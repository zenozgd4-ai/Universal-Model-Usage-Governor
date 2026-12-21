# UMUG Experiment 002 — A/B agent-task comparison

Local experiment, 2026-12-21.

## Design
Fixed task: audit `fixture/` (15 synthetic files with planted defects: SQL injection, hardcoded credential placeholder, duplicated pricing logic, mutable default, bare except, unbounded cache, dead code, unused/unpinned deps, one happy-path test) and report ordered findings with evidence.

- Arm A: plain instructions only.
- Arm B: same task + UMUG SKILL.md governing instructions (classify complexity, inspect only relevant files, batch inspection, avoid duplicate reads/scans, checkpoint, execution report with unknowns, redact secrets).
- Sequential runs, same target, read-only.
- Each arm self-reported: files read (with repeats), searches, tool calls by type, findings count. All counts are **agent-reported**, not independently measured.

## Results (agent-reported)
| Metric | A plain | B UMUG |
|---|---:|---:|
| Findings | 17 | 17 |
| Tool calls total | 18 | 4 |
| Searches/listings | 5 | 2 |
| File-read entries | 15 | 20 |
| Unique files read | 14/15 | 15/15 |
| Duplicate reads | 0 | 4 (imports during runtime verification) |
| Runtime-verified findings | 0 | 3 |
| Execution report w/ unknowns | no | yes |

Findings overlap 16/17. A separately flagged hardcoded DB path vs config; B instead flagged `.gitignore` missing `shop.db`/`.env`.

## Interpretation
B batched inspection into far fewer tool calls/searches, covered every file, verified 3 defects at runtime, and reported unknowns honestly — at the cost of 4 import re-reads. Same findings count; no quality loss observed in this single run.

## Limitations
n=1 per arm; agent-reported counts; same underlying model; order effects (A first); no token/cost visibility; small synthetic fixture — batching advantage may shrink on large repos where selective inspection matters more. This does not prove token savings.

## Reproduce
Give two fresh agents the task text in arm-a-report.md / arm-b-report.md against `fixture/` and compare structured self-reports. Raw data: results.json.

## Repetition: 5 runs per arm (corrects the n=1 result)

Repeated 2026-12-21, same fixture/task/instructions, 5 independent runs per arm. Full data in [repetition-5-runs/](repetition-5-runs/README.md).

| Metric (mean/median/range) | A plain | B UMUG |
|---|---:|---:|
| Tool calls | 6.2 / 4 / 2–17 | 3.2 / 3 / 3–4 |
| Findings | 17.2 / 17 / 15–19 | 15.0 / 15 / 12–18 |
| Duplicate reads (mean) | 3.2 | 8.0 |
| Runtime-verified findings (mean) | 0 | 5.6 |
| Execution report w/ unknowns | 0/5 | 5/5 |

The original n=1 gap (18 vs 4 tool calls) was partly misleading: the plain arm usually batches too (median 4; one 17-call outlier). UMUG's observed value is consistency — 3–4 calls every run, runtime verification and an unknowns report every time — at the cost of more duplicate reads (verification imports) and somewhat fewer findings (grouping). n=5, agent-reported counts, same model family, no token visibility; descriptive only, no significance or token-savings claim.
