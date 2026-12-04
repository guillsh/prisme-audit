import { reportUrl } from "../api.js";
import { Severity } from "../components/ui.jsx";

export default function Files({ r }) {
  const withPatch = r.kept.filter((f) => f.patch_file);
  const proven = withPatch.filter((f) => f.patch_status.startsWith("proven"));
  const proposed = withPatch.filter((f) => !f.patch_status.startsWith("proven"));
  return (
    <div className="page files">
      <section className="card" aria-labelledby="dl-title">
        <h2 id="dl-title">Downloads</h2>
        <ul className="plain links">
          <li><a href={reportUrl(r.name, "AUDIT.html", r.snap)}>AUDIT.html</a> <span className="muted">full accessible HTML report</span></li>
          <li><a href={reportUrl(r.name, "REPORT.md", r.snap)}>REPORT.md</a> <span className="muted">the report, Markdown</span></li>
          <li><a href={reportUrl(r.name, "findings.sarif", r.snap)}>findings.sarif</a> <span className="muted">for GitHub code scanning</span></li>
          <li><a href={reportUrl(r.name, "findings.json", r.snap)}>findings.json</a> <span className="muted">machine-readable findings</span></li>
          <li><a href={reportUrl(r.name, "patches/proven.diff", r.snap)}>patches/proven.diff</a> <span className="muted">every proven patch, one <code>git apply</code></span></li>
          <li><a href={reportUrl(r.name, "patches/all.diff", r.snap)}>patches/all.diff</a> <span className="muted">every patch that passed the checks</span></li>
          <li><a href={reportUrl(r.name, "statements/accessibility-statement.md", r.snap)}>Accessibility statement (draft, RGAA)</a></li>
          <li><a href={reportUrl(r.name, "statements/ecodesign-statement.md", r.snap)}>Eco-design statement (draft, RGESN)</a></li>
        </ul>
      </section>
      <PatchTable title="Proven patches" list={proven} r={r} />
      <PatchTable title="Proposed patches (to review)" list={proposed} r={r} />
    </div>
  );
}

function PatchTable({ title, list, r }) {
  const id = title.replace(/\W+/g, "-").toLowerCase();
  return (
    <section className="card" aria-labelledby={id}>
      <h2 id={id}>
        {title} <span className="muted">({list.length})</span>
      </h2>
      {list.length === 0 ? (
        <p className="muted">None.</p>
      ) : (
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th scope="col">Finding</th>
                <th scope="col">Severity</th>
                <th scope="col">File</th>
                <th scope="col">Patch</th>
              </tr>
            </thead>
            <tbody>
              {list.map((f) => (
                <tr key={f.id}>
                  <th scope="row">{f.title}</th>
                  <td><Severity value={f.severity} /></td>
                  <td className="mono">{f.file}{f.line ? `:${f.line}` : ""}</td>
                  <td><a href={reportUrl(r.name, f.patch_file, r.snap)} className="mono">{f.patch_file.split("/").pop()}</a></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
