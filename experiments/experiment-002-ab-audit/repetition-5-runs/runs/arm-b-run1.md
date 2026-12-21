# Arm B run 1 — UMUG

Findings (18, 9 runtime-verified): SQL injection (verified UNION); hardcoded secrets; DEBUG=True; connections never closed; average_price ZeroDivisionError; mutable default; no money validation; float money; bare except; unbounded cache; SELECT */unbounded; startup assumes db/table; duplicated pricing; dead code; unpinned/unused deps; .gitignore gaps; quadratic report; minimal tests. Execution report with unknowns.

## Self-report (agent-reported)
- tool_calls_total: 3
- tool_calls_by_type: muse.exec 3
- searches_listings: 1
- file_read_entries: 23
- unique_files_read: 15 / 15
- duplicate_reads: 7
- findings_count: 18
- runtime_verified_findings: 9
- execution_report: yes
