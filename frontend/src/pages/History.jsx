import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { AXIS_LABEL, adminToken, deleteProject, deleteSnapshot, getConfig, listHistory } from "../api.js";
import useAsync from "../useAsync.js";
import { ErrorBox, Grade, Loading, fmt } from "../components/ui.jsx";

// Every archived audit of one repo (reports/.history/<repo>/<id>/), newest first, with deletion when the
// server has an admin token.
export default function History({ name }) {
  const [version, setVersion] = useState(0);
  const { loading, data, error } = useAsync(
    () => Promise.all([listHistory(name), getConfig().catch(() => ({ delete_enabled: false }))]),
    [name, version]
  );
  const [message, setMessage] = useState(null);
  const [failures, setFailures] = useState(0); // remounts the token form: a refused token was forgotten
  const navigate = useNavigate();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} />;
  const [snaps, config] = data;
  const home = `/project/${encodeURIComponent(name)}`;
  const axes = [...new Set(snaps.flatMap((s) => Object.keys(s.axes || {})))];

  const run = async (fn, done) => {
    setMessage(null);
    try {
      await fn();
      done();
    } catch (e) {
      setMessage({ error: true, text: `Not deleted: ${e.message}` });
      setFailures((n) => n + 1);
    }
  };

  const removeSnapshot = (s) => {
    if (!window.confirm(`Delete the audit of ${s.date} (${s.id})? This cannot be undone.`)) return;
    run(() => deleteSnapshot(name, s.id), () => {
      setMessage({ text: `Audit ${s.id} deleted.` });
      setVersion((v) => v + 1);
    });
  };

  return (
    <div className="page history">
      {message && (
        <p className={message.error ? "error" : "notice"} role={message.error ? "alert" : "status"}>
          {message.text}
        </p>
      )}

      <section className="card" aria-labelledby="hist-title">
        <h2 id="hist-title">
          Audit history <span className="muted">({snaps.length})</span>
        </h2>
        <p className="muted">
          Each final report is archived when it is written, so the next audit of the same repo does not erase it.
        </p>
        {snaps.length === 0 ? (
          <p>No archived audit yet.</p>
        ) : (
          <>
            {snaps.length > 1 && <Trend snaps={snaps} axes={axes} />}
            <div className="table-wrap">
              <table>
                <caption className="sr-only">Archived audits of {name}, newest first</caption>
                <thead>
                  <tr>
                    <th scope="col">Date</th>
                    <th scope="col">Commit</th>
                    <th scope="col">Engine</th>
                    {axes.map((a) => (
                      <th scope="col" key={a}>{AXIS_LABEL[a] || a}</th>
                    ))}
                    <th scope="col">Critical</th>
                    <th scope="col">To confirm</th>
                    <th scope="col">Footprint</th>
                    <th scope="col"><span className="sr-only">Actions</span></th>
                  </tr>
                </thead>
                <tbody>
                  {snaps.map((s, i) => (
                    <tr key={s.id}>
                      <th scope="row">
                        <Link to={`${home}/snapshot/${encodeURIComponent(s.id)}`}>{s.date || s.id}</Link>
                        {i === 0 && <span className="tag">latest</span>}
                      </th>
                      <td className="mono">{s.commit}</td>
                      <td>{s.engine}</td>
                      {axes.map((a) => (
                        <td key={a}>
                          {s.axes?.[a] ? (
                            <span className="row">
                              <Grade value={s.axes[a].grade} size="sm" /> {s.axes[a].count}
                            </span>
                          ) : (
                            "—"
                          )}
                        </td>
                      ))}
                      <td>{s.critical}</td>
                      <td>{s.to_confirm}</td>
                      <td>{s.total_wh != null ? `${fmt(s.total_wh, 2)} Wh` : "—"}</td>
                      <td>
                        {config.delete_enabled && (
                          <button type="button" className="button button-danger small" onClick={() => removeSnapshot(s)}>
                            Delete<span className="sr-only"> the audit of {s.date}</span>
                          </button>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </section>

      {config.delete_enabled ? (
        <>
          <TokenForm key={failures} />
          <DeleteProject
            name={name}
            onDelete={() =>
              run(() => deleteProject(name), () => navigate("/", { replace: true }))
            }
          />
        </>
      ) : (
        <p className="muted small">
          Deletion is turned off on this server (set <code>PRISME_ADMIN_TOKEN</code> to turn it on).
        </p>
      )}
    </div>
  );
}

function TokenForm() {
  const [saved, setSaved] = useState(Boolean(adminToken.get()));
  const [value, setValue] = useState("");
  return (
    <section className="card" aria-labelledby="token-title">
      <h2 id="token-title">Admin token</h2>
      {saved ? (
        <p>
          Token saved for this tab.{" "}
          <button type="button" className="button small" onClick={() => (adminToken.set(""), setSaved(false))}>
            Forget it
          </button>
        </p>
      ) : (
        <form
          className="inline-form"
          onSubmit={(e) => {
            e.preventDefault();
            adminToken.set(value.trim());
            setValue("");
            setSaved(Boolean(value.trim()));
          }}
        >
          <label htmlFor="admin-token">Token needed to delete (kept until this tab is closed)</label>
          <input id="admin-token" type="password" autoComplete="off" value={value} onChange={(e) => setValue(e.target.value)} />
          <button type="submit" className="button">Save</button>
        </form>
      )}
    </section>
  );
}

function DeleteProject({ name, onDelete }) {
  const [typed, setTyped] = useState("");
  return (
    <section className="card danger" aria-labelledby="danger-title">
      <h2 id="danger-title">Delete this project</h2>
      <p>Deletes the current report and every archived audit of <strong>{name}</strong>. This cannot be undone.</p>
      <form
        className="inline-form"
        onSubmit={(e) => {
          e.preventDefault();
          if (typed === name) onDelete();
        }}
      >
        <label htmlFor="confirm-name">Type the project name to confirm</label>
        <input id="confirm-name" type="text" autoComplete="off" value={typed} onChange={(e) => setTyped(e.target.value)} />
        <button type="submit" className="button button-danger" disabled={typed !== name}>
          Delete the project
        </button>
      </form>
    </section>
  );
}

// Findings kept per axis, oldest to newest. The table below has the same numbers.
const AXIS_COLOR = { accessibility: "#2f6fbf", security: "#c4262e", green: "#2e8540" };

function Trend({ snaps, axes }) {
  const pts = [...snaps].reverse();
  const W = 640, H = 180, L = 36, R = 110, T = 12, B = 28;
  const max = Math.max(1, ...pts.flatMap((s) => axes.map((a) => s.axes?.[a]?.count || 0)));
  const x = (i) => L + (pts.length === 1 ? 0 : (i * (W - L - R)) / (pts.length - 1));
  const y = (v) => T + (H - T - B) * (1 - v / max);
  const ticks = [0, Math.round(max / 2), max];
  return (
    <figure className="trend">
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label="Findings kept per axis over time; the table below has the same numbers">
        {ticks.map((t) => (
          <g key={t}>
            <line x1={L} x2={W - R} y1={y(t)} y2={y(t)} stroke="#e6e6e6" />
            <text x={L - 6} y={y(t) + 4} textAnchor="end" fontSize="11" fill="#5f5f5f">{t}</text>
          </g>
        ))}
        {pts.map((s, i) => (
          <text key={s.id} x={x(i)} y={H - 8} textAnchor="middle" fontSize="11" fill="#5f5f5f">
            {(s.date || s.id).slice(5, 16)}
          </text>
        ))}
        {axes.map((a) => {
          const d = pts.map((s, i) => `${i ? "L" : "M"}${x(i)},${y(s.axes?.[a]?.count || 0)}`).join(" ");
          const last = pts[pts.length - 1].axes?.[a]?.count || 0;
          return (
            <g key={a}>
              <path d={d} fill="none" stroke={AXIS_COLOR[a]} strokeWidth="2" />
              {pts.map((s, i) => (
                <circle key={i} cx={x(i)} cy={y(s.axes?.[a]?.count || 0)} r="3" fill={AXIS_COLOR[a]} />
              ))}
              <text x={W - R + 8} y={y(last) + 4} fontSize="12" fill={AXIS_COLOR[a]}>
                {AXIS_LABEL[a] || a} {last}
              </text>
            </g>
          );
        })}
      </svg>
      <figcaption className="muted small">Findings kept per axis, oldest audit on the left.</figcaption>
    </figure>
  );
}
