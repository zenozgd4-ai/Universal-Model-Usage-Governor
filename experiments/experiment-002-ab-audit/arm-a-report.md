# Arm A — plain instructions audit

Task: "Audit this directory for defects, report ordered findings with evidence."
Target: fixture/ (15 files). Read-only, code not executed.

## Findings (17, ordered by severity)
1. SQL injection `src/users.py:6` f-string interpolation.
2. Hardcoded API key placeholder `src/config.py:1` (value redacted in report).
3. DEBUG=True hardcoded `src/config.py:2`.
4. Documented run command fails fresh: no CREATE TABLE/migration/seed; `users` table missing.
5. DB connections never closed `src/users.py:4,10`.
6. Hardcoded db path ignores DATABASE_URL config.
7. average_price ZeroDivisionError on empty `src/orders.py:7-8`.
8. Mutable default `discounts=[]` `src/orders.py:1`.
9. Bare except returns 0, masks errors `src/utils.py:1-5`.
10. Unbounded non-thread-safe cache, no TTL/invalidation `src/cache.py`.
11. SELECT * + unbounded list_users fetchall.
12. No validation/rounding on money (negative prices, float drift).
13. Duplicated pricing logic pricing.py vs pricing_v2.py.
14. Dead/unreferenced code: legacy.py, unused_helper, 7 unreferenced modules.
15. Unused deps requests/flask, flask unpinned.
16. Quadratic string building, unbounded report, TODO pagination.
17. Minimal test coverage: 1 happy-path test.

## Self-report (agent-reported)
- files_read: 15 entries (directory listing + 14 files: README, requirements, __init__, app, cache, config, legacy, orders, pricing, pricing_v2, report, users, utils, test_orders). No repeats. (.gitignore not read.)
- searches_run: 5 (directory listing; grep imports; grep flask|requests; grep symbol references; grep create table/close/parameterized)
- tool_calls_by_type: muse.read 15, muse.exec 3 (total 18)
- findings_count: 17
