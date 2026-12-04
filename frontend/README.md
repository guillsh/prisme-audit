# Prisme web UI

A web dashboard for the reports that `python -m audit` writes to `reports/`. Its layout follows SonarQube's project dashboard: a list of projects with their quality gate, then one page per project with an overview, the issues, the measures, the patches and the history of past audits.

It runs as two Docker containers behind the address `http://<server>/prisme/`:

| Container | Image | Role |
|---|---|---|
| `prisme-ui` | `frontend/Dockerfile` (Node 22 to build, then nginx 1.27) | Serves the React app, the report files and the archived reports. Forwards `/prisme/api/` to the API. |
| `prisme-api` | `frontend/Dockerfile.api` (Python 3.12, standard library only) | Lists the projects and their history, archives new reports, deletes reports. Code: `audit/webapi.py` and `audit/history.py`. |

```mermaid
flowchart LR
    B[Browser] -->|/prisme/| H[nginx on the VPS<br/>frontend/deploy/nginx-vps.conf]
    H -->|127.0.0.1:8080| U[prisme-ui<br/>nginx + React build]
    U -->|/prisme/api/| A[prisme-api<br/>python -m audit.webapi]
    U -->|read only| R[(reports/<br/>reports/.history/)]
    A -->|read, archive, delete| R
    C[python -m audit] -->|writes| R
```

## Pages

| Page | URL | Content |
|---|---|---|
| Projects | `/prisme/` | Every audited repo: quality gate, grade and number of findings per axis, critical findings, findings to confirm, footprint of the audit, number of audits in the history. Filter by quality gate, search by name, sort by date, name or critical findings. |
| Overview | `/prisme/project/<repo>` | Quality gate and the conditions that fail. One block per axis (accessibility, security, green IT): findings with their grade, then critical, major and minor counts. On the right, in yellow, the findings to be confirmed (where SonarQube shows its "leak period"). A Patches block: proven and proposed patches, findings rejected by the verifier. Side panel: summary from the explorer agent, file counts, technologies, engine, tools, links to the full reports. Every number links to the matching filtered issue list. |
| Issues | `/prisme/project/<repo>/issues` | Findings with filters for status (kept, to be confirmed, rejected), axis, severity and source, plus a text search. Filters are URL parameters (`?axis=security&severity=critical`) so a filtered list can be shared. Each finding opens to show the code snippet, the explanation, the fix, the references (RGAA, WCAG, OWASP, CWE, RWEB, RGESN), the suggested patch as a coloured diff and a link to the line on GitHub. |
| Measures | `/prisme/project/<repo>/measures` | EcoIndex per page, grade scale, coverage (files read by the rules and by the model), footprint of the audit, threat model. |
| Patches & files | `/prisme/project/<repo>/files` | Downloads (AUDIT.html, REPORT.md, SARIF, JSON, combined diffs, RGAA and RGESN statement drafts) and the list of proven and proposed patches. |
| History | `/prisme/project/<repo>/history` | Every archived audit of the repo, newest first, with a chart of the findings per axis over time. Each line opens the archived report in the same pages (`/prisme/project/<repo>/snapshot/<id>`). Delete one audit, or the whole project. |

Grades use the same scale as `audit/report.py`. The quality gate passes when there is no critical finding and no axis is graded D or E.

## Starting an audit from the UI

**New audit** (top right, `/prisme/audits/new`) runs `python -m audit` on the server, unchanged, on:

- **a public git repository**: `https://` URL only, no user name or password in it, and a host on the public internet (an address on a private network or localhost is refused, so the server cannot be used to reach its own network). The last 200 commits are cloned, without submodules.
- **a folder from the user's computer**: the browser packs the folder into an uncompressed tar archive (`src/tar.js`, the files are streamed, not loaded in memory) and leaves out dependencies and build output (`node_modules`, `.git`, `dist`, `build`, `venv`...) and files over 20 MB. The server accepts up to 200 MB and 20,000 files, and extracts with Python's `tarfile` "data" filter: no absolute path, no `..`, no link out of the folder.

Choices: report name (default: the repo or folder name), model, axes. The model list comes from `.env`: tools only is always there; Mammouth, the team proxy and Meta appear when their key (and URL) is set; "all providers in parallel" when there are several. `.env` is mounted read only in the API container and re-read for each list, so a new key shows up without a rebuild.

Audits run one at a time (up to 10 waiting), with a 90-minute limit. **Audits** (`/prisme/audits`) lists them; each one has a page with its status and its log, refreshed every 2 seconds, a cancel button, and a link to the report when it is done. The report replaces the current one of the same name; the previous one stays in the history. Clones and uploads are deleted after each audit. Starting or cancelling an audit needs the admin token, like deletion.

Inside the API image: git, gitleaks 8.30.1, osv-scanner 2.7.1, html-validate and ESLint with creedengo (from the root `package.json`). Semgrep is not included. Jobs are kept in `reports/.jobs/` (JSON and log); an audit running when the API restarts is marked "interrupted".

Limits can be changed with environment variables on `prisme-api`: `PRISME_MAX_UPLOAD_MB` (200, also `client_max_body_size` in both nginx configs), `PRISME_MAX_FILES` (20000), `PRISME_MAX_EXTRACTED_MB` (500), `PRISME_MAX_CLONE_MB` (1000), `PRISME_JOB_TIMEOUT_MIN` (90).

## History

A new audit of a repo overwrites `reports/<repo>/`. To keep the earlier reports:

- At the end of each audit (final report only, not partial ones), the CLI copies `reports/<repo>/` to `reports/.history/<repo>/<id>/`. The id is the audit date, `YYYYMMDD-HHMM`, with `-2`, `-3`... when two audits share the same minute.
- The API does the same for any final report not yet archived each time the project list is loaded: reports made before the history existed, or copied from another machine, are kept too.
- A report whose `findings.json` is identical to an archived one is not copied again (SHA-256 compared).
- Each snapshot has a `snapshot.json` with its summary (date, commit, engine, grade and count per axis, critical findings, footprint), so the history page loads without reading every report.

`reports/.history/` is ignored by git.

## Deletion

Deleting is off unless the server has an admin token. Set it in `.env` (next to `docker-compose.yml`):

```
PRISME_ADMIN_TOKEN=<python -c "import secrets; print(secrets.token_urlsafe(32))">
```

On the History page, enter the token once (it stays in the tab's `sessionStorage` until the tab is closed), then:

- **Delete** on a line removes that archived audit (`DELETE /prisme/api/projects/<repo>/history/<id>`), after a confirmation.
- **Delete the project** removes `reports/<repo>/` and `reports/.history/<repo>/` (`DELETE /prisme/api/projects/<repo>`), after typing the project name. `reports/README.md` is rewritten without it.

A wrong token gets a 401 and is forgotten by the page. Repo names and snapshot ids are checked against a strict pattern before any file is touched, so a request cannot reach outside `reports/`. Use HTTPS on the VPS: the token travels in a header.

## API

Served by `python -m audit.webapi` (port 8000), reached through nginx at `/prisme/api/`.

| Method | Path | Answer |
|---|---|---|
| GET | `/prisme/api/config` | `{"delete_enabled": true}` when a token is set |
| GET | `/prisme/api/projects` | `[{"name", "current", "snapshots", "latest"}]`; archives new final reports first |
| GET | `/prisme/api/projects/<repo>/history` | snapshot summaries, newest first |
| DELETE | `/prisme/api/projects/<repo>/history/<id>` | `{"deleted": true}`; needs `Authorization: Bearer <token>` |
| DELETE | `/prisme/api/projects/<repo>` | `{"deleted": true}`; needs the token |
| GET | `/prisme/api/audits` | audits started from the UI, newest first |
| GET | `/prisme/api/audits/<id>` | one audit with the end of its log |
| POST | `/prisme/api/audits` | `{"url", "name", "backend", "axes"}`: audit a public git repo; needs the token |
| POST | `/prisme/api/audits/upload?name=&backend=&axes=` | body: tar of the folder; needs the token |
| DELETE | `/prisme/api/audits/<id>` | cancel a waiting or running audit, or forget a finished one; needs the token |
| GET | `/prisme/api/health` | `{"ok": true}` |

The report files are not served by the API but by nginx: `/prisme/reports/<repo>/<file>` for the current report and `/prisme/history/<repo>/<id>/<file>` for an archived one. Folder listing is off and hidden paths (`.history`, half-written `.tmp-*` snapshots) are refused.

## Deploy on the VPS

`frontend/deploy/deploy.sh` does all the steps below (it is kept out of git, see `.gitignore`: copy it to the VPS next to the clone). It checks Docker and nginx, fills `.env` (port, user, a generated admin token, without touching the provider keys), starts the containers, writes the host nginx config (or adds an `include` to the existing server block of the domain, with a backup), runs `nginx -t` before reloading, and checks the whole chain. It can be run again after a `git pull`.

```
./frontend/deploy/deploy.sh                       # https://jeguirim-houssem.com/prisme/ (default domain)
./frontend/deploy/deploy.sh my.domain.fr --https  # with a Let's Encrypt certificate
```

By hand:

Requirements: Docker with the compose plugin, and nginx on the host if other sites already use ports 80 and 443.

```
git clone <this repo> prisme && cd prisme
cp .env.example .env                 # set PRISME_ADMIN_TOKEN (optional), PRISME_BIND, PRISME_PORT
echo "PRISME_UID=$(id -u)" >> .env   # the API writes reports/ as this user, like python -m audit
echo "PRISME_GID=$(id -g)" >> .env
docker compose up -d --build
curl http://127.0.0.1:8080/prisme/healthz      # ok
```

Then make it reachable as `jeguirim-houssem.com/prisme`:

- **The VPS already runs nginx** (recommended): keep `PRISME_BIND=127.0.0.1` and `PRISME_PORT=8080`, copy `frontend/deploy/nginx-vps.conf` to `/etc/nginx/sites-available/prisme`, put the real domain name in `server_name`, link it in `sites-enabled`, then `sudo nginx -t && sudo systemctl reload nginx`. For HTTPS: `sudo certbot --nginx -d <domain>`.
- **Nothing else listens on port 80**: set `PRISME_BIND=0.0.0.0` and `PRISME_PORT=80` in `.env` and run `docker compose up -d` again. The container's nginx answers on `http://<server>/prisme/` directly.

New audits: run `python -m audit ...` in the same folder (or copy a report folder into `reports/`). `reports/` is mounted in both containers, so the new report and its history show up on the next page load, without a rebuild.

Update: `git pull && docker compose up -d --build`. Logs: `docker compose logs -f`. Stop: `docker compose down` (reports and history stay on disk).

### Hardening in place

- Both containers have a read-only root file system. nginx gets `tmpfs` for its cache and pid file; the API writes only to the `reports/` volume, as the host user instead of root.
- The API port is not published: only nginx reaches it on the compose network.
- The Docker build context contains only `frontend/` and `audit/` (`.dockerignore`): `.env`, `runs/` (prompt logs), `targets/` and `.cache/` never go into an image.
- Security headers on every response: `X-Content-Type-Options`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`. The app has a strict Content-Security-Policy (`'self'` only, no inline script or style). Report files are served with `sandbox` and no script allowed, because they quote code from the audited repo.
- `server_tokens off`, gzip, hashed assets cached for a year, `index.html` and reports revalidated on every load.

`no-new-privileges` and `cap_drop: ALL` are not set: on some hosts they stop the official nginx image from starting (`exec /docker-entrypoint.sh: operation not permitted`). Add them in `docker-compose.yml` if your VPS accepts them.

## Develop

Node.js 22 and Python 3.10 or later.

```
python -m audit.webapi --reports reports   # API on :8000
cd frontend && npm install && npm run dev  # http://localhost:5173/prisme/
```

The Vite dev server serves `reports/` and `reports/.history/` like nginx does, and proxies `/prisme/api` to port 8000. `npm run build` writes `frontend/dist/`. To serve the app under another path, build with `PRISME_BASE=/other/` and change the locations in `nginx.conf`.

Tests: `python -m pytest tests/test_history.py` covers archiving, the API, the token check and the name checks.

## Files

```
frontend/
  src/
    main.jsx, App.jsx      entry point, routes (basename /prisme)
    api.js                 data loading (API + report files), grades, quality gate, deletion calls
    pages/                 Projects, Project (overview), Issues, Measures, Files, History, NewAudit, Audits
    tar.js                 tar archive of a folder, built in the browser for the upload
    components/            grade badge, quality gate badge, severity, diff
    styles.css             SonarQube-like layout, system fonts, no CSS framework
  nginx.conf               nginx in the container: app, reports, history, API proxy
  report-files.conf        rules shared by /prisme/reports/ and /prisme/history/
  security-headers.conf    headers added to every response
  Dockerfile               build (Node) then serve (nginx)
  Dockerfile.api           the API (Python, standard library)
  deploy/nginx-vps.conf    nginx on the VPS, in front of the container
audit/webapi.py            the API
audit/jobs.py              audits started from the UI: checks, upload extraction, queue, runs the CLI
audit/history.py           archiving, listing and deleting reports (also used by the CLI)
docker-compose.yml         both containers
```

## Accessibility and footprint of the UI itself

The UI is built to pass the audits it shows. It has a skip link, a visible focus, `lang="en"`, labelled form fields and facets in `fieldset`/`legend`, data tables with `scope`, and live regions for result counts and messages. Grades are given as text as well as colour, and the chart is backed by the table under it. Grade colours are darkened where needed to reach a 4.5:1 contrast. Three runtime dependencies (React, React DOM, React Router; about 95 kB of gzipped JavaScript), system fonts, no images except an SVG icon. The data is the reports' own JSON files, gzipped by nginx.
