import { useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { AXIS_LABEL, SEVERITIES, STATUS_LABEL, sourceLink } from "../api.js";
import { Severity } from "../components/ui.jsx";
import Diff from "../components/Diff.jsx";

const PAGE = 50;
const SEV_RANK = { critical: 0, major: 1, minor: 2 };

// Facet values: status, axis, severity, source. Each one is a URL parameter so a count on the overview can link here.
export default function Issues({ r }) {
  const [params, setParams] = useSearchParams();
  const [limit, setLimit] = useState(PAGE);
  const status = params.get("status") || "kept";
  const axis = params.get("axis") || "";
  const severity = params.get("severity") || "";
  const source = params.get("source") || "";
  const q = params.get("q") || "";

  const set = (key, value) => {
    const next = new URLSearchParams(params);
    if (value) next.set(key, value);
    else next.delete(key);
    setParams(next, { replace: true });
    setLimit(PAGE);
  };

  const base = useMemo(() => r.all.filter((f) => f.status === status), [r, status]);
  const match = (f, skip) =>
    (skip === "axis" || !axis || f.axis === axis) &&
    (skip === "severity" || !severity || f.severity === severity) &&
    (skip === "source" || !source || f.source === source) &&
    (!q || `${f.title} ${f.file} ${f.rule} ${f.detail}`.toLowerCase().includes(q.toLowerCase()));

  const shown = base.filter((f) => match(f)).sort(
    (a, b) => SEV_RANK[a.severity] - SEV_RANK[b.severity] || (a.file || "").localeCompare(b.file || "") || (a.line || 0) - (b.line || 0)
  );
  const count = (skip, key, value) => base.filter((f) => match(f, skip) && f[key] === value).length;
  const sources = [...new Set(base.map((f) => f.source))].sort();

  return (
    <div className="page issues">
      <aside className="facets" aria-label="Filters">
        <h2>Filters</h2>
        <Facet
          legend="Status"
          name="status"
          value={status}
          onChange={(v) => set("status", v === "kept" ? "" : v)}
          options={Object.entries(STATUS_LABEL).map(([v, label]) => [v, label, r.all.filter((f) => f.status === v).length])}
        />
        <Facet
          legend="Axis"
          name="axis"
          value={axis}
          onChange={(v) => set("axis", v)}
          options={[["", "All"], ...r.axes.map((a) => [a, AXIS_LABEL[a], count("axis", "axis", a)])]}
        />
        <Facet
          legend="Severity"
          name="severity"
          value={severity}
          onChange={(v) => set("severity", v)}
          options={[["", "All"], ...SEVERITIES.map((s) => [s, s[0].toUpperCase() + s.slice(1), count("severity", "severity", s)])]}
        />
        <Facet
          legend="Source"
          name="source"
          value={source}
          onChange={(v) => set("source", v)}
          options={[["", "All"], ...sources.map((s) => [s, s, count("source", "source", s)])]}
        />
      </aside>

      <section className="issue-list" aria-labelledby="issues-title">
        <div className="list-head">
          <h2 id="issues-title">{STATUS_LABEL[status]} findings</h2>
          <label>
            <span className="sr-only">Search in findings</span>
            <input type="search" placeholder="Search title, file, rule…" defaultValue={q} onChange={(e) => set("q", e.target.value)} />
          </label>
        </div>
        <p className="muted" aria-live="polite">
          {shown.length} finding{shown.length === 1 ? "" : "s"}
        </p>
        <ul className="issues-ul">
          {shown.slice(0, limit).map((f) => (
            <Issue key={`${f.status}-${f.id}`} f={f} meta={r.meta} />
          ))}
        </ul>
        {shown.length > limit && (
          <button type="button" className="button" onClick={() => setLimit(limit + PAGE)}>
            Show {Math.min(PAGE, shown.length - limit)} more
          </button>
        )}
      </section>
    </div>
  );
}

function Facet({ legend, name, value, onChange, options }) {
  return (
    <fieldset>
      <legend>{legend}</legend>
      {options.map(([v, label, n]) => (
        <label key={v || "all"} className="radio">
          <input type="radio" name={name} value={v} checked={value === v} onChange={() => onChange(v)} />
          <span className="facet-label">{label}</span>
          {n !== undefined && <span className="facet-count">{n}</span>}
        </label>
      ))}
    </fieldset>
  );
}

function Issue({ f, meta }) {
  const link = sourceLink(meta, f);
  const where = `${f.file || "(repo)"}${f.line ? `:${f.line}` : ""}`;
  return (
    <li className="issue card">
      <details>
        <summary>
          <span className="issue-title">{f.title}</span>
          <span className="issue-meta">
            <Severity value={f.severity} />
            <span className={`axis axis-${f.axis}`}>{AXIS_LABEL[f.axis] || f.axis}</span>
            <span className="mono">{where}</span>
            <span className="muted">{f.source}</span>
            {f.patch_diff && <span className="tag">patch</span>}
          </span>
        </summary>
        <div className="issue-body">
          {f.snippet && <pre className="snippet"><code>{f.snippet}</code></pre>}
          {f.detail && <p>{f.detail}</p>}
          {f.severity_note && <p className="muted">Severity: {f.severity_note}</p>}
          {f.reject_reason && <p className="muted">Rejected: {f.reject_reason}</p>}
          <h4>How to fix</h4>
          <p>{f.fix}</p>
          {f.references?.length > 0 && (
            <p className="refs">
              {f.references.map((x) => (
                <span key={x} className="chip">{x}</span>
              ))}
            </p>
          )}
          {f.patch_diff && (
            <>
              <h4>Suggested patch</h4>
              {f.patch_status && <p className="muted">{f.patch_status}</p>}
              <Diff text={f.patch_diff} />
              {f.patch_explanation && <p>{f.patch_explanation}</p>}
            </>
          )}
          <p className="muted small">
            Rule <span className="mono">{f.rule}</span> · confidence {f.confidence} · id <span className="mono">{f.id}</span>
            {link && (
              <>
                {" · "}
                <a href={link} rel="noopener noreferrer">Open {where} in the source</a>
              </>
            )}
          </p>
        </div>
      </details>
    </li>
  );
}
