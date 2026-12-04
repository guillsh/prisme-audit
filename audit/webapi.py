"""Small HTTP API for the web UI (frontend/): report list, history, deletion. Standard library only.

    python -m audit.webapi --reports reports --port 8000

GET    /api/config                         what this server allows: deletion, audits, backends, upload limit
GET    /api/projects                       every repo, its current report summary and number of snapshots
GET    /api/projects/<name>/history        snapshots of one repo, newest first
DELETE /api/projects/<name>/history/<id>   delete one snapshot           (admin token)
DELETE /api/projects/<name>                delete the report and history  (admin token)
GET    /api/audits                         audits started from the UI, newest first
GET    /api/audits/<id>                    one audit and the end of its log
POST   /api/audits                         audit a public git repo: {"url", "name", "backend", "axes"}  (admin token)
POST   /api/audits/upload?name=&backend=&axes=   audit a folder sent as an uncompressed tar       (admin token)
DELETE /api/audits/<id>                    cancel a waiting or running audit, or forget a finished one (admin token)

Report files themselves are served by nginx. Deletion and audits need PRISME_ADMIN_TOKEN, sent as "Authorization:
Bearer <token>"; without that variable, both are turned off. Listing also archives any final report not yet in the
history (reports made before the history existed, or written by another machine).
"""
from __future__ import annotations

import argparse
import hmac
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from . import history, jobs, report

LOCK = threading.Lock()  # one writer at a time: snapshot and delete touch the same folders


class Handler(BaseHTTPRequestHandler):
    reports: Path = Path("reports")
    token: str = ""
    jobs: jobs.Manager | None = None
    server_version = "prisme-api"
    sys_version = ""

    def _send(self, code: int, body) -> None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _parts(self) -> list[str] | None:
        path = urlsplit(self.path).path
        for prefix in ("/prisme/api", "/api"):
            if path == prefix or path.startswith(prefix + "/"):
                return [unquote(p) for p in path[len(prefix):].split("/") if p]
        return None

    def _authorized(self) -> bool:
        got = self.headers.get("Authorization", "")
        return bool(self.token) and hmac.compare_digest(got.encode(), f"Bearer {self.token}".encode())

    def do_GET(self) -> None:
        p = self._parts()
        if p is None:
            return self._send(404, {"error": "not found"})
        if p == ["config"]:
            return self._send(200, {"delete_enabled": bool(self.token),
                                    "audit_enabled": bool(self.token and self.jobs),
                                    "backends": self.jobs.backends() if self.jobs else [],
                                    "max_upload_mb": jobs.MAX_UPLOAD // 1048576,
                                    "max_files": jobs.MAX_FILES})
        if self.jobs and p == ["audits"]:
            return self._send(200, self.jobs.list())
        if self.jobs and len(p) == 2 and p[0] == "audits":
            job = self.jobs.get(p[1])
            if not job:
                return self._send(404, {"error": "no such audit"})
            return self._send(200, dict(job, log=self.jobs.log_tail(p[1])))
        if p == ["health"]:
            return self._send(200, {"ok": True})
        if p == ["projects"]:
            return self._send(200, self._projects())
        if len(p) == 3 and p[0] == "projects" and p[2] == "history" and history.valid_name(p[1]):
            return self._send(200, history.list_snapshots(self.reports, p[1]))
        return self._send(404, {"error": "not found"})

    def _guard(self) -> bool:
        """Admin token check for every change. Sends the error and returns False when refused."""
        if not self.token:
            self._send(403, {"error": "turned off on this server (PRISME_ADMIN_TOKEN is not set)"})
            return False
        if not self._authorized():
            self._send(401, {"error": "wrong or missing admin token"})
            return False
        return True

    def do_POST(self) -> None:
        p = self._parts()
        if not self.jobs or p not in (["audits"], ["audits", "upload"]):
            return self._send(404, {"error": "not found"})
        if not self._guard():
            return None
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = -1
        try:
            if p == ["audits"]:
                if not 0 < length <= 4096:
                    return self._send(400, {"error": "send a small JSON body"})
                try:
                    body = json.loads(self.rfile.read(length))
                    assert isinstance(body, dict)
                except (ValueError, AssertionError):
                    return self._send(400, {"error": "the body is not a JSON object"})
                job = self.jobs.submit_git(str(body.get("url", "")), body.get("name") or None,
                                           str(body.get("backend", "none")), list(body.get("axes") or []))
            else:
                q = parse_qs(urlsplit(self.path).query)
                arg = lambda k, d="": (q.get(k) or [d])[0]  # noqa: E731
                if length > jobs.MAX_UPLOAD:
                    self.close_connection = True  # do not read hundreds of MB just to refuse them
                job = self.jobs.submit_upload(self.rfile, length, arg("name"), arg("backend", "none"),
                                              [a for a in arg("axes").split(",") if a])
        except jobs.JobError as e:
            self.close_connection = True
            return self._send(400, {"error": str(e)})
        self.log_message("audit %s queued (%s, %s)", job["id"], job["source"], job["name"])
        return self._send(202, job)

    def do_DELETE(self) -> None:
        p = self._parts()
        if self.jobs and p and len(p) == 2 and p[0] == "audits":
            if not self._guard():
                return None
            ok = self.jobs.cancel(p[1])
            return self._send(200 if ok else 404, {"done": ok})
        if p is None or not p or p[0] != "projects" or len(p) not in (2, 4) or not history.valid_name(p[1]):
            return self._send(404, {"error": "not found"})
        if not self._guard():
            return None
        with LOCK:
            if len(p) == 4 and p[2] == "history":
                ok = history.delete_snapshot(self.reports, p[1], p[3])
            elif len(p) == 2:
                ok = history.delete_project(self.reports, p[1])
                if ok:
                    try:
                        report.write_index(self.reports)
                    except OSError:
                        pass
            else:
                ok = False
        self.log_message("DELETE %s -> %s", "/".join(p), "done" if ok else "not found")
        return self._send(200 if ok else 404, {"deleted": ok})

    def _projects(self) -> list[dict]:
        out = []
        with LOCK:
            for name in history.projects(self.reports):
                current = self.reports / name / "findings.json"
                if current.is_file():
                    try:
                        history.snapshot(self.reports / name)
                    except OSError:
                        pass
                snaps = history.list_snapshots(self.reports, name)
                out.append({"name": name, "current": current.is_file(), "snapshots": len(snaps),
                            "latest": snaps[0]["id"] if snaps else None})
        return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Prisme web API")
    ap.add_argument("--reports", default=os.environ.get("PRISME_REPORTS", "reports"))
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--port", type=int, default=int(os.environ.get("PRISME_API_PORT", "8000")))
    ap.add_argument("--work", default=os.environ.get("PRISME_WORK", ""),
                    help="folder for clones and uploads while they are audited (default: <reports>/../.work)")
    ap.add_argument("--no-audits", action="store_true", help="do not run audits from the UI")
    a = ap.parse_args(argv)
    Handler.reports = Path(a.reports).resolve()
    Handler.token = os.environ.get("PRISME_ADMIN_TOKEN", "")
    if not a.no_audits:
        Handler.jobs = jobs.Manager(Handler.reports, Path(a.work or Handler.reports.parent / ".work").resolve())
    print(f"Prisme API on {a.host}:{a.port}, reports in {Handler.reports}, deletion and audits "
          f"{'on' if Handler.token else 'off'}", flush=True)
    ThreadingHTTPServer((a.host, a.port), Handler).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
