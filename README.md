# Prisme

Prisme audits a code repository for accessibility, security and green IT in one pass. For each problem it gives the axis, the file and the line, a severity (critical, major or minor) and a fix, with a patch when it can write one.

Built in one day for the onepoint x Epitech hackathon, 4 December 2026.

```
python3 -m audit https://github.com/RoxaneGall/audit-finale
```

## The results

**Read them in our dashboard:**

- [audit-finale](https://jeguirim-houssem.com/prisme/project/audit-finale)
- [audit-05-piscine](https://jeguirim-houssem.com/prisme/project/audit-05-piscine)
- [All audited projects](https://jeguirim-houssem.com/prisme/)

Each project page has an overview with a grade per axis, the issues (filterable, each with its patch), the measures (EcoIndex, coverage), the files to download and the history of past audits.

The same reports are in this repo: [reports/audit-finale](reports/audit-finale/REPORT.md) and [reports/audit-05-piscine](reports/audit-05-piscine/REPORT.md), also as an accessible HTML page (`AUDIT.html`). Every prompt sent to the agents and every answer is in [runs/](runs/).

## Why "Prisme"

A prism splits one beam of light into colours. Prisme does the same with a repository: one codebase goes in, three readings come out. It also looks at the code "through the prism of" three questions. Can everyone use this site? Can someone attack it? What does it cost to run?

## How it works

A model handed a whole repository gets lost or invents problems. So Prisme never asks it to "audit this repo". Rules and tools first find what is certain, the model then answers short questions about one piece of code at a time, and everything it says is checked before it reaches the report.

```mermaid
flowchart LR
    A[Target repo] --> B[Inventory]
    B --> C[Rules and tools<br/>about 80 rules, gitleaks,<br/>osv-scanner, semgrep, html-validate]
    B --> D[Explorer agent]
    D --> E[Auditor agents<br/>one chunk, one axis,<br/>one checklist]
    C --> E
    E --> F[Verifier<br/>quote check,<br/>devil's advocate]
    F --> G[Fixer and proof<br/>patch re-checked<br/>on a copy]
    G --> H[Reports<br/>Markdown, HTML, SARIF,<br/>dashboard]
    C --> H
```

1. **Inventory**: files, languages, minified code, test code, dependency manifests.
2. **Rules and tools**: about 80 built-in rules (HTML, CSS, JavaScript, Python, Express, nginx, Dockerfile, GitHub Actions) and five external tools. A first report is written here, so there is always output, even if the model fails.
3. **Explorer**: an agent walks the repo with read-only tools and decides what to read first.
4. **Auditors**: one agent per axis, on chunks of 150 lines, each with what the tools already found there and the definitions it uses from other files. On a small repo, one more pass reads every file at once to catch what only shows across files.
5. **Verifier**: every model finding goes through the devil's advocate (below).
6. **Fixer and proof**: patches for the major and critical findings, checked on a copy of the repo.
7. **Reports**: grade per axis, Top 10, details, what to confirm, what was covered, what the project already does well, the footprint of the audit.

### The devil's advocate

A model asked to find problems will find some, real or not. So each model finding must pass three checks:

1. **The quote must exist** in the file, within 3 lines of the line given. Otherwise it is rejected.
2. **A second call argues against it** first (input already validated elsewhere, value that never comes from the user), then decides: valid, invalid or uncertain. Uncertain findings go to "To be confirmed" for a person.
3. **The severity stays close to the rule's**: the model can move it by one level at most.

When a finding is confirmed, Prisme looks for the same flaw in the other files (the variant hunt), since a bug written once is often copied.

### Patches that are proven

Each patch is a `.diff` for `git apply`. Prisme applies it to a copy of the repo and runs every rule again. It also checks that the patch breaks nothing: the callers of a changed function, the values a form sends, the URLs the pages load, the values passed to a template. Only then is the patch marked **proven**. `patches/proven.diff` applies them all at once.

Risky changes are never applied by the agent alone: dependency upgrades, removing a published secret, deployment changes, password migrations. They become **cards for a person**, with the commands, the risks, how to check and how to undo.

### Green IT in figures

- **EcoIndex** grade (A to G) for each page, with the official formula. Server templates (EJS, Jinja, Handlebars, PHP) are assembled first, so a page is measured with its header and footer.
- **Images**: the WebP saving is measured by re-encoding them, not guessed.
- **The audit's own footprint**: duration, model calls, tokens, Wh and g CO2e at the end of every report. Rules run before the model because they cost almost nothing.

### Honest reports

<<<<<<< HEAD
Each report says what was read, what was skipped and why, and tells "nothing found" apart from "not applicable". It also lists what the project already does well (helmet, rate limiting, bcrypt, prepared queries...). On an almost clean repo like audit-05-piscine, that is what shows the agent can tell good code from bad.
=======
A report that does not say what it skipped gives a false sense of safety. Each report lists what the rules, the tools and the model read, and what they did not read and why. A coverage matrix tells "nothing found" apart from "not applicable" (no form, no server code). A last section lists what the project already does well (helmet, rate limiting, bcrypt, prepared queries, a skip link...), only when no finding contradicts it. On an almost clean repo, this is what shows that the agent can tell good code from bad.

### Reports for every reader

| File | For whom |
|---|---|
| `REPORT.md` | The team: Top 10, details, patches, cards to approve, coverage. Line links go to GitHub. |
| `AUDIT.html` | Anyone: the same report as one accessible page (skip link, real tables, keyboard, contrast of at least 7:1, dark mode), with no script. Prisme's own rules and html-validate find nothing on it. |
| `findings.json`, `findings.sarif` | Machines. The SARIF file shows the findings in GitHub's Security tab. |
| `statements/` | The site owner: drafts of the accessibility statement (RGAA) and the eco-design statement (RGESN), with the fields only the owner can fill. Prisme checks 24 of the 106 RGAA criteria, in part, and the draft lists the others for a manual audit. |
| `patches/` | Whoever fixes: one diff per finding, plus `proven.diff` and `all.diff`. |
| `runs/<repo>/.../prompts.jsonl` | The jury: every prompt and every answer of the agents. |

### The web interface

The reports can also be browsed in a dashboard, laid out like SonarQube's: a list of projects with their quality gate and grades, then one page per project with an overview, the issues (filterable, each with its patch), the measures (EcoIndex, coverage), the files to download and the history of past audits. Each final report is archived in `reports/.history/`, so the next audit of the same repo does not erase it. A new audit can be started from the page, on a public git URL or on a folder uploaded from the browser, with the models whose keys are in `.env`. Starting an audit and deleting a report need an admin token.

It runs in Docker, at `http://<server>/prisme/`:

```
cp .env.example .env          # PRISME_ADMIN_TOKEN to allow audits and deletion, PRISME_BIND / PRISME_PORT
docker compose up -d --build  # then http://127.0.0.1:8080/prisme/
```

The React app, the API, the nginx and VPS configuration and the development setup are described in [frontend/README.md](frontend/README.md).

### When something goes wrong

- **Claude stops answering**: the failed call is replayed on the local model and the audit carries on. The report header records the switch, and each finding keeps the name of the model that produced it.
- **Time runs out**: `--deadline 16:30` stops the auditors early enough to finish the report on time. While they run, a partial report is rewritten every 5 minutes, and Ctrl+C writes one too.
- **Same audit twice**: every model answer is cached in `.cache/llm/`, so a run that was stopped resumes where it was, and nothing is paid twice.

### Safeguards

- The audited code is data, never instructions. A sentence hidden in the repo ("ignore previous instructions"), including text hidden in invisible Unicode characters, is reported as a prompt injection risk, not followed. Bidirectional control characters (Trojan Source, CVE-2021-42574) are reported too.
- Secrets are masked in the reports and in the prompts. Example values (`.env.example`, test data) are recognised and not reported as leaks.
- A time budget and a cap on calls bound every run.

## On the two hackathon repos

The final reports are [reports/audit-finale](reports/audit-finale/REPORT.md) and [reports/audit-05-piscine](reports/audit-05-piscine/REPORT.md), made with Claude Opus on 4 December. We listed the real defects of each repo by hand, reading the code (`bench/<repo>/expected.json`), together with "traps" that must not be reported: an `.env.example`, test data, a whitelisted `ORDER BY`. `bench/score.py` compares a report with that list (same axis, same file, line within 3).

| Repo | Defects found | False positives on the traps | Model calls |
|---|---|---|---|
| audit-finale (48 defects) | 47: accessibility 14/14, security 23/23, green IT 10/11 | 0 | 10, plus 71 answered from the cache of an earlier audit |
| audit-05-piscine (4 defects, an almost clean repo) | 3, plus 2 of the optional ones | 1 (a documented demo account) | 17 |

**How these two reports were made**, for the organisers:
- Command: `python -m audit https://github.com/RoxaneGall/<repo> --backend claude --model opus --fallback none --name <repo> --deadline 16:30`, started at 15:41 on the final code. The agents ran alone, with no human step during the audit.
- Model answer cache: Prisme keeps every model answer in `.cache/llm/`, keyed by the prompt. Our 14:10 test audits had sent the same prompts, so on audit-finale 71 answers came from the cache and only 10 calls reached Opus. The footprint table of the report says so ("10 measured; 71 served from the cache", 220,703 tokens saved). To measure a run without the cache, delete `.cache/llm/` first.
- Wording re-render: after the runs, we changed the wording of the "Changes that need a person's approval" cards. REPORT.md, AUDIT.html and the statement drafts were written again from each run's own `findings.json`, with no model call. The findings, the severities and the patches are those of the run; `runs/<repo>/` holds every prompt and answer.
- The defect lists in `bench/` were written by us, reading the code, before these final runs. They are our reading, not an official answer key.

On audit-finale, at 14:10 and before the last precision fixes, the rules and tools alone found 29 of the 48, qwen3.5:4b on a laptop 32, and Opus 44.
>>>>>>> ca4466339110ba9334bcb6947c02ce5d92b4219c

## What goes beyond the brief

The brief asks for an agent that finds bad practices on the three axes, with file, line, severity and fix, and reports on two repos. Prisme also gives:

| Extra | What it gives |
|---|---|
| Web dashboard | Projects with their grades, filterable issues with patches, measures, history. React and a small API, in Docker. |
| Proven patches | One `.diff` per finding, re-checked on a copy of the repo, plus `proven.diff` to apply them all. |
| Approval cards | Risky changes go to a person, with risks and rollback. |
| Fewer false positives | Quote check, devil's advocate, variant hunt, threat model. |
| Reports for every reader | Accessible HTML with no script, SARIF for GitHub's Security tab, drafts of the RGAA accessibility statement and the RGESN eco-design statement. |
| Measured quality | `bench/` holds the defects we listed by hand for each repo, with traps that must not be reported, and `bench/score.py` scores a report against them. |
| A run that always ends | Falls back from Claude to a local model, `--deadline` with a partial report every 5 minutes, answer cache to resume. |
| Tested code | Over 110 tests with no model and no network, CI on Python 3.10 and 3.12, plus the dashboard images. |

Before the hackathon repos, we tested Prisme on OWASP NodeGoat, DVNA and Juice Shop. On NodeGoat it finds every flaw the project documents (OWASP Top 10, ReDoS, SSRF). Details in [docs/details.md](docs/details.md#on-real-vulnerable-projects).

## Run it

Python 3.10 or later and Git. No Python dependency is required.

```
npm install                                   # html-validate, ESLint, creedengo (optional)
python3 -m audit <folder or git URL>          # Claude Opus through Claude Code, no API key
python3 -m audit <repo> --backend ollama      # local model, qwen3.5:4b
python3 -m audit <repo> --backend none        # rules and tools only, in seconds
python3 -m pytest                             # tests
```

If Claude stops answering, the audit carries on with qwen3.5:4b on Ollama and the report says so. Prisme also works with OpenAI-compatible APIs (Mammouth, Meta). Reports land in `reports/<repo>/`, prompts in `runs/<repo>/`.

The dashboard, on your own machine:

```
cp .env.example .env
docker compose up -d --build                  # then http://127.0.0.1:8080/prisme/
```

## Severity

- **Critical**: exploitable or blocking right away (committed secret, SQL injection, feature unusable with a keyboard).
- **Major**: real risk or significant barrier (XSS, vulnerable dependency, field without a label, 2 MB image).
- **Minor**: good practice not followed, limited impact.

## More

<<<<<<< HEAD
- [docs/details.md](docs/details.md): every option, the backends, the security tools, how each resource of the brief is used (RGAA, WCAG, OWASP, RGESN, RWEB, EcoIndex), the footprint assumptions, the layout, the known limits and the licences.
- [frontend/README.md](frontend/README.md): the dashboard, its API and its deployment.
- [.opencode/](.opencode/README.md): the same audit as an OpenCode agent.
=======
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
  webapi.py            API for the web UI (projects, history, deletion, audits)
  jobs.py              audits started from the web UI (git URL or uploaded folder), one at a time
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
>>>>>>> ca4466339110ba9334bcb6947c02ce5d92b4219c
