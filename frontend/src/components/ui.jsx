import { GRADE_TEXT } from "../api.js";

export function Grade({ value, size = "md" }) {
  return (
    <span className={`grade grade-${value} grade-${size}`} title={`Grade ${value}: ${GRADE_TEXT[value]}`}>
      <span aria-hidden="true">{value}</span>
      <span className="sr-only">grade {value} ({GRADE_TEXT[value]})</span>
    </span>
  );
}

export function Gate({ passed }) {
  return <span className={`gate ${passed ? "gate-ok" : "gate-ko"}`}>{passed ? "Passed" : "Failed"}</span>;
}

const SEV_ICON = { critical: "▲", major: "◆", minor: "▽" };
export function Severity({ value }) {
  return (
    <span className={`sev sev-${value}`}>
      <span aria-hidden="true">{SEV_ICON[value]}</span> {value}
    </span>
  );
}

export function Loading() {
  return <p className="page muted" role="status">Loading…</p>;
}

export function ErrorBox({ error }) {
  return (
    <div className="page">
      <p className="error" role="alert">Could not load the reports: {String(error.message || error)}</p>
    </div>
  );
}

export const fmt = (n, digits = 0) =>
  n === undefined || n === null || Number.isNaN(n) ? "—" : Number(n).toLocaleString("en-US", { maximumFractionDigits: digits });
