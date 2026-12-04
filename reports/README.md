# Audit reports

Grade per axis (A = very good to E = critical) and number of findings kept. Full report in each REPORT.md; machine-readable output in findings.json and findings.sarif; agent prompts and answers in runs/.

| Repo | Commit | Backend | Accessibility | Security | Green IT | Critical | To confirm | Audit footprint | Date |
|---|---|---|:---:|:---:|:---:|---:|---:|---|---|
| [audit-01-vitrine](audit-01-vitrine/REPORT.md) | a56095f | claude:opus | D (39) | E (23) | D (32) | 9 | 9 | 27.79 Wh, 2.95 g | 2026-12-04 10:28 |
| [prisme-self](prisme-self/REPORT.md) | 3d3f46f | claude:opus -> ollama:qwen3.5:4b | E (43) | E (68) | D (52) | 18 | 10 | 29.08 Wh, 2.46 g | 2026-12-04 12:40 |
| [vitrine-qwen](vitrine-qwen/REPORT.md) | a56095f | ollama:qwen3.5:4b | D (46) | E (35) | C (23) | 8 | 7 | 13.53 Wh, 0.62 g | 2026-12-04 12:56 |
| [vitrine-v13](vitrine-v13/REPORT.md) | a56095f | claude:opus | D (40) | E (36) | D (37) | 11 | 9 | 27.02 Wh, 2.80 g | 2026-12-04 12:28 |
