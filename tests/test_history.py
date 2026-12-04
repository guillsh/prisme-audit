"""Report history and the web API (audit/history.py, audit/webapi.py)."""
import json
import shutil
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

from audit import history, webapi

ROOT = Path(__file__).resolve().parent.parent


def _report(reports: Path, name: str, date: str, n: int, step: str = "final") -> Path:
    d = reports / name
    d.mkdir(parents=True, exist_ok=True)
    findings = [{"axis": "security", "severity": "critical", "id": str(i)} for i in range(n)]
    (d / "findings.json").write_text(json.dumps({"meta": {"date": date, "step": step, "axes": ["security"]},
                                                 "findings": findings}), encoding="utf-8")
    (d / "REPORT.md").write_text("# report\n", encoding="utf-8")
    return d


def test_snapshot_keeps_each_final_report_once(tmp_path):
    d = _report(tmp_path, "repo", "2026-12-04 13:47", 2)
    assert history.snapshot(d) == "20261204-1347"
    assert history.snapshot(d) is None  # same findings.json: nothing new
    _report(tmp_path, "repo", "2026-12-04 13:47", 3)
    assert history.snapshot(d) == "20261204-1347-2"
    snaps = history.list_snapshots(tmp_path, "repo")
    assert [s["id"] for s in snaps] == ["20261204-1347-2", "20261204-1347"]
    assert snaps[0]["critical"] == 3 and snaps[0]["axes"]["security"]["grade"] == "D"
    assert (tmp_path / ".history" / "repo" / "20261204-1347" / "REPORT.md").is_file()


def test_partial_report_is_not_archived(tmp_path):
    assert history.snapshot(_report(tmp_path, "repo", "2026-12-04 13:47", 1, step="partial")) is None


def test_delete_rejects_bad_names(tmp_path):
    _report(tmp_path, "repo", "2026-12-04 13:47", 1)
    assert not history.delete_project(tmp_path, "..")
    assert not history.delete_project(tmp_path, ".history")
    assert not history.delete_snapshot(tmp_path, "repo", "../../x")
    assert (tmp_path / "repo").is_dir()


@pytest.fixture
def api(tmp_path):
    _report(tmp_path, "repo", "2026-12-04 13:47", 1)
    webapi.Handler.reports, webapi.Handler.token = tmp_path, "s3cret"
    srv = ThreadingHTTPServer(("127.0.0.1", 0), webapi.Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}/api", tmp_path
    srv.shutdown()


def _call(url, method="GET", token=None):
    req = urllib.request.Request(url, method=method)
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def test_api_lists_archives_and_deletes(api):
    base, reports = api
    code, config = _call(f"{base}/config")
    assert code == 200 and config["delete_enabled"] is True
    code, projects = _call(f"{base}/projects")
    assert code == 200 and projects[0]["name"] == "repo" and projects[0]["snapshots"] == 1
    snap = projects[0]["latest"]
    assert _call(f"{base}/projects/repo/history/{snap}", "DELETE")[0] == 401
    assert _call(f"{base}/projects/repo/history/{snap}", "DELETE", "wrong")[0] == 401
    assert _call(f"{base}/projects/repo/history/{snap}", "DELETE", "s3cret") == (200, {"deleted": True})
    assert _call(f"{base}/projects/repo", "DELETE", "s3cret") == (200, {"deleted": True})
    assert not (reports / "repo").exists()
    assert _call(f"{base}/projects", "GET") == (200, [])


def test_api_without_token_refuses_deletion(api):
    base, _ = api
    webapi.Handler.token = ""
    assert _call(f"{base}/projects/repo", "DELETE", "anything")[0] == 403
    assert _call(f"{base}/config")[1]["delete_enabled"] is False


def test_real_reports_archive(tmp_path):
    # any committed report: the folder names change when the reports are regenerated
    src = next((d for d in sorted((ROOT / "reports").iterdir()) if (d / "findings.json").is_file()), None)
    if src is None:
        pytest.skip("no committed report")
    shutil.copytree(src, tmp_path / src.name)
    snap = history.snapshot(tmp_path / src.name)
    assert snap and history.list_snapshots(tmp_path, src.name)[0]["kept"] > 0
