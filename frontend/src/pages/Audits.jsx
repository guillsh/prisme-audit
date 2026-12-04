import { useEffect, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { adminToken, cancelAudit, forget, getAudit, listAudits } from "../api.js";
import { ErrorBox, Loading } from "../components/ui.jsx";

const STATUS = {
  queued: "Waiting",
  running: "Running",
  done: "Done",
  failed: "Failed",
  cancelled: "Cancelled",
  interrupted: "Interrupted",
};
const ACTIVE = ["queued", "running"];

// Polls while something is waiting or running, stops when everything is finished.
function usePoll(fn, isActive, ms = 2500) {
  const [state, setState] = useState({ loading: true, data: null, error: null });
  const timer = useRef(null);
  useEffect(() => {
    let live = true;
    const tick = async () => {
      try {
        const data = await fn();
        if (!live) return;
        setState({ loading: false, data, error: null });
        if (isActive(data)) timer.current = setTimeout(tick, ms);
      } catch (error) {
        if (live) setState({ loading: false, data: null, error });
      }
    };
    tick();
    return () => {
      live = false;
      clearTimeout(timer.current);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  return state;
}

export function StatusBadge({ status }) {
  return <span className={`status status-${status}`}>{STATUS[status] || status}</span>;
}

function duration(job) {
  if (!job.started) return "—";
  const end = job.finished ? new Date(job.finished.replace(" ", "T")) : new Date();
  const s = Math.max(0, Math.round((end - new Date(job.started.replace(" ", "T"))) / 1000));
  return s < 60 ? `${s} s` : `${Math.floor(s / 60)} min ${String(s % 60).padStart(2, "0")} s`;
}

export default function Audits() {
  const { loading, data, error } = usePoll(listAudits, (jobs) => jobs.some((j) => ACTIVE.includes(j.status)));
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} />;
  return (
    <div className="page">
      <div className="list-head">
        <h1>Audits started from the UI</h1>
        <Link to="/audits/new" className="button button-primary link-button">
          New audit
        </Link>
      </div>
      {data.length === 0 ? (
        <p className="empty">No audit started from the UI yet.</p>
      ) : (
        <div className="card table-wrap">
          <table>
            <caption className="sr-only">Audits, newest first</caption>
            <thead>
              <tr>
                <th scope="col">Report</th>
                <th scope="col">Status</th>
                <th scope="col">Source</th>
                <th scope="col">Model</th>
                <th scope="col">Started</th>
                <th scope="col">Duration</th>
              </tr>
            </thead>
            <tbody>
              {data.map((j) => (
                <tr key={j.id}>
                  <th scope="row">
                    <Link to={`/audits/${j.id}`}>{j.name}</Link>
                  </th>
                  <td><StatusBadge status={j.status} /></td>
                  <td className="ellipsis">{j.source === "git" ? <span className="mono">{j.url}</span> : `uploaded folder (${j.files ?? "?"} files)`}</td>
                  <td>{j.backend}</td>
                  <td>{j.created}</td>
                  <td>{duration(j)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export function AuditDetail() {
  const { id } = useParams();
  const { loading, data: job, error } = usePoll(() => getAudit(id), (j) => ACTIVE.includes(j.status), 2000);
  const [message, setMessage] = useState("");
  const logRef = useRef(null);

  useEffect(() => {
    if (job?.status === "done") forget(job.name); // the project pages load the new report
    if (logRef.current) logRef.current.scrollTop = logRef.current.scrollHeight;
  }, [job]);

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} />;
  const active = ACTIVE.includes(job.status);

  const cancel = async () => {
    if (!window.confirm(`Cancel the audit of ${job.name}?`)) return;
    try {
      await cancelAudit(job.id);
      setMessage("Cancellation asked: the audit stops in a few seconds.");
    } catch (e) {
      setMessage(`Not cancelled: ${e.message}${adminToken.get() ? "" : " (enter the admin token on the New audit page)"}`);
    }
  };

  return (
    <div className="page audit-detail">
      <p>
        <Link to="/audits">← All audits</Link>
      </p>
      <div className="list-head">
        <h1>
          Audit of {job.name} <StatusBadge status={job.status} />
        </h1>
        {active && (
          <button type="button" className="button button-danger" onClick={cancel}>
            Cancel the audit
          </button>
        )}
      </div>
      {message && <p className="notice" role="status">{message}</p>}
      {job.status === "done" && (
        <p className="notice" role="status">
          The report is ready: <Link to={`/project/${encodeURIComponent(job.name)}`}>open {job.name}</Link>.
        </p>
      )}
      {job.error && (
        <p className="error" role="alert">
          {job.error}
        </p>
      )}
      <dl className="kv card">
        <div><dt>Source</dt><dd className="mono">{job.source === "git" ? job.url : `uploaded folder, ${job.files ?? "?"} files, ${job.size_mb ?? "?"} MB`}</dd></div>
        <div><dt>Model</dt><dd>{job.backend}</dd></div>
        <div><dt>Axes</dt><dd>{job.axes.join(", ")}</dd></div>
        <div><dt>Queued</dt><dd>{job.created}</dd></div>
        <div><dt>Duration</dt><dd>{duration(job)}</dd></div>
      </dl>
      <h2>Log</h2>
      <pre className="log" ref={logRef} tabIndex={0} aria-label="Audit log">
        {job.log || "(empty)"}
      </pre>
      {active && <p className="muted small">Refreshed every 2 seconds. You can close this page: the audit goes on.</p>}
    </div>
  );
}
