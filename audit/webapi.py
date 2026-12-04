"""Small HTTP API for the web UI (frontend/): report list, history, deletion. Standard library only.

    python -m audit.webapi --reports reports --port 8000

GET    /api/config                         {"delete_enabled": bool}
GET    /api/projects                       every repo, its current report summary and number of snapshots
GET    /api/projects/<name>/history        snapshots of one repo, newest first
DELETE /api/projects/<name>/history/<id>   delete one snapshot           (admin token)
DELETE /api/projects/<name>                delete the report and history  (admin token)

Report files themselves are served by nginx. Deletion needs PRISME_ADMIN_TOKEN, sent as "Authorization: Bearer
<token>"; without that variable, deletion is turned off. Listing also archives any final report not yet in the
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
from urllib.parse import unquote, urlsplit

from . import history, report

LOCK = threading.Lock()  # one writer at a time: snapshot and delete touch the same folders


class Handler(BaseHTTPRequestHandler):
    reports: Path = Path("reports")
    token: str = ""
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
            return self._send(200, {"delete_enabled": bool(self.token)})
        if p == ["health"]:
            return self._send(200, {"ok": True})
        if p == ["projects"]:
            return self._send(200, self._projects())
        if len(p) == 3 and p[0] == "projects" and p[2] == "history" and history.valid_name(p[1]):
            return self._send(200, history.list_snapshots(self.reports, p[1]))
        return self._send(404, {"error": "not found"})

    def do_DELETE(self) -> None:
        p = self._parts()
        if p is None or not p or p[0] != "projects" or len(p) not in (2, 4) or not history.valid_name(p[1]):
            return self._send(404, {"error": "not found"})
        if not self.token:
            return self._send(403, {"error": "deletion is turned off (PRISME_ADMIN_TOKEN is not set)"})
        if not self._authorized():
            return self._send(401, {"error": "wrong or missing admin token"})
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
    a = ap.parse_args(argv)
    Handler.reports = Path(a.reports).resolve()
    Handler.token = os.environ.get("PRISME_ADMIN_TOKEN", "")
    print(f"Prisme API on {a.host}:{a.port}, reports in {Handler.reports}, deletion "
          f"{'on' if Handler.token else 'off'}", flush=True)
    ThreadingHTTPServer((a.host, a.port), Handler).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
