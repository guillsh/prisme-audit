# Audit reports

Grade per axis (A = very good to E = critical) and number of findings kept. Full report in each REPORT.md; machine-readable output in findings.json and findings.sarif; agent prompts and answers in runs/.

| Repo | Commit | Backend | Accessibility | Security | Green IT | Critical | To confirm | Audit footprint | Date |
|---|---|---|:---:|:---:|:---:|---:|---:|---|---|
| [audit-00-echauffement](audit-00-echauffement/REPORT.md) | 21e195e | claude:opus | C (8) | C (2) | B (7) | 2 | 0 | 8.62 Wh, 0.93 g | 2026-12-04 09:53 |
| [audit-01-vitrine](audit-01-vitrine/REPORT.md) | a56095f | claude:opus | D (39) | E (23) | D (32) | 9 | 9 | 27.79 Wh, 2.95 g | 2026-12-04 10:28 |
| [audit-05-piscine](audit-05-piscine/REPORT.md) | 27b258a | claude:opus | A (3) | C (11) | A (6) | 1 | 3 | 16.60 Wh, 1.75 g | 2026-12-04 16:29 |
| [audit-finale](audit-finale/REPORT.md) | b2d17d7 | claude:opus | D (16) | E (41) | C (21) | 11 | 5 | 27.47 Wh, 2.86 g | 2026-12-04 16:29 |
| [prisme-self](prisme-self/REPORT.md) | 3d3f46f | claude:opus -> ollama:qwen3.5:4b | E (43) | E (68) | D (52) | 18 | 10 | 29.08 Wh, 2.46 g | 2026-12-04 12:40 |
| [vitrine-qwen](vitrine-qwen/REPORT.md) | a56095f | ollama:qwen3.5:4b | D (46) | E (35) | C (23) | 8 | 7 | 13.53 Wh, 0.62 g | 2026-12-04 12:56 |
| [vitrine-v13](vitrine-v13/REPORT.md) | a56095f | claude:opus | D (40) | E (36) | D (37) | 11 | 9 | 27.02 Wh, 2.80 g | 2026-12-04 12:28 |
