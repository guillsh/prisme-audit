# Prisme in detail

The [README](../README.md) is the short version. This page has the rest: install, every option, how the brief's resources are used, the tests on known vulnerable apps, the footprint assumptions, the layout and the limits.

## How the brief's resources are used

| Resource | Where it is used |
|---|---|
| RGAA | Each accessibility finding cites its RGAA 4.1.2 criterion. Draft accessibility statement with the official criterion titles. |
| WCAG 2.2 | Each accessibility finding cites its WCAG criterion. Two rules cover criteria new in 2.2: 2.5.8 target size (24 x 24 px) and 3.3.8 accessible authentication (paste blocked on a password field). |
| OWASP Top 10 | Each security finding cites its OWASP Top 10:2025 category and CWE. |
| OWASP Cheat Sheets | Each security finding links to the cheat sheet that explains the fix (e.g. SQL injection to "SQL Injection Prevention"). The link is also in the SARIF output, so it shows in GitHub's Security tab. |
| gitleaks | Run on the files and the whole git history, with secrets masked. |
| Semgrep | Run with our local rules only, no telemetry. |
| RGESN | Cited on green IT findings. Draft eco-design statement following the RGESN 2024 example. |
| RWEB 115 best practices (CNUMR) | Each green IT finding cites its RWEB sheet number. |
| EcoIndex | Estimated EcoIndex grade (A to G) for each HTML page, using the official formula and quantiles (checked against the tests of cnumr/ecoindex_python). It is computed from the source code without a browser, so it is a lower bound, and the report says so. Server-side templates are assembled first (`audit/templates.py`: EJS includes, Jinja/Nunjucks/Twig `include` and `extends` with blocks, Handlebars partials and layout, PHP `include`/`require`), so a page is measured with its header and footer, and a partial is never taken for a page. |

## On real vulnerable projects

Prisme was tested on three deliberately vulnerable applications maintained by others.

| Project | Size | Tools only | With Claude Opus, high effort |
|---|---|---|---|
| OWASP NodeGoat (Express, MongoDB) | 92 files | 144 findings in 14 s | 190 findings kept, 6 to confirm, 4 rejected; 40 chunks read (cap), 105 calls, 16 min, about 34 Wh estimated |
| DVNA (Express, EJS, MySQL) | 7.6 MB | 33 findings in 15 s | not run |
| OWASP Juice Shop (Angular, Express) | 1,500 files | 332 findings in 41 s | not run |

NodeGoat documents its own flaws, one tutorial per OWASP Top 10 category plus ReDoS and SSRF. Prisme finds all of them:

| Flaw documented by NodeGoat | Found by |
|---|---|
| A1 Server-side code injection (`eval` on `req.body`) | built-in rule and semgrep |
| A1 NoSQL injection (`$where` built from the request) | built-in rule (in the DAO) and Opus (in the route that passes the parameter) |
| A1 Log injection | Opus |
| A2 Passwords stored and compared in clear text, session fixation, weak password policy, account enumeration | Opus |
| A3 XSS (template escaping disabled, badly encoded "website" field) | built-in rule and Opus |
| A4 Insecure direct object reference (allocations) | Opus |
| A5 Misconfiguration (no security headers, `x-powered-by`) | Opus |
| A6 Sensitive data (HTTP only, personal data in clear text) | Opus |
| A7 Missing access control (`/benefits` route without `isAdmin`) | Opus, thanks to the multi-file context: the routes chunk came with `isAdminUserMiddleware` from `session.js` |
| A8 CSRF (protection commented out) | Opus |
| A9 Vulnerable dependencies | osv-scanner |
| A10 Open redirect | Opus |
| ReDoS, SSRF | Opus (ReDoS) and semgrep (SSRF) |

Caveats: NodeGoat has comments next to some flaws that hint at the fix (for example "Fix for A7" right under the faulty route), so an unknown repo will be harder. With a cap of 40 chunks, the model read only part of the eligible files, starting with those the explorer ranked first; the Coverage section of the report lists the rest.

What these runs led us to fix (the first raw reports had 546 findings on Juice Shop):
- **Test code**: 40% of Juice Shop's raw findings were in tests, including 143 "secrets" that are fake credentials. Accessibility, green IT and http:// link findings are now dropped in tests, and security findings are lowered one level and grouped per file. The model no longer reads tests.
- **Templates**: EJS pages that include their header (`<% include ... %>`) are no longer flagged for a missing `<title>` or `<h1>`; `<%- include(...) %>` is no longer taken for XSS; Angular Material fields and `mat-*` components are recognised as labelled and keyboard accessible.
- **Text taken for code**: an `eval()` or SQL query quoted in a tutorial page is no longer flagged; only `<script>` blocks and template code count. `cipher.update(...)` is no longer taken for a SQL `UPDATE`.
- **Links**: a plain `<a href="http://...">` to another site is no longer flagged; only resources loaded over HTTP are.
- **New detections**: NoSQL injection (`$where`), XXE (`noent: true`), disabled template escaping, and 5 semgrep rules (eval on request data, NoSQL, SSRF, file path from the request, raw MongoDB filter).

## Footprint of the agent itself

An eco-design audit tool should measure what it uses. Each report ends with a "Footprint of this audit" section, also stored in `run.json` and in `reports/README.md`.

- **Measured**: duration, number of model calls, tokens sent and generated (as reported by Ollama or Claude Code), calls served from the cache, and the actual NVIDIA GPU power read every second with `nvidia-smi`.
- **Estimated**, with assumptions shown in the report and set in `config.toml` under `[footprint]`:
  - rest of the machine: 35 W for the duration of the audit;
  - one call to a remote model: 0.24 Wh and 0.03 g CO2e, the median Gemini prompt measured by Google (August 2025), since no figure is published for Claude; our calls are longer than the median, so this is probably an underestimate;
  - French electricity: 46.1 g CO2e/kWh (ADEME Base Empreinte, 2025 average mix).

Most findings come from rules and tools with no model call. On NodeGoat, a tools-only audit took 14 s, while the Opus audit made 105 calls for an estimated 34 Wh. A rerun with a warm cache costs a fraction of that. That is why tools run first and the model runs second, within a bounded budget. Claude Code also adds its own context to every call (about 6,000 tokens against under 1,000 for our prompt); calling Ollama directly with short prompts avoids that.

## Install

Only Python and a model backend are required. Every extra tool improves the report, but Prisme runs without it and the report says what was missing.

### Base

- Python 3.10 or later and Git. No required Python dependency: only the standard library is used (a small TOML reader stands in for `tomllib` on 3.10). If Pillow is installed (`pip install pillow`), the WebP saving of heavy images is measured instead of estimated.
- Node.js LTS, then `npm install` in this folder. This installs html-validate, ESLint and the creedengo eco-design plugin.

### Default backend: Claude Code

Install Claude Code, run `claude` once to log in, then check with `claude -p "say hello" --model opus`. Prisme calls it as `claude -p --model opus --effort high`, with no API key. Model and effort are set in `config.toml` under `[claude]`, or with `--model` and `--effort`.

### Fallback backend: Ollama with qwen3.5:4b

Used automatically if Claude stops answering, or directly with `--backend ollama`.

```
ollama pull qwen3.5:4b
python3 -m audit path/to/repo --backend ollama --max-tasks 6
```

With 8 GB of RAM, set `OLLAMA_NUM_PARALLEL=1`, `OLLAMA_CONTEXT_LENGTH=8192` and `OLLAMA_KEEP_ALIVE=30m` before starting Ollama. `ollama ps` shows whether the model runs on the GPU, the CPU or both.

### OpenAI-compatible providers: Mammouth, the team proxy, Meta Model API

Any provider with an OpenAI-compatible chat API can be used. Three are declared in `config.toml` (`[providers.*]`): Mammouth AI, the team's VPS proxy and Meta Model API (Muse Spark). Keys are never written in the config: copy `.env.example` to `.env` (ignored by git) and fill in the keys you have.

```
cp .env.example .env            # then fill in MAMMOUTH_API_KEY, META_API_KEY...
python3 -m audit path/to/repo --backend meta
python3 -m audit path/to/repo --backend pool --fallback claude,ollama
```

- `--backend pool` sends the calls to every provider that has its key, in parallel; the least busy one takes the next call. A provider that fails 3 times in a row is skipped for a minute (circuit breaker), the others carry on.
- `--fallback` is a chain: when the backend stops answering, the next one takes over and the report says so.
- Calls run in parallel up to each provider's `max_concurrency` (`--workers` overrides it), for the auditors, the verifier and the fixer.
- Structured output: `response_format` with the JSON schema first, then plain JSON mode, then plain text if the provider refuses it. The answer is validated against the schema in every case.

The provider client, the pool and the circuit breaker are adapted from HoussemJEGUIRIM/Hakathon-Tuto-One-Point (MIT), rewritten with the standard library only.

### Security tools (recommended)

- **gitleaks** (secrets, including git history): from https://github.com/gitleaks/gitleaks/releases, binary copied to `bin/` or on the PATH.
- **osv-scanner** (vulnerable dependencies): from https://github.com/google/osv-scanner/releases, copied to `bin/`. Download the vulnerability database ahead of time so the audit does not depend on the network:
  ```
  bin/osv-scanner scan source -r --offline-vulnerabilities --download-offline-databases path/to/repo
  ```
  osv-scanner reads lock files, not a bare `package.json`. When a `package.json` has no lock file next to it, Prisme copies it alone into a temporary folder and runs `npm install --package-lock-only --ignore-scripts` there: npm reads the public registry, installs nothing and runs no script, and the audited repo's `.npmrc` is not used. osv-scanner then checks the generated lock file, and the findings point to the repo's `package.json` (transitive dependencies on line 1, with the direct dependency that brings them in). Turn it off with `npm_lock = false` under `[tools]`.
- **semgrep**: `pipx install semgrep`. Only the local rules in `audit/rules/semgrep.yml` are used.

Check: `python3 -m audit path/to/repo --backend none` lists the tools it found and finishes in seconds.

## Usage

```
python3 -m audit <folder or git URL> [options]

  --backend claude               backend for the model agents (default: claude, see config.toml):
                                 claude, ollama, none, pool, or a provider (mammouth, proxy, meta)
  --model opus                   model (opus, sonnet, haiku for Claude; qwen3.5:4b for Ollama)
  --effort high                  Claude reasoning effort: low, medium, high, xhigh, max
  --fallback claude,ollama       fallback chain if the backend stops answering (default: ollama; none = off)
  --workers 4                    model calls in parallel (default: what the provider allows)
  --axes security,green          axes to audit (default: all 3)
  --max-tasks 40                 maximum number of auditor calls
  --budget 45                    time budget for the auditors, in minutes
  --deadline 16:30               local time by which the report must be final
  --report-every 5               rewrite the partial report every N minutes (0 = off)
  --no-explorer / --no-verify / --no-fix
  --name my-repo                 report folder name
```

A git URL is cloned into `targets/` (not versioned). Output:

- `reports/<repo>/REPORT.md`: the report to read. Line links point to GitHub when the target comes from there.
- `reports/<repo>/AUDIT.html`: the same report as an accessible HTML page.
- `reports/<repo>/patches/`: one `.diff` per suggested fix, to apply with `git apply`. Each one is computed on the original file, so two fixes on the same lines do not apply one after the other: `proven.diff` (proven patches) and `all.diff` (every patch that parses and passed the checks) combine them in one `git apply`, and a patch that changes the same lines as a more important one is left out, with a note.
- `reports/<repo>/statements/`: drafts of the accessibility (RGAA) and eco-design (RGESN) statements.
- `reports/<repo>/findings.json` and `findings.sarif`: the same findings for machines. The SARIF file can be uploaded to GitHub code scanning.
- `reports/README.md`: one table with every audited repo.
- `reports/.history/<repo>/<date>/`: a copy of each final report, so the next audit of the same repo does not erase it (not versioned). The web UI lists them.
- `runs/<repo>/<timestamp>/prompts.jsonl`: every prompt and answer of the agents.

### Deadline, partial reports and resume

- `--deadline 16:30` stops the auditors early enough to keep a few minutes for the verifier, the fixer and the report (`deadline_reserve_minutes`). Model findings that could not get a second opinion in time go to "To be confirmed".
- While the auditors run, `REPORT.md` is rewritten every 5 minutes with a "Partial report" banner, so there is always something to read.
- Ctrl+C writes the partial report and exits with code 130. Running the same command again resumes: answers already received come from the cache in `.cache/llm/`, so only the remaining chunks call the model.

All settings (model, chunk size, budgets, exclusions) are in `config.toml`.

An OpenCode setup with the same audit (one main agent that runs `python3 -m audit` and three read-only subagents, one per axis) is in [.opencode/](../.opencode/README.md).

## Tests

```
python3 -m pip install -r requirements-dev.txt
python3 -m pytest
```

The tests run in a few seconds with no model and no network. They use two small sites in `tests/fixtures/`: `site` has one planted problem per rule, `clean` is the same site fixed, where no rule may fire. The LLM layer is tested against a local fake OpenAI-compatible server (structured output fallback, circuit breaker, pool, fallback chain). The rules on invisible characters build their test files on the fly, so that no file with bidi characters is committed. The fixture's `package.json` is stored as `package.fixture.json` so that GitHub does not flag its deliberately outdated versions.

GitHub Actions (`.github/workflows/ci.yml`) runs pyflakes, the tests on Python 3.10 and 3.12, a tools-only audit of the fixture site whose summary appears on the run page, and the build of the two web UI images.

## Layout

```
audit/                 the agent
  __main__.py          orchestrator (6 steps)
  inventory.py         repo inventory
  references.py        rule catalogue: title, severity, references, fix
  rules/               deterministic rules (a11y, security, green, EcoIndex, CSS cascade, HTML, nginx,
                       Express, routes called by the pages, Dockerfile and GitHub Actions, semgrep.yml)
  tools_ext.py         gitleaks, osv-scanner, semgrep, html-validate, creedengo
  llm/                 backends: Claude Code, Ollama, OpenAI-compatible providers, pool, fallback chain
                       (cache, log, JSON validation, retries, circuit breaker)
  agents/              explorer, auditors, verifier and fixer
  context.py           multi-file context: definition index, middlewares, on-request definitions
  coverage.py          what was read, by what, and what was skipped
  zones.py             test code handling
  footprint.py         footprint of the audit (GPU samples, tokens, estimates)
  prompts.py           prompts and JSON schemas
  report.py            REPORT.md, findings.json, findings.sarif, index
  history.py           archived reports (reports/.history/), listing and deletion
  webapi.py            API for the web UI (projects, history, deletion)
  html_report.py       AUDIT.html
  statements.py        accessibility and eco-design statement drafts
  proof.py             patches as diffs, re-checked on a copy of the repo
  contracts.py         what a patch must keep working (callers, form values, URLs, template values)
  approval.py          changes that need a person's approval (dependencies, secrets, configuration)
  threat.py            threat model and severity adjustments
  priorities.py        Top 10 and Top 3 per axis
  good_practices.py    what the project already does well
  templates.py         server-side templates assembled into pages (EJS, Jinja, Handlebars, PHP)
  data/                offline table of vulnerable versions, RGAA criteria
reports/  runs/        generated reports and prompt logs
frontend/              web UI: React app, nginx config, Dockerfiles, VPS config (see frontend/README.md)
docker-compose.yml     web UI and its API
tests/                 pytest suite and fixture sites
.github/workflows/     CI: pyflakes, tests, tools-only audit, web UI images
.opencode/             OpenCode mode
config.toml            settings (.env for provider keys, see .env.example)
```

## Known limits

- The built-in rules read HTML, CSS, JS/TS and Python with lenient regular expressions, not full parsers. Other languages are covered by the external tools and the model only.
- Contrast: the background comes from the same rule, or from the nearest ancestor with a background in the repo's HTML pages (static cascade, simple selectors only). When nothing declares a background (element, ancestors, html, body), the browser's white is assumed, with medium confidence and the reason in the finding, unless an ancestor has a class that usually sets a background in a CSS framework the repo does not contain (`bg-dark`...). Text over an image, a gradient or a positioned block is skipped rather than guessed.
- The multi-file context is regex-based (JS/TS and Python). A name defined in several places is not attached, to avoid attaching the wrong one.
- Green IT size savings are rough estimates, except for images when Pillow is installed (WebP at quality 80, measured).
- Dockerfiles and workflows are read line by line, not with a YAML or Dockerfile parser.
- The model can be wrong. Each finding states its source and confidence, and doubtful ones go to "To be confirmed" instead of being asserted.

## References and licences

- RGAA 4.1.2 (DINUM, Licence Ouverte 2.0) and WCAG 2.2 (W3C). The criterion titles in `audit/data/rgaa_criteria.json` come from the official `criteres.json` (DISIC/RGAA), Licence Ouverte 2.0.
- OWASP Top 10:2025, OWASP Cheat Sheet Series (CC BY-SA 4.0, linked, not copied) and CWE (MITRE).
- EcoIndex, GreenIT.fr / CNUMR (https://www.ecoindex.fr): formula and quantiles taken unchanged from cnumr/ecoindex_python (CC BY-NC-ND).
- RWEB, 115 web eco-design best practices, Collectif Conception Numérique Responsable (https://collectif.greenit.fr), CC BY-NC-ND 4.0. Only sheet numbers are cited.
- RGESN 2024 (ARCEP, ARCOM, DINUM, ADEME).
- The offline table of vulnerable versions (`audit/data/vulnerable_versions.json`) is adapted from HoussemJEGUIRIM/Hakathon-Tuto-One-Point (MIT).
- Pillow (MIT-CMU licence), optional, is imported only to measure the WebP saving.
- Web UI: React, React DOM and React Router (MIT), built with Vite (MIT), served by nginx (BSD-2-Clause). Its layout is inspired by SonarQube's project dashboard; no SonarQube code or asset is used.
- External tools are called as is and not redistributed: gitleaks (MIT), osv-scanner (Apache 2.0), semgrep CE (LGPL 2.1), html-validate (MIT), ESLint (MIT), creedengo (GPL 3.0).
