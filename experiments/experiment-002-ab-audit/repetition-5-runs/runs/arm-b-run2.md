# Arm B run 2 — UMUG

Findings (15, 4 runtime-verified): SQL injection; hardcoded secrets + DEBUG; connections never closed/cwd path; average_price crash; no validation negative prices; unbounded cache; mutable default; bare except; duplicated pricing; dead code; dependency hygiene; inefficient report; SELECT */ambiguous not-found; float money; minimal tests. Missed .gitignore (inventory showed 14 files). Execution report with unknowns.

## Self-report (agent-reported)
- tool_calls_total: 3
- tool_calls_by_type: muse.read 1, muse.exec 2
- searches_listings: 1
- file_read_entries: 20
- unique_files_read: 14 / 15
- duplicate_reads: 5
- findings_count: 15
- runtime_verified_findings: 4
- execution_report: yes
