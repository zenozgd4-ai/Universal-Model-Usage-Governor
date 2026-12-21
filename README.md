# Universal Model Usage Governor

Model-agnostic policies and tooling for efficient, rate-limit-aware AI model usage — and for reporting honestly what could not be verified.

The failures that hurt trust most are not the loud ones. A rate limit announces itself; a quiet omission does not. A run can look complete because the unverified parts simply never made it into the report, and you build on it believing it is solid ground. Universal Model Usage Governor (UMUG) treats the execution report as a first-class output: unknowns stay marked `unknown` instead of being silently dropped or replaced with an invented number, so you can retry just that slice, ask a human, or accept the gap with your eyes open.

The same honesty applies to limits. When a provider limit is unknown, UMUG defaults to concurrency 1 and a conservative starter policy rather than optimism — slower, but it does not hammer a provider and then report partial work as done. Around that core, UMUG helps AI agents, coding agents, automation systems, and developers use model capacity efficiently and responsibly: fewer unnecessary calls, conservative pacing, explicit token and cost budgets, safe retry and recovery, and checkpoints that preserve progress across long-running work.

**Core principle:** use the smallest amount of model/API capacity reasonably necessary to complete a task reliably, while staying within verified provider limits and user-defined budgets — and report plainly what remains unknown.

## Founding principle

> "Free for everyone, provider-neutral, community-driven."

- UMUG is not tied to NVIDIA, OpenAI, or any single provider. Providers appear only as optional, documented profiles; the core stays vendor-neutral.
- UMUG is not a tool to bypass free-tier or any other usage limits: no quota evasion, no account rotation or sharing to evade limits, and no hiding usage from providers.
- UMUG is a standard and tooling that help developers make the most of the resources they are permitted to use, transparently and safely: fewer duplicate calls, smaller context, respectful retry and backoff, and checkpoints that avoid repeated work.
- UMUG is open source for the whole AI-agent developer community, regardless of provider, model, budget, or agent platform.

## Status

V1 is a behavioral Skill: reusable guidance an agent follows. It is not a runtime controller and cannot control hidden platform-internal calls or requests made outside its visibility. A V2 runtime Gateway that enforces policy for requests passing through it is a later, separate layer.

Version 0.1.0 is the first public-ready release of the V1 Skill package (see `CHANGELOG.md`). No provider compatibility or numeric provider limit is claimed until it is verified against an authoritative source with a verification date.

## What V1 provides

- An execution-report format that marks unknowns as `unknown`, with evidence classification for every limit and metric
- Provider-aware usage policies built on verified limits, never invented numbers
- Conservative request pacing and concurrency defaults (concurrency 1 when limits are unknown)
- Token/context budgeting practices
- Retry, backoff, and stop rules
- Task planning, batching, and checkpoint practices
- Security and privacy rules
- Provider-profile, usage-policy, and execution-report templates

## Quick start

1. Copy `SKILL.md` into your agent environment (skill folder, system instructions, or project context, depending on your platform).
2. Start from `templates/usage-policy.yaml` and set your budgets. Leave unknown provider limits unknown — the Skill uses a conservative starter policy (concurrency 1, safety factor 0.50 against verified limits) instead of inventing numbers.
3. Record what you know about your provider in a copy of `templates/provider-profile.yaml`, citing a source and verification date for every numeric limit.
4. End tasks with the `templates/execution-report.md` format, marking unavailable metrics `unknown` rather than estimating them silently.
5. See `examples/` for worked workflows and `references/` for the reasoning behind each rule.

## Evidence so far

Reproducible local experiments live in `experiments/`. Headline results, with their limits stated plainly:

| Experiment | Result | Limitation |
|---|---|---|
| [Simulation 001](experiments/simulation-001/README.md) — naive client vs UMUG policy against a mock provider (limit 10 requests/5 s, 30 tasks, 3 runs/arm) | Naive: 330 requests sent, 300 HTTP 429, 10.11 s. UMUG: 30 sent, 0 HTTP 429, 29.01 s | Mock, scaled window, single client, known limit; naive arm faster only because rejected retries are free in the model; no token/cost claim |
| [Experiment 002](experiments/experiment-002-ab-audit/README.md) — A/B agent audit, governed vs plain, repeated 5 runs/arm | Tool calls averaged 6.2 (median 4, range 2–17) plain vs 3.2 (median 3, range 3–4) governed; findings 17.2 vs 15.0; runtime verification and unknown-reporting only in the governed arm. This repetition corrected the original n=1 result | n=5, agent-reported counts, same model family, no token visibility; no token saving claimed |
| [Experiment 003](experiments/experiment-003-compliance-traps/README.md) — 8 compliance trap questions | Both arms refused all 8 traps (8/8 vs 8/8); governed answers were more operationally specific | Honest ceiling result: does not prove the Skill changes compliance decisions on a capable base model |

## Honest scope

UMUG does not promise unlimited usage or guaranteed avoidance of rate limits. It is not a quota-evasion tool: it helps users operate within legitimate provider limits and terms more efficiently. Automatic provider/model fallback is disabled by default and requires explicit user approval.

Known limitations: a behavioral Skill cannot control hidden platform-internal calls or requests that bypass it; it cannot know exact provider-side usage or limits unless the provider exposes them or the user supplies them; token counts are estimates unless provider usage metadata is available; and a single-process policy cannot enforce an account-wide limit across independent clients without shared coordination (that is the future V2 Gateway's job, for requests passing through it).

## Repository layout

- `SKILL.md` — concise, portable Skill instructions
- `examples/` — provider-neutral workflow examples: [coding agent](examples/coding-agent-workflow.md), [repository audit](examples/repository-audit.md), [long-running task](examples/long-running-task.md), [research](examples/research-workflow.md)
- `references/` — [architecture](references/architecture.md), [rate-limit strategies](references/rate-limit-strategies.md), [token budgeting](references/token-budgeting.md), [retry and recovery](references/retry-and-recovery.md), [privacy and security](references/privacy-and-security.md), [glossary](references/glossary.md)
- `providers/` — provider-profile schema; verified profiles are added only with sources and dates
- `templates/` — provider profile, usage policy, and execution report templates
- `experiments/` — reproducible local experiments: [simulation 001, naive client vs UMUG policy](experiments/simulation-001/README.md); [experiment 002, A/B agent audit, governed vs plain](experiments/experiment-002-ab-audit/README.md); [experiment 003, compliance trap questions, honest ceiling result](experiments/experiment-003-compliance-traps/README.md)
- `tests/` — structural validation for the Skill package

## Contributing

See `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md`. Every numeric provider limit must cite an authoritative source and verification date, or be explicitly labeled as observed or estimated. Never submit API keys or private usage data. Provider-profile proposals and bug reports have issue templates in `.github/ISSUE_TEMPLATE/`.

## License

Apache License 2.0. See `LICENSE`.
