"""Audits started from the web UI (audit/jobs.py): URL checks, safe upload extraction, a real tools-only run."""
import io
import json
import shutil
import tarfile
from pathlib import Path

import pytest

from audit import jobs

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "site"


@pytest.mark.parametrize("url", [
    "http://github.com/a/b.git",           # not https
    "https://user:pw@github.com/a/b.git",  # credentials
    "https://127.0.0.1/a.git",             # loopback
    "https://10.0.0.5/a.git",              # private network
    "https://localhost/a.git",
    "file:///etc/passwd",
    "https://github.com/a/b;rm -rf /",
])
def test_git_url_refused(url):
    with pytest.raises(jobs.JobError):
        jobs.check_git_url(url)


def test_names():
    assert jobs.name_from_url("https://github.com/org/my-repo.git") == "my-repo"
    assert jobs.safe_name("mon projet (v2)") == "mon-projet-v2"
    with pytest.raises(jobs.JobError):
        jobs.safe_name("..")


def _tar(entries) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as t:
        for name, data, kind in entries:
            info = tarfile.TarInfo(name)
            if kind == "sym":
                info.type, info.linkname = tarfile.SYMTYPE, data
                t.addfile(info)
            else:
                info.size = len(data)
                t.addfile(info, io.BytesIO(data))
    return buf.getvalue()


@pytest.fixture
def manager(tmp_path, monkeypatch):
    monkeypatch.setenv("PRISME_RUNS_DIR", str(tmp_path / "runs"))
    return jobs.Manager(tmp_path / "reports", tmp_path / "work")


@pytest.mark.parametrize("entries", [
    [("../evil.txt", b"x", "file")],
    [("link", "/etc/passwd", "sym")],
])
def test_upload_refuses_paths_out_of_the_folder(manager, tmp_path, entries):
    body = _tar(entries)
    with pytest.raises(jobs.JobError):
        manager.submit_upload(io.BytesIO(body), len(body), "x", "none", [])
    assert not (tmp_path / "evil.txt").exists() and manager.list() == []


def test_upload_absolute_path_stays_inside(manager, tmp_path):
    body = _tar([("/abs.txt", b"x", "file")])
    job = manager.submit_upload(io.BytesIO(body), len(body), "x", "none", [])
    manager.cancel(job["id"])
    assert not Path("/abs.txt").exists()  # the "data" filter drops the leading slash


def test_upload_size_limit(manager, monkeypatch):
    monkeypatch.setattr(jobs, "MAX_UPLOAD", 10)
    with pytest.raises(jobs.JobError, match="too big"):
        manager.submit_upload(io.BytesIO(b"x" * 20), 20, "x", "none", [])


def test_unknown_backend_refused(manager):
    with pytest.raises(jobs.JobError, match="backend"):
        manager.submit_upload(io.BytesIO(b"x"), 1, "x", "claude", [])


def test_uploaded_folder_is_audited(manager, tmp_path):
    site = tmp_path / "site"
    shutil.copytree(FIXTURE, site)
    (site / "package.fixture.json").rename(site / "package.json")
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as t:
        for p in sorted(site.rglob("*")):
            if p.is_file():
                t.add(p, arcname=str(p.relative_to(site)))
    body = buf.getvalue()
    job = manager.submit_upload(io.BytesIO(body), len(body), "fixture-web", "none", ["security", "green"])
    assert job["status"] == "queued"
    jobs.wait_idle(manager, timeout=180)
    done = manager.get(job["id"])
    assert done["status"] == "done", manager.log_tail(job["id"])
    data = json.loads((tmp_path / "reports" / "fixture-web" / "findings.json").read_text(encoding="utf-8"))
    assert {f["axis"] for f in data["findings"]} <= {"security", "green"} and data["findings"]
    assert (tmp_path / "reports" / ".history" / "fixture-web").is_dir()  # the CLI archived it
    assert not (tmp_path / "work" / job["id"]).exists()                    # the upload was cleaned up
    assert "Done" in manager.log_tail(job["id"])
