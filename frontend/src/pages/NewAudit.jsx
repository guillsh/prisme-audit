import { useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { AXES, AXIS_LABEL, adminToken, getConfig, startGitAudit, uploadAudit } from "../api.js";
import { buildTar } from "../tar.js";
import useAsync from "../useAsync.js";
import { ErrorBox, Loading, fmt } from "../components/ui.jsx";
import TokenForm from "../components/TokenForm.jsx";

// Folders that are never sent: dependencies, build output, caches, VCS data. They are not the project's code,
// and node_modules alone can be hundreds of MB.
const SKIP_DIRS = new Set([
  "node_modules", ".git", ".hg", ".svn", "dist", "build", "out", ".next", ".nuxt", ".svelte-kit", ".angular",
  "coverage", ".cache", ".parcel-cache", ".turbo", "vendor", "bower_components", "__pycache__", ".venv", "venv",
  "env", ".tox", ".mypy_cache", ".pytest_cache", "target", ".gradle", ".idea", ".terraform",
]);
const MAX_FILE = 20 * 1024 * 1024;

function selectFiles(fileList) {
  const kept = [];
  let skipped = 0;
  let top = "";
  for (const file of fileList) {
    const parts = (file.webkitRelativePath || file.name).split("/");
    top = top || (parts.length > 1 ? parts[0] : "");
    const rel = parts.length > 1 ? parts.slice(1) : parts;
    if (rel.slice(0, -1).some((d) => SKIP_DIRS.has(d)) || file.size > MAX_FILE) {
      skipped += 1;
      continue;
    }
    kept.push({ path: rel.join("/"), file });
  }
  return { kept, skipped, top, size: kept.reduce((n, e) => n + e.file.size, 0) };
}

const nameFromUrl = (url) =>
  (url.trim().replace(/\/+$/, "").split("/").pop() || "").replace(/\.git$/, "").replace(/[^A-Za-z0-9._-]+/g, "-");

export default function NewAudit() {
  const { loading, data: config, error } = useAsync(getConfig, []);
  const navigate = useNavigate();
  const [source, setSource] = useState("git");
  const [url, setUrl] = useState("");
  const [name, setName] = useState("");
  const [folder, setFolder] = useState(null);
  const [backend, setBackend] = useState("");
  const [axes, setAxes] = useState([...AXES]);
  const [busy, setBusy] = useState(null); // null | "sending" | progress 0..1
  const [failure, setFailure] = useState("");
  const [tokenKey, setTokenKey] = useState(0);

  const defaultBackend = useMemo(() => {
    const list = config?.backends || [];
    return (list.find((b) => b.name !== "none" && b.name !== "pool") || list[0] || { name: "none" }).name;
  }, [config]);

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} />;
  if (!config.audit_enabled) {
    return (
      <div className="page">
        <h1>New audit</h1>
        <p className="notice-plain">
          Audits from the UI are turned off on this server: set <code>PRISME_ADMIN_TOKEN</code> in <code>.env</code> and
          restart the containers.
        </p>
      </div>
    );
  }

  const chosenBackend = backend || defaultBackend;
  const reportName = name.trim() || (source === "git" ? nameFromUrl(url) : folder?.top || "");
  const tooBig = folder && (folder.size > config.max_upload_mb * 1048576 || folder.kept.length > config.max_files);
  const ready =
    axes.length > 0 && reportName && !busy && (source === "git" ? /^https:\/\//.test(url.trim()) : folder?.kept.length > 0 && !tooBig);

  const submit = async (e) => {
    e.preventDefault();
    if (!ready) return;
    if (!adminToken.get()) {
      setFailure("Enter the admin token first.");
      return;
    }
    setFailure("");
    setBusy("sending");
    try {
      const opts = { name: reportName, backend: chosenBackend, axes };
      const job =
        source === "git"
          ? await startGitAudit({ ...opts, url: url.trim() })
          : await uploadAudit(buildTar(folder.kept), opts, (p) => setBusy(p));
      navigate(`/audits/${job.id}`);
    } catch (err) {
      setFailure(err.message);
      setTokenKey((k) => k + 1); // a refused token was forgotten: show the form again
      setBusy(null);
    }
  };

  return (
    <div className="page new-audit">
      <h1>New audit</h1>
      <p className="muted">
        The audit runs on this server with the same engine as <code>python -m audit</code>. The report replaces the current
        one of the same name; the previous one stays in the history.
      </p>

      <TokenForm key={tokenKey} purpose="start an audit" />

      <form className="card form" onSubmit={submit}>
        <fieldset>
          <legend>What to audit</legend>
          <label className="radio">
            <input type="radio" name="source" value="git" checked={source === "git"} onChange={() => setSource("git")} /> A public
            git repository
          </label>
          <label className="radio">
            <input type="radio" name="source" value="upload" checked={source === "upload"} onChange={() => setSource("upload")} /> A
            folder from my computer
          </label>
        </fieldset>

        {source === "git" ? (
          <div className="field">
            <label htmlFor="git-url">Repository URL (https)</label>
            <input
              id="git-url"
              type="url"
              inputMode="url"
              placeholder="https://github.com/org/repo.git"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              aria-describedby="git-url-help"
              required
            />
            <p id="git-url-help" className="muted small">
              Public repositories only. The last 200 commits are cloned, so gitleaks also searches the history for secrets.
            </p>
          </div>
        ) : (
          <div className="field">
            <label htmlFor="folder">Project folder</label>
            <input
              id="folder"
              type="file"
              webkitdirectory=""
              directory=""
              multiple
              aria-describedby="folder-help"
              onChange={(e) => setFolder(e.target.files.length ? selectFiles(e.target.files) : null)}
            />
            <p id="folder-help" className="muted small">
              Dependencies and build output (node_modules, .git, dist, build, venv…) and files over 20 MB are not sent. Limit:{" "}
              {config.max_upload_mb} MB and {fmt(config.max_files)} files. The browser asks you to confirm the upload.
            </p>
            {folder && (
              <p className={tooBig ? "error" : "notice"} role="status">
                {fmt(folder.kept.length)} files to send ({fmt(folder.size / 1048576, 1)} MB)
                {folder.skipped > 0 && `, ${fmt(folder.skipped)} left out`}
                {tooBig && ": over the server's limit."}
              </p>
            )}
          </div>
        )}

        <div className="field">
          <label htmlFor="report-name">Report name</label>
          <input
            id="report-name"
            type="text"
            placeholder={source === "git" ? nameFromUrl(url) || "repo" : folder?.top || "folder name"}
            value={name}
            onChange={(e) => setName(e.target.value.replace(/[^A-Za-z0-9._-]/g, "-"))}
            aria-describedby="report-name-help"
          />
          <p id="report-name-help" className="muted small">
            Letters, digits, “.”, “-”, “_”. Default: {reportName || "the repository or folder name"}.
          </p>
        </div>

        <div className="field">
          <label htmlFor="backend">Model</label>
          <select id="backend" value={chosenBackend} onChange={(e) => setBackend(e.target.value)}>
            {config.backends.map((b) => (
              <option key={b.name} value={b.name}>
                {b.label}
              </option>
            ))}
          </select>
        </div>

        <fieldset>
          <legend>Axes</legend>
          {AXES.map((a) => (
            <label key={a} className="radio">
              <input
                type="checkbox"
                checked={axes.includes(a)}
                onChange={(e) => setAxes(e.target.checked ? [...axes, a] : axes.filter((x) => x !== a))}
              />{" "}
              {AXIS_LABEL[a]}
            </label>
          ))}
        </fieldset>

        {failure && (
          <p className="error" role="alert">
            Not started: {failure}
          </p>
        )}
        {typeof busy === "number" && (
          <p role="status">
            Uploading… <progress max="1" value={busy}>{Math.round(busy * 100)} %</progress> {Math.round(busy * 100)} %
          </p>
        )}
        <button type="submit" className="button button-primary" disabled={!ready}>
          {busy ? "Starting…" : "Start the audit"}
        </button>
      </form>
    </div>
  );
}
