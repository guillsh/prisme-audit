import { Link, NavLink, Route, Routes, useParams } from "react-router-dom";
import { AXIS_LABEL, listHistory, loadReport, reportUrl } from "../api.js";
import useAsync from "../useAsync.js";
import { ErrorBox, Gate, Grade, Loading, fmt } from "../components/ui.jsx";
import Issues from "./Issues.jsx";
import Measures from "./Measures.jsx";
import Files from "./Files.jsx";
import History from "./History.jsx";

// The current report, or an archived one (/project/<name>/snapshot/<id>/...). When the current report was
// deleted but the history was kept, the latest snapshot is shown.
async function load(name, snap) {
  if (snap) return loadReport(name, snap);
  try {
    return await loadReport(name);
  } catch (e) {
    const snaps = await listHistory(name).catch(() => []);
    if (!snaps.length) throw e;
    return loadReport(name, snaps[0].id);
  }
}

export default function Project() {
  const { name, snap } = useParams();
  const { loading, data: r, error } = useAsync(() => load(name, snap), [name, snap]);
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} />;
  const home = `/project/${encodeURIComponent(name)}`;
  const base = snap ? `${home}/snapshot/${encodeURIComponent(snap)}` : home;

  return (
    <>
      <div className="project-header">
        <div className="project-title">
          <h1>{r.name}</h1>
          <span className="muted">
            {r.meta.date} · Commit {r.meta.commit || "—"}
          </span>
        </div>
        <nav aria-label="Project" className="tabs">
          <NavLink end to={base}>Overview</NavLink>
          <NavLink to={`${base}/issues`}>Issues</NavLink>
          <NavLink to={`${base}/measures`}>Measures</NavLink>
          <NavLink to={`${base}/files`}>Patches & files</NavLink>
          <NavLink to={`${home}/history`}>History</NavLink>
        </nav>
      </div>
      {r.snap && (
        <p className="banner" role="note">
          Archived audit of {r.meta.date} (snapshot <span className="mono">{r.snap}</span>).{" "}
          {snap && <Link to={home}>Back to the latest report</Link>}
        </p>
      )}
      {r.partial && (
        <p className="banner" role="note">
          Partial report (step “{r.meta.step}”): the audit was still running when this report was written.
        </p>
      )}
      <Routes>
        <Route index element={<Overview r={r} base={base} />} />
        <Route path="issues" element={<Issues r={r} />} />
        <Route path="measures" element={<Measures r={r} />} />
        <Route path="files" element={<Files r={r} />} />
        <Route path="history" element={<History name={name} />} />
      </Routes>
    </>
  );
}

function Overview({ r, base }) {
  const m = r.meta;
  const fp = m.footprint || {};
  const cov = m.coverage || {};
  const patches = m.patches || {};
  return (
    <div className="page overview">
      <div className="overview-main">
        <section className="gate-row" aria-labelledby="gate-title">
          <h2 id="gate-title">Quality Gate</h2>
          <Gate passed={r.gate.passed} />
          <ul className="conditions">
            {r.gate.conditions
              .filter((c) => !c.ok)
              .map((c) => (
                <li key={c.label}>
                  <span aria-hidden="true">✕</span> {c.label} <span className="muted">({c.value})</span>
                </li>
              ))}
          </ul>
        </section>

        {r.axes.map((a) => {
          const s = r.perAxis[a];
          const link = (extra = "") => `${base}/issues?axis=${a}${extra}`;
          return (
            <section key={a} className="measure-block" aria-labelledby={`axis-${a}`}>
              <h2 id={`axis-${a}`}>
                <Link to={link()}>{AXIS_LABEL[a]}</Link>
              </h2>
              <div className="measure-box">
                <div className="measure-main">
                  <Big value={s.count} to={link()} label="Findings" grade={s.grade} />
                  <Big value={s.bySeverity.critical} to={link("&severity=critical")} label="Critical" />
                  <Big value={s.bySeverity.major} to={link("&severity=major")} label="Major" />
                  <Big value={s.bySeverity.minor} to={link("&severity=minor")} label="Minor" />
                </div>
                <div className="measure-side">
                  <Big value={s.toConfirm} to={link("&status=to_confirm")} label="To be confirmed" />
                </div>
              </div>
            </section>
          );
        })}

        <section className="measure-block" aria-labelledby="patches-title">
          <h2 id="patches-title">
            <Link to={`${base}/files`}>Patches</Link>
          </h2>
          <div className="measure-box">
            <div className="measure-main">
              <Big value={patches.proven ?? 0} to={`${base}/files`} label="Proven patches" />
              <Big value={patches.proposed ?? 0} to={`${base}/files`} label="Proposed patches" />
              <Big value={r.rejected.length} to={`${base}/issues?status=rejected`} label="Rejected by the verifier" />
            </div>
            <div className="measure-side">
              <Big value={`${fmt(fp.total_wh, 1)} Wh`} label="Audit footprint" />
            </div>
          </div>
        </section>
      </div>

      <aside className="overview-side" aria-label="About this audit">
        {m.summary && <p className="summary">{m.summary}</p>}

        <div className="side-stats">
          <div>
            <span className="side-big">{fmt(cov.files_total)}</span>
            <span className="muted">Files</span>
          </div>
          <div>
            <span className="side-big">{fmt(cov.code_files)}</span>
            <span className="muted">Code files</span>
          </div>
          <div>
            <span className="side-big">{fmt(cov.llm?.files_read)}</span>
            <span className="muted">Read by the model</span>
          </div>
        </div>

        {m.exploration?.technologies?.length > 0 && (
          <Side title="Technologies">
            <ul className="chips">
              {m.exploration.technologies.map((t) => (
                <li key={t}>{t}</li>
              ))}
            </ul>
          </Side>
        )}

        <Side title="Quality gate">
          <ul className="plain">
            {r.gate.conditions.map((c) => (
              <li key={c.label}>
                <span className={c.ok ? "ok" : "ko"} aria-hidden="true">
                  {c.ok ? "✓" : "✕"}
                </span>{" "}
                {c.label} <span className="muted">({c.value})</span>
              </li>
            ))}
          </ul>
        </Side>

        <Side title="Engine">
          <p>{m.engine || "—"}</p>
          {m.llm && (
            <p className="muted">
              {fmt(m.llm.calls)} calls, {fmt(m.llm.cache)} from cache, {fmt(m.duration_s / 60, 1)} min
            </p>
          )}
        </Side>

        {m.tools && (
          <Side title="Tools">
            <ul className="plain">
              {Object.entries(m.tools).map(([k, v]) => (
                <li key={k}>
                  {k} <span className="muted">{v}</span>
                </li>
              ))}
            </ul>
          </Side>
        )}

        <Side title="Reports">
          <ul className="plain links">
            <li><a href={reportUrl(r.name, "AUDIT.html", r.snap)}>Full HTML report</a></li>
            <li><a href={reportUrl(r.name, "REPORT.md", r.snap)}>REPORT.md</a></li>
            <li><a href={reportUrl(r.name, "findings.json", r.snap)}>findings.json</a></li>
            <li><a href={reportUrl(r.name, "findings.sarif", r.snap)}>findings.sarif</a></li>
            {/^https:\/\//.test(m.base_link || "") && (
              <li><a href={m.base_link} rel="noopener noreferrer">Source code at {m.commit}</a></li>
            )}
          </ul>
        </Side>

        <Side title="Key">
          <p className="mono">{r.name}</p>
        </Side>
      </aside>
    </div>
  );
}

function Big({ value, label, to, grade }) {
  const v = to ? <Link to={to}>{value}</Link> : value;
  return (
    <div className="big">
      <span className="big-value">
        {v} {grade && <Grade value={grade} />}
      </span>
      <span className="big-label">{label}</span>
    </div>
  );
}

function Side({ title, children }) {
  return (
    <section className="side-block">
      <h3>{title}</h3>
      {children}
    </section>
  );
}
