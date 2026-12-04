import { AXIS_LABEL } from "../api.js";
import { Grade, fmt } from "../components/ui.jsx";

const ECO_GRADE = (g) => (["A", "B", "C", "D", "E"].includes(g) ? g : "E");

export default function Measures({ r }) {
  const m = r.meta;
  const eco = m.ecoindex || [];
  const cov = m.coverage || {};
  const llm = cov.llm || {};
  const fp = m.footprint || {};
  const tm = m.threat_model;

  return (
    <div className="page measures">
      <section className="card" aria-labelledby="eco-title">
        <h2 id="eco-title">EcoIndex per page</h2>
        <p className="muted">Estimated from the source code without a browser: a lower bound.</p>
        {eco.length === 0 ? (
          <p>No HTML page found.</p>
        ) : (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th scope="col">Page</th>
                  <th scope="col">Score</th>
                  <th scope="col">Grade</th>
                  <th scope="col">DOM elements</th>
                  <th scope="col">Requests</th>
                  <th scope="col">Size (kB)</th>
                  <th scope="col">GHG (g CO₂e)</th>
                  <th scope="col">Water (cl)</th>
                </tr>
              </thead>
              <tbody>
                {eco.map((p) => (
                  <tr key={p.page}>
                    <th scope="row" className="mono">{p.page}</th>
                    <td>{p.score}</td>
                    <td>
                      {/* EcoIndex goes to G; letters past E share the E colour */}
                      <span className={`grade grade-${ECO_GRADE(p.grade)} grade-sm`}>{p.grade}</span>
                    </td>
                    <td>{fmt(p.dom)}</td>
                    <td>{fmt(p.requests)}</td>
                    <td>{fmt(p.size_kb, 1)}</td>
                    <td>{fmt(p.ghg_g, 2)}</td>
                    <td>{fmt(p.water_cl, 2)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <div className="grid-2">
        <section className="card" aria-labelledby="axes-title">
          <h2 id="axes-title">Grades per axis</h2>
          <p className="muted">A: no critical, at most 2 major · B: at most 5 major · C: at most 1 critical and 10 major · D: at most 3 critical · E: more.</p>
          <ul className="plain">
            {r.axes.map((a) => (
              <li key={a} className="row">
                <Grade value={r.perAxis[a].grade} /> {AXIS_LABEL[a]}: {r.perAxis[a].count} findings
              </li>
            ))}
          </ul>
        </section>

        <section className="card" aria-labelledby="cov-title">
          <h2 id="cov-title">Coverage</h2>
          <KV
            rows={[
              ["Files", cov.files_total],
              ["Code files", cov.code_files],
              ["Read by the rules", cov.read_by_rules],
              ["Test files", cov.test_files],
              ["Files read by the model", llm.files_read !== undefined ? `${llm.files_read} / ${llm.files_eligible}` : undefined],
              ["Model tasks", llm.tasks_done !== undefined ? `${llm.tasks_done} / ${llm.tasks_possible}` : undefined],
              ["Unread files", llm.files_unread?.length],
              ["Stopped", llm.stopped || "no"],
            ]}
          />
          {cov.elements && (
            <>
              <h3>Elements found</h3>
              <KV rows={Object.entries(cov.elements)} />
            </>
          )}
        </section>

        <section className="card" aria-labelledby="fp-title">
          <h2 id="fp-title">Footprint of this audit</h2>
          <KV
            rows={[
              ["Duration", fp.duration_s !== undefined ? `${fmt(fp.duration_s / 60, 1)} min` : undefined],
              ["Model calls", fp.llm_calls],
              ["Calls from cache", fp.calls_cached],
              ["Tokens in / out", fp.tokens_in !== undefined ? `${fmt(fp.tokens_in)} / ${fmt(fp.tokens_out)}` : undefined],
              ["GPU", fp.gpu ? `${fp.gpu}, ${fmt(fp.gpu_wh, 2)} Wh measured` : undefined],
              ["Total energy", fp.total_wh !== undefined ? `${fmt(fp.total_wh, 2)} Wh` : undefined],
              ["Emissions", fp.gco2e !== undefined ? `${fmt(fp.gco2e, 2)} g CO₂e` : undefined],
              ["Per finding", fp.wh_per_finding !== undefined ? `${fmt(fp.wh_per_finding, 3)} Wh` : undefined],
              ["Equivalent", fp.led_10w_minutes !== undefined ? `a 10 W LED bulb for ${fmt(fp.led_10w_minutes)} min` : undefined],
            ]}
          />
          {fp.assumptions?.grid_source && <p className="muted small">Grid: {fp.assumptions.grid_source}. Remote calls: {fp.assumptions.remote_source}.</p>}
        </section>

        {tm && (
          <section className="card" aria-labelledby="tm-title">
            <h2 id="tm-title">Threat model</h2>
            <p>{tm.text}</p>
            <KV
              rows={[
                ["Kind", tm.kind],
                ["Server routes", tm.routes],
                ["Authentication", tm.authentication ? "yes" : "no"],
                ["Personal data", tm.personal_data ? "yes" : "no"],
                ["Severities raised / lowered", tm.adjusted ? `${tm.adjusted.raised} / ${tm.adjusted.lowered}` : undefined],
              ]}
            />
          </section>
        )}
      </div>
    </div>
  );
}

function KV({ rows }) {
  const kept = rows.filter(([, v]) => v !== undefined && v !== null && v !== "");
  return (
    <dl className="kv">
      {kept.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{typeof v === "number" ? fmt(v) : v}</dd>
        </div>
      ))}
    </dl>
  );
}
