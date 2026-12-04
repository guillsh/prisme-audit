"""Audits started from the web UI: a git URL to clone or an uploaded folder, run one at a time with `python -m audit`.

Each job is a JSON file and a log in reports/.jobs/. The audit itself is the CLI, run as a child process, so a web
audit gives the same report (and history snapshot) as one run by hand. Standard library only.
"""
from __future__ import annotations

import ipaddress
import json
import os
import queue
import re
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import tarfile
import threading
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

from . import history

ROOT = Path(__file__).resolve().parent.parent
JOBS = ".jobs"
ID_RE = re.compile(r"^\d{8}-\d{6}-[0-9a-f]{6}$")
AXES = ("accessibility", "security", "green")
ACTIVE = ("queued", "running")

MAX_UPLOAD = int(os.environ.get("PRISME_MAX_UPLOAD_MB", "200")) * 1024 * 1024
MAX_FILES = int(os.environ.get("PRISME_MAX_FILES", "20000"))
MAX_EXTRACTED = int(os.environ.get("PRISME_MAX_EXTRACTED_MB", "500")) * 1024 * 1024
MAX_CLONE = int(os.environ.get("PRISME_MAX_CLONE_MB", "1000")) * 1024 * 1024
JOB_TIMEOUT = int(os.environ.get("PRISME_JOB_TIMEOUT_MIN", "90")) * 60
CLONE_TIMEOUT = 300
QUEUE_MAX = 10


class JobError(ValueError):
    """A request the API refuses (bad URL, too big...): the message is shown to the user."""


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def safe_name(raw: str) -> str:
    """Report name from a repo or folder name: letters, digits, dot, dash, underscore."""
    n = re.sub(r"[^A-Za-z0-9._-]+", "-", (raw or "").strip()).strip(".-_")[:80]
    if not history.valid_name(n):
        raise JobError("give a report name made of letters, digits, '.', '-' or '_'")
    return n


def check_git_url(url: str) -> str:
    """Public https URL only: no credentials, no other protocol, no address on a private network (the server
    would otherwise clone from its own network on behalf of the user)."""
    url = (url or "").strip()
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or len(url) > 500:
        raise JobError("the git URL must start with https:// (e.g. https://github.com/org/repo.git)")
    if parts.username or parts.password or "@" in parts.netloc:
        raise JobError("the git URL must not contain a user name or a password: only public repositories")
    if not re.fullmatch(r"[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+", url):
        raise JobError("the git URL contains characters that are not allowed")
    try:
        infos = socket.getaddrinfo(parts.hostname, parts.port or 443, proto=socket.IPPROTO_TCP)
    except socket.gaierror:
        raise JobError(f"unknown host: {parts.hostname}") from None
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if not ip.is_global:
            raise JobError(f"{parts.hostname} is on a private network: only public repositories can be audited")
    return url


def read_env(path: Path) -> dict:
    """KEY=VALUE lines of .env, without changing os.environ: the audit process reads .env itself."""
    out = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return out
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            k, v = k.strip().removeprefix("export ").strip(), v.strip().strip('"').strip("'")
            if k and v:
                out[k] = v
    return out


def name_from_url(url: str) -> str:
    return re.sub(r"\.git$", "", urlsplit(url).path.rstrip("/").split("/")[-1] or "repo")


class Manager:
    """Jobs on disk, one worker thread, one audit at a time."""

    def __init__(self, reports: Path, work: Path, config: Path | None = None):
        self.reports = reports
        self.dir = reports / JOBS
        self.work = work
        self.config = config or ROOT / "config.toml"
        self.lock = threading.Lock()
        self.q: queue.Queue[str] = queue.Queue()
        self.procs: dict[str, subprocess.Popen] = {}
        self.cancelled: set[str] = set()
        self.dir.mkdir(parents=True, exist_ok=True)
        self.work.mkdir(parents=True, exist_ok=True)
        for job in self.list(limit=10_000):  # the API restarted while these were waiting or running
            if job["status"] in ACTIVE:
                self._update(job["id"], status="interrupted", finished=now(),
                             error="the server restarted during the audit; launch it again")
                shutil.rmtree(self.work / job["id"], ignore_errors=True)
        threading.Thread(target=self._worker, daemon=True, name="audit-worker").start()

    # ------------------------------------------------------------------ backends
    def backends(self) -> list[dict]:
        """Model backends usable from this server: tools only always; a provider when its key (and URL) is set."""
        out = [{"name": "none", "label": "Tools only (no model, fastest)"}]
        try:
            from .__main__ import load_config  # read only: the CLI and config.toml are used as they are
            providers = load_config(self.config).get("providers", {})
        except (OSError, ValueError, ImportError):
            providers = {}
        env = {**read_env(ROOT / ".env"), **{k: v for k, v in os.environ.items() if v}}  # .env re-read each time
        ready = []
        for name, p in providers.items():
            key = env.get(p.get("api_key_env", ""), "") if p.get("api_key_env") else "x"
            url = p.get("base_url") or env.get(p.get("base_url_env", ""), "")
            if key and url:
                ready.append(name)
                out.append({"name": name, "label": f"{name} ({p.get('model', 'default model')})"})
        if len(ready) > 1:
            out.append({"name": "pool", "label": f"All providers in parallel ({', '.join(ready)})"})
        return out

    # ------------------------------------------------------------------ jobs on disk
    def _path(self, job_id: str) -> Path:
        return self.dir / f"{job_id}.json"

    def log_path(self, job_id: str) -> Path:
        return self.dir / f"{job_id}.log"

    def get(self, job_id: str) -> dict | None:
        if not ID_RE.match(job_id or ""):
            return None
        try:
            return json.loads(self._path(job_id).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None

    def list(self, limit: int = 50) -> list[dict]:
        jobs = []
        for p in sorted(self.dir.glob("*.json"), reverse=True)[:limit]:
            try:
                jobs.append(json.loads(p.read_text(encoding="utf-8")))
            except (OSError, json.JSONDecodeError):
                continue
        return jobs

    def log_tail(self, job_id: str, lines: int = 300) -> str:
        try:
            with open(self.log_path(job_id), "rb") as f:
                f.seek(0, os.SEEK_END)
                f.seek(max(0, f.tell() - 200_000))
                return b"\n".join(f.read().splitlines()[-lines:]).decode("utf-8", "replace")
        except OSError:
            return ""

    def _save(self, job: dict) -> None:
        tmp = self._path(job["id"]).with_suffix(".tmp")
        tmp.write_text(json.dumps(job, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self._path(job["id"]))

    def _update(self, job_id: str, **changes) -> dict:
        with self.lock:
            job = self.get(job_id) or {"id": job_id}
            job.update(changes)
            self._save(job)
            return job

    def _log(self, job_id: str, text: str) -> None:
        with open(self.log_path(job_id), "a", encoding="utf-8") as f:
            f.write(text.rstrip("\n") + "\n")

    # ------------------------------------------------------------------ creating jobs
    def _new(self, source: str, name: str, backend: str, axes: list[str], **extra) -> dict:
        if backend not in {b["name"] for b in self.backends()}:
            raise JobError(f"backend not available on this server: {backend}")
        axes = [a for a in axes if a in AXES] or list(AXES)
        if sum(1 for j in self.list(limit=200) if j["status"] in ACTIVE) >= QUEUE_MAX:
            raise JobError(f"{QUEUE_MAX} audits are already waiting: try again later")
        job = {"id": f"{datetime.now():%Y%m%d-%H%M%S}-{secrets.token_hex(3)}", "source": source,
               "name": safe_name(name), "backend": backend, "axes": axes, "status": "queued",
               "created": now(), "started": None, "finished": None, "error": "", **extra}
        with self.lock:
            self._save(job)
        return job

    def submit_git(self, url: str, name: str | None, backend: str, axes: list[str]) -> dict:
        url = check_git_url(url)
        job = self._new("git", name or name_from_url(url), backend, axes, url=url)
        self._log(job["id"], f"[{now()}] Queued: git {url}")
        self.q.put(job["id"])
        return job

    def submit_upload(self, stream, length: int, name: str, backend: str, axes: list[str]) -> dict:
        """The body is an uncompressed tar of the folder, built by the browser. Extracted with tarfile's "data"
        filter: no absolute path, no "..", no link out of the folder, no device file."""
        if length <= 0:
            raise JobError("empty upload")
        if length > MAX_UPLOAD:
            raise JobError(f"the folder is too big ({length // 1048576} MB, limit {MAX_UPLOAD // 1048576} MB)")
        job = self._new("upload", name, backend, axes)
        wdir = self.work / job["id"]
        try:
            wdir.mkdir(parents=True)
            archive = wdir / "upload.tar"
            left = length
            with open(archive, "wb") as f:
                while left > 0:
                    chunk = stream.read(min(1 << 20, left))
                    if not chunk:
                        raise JobError("the upload was interrupted")
                    f.write(chunk)
                    left -= len(chunk)
            self._extract(archive, wdir / "src")
            archive.unlink()
        except (JobError, tarfile.TarError, OSError) as e:
            shutil.rmtree(wdir, ignore_errors=True)
            self._path(job["id"]).unlink(missing_ok=True)
            raise JobError(f"upload refused: {e}") from None
        files = sum(1 for p in (wdir / "src").rglob("*") if p.is_file())
        self._update(job["id"], files=files, size_mb=round(length / 1048576, 1))
        self._log(job["id"], f"[{now()}] Queued: uploaded folder, {files} files, {length / 1048576:.1f} MB")
        self.q.put(job["id"])
        return job

    @staticmethod
    def _extract(archive: Path, dest: Path) -> None:
        with tarfile.open(archive, mode="r:") as tar:
            members = tar.getmembers()
            if len(members) > MAX_FILES:
                raise JobError(f"too many files ({len(members)}, limit {MAX_FILES})")
            if sum(m.size for m in members) > MAX_EXTRACTED:
                raise JobError(f"the files add up to more than {MAX_EXTRACTED // 1048576} MB")
            dest.mkdir(parents=True)
            tar.extractall(dest, filter="data")
        if not any(dest.iterdir()):
            raise JobError("the folder is empty")

    def cancel(self, job_id: str) -> bool:
        job = self.get(job_id)
        if not job:
            return False
        if job["status"] in ACTIVE:
            self.cancelled.add(job_id)
            proc = self.procs.get(job_id)
            if proc and proc.poll() is None:
                try:
                    os.killpg(proc.pid, signal.SIGTERM)  # the audit and the tools it started
                except OSError:
                    pass
            if job["status"] == "queued":
                self._update(job_id, status="cancelled", finished=now())
            return True
        # finished: forget the job (the report itself stays)
        self._path(job_id).unlink(missing_ok=True)
        self.log_path(job_id).unlink(missing_ok=True)
        return True

    # ------------------------------------------------------------------ running
    def _worker(self) -> None:
        while True:
            job_id = self.q.get()
            try:
                if job_id in self.cancelled:
                    continue
                self._run(job_id)
            except Exception as e:  # noqa: BLE001 - a job must never stop the worker
                self._update(job_id, status="failed", finished=now(), error=f"internal error: {e}")
            finally:
                self.procs.pop(job_id, None)
                self.cancelled.discard(job_id)
                shutil.rmtree(self.work / job_id, ignore_errors=True)

    def _run(self, job_id: str) -> None:
        job = self._update(job_id, status="running", started=now())
        wdir = self.work / job_id
        src = wdir / "src"
        env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="/bin/true", PYTHONUNBUFFERED="1")
        if job["source"] == "git":
            self._log(job_id, f"[{now()}] Cloning {job['url']}")
            wdir.mkdir(parents=True, exist_ok=True)
            rc = self._exec(job_id, ["git", "-c", "protocol.allow=never", "-c", "protocol.https.allow=always",
                                     "clone", "--depth", "200", "--single-branch", "--no-recurse-submodules",
                                     "--", job["url"], str(src)], env, CLONE_TIMEOUT)
            if rc != 0:
                return self._finish(job_id, rc, "git clone failed (is the repository public?)")
            size = sum(p.stat().st_size for p in src.rglob("*") if p.is_file())
            if size > MAX_CLONE:
                return self._finish(job_id, 1, f"the repository is too big ({size // 1048576} MB)")
        cmd = [sys.executable, "-m", "audit", str(src), "--name", job["name"], "--out", str(self.reports),
               "--backend", job["backend"], "--fallback", "none", "--axes", ",".join(job["axes"]),
               "--config", str(self.config)]
        self._log(job_id, f"[{now()}] Auditing as '{job['name']}' (backend {job['backend']})")
        rc = self._exec(job_id, cmd, env, JOB_TIMEOUT, cwd=ROOT)
        ok = rc == 0 and (self.reports / job["name"] / "findings.json").is_file()
        self._finish(job_id, rc, "" if ok else "the audit did not finish, see the log")

    def _exec(self, job_id: str, cmd: list[str], env: dict, timeout: int, cwd: Path | None = None) -> int:
        if job_id in self.cancelled:
            return -1
        with open(self.log_path(job_id), "a", encoding="utf-8") as log:
            proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT,
                                    stdin=subprocess.DEVNULL, start_new_session=True)
            self.procs[job_id] = proc
            try:
                return proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
                log.write(f"[{now()}] Stopped after {timeout // 60} minutes\n")
                return -9

    def _finish(self, job_id: str, rc: int, error: str) -> None:
        if job_id in self.cancelled:
            self._log(job_id, f"[{now()}] Cancelled")
            self._update(job_id, status="cancelled", finished=now(), returncode=rc)
            return
        status = "failed" if error else "done"
        self._log(job_id, f"[{now()}] {'Done' if status == 'done' else 'Failed: ' + error}")
        self._update(job_id, status=status, finished=now(), returncode=rc, error=error)


def wait_idle(m: Manager, timeout: float = 60) -> None:
    """Tests: wait until no job is queued or running."""
    end = time.time() + timeout
    while time.time() < end:
        if not any(j["status"] in ACTIVE for j in m.list()):
            return
        time.sleep(0.2)
    raise TimeoutError("jobs still running")
