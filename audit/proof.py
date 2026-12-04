"""Proven fixes: a patch is applied to a copy of the repo and the rules run again.

- "proven": the patch changes the flagged line, the patched file still parses, the rule no longer fires there, no
  other rule fires on the file where it did not before, and the patch keeps working with the rest of the repo
  (callers of the functions it changes, values the pages send, URLs the pages load, values passed to the
  template: see contracts.py).
- "proposed": one of these could not be checked or failed (model finding, external tool, the rule still fires, a
  caller to update...), so a person has to review it. The reasons are in patch_checks and in the report.

Each patch is also written as a unified diff (reports/<repo>/patches/<id>.diff) that applies with `git apply`.
"""
from __future__ import annotations

import difflib
import json
import shutil
import subprocess
import tempfile
import time
from collections import Counter
from pathlib import Path

from . import contracts
from .findings import SEV_RANK, Finding
from .inventory import build_inventory
from .util import log, norm_ws

MAX_COPY_BYTES = 2_000_000


def apply_fix(lines: list[str], first: int, last: int, fixed: str, window: tuple[int, int]) -> list[str] | None:
    """New file lines with lines first..last (1-based) replaced, or None if the range is not usable."""
    a, b = window
    if not (a <= first <= last <= b) or last > len(lines):
        return None
    new = fixed.rstrip("\n").split("\n")
    indent = lines[first - 1][: len(lines[first - 1]) - len(lines[first - 1].lstrip())]
    if indent and all(not x[:1].isspace() for x in new if x.strip()):
        new = [indent + x if x.strip() else x for x in new]  # the model dropped the indentation
    return lines[: first - 1] + new + lines[last:]


def unified(path: str, old_text: str, new_text: str, crlf: bool = False) -> str:
    """git-style diff, including the marker for a file without a final newline.

    crlf: the file on disk ends its lines with \\r\\n (FileInfo.text() reads it with \\n only); the diff then
    carries \\r\\n in its code lines, otherwise `git apply` does not find them."""
    if crlf:
        old_text, new_text = old_text.replace("\n", "\r\n"), new_text.replace("\n", "\r\n")
    out = []
    for line in difflib.unified_diff(old_text.splitlines(keepends=True), new_text.splitlines(keepends=True),
                                     f"a/{path}", f"b/{path}", n=2):
        out.append(line)
        if not line.endswith("\n"):
            out.append("\n\\ No newline at end of file\n")
    return "".join(out)


def parses(path: str, text: str) -> str | None:
    """None if the patched file parses (when we know how to check), else the error."""
    if path.endswith(".py"):
        try:
            compile(text, path, "exec")
        except SyntaxError as e:
            return f"Python syntax error line {e.lineno}"
    elif path.endswith(".json"):
        try:
            json.loads(text)
        except json.JSONDecodeError as e:
            return f"invalid JSON line {e.lineno}"
    elif path.endswith((".js", ".mjs", ".cjs")) and shutil.which("node"):
        with tempfile.NamedTemporaryFile("w", suffix=Path(path).suffix, delete=False, encoding="utf-8") as t:
            t.write(text)
        try:
            r = subprocess.run(["node", "--check", t.name], capture_output=True, text=True, timeout=20)
            if r.returncode:
                return "JavaScript syntax error: " + (r.stderr.strip().splitlines() or ["?"])[-1][:120]
        except (OSError, subprocess.TimeoutExpired):
            return None
        finally:
            Path(t.name).unlink(missing_ok=True)
    return None


def _modules():
    from .rules import a11y, green, security
    return {"accessibility": a11y.run, "security": security.run, "green": green.run}


def _run_rules(root: Path, runs: dict) -> dict[str, list[Finding]]:
    inv = build_inventory(root)
    return {axis: run(inv) for axis, run in runs.items()}


def _fires(results: dict[str, list[Finding]], f: Finding, lo: int, hi: int) -> bool:
    return any(x.rule == f.rule and x.file == f.file and x.line and lo <= x.line <= hi
               for x in results.get(f.axis, []))


def _signature(results: dict[str, list[Finding]], path: str, skip_rule: str, region: tuple[int, int]) -> Counter:
    """What the rules report on one file, independent of line numbers (a patch shifts the lines below it).

    On the patched lines (region) the text changes, so only the rule counts there: a rule that already fired on
    the replaced lines and still fires on the new ones is not a new problem."""
    a, b = region
    return Counter((x.rule, "@patched" if x.line and a <= x.line <= b else norm_ws(x.snippet))
                   for fs in results.values() for x in fs if x.file == path and x.rule != skip_rule)


def _new_problems(before: dict, after: dict, path: str, skip_rule: str, old_region: tuple[int, int],
                  new_region: tuple[int, int]) -> list[str]:
    added = _signature(after, path, skip_rule, new_region) - _signature(before, path, skip_rule, old_region)
    out = []
    for (rule, snippet), _ in added.items():
        x = next(x for fs in after.values() for x in fs if x.file == path and x.rule == rule
                 and ((snippet == "@patched" and x.line and new_region[0] <= x.line <= new_region[1])
                      or norm_ws(x.snippet) == snippet))
        out.append(f"the patch adds a new problem: {x.title} (line {x.line} of the patched file)")
    return out


def prove(findings: list[Finding], inv, budget_s: float = 90, deadline_ts: float | None = None) -> dict:
    """Check every finding that has a diff. Returns counts."""
    todo = [f for f in findings if f.patch_diff and f.status != "rejected"]
    stats = {"proven": 0, "proposed": 0}
    if not todo:
        return stats
    t0 = time.time()
    tmp = Path(tempfile.mkdtemp(prefix="prisme-proof-"))
    try:
        for fi in inv.files:  # text files only: the rules do not read the rest
            if fi.is_text and fi.size <= MAX_COPY_BYTES:
                dst = tmp / fi.path
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(inv.root / fi.path, dst)
        runs = _modules()
        base = _run_rules(tmp, runs)
        for f in todo:
            fi = inv.get(f.file)
            new_text = getattr(f, "_patched_text", None)  # set by attach_diff
            first, last = getattr(f, "_replaced", (f.line or 0, f.line or 0))
            err = parses(f.file, new_text) if new_text is not None else None
            f.patch_checks = []
            if new_text is None or fi is None:
                f.patch_status = "proposed: not re-checked"
                stats["proposed"] += 1
                continue
            if err:
                f.patch_status = f"proposed: the patched file does not parse ({err})"
                stats["proposed"] += 1
                continue
            if time.time() - t0 > budget_s or (deadline_ts and time.time() > deadline_ts):
                f.patch_status = "proposed: not re-checked (time budget)"
                stats["proposed"] += 1
                continue
            # what the patch could break elsewhere: checked for every patch, model findings included
            f.patch_checks = contracts.check(inv, f.file, fi.text(), new_text, first, last)
            (tmp / f.file).write_text(new_text, encoding="utf-8")
            try:
                after = _run_rules(tmp, runs)
            finally:
                shutil.copyfile(inv.root / f.file, tmp / f.file)
            lo, hi = getattr(f, "_patched_range", (f.line, f.line))  # the replaced lines only: a
            # neighbour with the same problem must not hide that this one is fixed
            f.patch_checks += _new_problems(base, after, f.file, f.rule, (first, last), (lo, max(lo, hi)))
            if f.source.startswith("llm") or f.axis not in runs:
                status = "proposed: model finding, no rule to run again; review it"
            elif not _fires(base, f, f.line - 1, f.line + 1):
                status = "proposed: the rule cannot be re-run on this file alone"
            elif f.line and not first <= f.line <= last:
                status = "proposed: the patch does not change the flagged line"
            elif _fires(after, f, lo, max(lo, hi)):
                status = "proposed: the rule still fires on the patched copy"
            elif f.patch_checks:
                status = "proposed: the rule no longer fires, but the patch breaks or leaves out other code"
            else:
                status = "proven: the rule no longer fires on the patched copy, and no other check fails"
            f.patch_status = status
            stats["proven" if status.startswith("proven") else "proposed"] += 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    log(f"   patches checked: {stats['proven']} proven, {stats['proposed']} to review")
    return stats


def attach_diff(f: Finding, fi, first: int, last: int, fixed: str, window: tuple[int, int]) -> bool:
    """Compute the diff of the fixer's answer; False if the line range it gave is not usable."""
    text = fi.text() or ""
    lines = text.split("\n")
    eol = text.endswith("\n")
    if eol:
        lines = lines[:-1]  # split() leaves an empty string after the final newline
    new = apply_fix(lines, first, last, fixed, window)
    if new is None or new == lines:
        return False
    f._original_text = text
    f._patched_text = "\n".join(new) + ("\n" if eol else "")
    f._patched_range = (first, first + len(new) - len(lines) + last - first)
    f._replaced = (first, last)
    try:
        crlf = b"\r\n" in fi.abs.read_bytes()[:65536]
    except OSError:
        crlf = False
    f.patch_diff = unified(f.file, text, f._patched_text, crlf)
    return True


# ------------------------------------------------------------------ patches that go together
def _replacement(f: Finding) -> tuple[int, int, list[str]]:
    """(first, last, new lines): the lines of the original file that the patch replaces, and by what."""
    first, last = f._replaced
    old_n, new = len(f._original_text.split("\n")), f._patched_text.split("\n")
    return first, last, new[first - 1: last + len(new) - old_n]


def _priority(f: Finding):
    first, last = f._replaced
    return (SEV_RANK.get(f.severity, 9), not f.patch_status.startswith("proven"), -(last - first), f.file, first)


def combine(findings: list[Finding]) -> tuple[list[Finding], list[tuple[Finding, Finding]]]:
    """The patches that can be applied together: per file, a patch is left out when it replaces lines that a
    patch of higher priority (more severe, proven, wider) already replaces. Returns (kept, [(left out, by)])."""
    kept: list[Finding] = []
    left: list[tuple[Finding, Finding]] = []
    for f in sorted(findings, key=_priority):
        a, b = f._replaced
        clash = next((k for k in kept if k.file == f.file and a <= k._replaced[1] and k._replaced[0] <= b), None)
        if clash:
            left.append((f, clash))
        else:
            kept.append(f)
    return kept, left


def combined_diff(patches: list[Finding]) -> str:
    """One diff per file with every patch applied, built on the original lines (not one diff after another)."""
    out = []
    for path in sorted({f.file for f in patches}):
        fs = sorted((f for f in patches if f.file == path), key=lambda f: f._replaced[0], reverse=True)
        original = fs[0]._original_text
        eol = original.endswith("\n")
        lines = original.split("\n")[:-1] if eol else original.split("\n")
        for f in fs:  # bottom first: the line numbers above stay valid
            first, last, new = _replacement(f)
            lines = lines[: first - 1] + new + lines[last:]
        text = "\n".join(lines) + ("\n" if eol else "")
        out.append(unified(path, original, text, crlf="\r\n" in fs[0].patch_diff))
    return "".join(out)


def write_combined(findings: list[Finding], out_dir: Path) -> dict:
    """patches/proven.diff (proven patches only) and patches/all.diff (every patch that parses and passed the
    checks, proven or to review), each applying with one `git apply`. Notes the overlapping patches."""
    ok = [f for f in findings if f.patch_diff and f.status != "rejected" and hasattr(f, "_original_text")
          and hasattr(f, "_replaced") and "does not parse" not in f.patch_status and not f.patch_checks
          and not f.approval]  # changes a person approves are applied one by one (approval.py)
    if not ok:
        return {}
    kept, left = combine(ok)
    for f, by in left:
        f.patch_checks.append(f"it changes the same lines as patch {by.id} ({by.title}): apply one of the two; "
                              f"the combined diffs keep {by.id}")
    res = {"left_out": [f.id for f, _ in left]}
    for name, sel in (("proven", [f for f in kept if f.patch_status.startswith("proven")]), ("all", kept)):
        if sel:
            (out_dir / "patches").mkdir(parents=True, exist_ok=True)
            (out_dir / "patches" / f"{name}.diff").write_bytes(combined_diff(sel).encode("utf-8"))
            res[name] = len(sel)
    return res
