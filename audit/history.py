"""Report history: each final report is copied to reports/.history/<repo>/<id>/ so a new audit does not erase the last one.

Used by the CLI (after the final report) and by the web API (lists, archives reports made before this existed, deletes).
Standard library only.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from collections import Counter
from pathlib import Path

HISTORY = ".history"
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
ID_RE = re.compile(r"^\d{8}-\d{4}(-\d{1,3})?$")
SNAPSHOT = "snapshot.json"


def valid_name(name: str) -> bool:
    return bool(NAME_RE.match(name or "")) and ".." not in name


def valid_id(snap: str) -> bool:
    return bool(ID_RE.match(snap or ""))


def history_dir(reports_dir: Path, name: str) -> Path:
    return reports_dir / HISTORY / name


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _grade(kept: list[dict], axis: str) -> str:
    from .report import grade  # late import: report imports most of the package
    return grade(Counter(f.get("severity") for f in kept if f.get("axis") == axis))


def summary(data: dict) -> dict:
    """What the history list shows for one report: date, engine, counts and grade per axis."""
    meta = data.get("meta", {})
    kept = data.get("findings", [])
    axes = [a for a in (meta.get("axes") or ["accessibility", "security", "green"])]
    fp = meta.get("footprint") or {}
    return {
        "date": meta.get("date", ""),
        "commit": meta.get("commit", ""),
        "engine": meta.get("engine", ""),
        "step": meta.get("step", ""),
        "kept": len(kept),
        "to_confirm": len(data.get("to_confirm", [])),
        "rejected": len(data.get("rejected", [])),
        "critical": sum(1 for f in kept if f.get("severity") == "critical"),
        "axes": {a: {"count": sum(1 for f in kept if f.get("axis") == a), "grade": _grade(kept, a)} for a in axes},
        "total_wh": fp.get("total_wh"),
        "gco2e": fp.get("gco2e"),
    }


def _new_id(hdir: Path, date: str) -> str:
    digits = re.sub(r"\D", "", date)[:12]
    base = f"{digits[:8]}-{digits[8:12]}" if len(digits) == 12 else "00000000-0000"
    snap, n = base, 1
    while (hdir / snap).exists():
        n += 1
        snap = f"{base}-{n}"
    return snap


def snapshot(report_dir: Path) -> str | None:
    """Copy a final report into the history. Returns the snapshot id, or None when there is nothing new to keep
    (no report, partial report, or the same findings.json as the last snapshot)."""
    fj = report_dir / "findings.json"
    if not fj.is_file() or not valid_name(report_dir.name):
        return None
    try:
        data = json.loads(fj.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    meta = data.get("meta", {})
    if meta.get("step") not in (None, "final"):
        return None
    sha = _sha(fj)
    hdir = history_dir(report_dir.parent, report_dir.name)
    if any(s.get("sha256") == sha for s in list_snapshots(report_dir.parent, report_dir.name)):
        return None
    hdir.mkdir(parents=True, exist_ok=True)
    snap = _new_id(hdir, meta.get("date", ""))
    tmp = hdir / f".tmp-{snap}"
    shutil.copytree(report_dir, tmp)
    info = dict(summary(data), id=snap, sha256=sha)
    (tmp / SNAPSHOT).write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.rename(hdir / snap)  # a reader never sees a half-copied snapshot
    return snap


def list_snapshots(reports_dir: Path, name: str) -> list[dict]:
    """Snapshots of one repo, newest first."""
    hdir = history_dir(reports_dir, name)
    out = []
    if hdir.is_dir():
        for d in hdir.iterdir():
            if not (d.is_dir() and valid_id(d.name)):
                continue
            try:
                out.append(json.loads((d / SNAPSHOT).read_text(encoding="utf-8")))
            except (OSError, json.JSONDecodeError):
                continue
    return sorted(out, key=lambda s: s.get("id", ""), reverse=True)


def projects(reports_dir: Path) -> list[str]:
    """Repos with a current report or at least one snapshot."""
    names = {p.name for p in reports_dir.iterdir() if (p / "findings.json").is_file() and valid_name(p.name)}
    root = reports_dir / HISTORY
    if root.is_dir():
        names |= {p.name for p in root.iterdir() if p.is_dir() and valid_name(p.name) and any(p.iterdir())}
    return sorted(names)


def delete_snapshot(reports_dir: Path, name: str, snap: str) -> bool:
    if not (valid_name(name) and valid_id(snap)):
        return False
    d = history_dir(reports_dir, name) / snap
    if not d.is_dir():
        return False
    shutil.rmtree(d)
    hdir = history_dir(reports_dir, name)
    if hdir.is_dir() and not any(hdir.iterdir()):
        hdir.rmdir()
    return True


def delete_project(reports_dir: Path, name: str) -> bool:
    """Remove the current report and every snapshot of one repo."""
    if not valid_name(name):
        return False
    found = False
    for d in (reports_dir / name, history_dir(reports_dir, name)):
        if d.is_dir():
            shutil.rmtree(d)
            found = True
    return found
