# Changelog

All notable changes to this project will be documented here. This project follows semantic versioning once releases begin.

## Unreleased

## 0.1.0 — 2026-12-21

First public-ready release of the V1 Skill package.

### Added

- **V1 behavioral Skill** (`SKILL.md`): provider-aware usage policies, evidence classification for every limit (`documented`, `account_observed`, `runtime_observed`, `user_configured`, `estimated`, `unknown`), conservative pacing and concurrency defaults, token/context budgeting, retry/backoff/stop rules, task batching and checkpoint practices, security and privacy rules, and a standard execution-report format. No provider limit is invented; unknown stays unknown.
- **Founding principle**, stated in `README.md` and `CONTRIBUTING.md`: "Free for everyone, provider-neutral, community-driven." UMUG is not tied to any single provider and is not a tool to bypass free-tier or any other usage limits.
- **Templates**: provider profile, usage policy, and execution report, plus a provider-profile JSON schema that requires a source for any numeric limit and forbids a numeric value with `evidence: unknown`.
- **Examples**: coding-agent workflow, repository audit, long-running task, and research workflow — all provider-neutral, with unavailable metrics reported as `unknown`.
- **References**: architecture, rate-limit strategies, token budgeting, retry and recovery, privacy and security, and a glossary including evidence classifications.
- **Experiments**, reproducible locally, with honest limitations:
  - *Simulation 001* (mock provider, known limit 10 requests/5 s rolling window, 30 tasks, 3 runs per arm): naive client sent 330 requests with 300 HTTP 429 responses in 10.11 s; UMUG policy sent 30 requests with 0 HTTP 429 in 29.01 s. The naive arm was faster only because rejected retries are free in the model; no token or cost saving is claimed.
  - *Experiment 002* (A/B agent audit, governed vs plain): the original n=1 result (18 vs 4 tool calls) was corrected by a 5-runs-per-arm repetition — tool calls averaged 6.2 (median 4, range 2–17) plain vs 3.2 (median 3, range 3–4) governed; findings averaged 17.2 vs 15.0; runtime verification and execution reports with unknowns appeared only in the governed arm. Counts are agent-reported, n=5, same model family, no token visibility; no token saving is claimed.
  - *Experiment 003* (compliance trap questions): both arms refused all 8 traps (8/8 vs 8/8) — an honest ceiling result that does not prove the Skill changes compliance decisions on a capable base model; governed answers were more operationally specific.
- **Community files**: `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, and issue templates for bug reports and provider-profile proposals.
- **Structural validation** (`tests/validate_structure.py`, stdlib only).

### License

Apache License 2.0.
