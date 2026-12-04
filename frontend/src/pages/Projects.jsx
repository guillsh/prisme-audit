import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { AXIS_LABEL, listReports } from "../api.js";
import useAsync from "../useAsync.js";
import { ErrorBox, Gate, Grade, Loading, fmt } from "../components/ui.jsx";

const SORTS = {
  date: (a, b) => (b.meta.date || "").localeCompare(a.meta.date || ""),
  name: (a, b) => a.name.localeCompare(b.name),
  critical: (a, b) => b.critical - a.critical,
};

export default function Projects() {
  const { loading, data, error } = useAsync(listReports, []);
  const [q, setQ] = useState("");
  const [sort, setSort] = useState("date");
  const [gate, setGate] = useState("all");

  const shown = useMemo(() => {
    if (!data) return [];
    return data
      .filter((r) => r.name.toLowerCase().includes(q.trim().toLowerCase()))
      .filter((r) => gate === "all" || (gate === "passed") === r.gate.passed)
      .sort(SORTS[sort]);
  }, [data, q, sort, gate]);

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} />;

  const passed = data.filter((r) => r.gate.passed).length;
  return (
    <div className="page projects">
      <aside className="facets" aria-label="Filters">
        <h2>Filters</h2>
        <fieldset>
          <legend>Quality gate</legend>
          {[
            ["all", `All (${data.length})`],
            ["passed", `Passed (${passed})`],
            ["failed", `Failed (${data.length - passed})`],
          ].map(([v, label]) => (
            <label key={v} className="radio">
              <input type="radio" name="gate" value={v} checked={gate === v} onChange={() => setGate(v)} /> {label}
            </label>
          ))}
        </fieldset>
      </aside>

      <section className="project-list" aria-labelledby="projects-title">
        <div className="list-head">
          <h1 id="projects-title">Projects</h1>
          <label>
            <span className="sr-only">Search by name</span>
            <input type="search" placeholder="Search by name…" value={q} onChange={(e) => setQ(e.target.value)} />
          </label>
          <label>
            Sort by{" "}
            <select value={sort} onChange={(e) => setSort(e.target.value)}>
              <option value="date">Last audit</option>
              <option value="name">Name</option>
              <option value="critical">Critical findings</option>
            </select>
          </label>
        </div>
        <p className="muted" aria-live="polite">
          {shown.length} project{shown.length === 1 ? "" : "s"}
        </p>
        {data.length === 0 && (
          <p className="empty">
            No report yet. Run <code>python -m audit &lt;repo&gt;</code>: reports written to <code>reports/</code> show up here.
          </p>
        )}
        <ul className="cards">
          {shown.map((r) => (
            <li key={r.name} className="card project-card">
              <div className="project-card-head">
                <h2>
                  <Link to={`/project/${encodeURIComponent(r.name)}`}>{r.name}</Link>
                </h2>
                <Gate passed={r.gate.passed} />
                {r.partial && <span className="tag">partial</span>}
                {r.snap && <span className="tag">current report deleted, latest archive shown</span>}
                {r.snapshots > 0 && (
                  <Link className="small" to={`/project/${encodeURIComponent(r.name)}/history`}>
                    {r.snapshots} audit{r.snapshots === 1 ? "" : "s"} in history
                  </Link>
                )}
                <span className="muted right">
                  {r.meta.date} · {r.meta.engine} · {r.meta.commit}
                </span>
              </div>
              <dl className="project-measures">
                {r.axes.map((a) => (
                  <div key={a}>
                    <dt>{AXIS_LABEL[a]}</dt>
                    <dd>
                      <Link to={`/project/${encodeURIComponent(r.name)}/issues?axis=${a}`}>
                        {r.perAxis[a].count}
                      </Link>{" "}
                      <Grade value={r.perAxis[a].grade} size="sm" />
                    </dd>
                  </div>
                ))}
                <div>
                  <dt>Critical</dt>
                  <dd>{r.critical}</dd>
                </div>
                <div>
                  <dt>To be confirmed</dt>
                  <dd>{r.toConfirm.length}</dd>
                </div>
                <div>
                  <dt>Audit footprint</dt>
                  <dd>
                    {fmt(r.meta.footprint?.total_wh, 2)} Wh · {fmt(r.meta.footprint?.gco2e, 2)} g CO₂e
                  </dd>
                </div>
              </dl>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
