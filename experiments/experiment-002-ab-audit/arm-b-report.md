# Arm B — UMUG-governed audit

Task: same audit + UMUG SKILL.md governing instructions. Classification: low-medium complexity, staged inventory -> batched read -> batched runtime verification. Read-only (PYTHONDONTWRITEBYTECODE=1).

## Findings (17, ordered by severity)
1. SQL injection src/users.py:6.
2. Hardcoded credential src/config.py:1 (redacted; real vs placeholder unverified).
3. DEBUG=True src/config.py:2.
4. Run path fails fresh: no schema/db; relative shop.db path.
5. DB connections never closed.
6. average_price([]) ZeroDivisionError — runtime-verified.
7. No pricing validation, negative totals — runtime-verified apply_discount(100,150)=-50, total_price([10],[20])=-10; float money.
8. Bare except masks errors — runtime-verified parse_int('1.5')=0, parse_int(None)=0.
9. Mutable default discounts=[] (latent).
10. Unbounded never-invalidated cache, thread race.
11. Unbounded SELECT * fetchall.
12. Duplicated pricing logic pricing_v2.py.
13. Dead/unused modules and unused_helper.
14. Unpinned flask; unused requests/flask deps.
15. Report string building doesn't scale; TODO pagination.
16. Near-zero test coverage (1 happy path).
17. .gitignore misses shop.db/.env — accidental commit risk.

## Execution report (UMUG)
Provider/model/limits unknown, no numbers invented. Conservative starter policy, concurrency 1, staged checkpoints. Requests/tokens unknown, retries 0, no fallback/subagents. Duplicate work avoided: inventoried once, all 15 files once in batched pass, one batched runtime verification, no grep rescans. Secrets redacted. Limitations stated.

## Self-report (agent-reported)
- files_read: 20 entries (directory listing + all 15 files + 4 re-reads via import in runtime verification: __init__, orders, pricing, utils)
- searches_run: 2 (directory listing; find|wc inventory)
- tool_calls_by_type: muse.read 1, muse.exec 3 (total 4)
- findings_count: 17
