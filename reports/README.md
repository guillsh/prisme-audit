# Audit reports

Grade per axis (A = very good to E = critical) and number of findings kept. Full report in each REPORT.md; machine-readable output in findings.json and findings.sarif; agent prompts and answers in runs/.

| Repo | Commit | Backend | Accessibility | Security | Green IT | Critical | To confirm | Audit footprint | Date |
|---|---|---|:---:|:---:|:---:|---:|---:|---|---|
| [audit-05-piscine](audit-05-piscine/REPORT.md) | 27b258a | claude:opus | A (2) | C (10) | A (6) | 1 | 3 | 7.81 Wh, 0.68 g | 2026-12-04 15:41 |
| [audit-05-piscine-opus](audit-05-piscine-opus/REPORT.md) | 27b258a | claude:opus | A (4) | D (12) | A (6) | 2 | 2 | 23.92 Wh, 2.05 g | 2026-12-04 13:47 |
| [audit-05-piscine-qwen](audit-05-piscine-qwen/REPORT.md) | 27b258a | ollama:qwen3.5:4b | B (5) | D (10) | A (6) | 2 | 5 | 14.56 Wh, 0.67 g | 2026-12-04 13:56 |
| [audit-finale](audit-finale/REPORT.md) | b2d17d7 | claude:opus | D (15) | E (42) | C (20) | 11 | 5 | 4.40 Wh, 0.39 g | 2026-12-04 15:41 |
| [audit-finale-opus](audit-finale-opus/REPORT.md) | b2d17d7 | claude:opus | D (15) | E (36) | C (20) | 12 | 3 | 22.84 Wh, 1.85 g | 2026-12-04 13:47 |
| [audit-finale-qwen](audit-finale-qwen/REPORT.md) | b2d17d7 | ollama:qwen3.5:4b | D (14) | E (32) | C (19) | 9 | 1 | 12.21 Wh, 0.56 g | 2026-12-04 13:47 |
