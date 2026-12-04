"""Changes that need a person's approval.

The agents run alone, so nothing blocks the run: the gate acts on what the report offers. A patch that installs
packages, touches a secret, the deployment or the repository configuration, invalidates stored passwords or
sessions, or needs other files to change too is taken out of the combined diffs (proven.diff / all.diff). The
report lists it as a change card: files, commands, why, risks, how to check it, how to undo it.
"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import PurePosixPath

from .findings import Finding

MANIFESTS = {"package.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "requirements.txt",
             "pyproject.toml", "poetry.lock", "Pipfile", "Pipfile.lock", "composer.json", "composer.lock",
             "go.mod", "go.sum", "Cargo.toml", "Cargo.lock", "pom.xml", "build.gradle", "Gemfile", "Gemfile.lock"}
INFRA = {".gitignore", "Dockerfile", "docker-compose.yml", "docker-compose.yaml", "nginx.conf", "Procfile",
         ".htaccess", "vercel.json", "netlify.toml"}


def _name(path: str) -> str:
    return PurePosixPath(path or "").name


def is_dependency(f: Finding) -> bool:
    return f.rule in ("sec.dependency", "sec.no-lockfile") or _name(f.file) in MANIFESTS


EXAMPLES = (".example", ".sample", ".dist", ".template")


def is_secret(f: Finding) -> bool:
    if _name(f.file).endswith(EXAMPLES):  # placeholder values, nothing to revoke
        return False
    return f.rule.startswith("sec.secret") or f.source == "gitleaks" or _name(f.file).startswith(".env")


def reasons(f: Finding) -> list[str]:
    """Why a person must approve this change before it is applied; empty when it is safe to apply alone."""
    r = []
    text = f"{f.title} {f.detail}".lower()
    if is_dependency(f):
        r.append("it changes the dependencies: packages must be installed, the lock file regenerated and the "
                 "tests run")
    if is_secret(f):
        r.append("a secret was published: it must be revoked and replaced, and removing it from git needs "
                 "commands that a person runs")
    if _name(f.file) in INFRA or f.file.startswith((".github/", ".gitlab", "deploy/", "infra/")):
        r.append("it changes the deployment or the repository configuration")
    if f.rule == "sec.weak-hash" and ("password" in text or "mot de passe" in text):
        r.append("stored password hashes stop matching: existing accounts need a migration (rehash at next login)")
    if f.rule == "sec.cookie" or ("session" in text and f.axis == "security" and "secret" in text):
        r.append("it changes how users stay logged in: open sessions may end")
    other = [c for c in f.patch_checks if not c.startswith("it changes the same lines as patch")]
    if other:
        r.append("other places must change with it: " + other[0])
    return r


def gate(findings: list[Finding]) -> list[Finding]:
    """Mark the patches that need approval (f.approval). Returns them."""
    out = []
    for f in findings:
        f.approval = reasons(f) if f.patch_diff else []
        if f.approval:
            out.append(f)
    return out


def _dep(f: Finding) -> tuple[str, str, str, str]:
    """(package, version, fixed version, brought in by) from a sec.dependency finding."""
    m = re.search(r"dependency:\s*(\S+)\s+(\S+)", f.title)
    name, ver = (m.group(1), m.group(2)) if m else (f.title, "")
    fx = re.search(r"[Vv]ersions?\s+(\d[\w.+-]*)\s+(?:or later\s+)?fix", f.detail) \
        or re.search(r"(?:to|>=)\s*(\d+\.\d+[\w.+-]*)", f.fix)
    by = re.search(r"brought in by\s+([@\w./-]+)", f.detail)
    return name, ver, fx.group(1).rstrip(".") if fx else "", by.group(1).rstrip(".,") if by else ""


def _major(a: str, b: str) -> bool:
    x, y = re.match(r"\d+", a or ""), re.match(r"\d+", b or "")
    return bool(x and y and x.group(0) != y.group(0))


def cards(findings: list[Finding]) -> list[dict]:
    """One card per dependency manifest, one per published secret file, one per other gated patch."""
    out = []
    deps: dict[str, list[Finding]] = defaultdict(list)
    for f in findings:
        if f.rule == "sec.dependency":
            deps[f.file].append(f)
    for manifest, fs in deps.items():
        npm = _name(manifest) == "package.json"
        direct, trans, risks = [], [], []
        for f in fs:
            name, ver, fixed, by = _dep(f)
            target = fixed or "latest"
            (trans if by else direct).append((name, ver, target, by))
            if _major(ver, fixed) and not by:
                risks.append(f"{name} {ver} to {fixed} is a major version: its API may have changed")
        cmds = []
        tops = {n for n, *_ in direct}
        follow = [n for n, _, _, b in trans if b in tops]  # comes with the upgrade of its parent
        force = [(n, v, t) for n, v, t, b in trans if b not in tops and not _major(v, t)]
        manual = [n for n, v, t, b in trans if b not in tops and _major(v, t)]
        if npm:
            if direct:
                cmds.append("npm install " + " ".join(f"{n}@^{t}" if t[0].isdigit() else f"{n}@{t}"
                                                      for n, _, t, _ in direct))
            if force:
                cmds.append('# then add to package.json: "overrides": {' + ", ".join(
                    f'"{n}": "^{t}"' for n, _, t in force) + "} and run npm install again")
            if follow or manual:
                cmds.append(f"npm ls {' '.join(follow + manual)}   # still old? upgrade the package that brings it")
            cmds += ["npm audit", "npm test"]
        else:
            cmds += [f"upgrade {n} to {t}" for n, _, t, _ in direct + trans] + ["run the tests"]
        out.append({
            "title": f"Upgrade {len(fs)} vulnerable package(s) in {manifest}",
            "files": [manifest, "package-lock.json"] if npm else [manifest],
            "commands": cmds,
            "why": ", ".join(f"{n} {v}" + (f" (via {b})" if b else "") for n, v, _, b in direct + trans),
            "risks": risks + ["a new lock file pulls other versions too: run the app, not only the tests"],
            "check": "the dependency scan (osv-scanner or npm audit) no longer lists these packages; the tests pass",
            "rollback": f"git checkout -- {manifest}" + (" package-lock.json && npm ci" if npm else ""),
            "ids": [f.id for f in fs],
        })
    secrets: dict[str, list[Finding]] = defaultdict(list)
    for f in findings:
        if is_secret(f) and _name(f.file).startswith(".env"):
            secrets[f.file].append(f)
    for path, fs in secrets.items():
        out.append({
            "title": f"Take {path} out of the repository and replace its secrets",
            "files": [path, ".gitignore"],
            "commands": [f"# first revoke and regenerate each key of {path} at its provider",
                         f"git rm --cached {path}", f"echo {path} >> .gitignore",
                         f"# optional, with every clone owner: git filter-repo --path {path} --invert-paths"],
            "why": "the file is in the history: anyone with a clone has the keys",
            "risks": ["the app stops working until the new keys are set where it runs",
                      "rewriting the history forces everyone to clone again",
                      "undoing brings the file back, not the revoked keys"],
            "check": f"git ls-files {path} prints nothing; the old keys are refused by the provider",
            "rollback": f"git checkout HEAD~1 -- {path}",
            "ids": [f.id for f in fs],
        })
    done = {i for c in out for i in c["ids"]}
    for f in findings:
        if getattr(f, "approval", None) and f.id not in done:
            out.append({
                "title": f.title, "files": [f.file],
                "commands": [f"git apply {f.patch_file or f'patches/{f.id}.diff'}"],
                "why": "; ".join(f.approval),
                "risks": [c for c in f.patch_checks if c not in "; ".join(f.approval)],
                "check": "read the diff, run the tests, try the screen or route it changes",
                "rollback": f"git apply -R {f.patch_file or f'patches/{f.id}.diff'}",
                "ids": [f.id],
            })
    return out
