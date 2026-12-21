# UMUG Experiment 002 — repetition (5 runs/arm)

Local, 2026-12-21. Same fixture/task as experiment 002. Arm A plain, Arm B UMUG-governed. 5 sequential isolated runs per arm, identical instructions per arm. Counts agent-reported.

| Metric (mean / median / range) | A plain | B UMUG |
|---|---:|---:|
| Tool calls | 6.2 / 4 / 2–17 | 3.2 / 3 / 3–4 |
| Searches/listings | 2.4 / 2 / 2–4 | 1.4 / 1 / 1–3 |
| File-read entries | 19.4 / 16 / 16–32 | 23.8 / 21 / 20–34 |
| Duplicate reads | 3.2 / 0 / 0–16 | 8.0 / 5 / 5–18 |
| Findings | 17.2 / 17 / 15–19 | 15.0 / 15 / 12–18 |
| Runtime-verified findings | 0 | 5.6 / 5 / 4–9 |
| Execution report w/ unknowns | 0/5 | 5/5 |

Original n=1 was tool calls 18 vs 4, findings 17 vs 17. Repetition shows plain arm usually batches too (median 4 calls; one 17-call outlier); UMUG arm is consistently 3–4 calls. Findings count lower in B partly due to grouping, not clearly missed planted defects; B adds runtime verification and honest unknowns, at cost of import re-reads counted as duplicates.

Limitations: n=5, agent-reported counts with inconsistent duplicate counting (wc/AST/import re-reads), same model family, order A-then-B, no token/cost visibility, descriptive only — no significance or token-savings claim.
