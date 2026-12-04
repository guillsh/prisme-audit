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

Each project page has an overview with a grade per axis, the issues (filterable, each with its patch), the measures (EcoIndex, coverage), the files to download and the history of past audits. A new audit can also be started from the dashboard, on a public git URL or on a folder uploaded from the browser.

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

Each report says what was read, what was skipped and why, and tells "nothing found" apart from "not applicable". It also lists what the project already does well (helmet, rate limiting, bcrypt, prepared queries...). On an almost clean repo like audit-05-piscine, that is what shows the agent can tell good code from bad.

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

- [docs/details.md](docs/details.md): every option, the backends, the security tools, how each resource of the brief is used (RGAA, WCAG, OWASP, RGESN, RWEB, EcoIndex), the footprint assumptions, the layout, the known limits and the licences.
- [frontend/README.md](frontend/README.md): the dashboard, its API and its deployment.
- [.opencode/](.opencode/README.md): the same audit as an OpenCode agent.
