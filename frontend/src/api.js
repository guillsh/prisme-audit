// Reads the reports written by `python -m audit`: the current one in reports/<repo>/, the archived ones in
// reports/.history/<repo>/<id>/ (served as /prisme/history/). The API (audit/webapi.py) lists them and deletes them.

export const BASE = import.meta.env.BASE_URL; // "/prisme/"
const API = `${BASE}api`;

// snap = snapshot id for an archived report, null for the current one.
export const reportUrl = (name, file = "", snap = null) =>
  snap
    ? `${BASE}history/${encodeURIComponent(name)}/${encodeURIComponent(snap)}/${file}`
    : `${BASE}reports/${encodeURIComponent(name)}/${file}`;

export const AXES = ["accessibility", "security", "green"];
export const AXIS_LABEL = { accessibility: "Accessibility", security: "Security", green: "Green IT" };
export const SEVERITIES = ["critical", "major", "minor"];
export const STATUS_LABEL = { kept: "Kept", to_confirm: "To be confirmed", rejected: "Rejected" };

const cache = new Map();

async function getJson(url) {
  const res = await fetch(url, { headers: { Accept: "application/json" } });
  if (!res.ok) throw new Error(`${url}: HTTP ${res.status}`);
  return res.json();
}

export const listProjects = () => getJson(`${API}/projects`);
export const listHistory = (name) => getJson(`${API}/projects/${encodeURIComponent(name)}/history`);
export const getConfig = () => getJson(`${API}/config`);

// Current report of every project; a project whose current report was deleted shows its latest snapshot.
export async function listReports() {
  const projects = await listProjects();
  const loaded = await Promise.all(
    projects.map((p) =>
      loadReport(p.name, p.current ? null : p.latest)
        .then((r) => ({ ...r, snapshots: p.snapshots }))
        .catch(() => null)
    )
  );
  return loaded.filter(Boolean);
}

export function loadReport(name, snap = null) {
  const key = `${name}@${snap || ""}`;
  if (!cache.has(key)) {
    const p = getJson(reportUrl(name, "findings.json", snap)).then((data) => prepare(name, data, snap));
    p.catch(() => cache.delete(key));
    cache.set(key, p);
  }
  return cache.get(key);
}

export function forget(name) {
  for (const k of [...cache.keys()]) if (k.startsWith(`${name}@`)) cache.delete(k);
}

// Deletion needs the admin token (PRISME_ADMIN_TOKEN on the server), kept for this browser tab only.
export const adminToken = {
  get: () => sessionStorage.getItem("prisme-admin-token") || "",
  set: (t) => (t ? sessionStorage.setItem("prisme-admin-token", t) : sessionStorage.removeItem("prisme-admin-token")),
};

async function del(url) {
  const res = await fetch(url, { method: "DELETE", headers: { Authorization: `Bearer ${adminToken.get()}` } });
  const body = await res.json().catch(() => ({}));
  if (res.status === 401) adminToken.set("");
  if (!res.ok) throw new Error(body.error || `HTTP ${res.status}`);
  return body;
}

export const deleteSnapshot = (name, snap) =>
  del(`${API}/projects/${encodeURIComponent(name)}/history/${encodeURIComponent(snap)}`).finally(() => forget(name));
export const deleteProject = (name) => del(`${API}/projects/${encodeURIComponent(name)}`).finally(() => forget(name));

// Same scale as audit/report.py grade().
export function grade(findings) {
  const c = findings.filter((f) => f.severity === "critical").length;
  const m = findings.filter((f) => f.severity === "major").length;
  if (c === 0 && m <= 2) return "A";
  if (c === 0 && m <= 5) return "B";
  if (c <= 1 && m <= 10) return "C";
  if (c <= 3) return "D";
  return "E";
}

export const GRADE_TEXT = { A: "very good", B: "good", C: "needs work", D: "poor", E: "critical" };

function prepare(name, data, snap = null) {
  const meta = data.meta || {};
  const kept = (data.findings || []).map((f) => ({ ...f, status: "kept" }));
  const toConfirm = (data.to_confirm || []).map((f) => ({ ...f, status: "to_confirm" }));
  const rejected = (data.rejected || []).map((f) => ({ ...f, status: "rejected" }));
  const axes = (meta.axes && meta.axes.length ? meta.axes : AXES).filter((a) => AXES.includes(a));

  const perAxis = {};
  for (const a of axes) {
    const list = kept.filter((f) => f.axis === a);
    perAxis[a] = {
      count: list.length,
      grade: grade(list),
      bySeverity: Object.fromEntries(SEVERITIES.map((s) => [s, list.filter((f) => f.severity === s).length])),
      toConfirm: toConfirm.filter((f) => f.axis === a).length,
    };
  }
  const critical = kept.filter((f) => f.severity === "critical").length;
  const badAxes = axes.filter((a) => ["D", "E"].includes(perAxis[a].grade));
  const gate = {
    passed: critical === 0 && badAxes.length === 0,
    conditions: [
      { label: "No critical finding", ok: critical === 0, value: `${critical} critical` },
      ...axes.map((a) => ({
        label: `${AXIS_LABEL[a]} grade better than D`,
        ok: !["D", "E"].includes(perAxis[a].grade),
        value: perAxis[a].grade,
      })),
    ],
  };
  return {
    name,
    snap,
    meta,
    axes,
    kept,
    toConfirm,
    rejected,
    all: [...kept, ...toConfirm, ...rejected],
    perAxis,
    critical,
    gate,
    partial: meta.step && meta.step !== "final",
  };
}

// Link to the line on the forge when the target came from GitHub/GitLab.
export function sourceLink(meta, f) {
  if (!/^https:\/\//.test(meta.base_link || "") || !f.file) return null;
  const file = f.file.split("/").map(encodeURIComponent).join("/");
  return `${meta.base_link}/${file}${f.line ? `#L${f.line}` : ""}`;
}

// ------------------------------------------------------------------ audits started from the UI
const auth = () => ({ Authorization: `Bearer ${adminToken.get()}` });

async function send(url, options) {
  const res = await fetch(url, { ...options, headers: { ...auth(), ...(options.headers || {}) } });
  const body = await res.json().catch(() => ({}));
  if (res.status === 401) adminToken.set("");
  if (!res.ok) throw new Error(body.error || `HTTP ${res.status}`);
  return body;
}

export const listAudits = () => getJson(`${API}/audits`);
export const getAudit = (id) => getJson(`${API}/audits/${encodeURIComponent(id)}`);
export const cancelAudit = (id) => send(`${API}/audits/${encodeURIComponent(id)}`, { method: "DELETE" });

export const startGitAudit = ({ url, name, backend, axes }) =>
  send(`${API}/audits`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url, name, backend, axes }),
  });

// XMLHttpRequest rather than fetch: it reports the upload progress.
export function uploadAudit(blob, { name, backend, axes }, onProgress) {
  const q = new URLSearchParams({ name, backend, axes: axes.join(",") });
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest();
    xhr.open("POST", `${API}/audits/upload?${q}`);
    xhr.setRequestHeader("Authorization", auth().Authorization);
    xhr.setRequestHeader("Content-Type", "application/x-tar");
    xhr.upload.onprogress = (e) => e.lengthComputable && onProgress(e.loaded / e.total);
    xhr.onload = () => {
      let body = {};
      try {
        body = JSON.parse(xhr.responseText);
      } catch {
        /* nginx error page */
      }
      if (xhr.status === 401) adminToken.set("");
      if (xhr.status >= 200 && xhr.status < 300) resolve(body);
      else reject(new Error(body.error || (xhr.status === 413 ? "the folder is too big for the server" : `HTTP ${xhr.status}`)));
    };
    xhr.onerror = () => reject(new Error("network error during the upload"));
    xhr.send(blob);
  });
}
