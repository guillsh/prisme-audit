"""External tools named in the brief: used when installed, skipped otherwise.

- gitleaks      : secrets (working tree + git history), values masked (--redact)
- osv-scanner   : vulnerable dependencies (offline database if downloaded in the last week)
- semgrep       : dangerous patterns, with OUR local rules (rules/semgrep.yml), no network
- html-validate : accessibility rules for HTML markup
- eslint + @creedengo/eslint-plugin : JS eco-design rules (installed in the audited project or globally)
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
import tempfile
from pathlib import Path

from . import references
from .findings import Finding
from .inventory import Inventory
from .rules import mk
from .rules.security import dummy_secret
from .util import line_text, log, redact_line

HERE = Path(__file__).parent
SEMGREP_RULES = HERE / "rules" / "semgrep.yml"

# html-validate rule -> our rule
HTMLV_MAP = {
    "wcag/h37": "a11y.img-alt", "area-alt": "a11y.img-alt", "input-missing-label": "a11y.input-label",
    "heading-level": "a11y.heading-order", "empty-title": "a11y.title", "wcag/h30": "a11y.link-name",
    "text-content": "a11y.button-name", "wcag/h32": "a11y.html-validate", "wcag/h36": "a11y.img-alt",
    "wcag/h63": "a11y.html-validate", "wcag/h67": "a11y.img-alt", "wcag/h71": "a11y.html-validate",
    "empty-heading": "a11y.heading-order", "no-autoplay": "a11y.autoplay", "meta-refresh": "a11y.html-validate",
    "hidden-focusable": "a11y.html-validate", "aria-label-misuse": "a11y.html-validate",
    "multiple-labeled-controls": "a11y.input-label", "prefer-native-element": "a11y.keyboard",
    "svg-focusable": "a11y.html-validate", "unique-landmark": "a11y.html-validate",
    "aria-hidden-body": "a11y.html-validate", "no-redundant-role": "a11y.html-validate",
}
HTMLV_RULES = {k: "error" for k in HTMLV_MAP}


ROOT = HERE.parent


def which(name: str) -> str | None:
    # 1) Node tools installed locally with "npm install" in the agent folder
    # (and binaries dropped by hand in the agent's bin/ folder, e.g. gitleaks.exe, osv-scanner.exe)
    for cand in (ROOT / "node_modules" / ".bin" / f"{name}.cmd", ROOT / "node_modules" / ".bin" / name,
                 ROOT / "bin" / f"{name}.exe", ROOT / "bin" / name):
        if cand.exists():
            return str(cand)
    p = shutil.which(name)
    if p:
        return p
    for extra in (Path.home() / "go" / "bin", Path.home() / ".local" / "bin", Path.home() / "bin"):
        for cand in (extra / name, extra / f"{name}.exe"):
            if cand.exists():
                return str(cand)
    return None


def _run(cmd: list[str], cwd: Path | None = None, timeout: int = 600) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        log(f"   ! {cmd[0]} : {e}")
        return None


def available() -> dict[str, str | None]:
    return {
        "gitleaks": which("gitleaks"),
        "osv-scanner": which("osv-scanner"),
        "semgrep": which("semgrep"),
        "html-validate": which("html-validate"),
        "eslint": which("eslint"),
    }


# ------------------------------------------------------------------ gitleaks
def gitleaks(inv: Inventory, exe: str) -> list[Finding]:
    out: list[Finding] = []
    with tempfile.TemporaryDirectory() as td:
        modes = [("dir", [exe, "dir", str(inv.root)])]
        if (inv.root / ".git").exists():
            modes.append(("git", [exe, "git", str(inv.root)]))
        for mode, base in modes:
            rep = Path(td) / f"gl-{mode}.json"
            opts = ["--report-format", "json", "--report-path", str(rep), "--redact", "--no-banner", "--exit-code", "0"]
            r = _run(base + opts)
            if r is not None and not rep.exists() and "unknown command" in (r.stderr + r.stdout).lower():
                # gitleaks < 8.19 (e.g. Ubuntu 24.04 package) has no dir/git subcommands, use "detect"
                old = [exe, "detect", "--source", str(inv.root)] + (["--no-git"] if mode == "dir" else [])
                r = _run(old + opts)
            if r is None or not rep.exists():
                if r is not None and r.stderr.strip():
                    log(f"   ! gitleaks ({mode}) : {r.stderr.strip().splitlines()[-1][:160]}")
                continue
            try:
                items = json.loads(rep.read_text(encoding="utf-8") or "[]")
            except json.JSONDecodeError:
                continue
            for it in items:
                path = it.get("File", "")
                try:
                    rel = Path(path).resolve().relative_to(inv.root).as_posix()
                except ValueError:
                    rel = path.replace("\\", "/")
                fi = inv.get(rel)
                line = it.get("StartLine") or None
                current = line_text(fi.lines(), line) if fi and fi.is_text else ""
                if current and dummy_secret(rel, current):
                    continue  # example value (.env.example) or test data, see security.dummy_secret
                ext = current if mode == "dir" else it.get("Match", "")
                commit = it.get("Commit", "")
                det = f"gitleaks rule {it.get('RuleID')}: {it.get('Description', '')}."
                if mode == "git" and commit:
                    det += f" Found in the git history (commit {commit[:8]}): revoke it even if it was deleted since."
                out.append(mk("sec.secret", rel, line, det, snippet=redact_line(ext or ""), source="gitleaks"))
    return out


# ------------------------------------------------------------------ osv-scanner
def _vkey(v: str) -> tuple:
    out = []
    for part in str(v).split("."):
        num = "".join(ch for ch in part if ch.isdigit())
        out.append(int(num) if num else 0)
    return tuple(out)


def _osv_db_fresh(max_days: float = 7) -> bool:
    """The osv-scanner offline database (user cache folder "osv-scalibr") exists and is less than a week old."""
    roots = [os.environ.get("OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY", ""), os.environ.get("LOCALAPPDATA", ""),
             os.environ.get("XDG_CACHE_HOME", ""), str(Path.home() / ".cache"), str(Path.home() / "Library" / "Caches")]
    for r in filter(None, roots):
        d = Path(r) / "osv-scalibr"
        zips = list(d.glob("*/all.zip")) if d.is_dir() else []
        if zips and time.time() - max(z.stat().st_mtime for z in zips) < max_days * 86400:
            return True
    return False


NPM_LOCKS = ("package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml")


def npm_without_lock(inv: Inventory) -> list[str]:
    """package.json files (outside dependency folders) with no lock file next to them: osv-scanner skips them."""
    out = []
    for fi in inv.files:
        p = Path(fi.path)
        if p.name == "package.json" and "node_modules" not in p.parts \
                and not any(inv.get((p.parent / lock).as_posix()) for lock in NPM_LOCKS):
            out.append(fi.path)
    return out


def generate_npm_locks(inv: Inventory, manifests: list[str], timeout: int = 240) -> tuple[Path | None, list[str]]:
    """Resolve each package.json into a package-lock.json, in a temporary copy that holds only the package.json.

    npm reads the public registry but installs nothing and runs no script (--package-lock-only --ignore-scripts).
    The project's .npmrc is not copied, so a registry set by the audited repo is not used. Returns the temporary
    folder (to delete) and the manifests that got a lock file.
    """
    npm = shutil.which("npm")
    if not npm or not manifests:
        return None, []
    tmp = Path(tempfile.mkdtemp(prefix="prisme-lock-"))
    done = []
    for rel in manifests:
        d = tmp / Path(rel).parent
        d.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(inv.root / rel, d / "package.json")
        r = _run([npm, "install", "--package-lock-only", "--ignore-scripts", "--no-audit", "--no-fund",
                  "--loglevel=error"], cwd=d, timeout=timeout)
        if r is not None and r.returncode == 0 and (d / "package-lock.json").exists():
            done.append(rel)
        else:
            err = (r.stderr.strip().splitlines() or ["no output"])[-1][:160] if r is not None else "timeout"
            log(f"   ! npm could not resolve {rel} ({err})")
    return tmp, done


def _osv_scan(exe: str, root: Path, offline: bool) -> dict | None:
    base = [exe, "scan", "source", "-r", "--format", "json"]
    # Order: local database updated if the network allows -> local database only -> online API.
    if offline and _osv_db_fresh():
        variants = [["--offline"], ["--offline-vulnerabilities", "--download-offline-databases"], []]
    elif offline:
        variants = [["--offline-vulnerabilities", "--download-offline-databases"], ["--offline"], []]
    else:
        variants = [[], ["--offline"]]
    r = None
    for extra in variants:
        r = _run(base + extra + [str(root)], timeout=900)
        if r is not None and r.stdout.strip().startswith("{"):
            break
    if r is None or not r.stdout.strip().startswith("{"):
        if r is not None and r.stderr:
            log(f"   ! osv-scanner : {r.stderr.strip().splitlines()[-1][:200] if r.stderr.strip() else 'no result'}")
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None


def osv(inv: Inventory, exe: str, offline: bool, npm_lock: bool = True) -> list[Finding]:
    if not inv.manifests():
        return []
    lockless = npm_without_lock(inv)
    tmp, resolved = generate_npm_locks(inv, lockless) if npm_lock and lockless else (None, [])
    try:
        out: list[Finding] = []
        # the repo itself, unless its only manifests are the package.json files resolved in the copy
        others = [m for m in inv.manifests() if m.path not in resolved]
        if others:
            data = _osv_scan(exe, inv.root, offline)
            if data:
                out += _osv_findings(data, inv, inv.root)
        if tmp and resolved:
            log(f"   - osv-scanner on {len(resolved)} lock file(s) generated by npm from package.json")
            data = _osv_scan(exe, tmp, offline)
            if data:
                out += _osv_findings(data, inv, tmp, generated=True)
        return out
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)


def _npm_tree(lock: Path) -> tuple[set[str], dict[str, str]]:
    """From a package-lock.json (v2/v3): the direct dependencies, and for every other package the first direct
    dependency that brings it in."""
    try:
        data = json.loads(lock.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set(), {}
    pkgs = data.get("packages", {})
    top = pkgs.get("", {})
    direct = set(top.get("dependencies", {})) | set(top.get("devDependencies", {})) | set(top.get("optionalDependencies", {}))

    def deps(name: str) -> list[str]:
        p = pkgs.get(f"node_modules/{name}", {})
        return list(p.get("dependencies", {})) + list(p.get("optionalDependencies", {}))

    via: dict[str, str] = {}
    for d in sorted(direct):
        todo, seen = deps(d), set()
        while todo:
            n = todo.pop()
            if n in seen or n in direct:
                continue
            seen.add(n)
            via.setdefault(n, d)
            todo.extend(deps(n))
    return direct, via


def _osv_findings(data: dict, inv: Inventory, root: Path, generated: bool = False) -> list[Finding]:
    """generated: the results come from a package-lock.json that npm resolved in a copy; they are reported on the
    repo's package.json (direct dependencies on their line, the others on line 1 with the word "transitive")."""
    out = []
    for res in data.get("results", []):
        src = res.get("source", {}).get("path", "")
        try:
            rel = Path(src).resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            rel = src
        via: dict[str, str] = {}
        direct: set[str] = set()
        if generated:
            lock = root / rel
            rel = (Path(rel).parent / "package.json").as_posix()
            direct, via = _npm_tree(lock)
        fi = inv.get(rel)
        for pkg in res.get("packages", []):
            p = pkg.get("package", {})
            name, ver = p.get("name"), p.get("version")
            vulns = pkg.get("vulnerabilities", [])
            if not vulns:
                continue
            ids = sorted({v.get("id") for v in vulns})
            scores = []
            for g in pkg.get("groups", []):
                try:
                    scores.append(float(g.get("max_severity") or 0))
                except ValueError:
                    pass
            top = max(scores, default=0.0)
            sev = "critical" if top >= 9.0 else "major" if top >= 4.0 or not scores else "minor"
            # lowest version that fixes every vulnerability (preferably within the same major version)
            per_vuln = []
            cur = _vkey(ver or "0")
            for v in vulns:
                fx = {ev["fixed"] for aff in v.get("affected", []) for rng in aff.get("ranges", [])
                      for ev in rng.get("events", []) if "fixed" in ev and _vkey(ev["fixed"]) > cur
                      and "-" not in ev["fixed"]}
                same = [x for x in fx if _vkey(x)[:1] == cur[:1]]
                if fx:
                    per_vuln.append(min(same or fx, key=_vkey))
            line = None
            transitive = generated and name not in direct
            if fi and fi.is_text and not transitive:
                lines = fi.lines()
                line = (next((i for i, l in enumerate(lines, 1) if f'"node_modules/{name}"' in l), None)
                        or next((i for i, l in enumerate(lines, 1) if f'"{name}"' in l or l.strip().startswith(f"{name}==")), None))
            elif transitive:
                line = 1
            det = (f"{name} {ver}: {len(ids)} known vulnerabilit{'y' if len(ids) == 1 else 'ies'}, max CVSS {top:.1f} "
                   f"({', '.join(ids[:5])}{'...' if len(ids) > 5 else ''}).")
            fixv = max(per_vuln, key=_vkey) if per_vuln else ""
            if fixv:
                det += f" Version {fixv} fixes all of them."
            if transitive:
                det += (f" Transitive dependency, brought in by {via[name]}." if via.get(name)
                        else " Transitive dependency.")
            if generated:
                det += (" Versions resolved by npm from package.json on the audit date, as the repo has no lock file: "
                        "a version range may resolve to another version on the deployed server.")
            low = rel.lower()
            cmd = (f" (npm install {name}@^{fixv})" if low.endswith(("package-lock.json", "package.json", "yarn.lock", "pnpm-lock.yaml"))
                   else f" (pip install \"{name}>={fixv}\")" if low.endswith((".txt", ".toml", ".lock", "pipfile")) else "")
            fix_txt = (f"Upgrade {name} to {fixv} or later{cmd}, then run the tests again." if fixv else
                    f"No fixed version is known for {name}: replace the dependency or isolate its use.")
            if transitive and fixv:  # not installed directly: upgrade what brings it in, or pin it
                fix_txt = (f"Upgrade {via.get(name) or 'the dependency that brings it in'} to a version that uses "
                           f"{name} {fixv} or later, or force that version with an \"overrides\" entry in "
                           f"package.json; then commit the lock file and run the tests again.")
            out.append(mk("sec.dependency", fi or rel, line, det, severity=sev, source="osv-scanner",
                          snippet=f"{name}@{ver}", title=f"Vulnerable dependency: {name} {ver}",
                          fix=fix_txt, refs_extra=ids[:3]))
    return out


# ------------------------------------------------------------------ semgrep
def semgrep(inv: Inventory, exe: str) -> list[Finding]:
    if not SEMGREP_RULES.exists():
        return []
    r = _run([exe, "scan", "--config", str(SEMGREP_RULES), "--json", "--metrics=off", "--quiet",
              "--disable-version-check", "--exclude", "node_modules", str(inv.root)], timeout=900)
    if r is None or not r.stdout.strip().startswith("{"):
        return []
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        return []
    out = []
    for res in data.get("results", []):
        path = res.get("path", "")
        try:
            rel = Path(path).resolve().relative_to(inv.root).as_posix()
        except ValueError:
            rel = path
        meta = res.get("extra", {}).get("metadata", {})
        rid = meta.get("audit_rule", "sec.semgrep")
        fi = inv.get(rel)
        line = res.get("start", {}).get("line")
        msg = res.get("extra", {}).get("message", "")
        sev = meta.get("audit_severity")
        out.append(mk(rid, fi or rel, line, f"semgrep {res.get('check_id', '').split('.')[-1]}: {msg}",
                      severity=sev, source="semgrep"))
    return out


# ------------------------------------------------------------------ html-validate
def html_validate(inv: Inventory, exe: str) -> list[Finding]:
    files = [f for f in inv.by_kind("markup") if f.ext in (".html", ".htm", ".xhtml") and not f.minified]
    if not files:
        return []
    out = []
    with tempfile.TemporaryDirectory() as td:
        cfg = Path(td) / "htmlvalidate.json"
        cfg.write_text(json.dumps({"root": True, "rules": HTMLV_RULES}), encoding="utf-8")
        for chunk in range(0, len(files), 50):
            batch = files[chunk:chunk + 50]
            r = _run([exe, "--config", str(cfg), "--formatter", "json"] + [str(f.abs) for f in batch])
            if r is None or not r.stdout.strip().startswith("["):
                continue
            try:
                data = json.loads(r.stdout)
            except json.JSONDecodeError:
                continue
            for res in data:
                try:
                    rel = Path(res.get("filePath", "")).resolve().relative_to(inv.root).as_posix()
                except ValueError:
                    continue
                fi = inv.get(rel)
                for msg in res.get("messages", []):
                    rid = HTMLV_MAP.get(msg.get("ruleId"), "a11y.html-validate")
                    out.append(mk(rid, fi or rel, msg.get("line"), f"html-validate {msg.get('ruleId')}: {msg.get('message')}",
                                  source="html-validate"))
    return out


# ------------------------------------------------------------------ eslint + creedengo
CREEDENGO_MAP = {
    "no-import-all-from-library": "green.import-all", "no-multiple-access-dom-element": "green.dom-access",
    "no-multiple-style-changes": "green.style-batch", "avoid-css-animations": "green.animation",
    "avoid-autoplay": "green.autoplay", "prefer-lighter-formats-for-image-files": "green.image-format",
    "limit-db-query-results": "green.select-star",
}

def creedengo(inv: Inventory, exe: str) -> list[Finding]:
    js = [f for f in inv.by_kind("script", "jsx") if not f.minified]
    if not js:
        return []
    # The config is written in the agent folder so that Node finds @creedengo/eslint-plugin there
    cfg_dir = ROOT / ".cache"
    cfg_dir.mkdir(exist_ok=True)
    cfg = cfg_dir / "eslint.config.mjs"
    cfg.write_text(
        "import creedengo from '@creedengo/eslint-plugin';\n"
        "export default [{ files: ['**/*.{js,mjs,cjs,jsx,ts,tsx}'], plugins: { '@creedengo': creedengo },\n"
        "  languageOptions: { ecmaVersion: 'latest', sourceType: 'module', parserOptions: { ecmaFeatures: { jsx: true } } },\n"
        "  rules: Object.fromEntries(Object.keys(creedengo.rules).map(r => ['@creedengo/' + r, 'warn'])) }];\n",
        encoding="utf-8")
    files = [str(f.abs) for f in js[:300] if f.ext in (".js", ".mjs", ".cjs", ".jsx")]
    if not files:
        return []
    r = _run([exe, "--no-config-lookup", "-c", str(cfg), "-f", "json", "--no-warn-ignored"] + files, cwd=inv.root)
    if r is None or not r.stdout.strip().startswith("["):
        return []
    out = []
    for res in json.loads(r.stdout):
        try:
            rel = Path(res.get("filePath", "")).resolve().relative_to(inv.root).as_posix()
        except ValueError:
            continue
        fi = inv.get(rel)
        for msg in res.get("messages", []):
            rule_id = msg.get("ruleId") or ""
            if not rule_id.startswith("@creedengo/"):
                continue
            out.append(mk(CREEDENGO_MAP.get(rule_id.split("/")[-1], "green.creedengo"), fi or rel, msg.get("line"),
                          f"creedengo {rule_id.split('/')[-1]}: {msg.get('message')}", source="creedengo"))
    return out


def run_all(inv: Inventory, cfg: dict) -> tuple[list[Finding], dict]:
    tools = available()
    status = {}
    out: list[Finding] = []
    enabled = cfg.get("tools", {})
    for name, fn in (("gitleaks", lambda e: gitleaks(inv, e)),
                     ("osv-scanner", lambda e: osv(inv, e, enabled.get("osv_offline", True),
                                                   enabled.get("npm_lock", True))),
                     ("semgrep", lambda e: semgrep(inv, e)),
                     ("html-validate", lambda e: html_validate(inv, e)),
                     ("eslint", lambda e: creedengo(inv, e))):
        exe = tools.get(name)
        if not enabled.get(name.replace("-", "_"), True):
            status[name] = "disabled"
            continue
        if not exe:
            status[name] = "not installed"
            continue
        log(f"   - {name}")
        try:
            res = fn(exe)
            status[name] = f"{len(res)} finding(s)"
            out.extend(res)
        except Exception as e:  # a failing tool must never block the audit
            status[name] = f"error: {e}"
    _ = references
    return out, status
