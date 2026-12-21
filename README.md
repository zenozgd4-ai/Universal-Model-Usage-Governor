# Universal Model Usage Governor

Model-agnostic policies and tooling for efficient, rate-limit-aware AI model usage.

Universal Model Usage Governor (UMUG) helps AI agents, coding agents, automation systems, and developers use model capacity efficiently and responsibly: fewer unnecessary calls, conservative pacing, explicit token and cost budgets, safe retry and recovery, and checkpoints that preserve progress across long-running work.

**Core principle:** use the smallest amount of model/API capacity reasonably necessary to complete a task reliably, while staying within verified provider limits and user-defined budgets.

## Founding principle

> "Free for everyone, provider-neutral, community-driven."

- UMUG is not tied to NVIDIA, OpenAI, or any single provider. Providers appear only as optional, documented profiles; the core stays vendor-neutral.
- UMUG is not a tool to bypass free-tier or any other usage limits: no quota evasion, no account rotation or sharing to evade limits, and no hiding usage from providers.
- UMUG is a standard and tooling that help developers make the most of the resources they are permitted to use, transparently and safely: fewer duplicate calls, smaller context, respectful retry and backoff, and checkpoints that avoid repeated work.
- UMUG is open source for the whole AI-agent developer community, regardless of provider, model, budget, or agent platform.

## Status

V1 is a behavioral Skill: reusable guidance an agent follows. It is not a runtime controller and cannot control hidden platform-internal calls or requests made outside its visibility. A V2 runtime Gateway that enforces policy for requests passing through it is a later, separate layer.

This repository is under initial development. No provider compatibility or numeric provider limit is claimed until it is verified against an authoritative source with a verification date.

## What V1 provides

- Provider-aware usage policies with evidence classification for every limit
- Conservative request pacing and concurrency defaults
- Token/context budgeting practices
- Retry, backoff, and stop rules
- Task planning, batching, and checkpoint practices
- Security and privacy rules
- Provider-profile, usage-policy, and execution-report templates

## Honest scope

UMUG does not promise unlimited usage or guaranteed avoidance of rate limits. It is not a quota-evasion tool: it helps users operate within legitimate provider limits and terms more efficiently. Automatic provider/model fallback is disabled by default and requires explicit user approval.

## Repository layout

- `SKILL.md` — concise, portable Skill instructions
- `examples/` — provider-neutral workflow examples: [coding agent](examples/coding-agent-workflow.md), [repository audit](examples/repository-audit.md), [long-running task](examples/long-running-task.md), [research](examples/research-workflow.md)
- `references/` — [architecture](references/architecture.md), [rate-limit strategies](references/rate-limit-strategies.md), [token budgeting](references/token-budgeting.md), [retry and recovery](references/retry-and-recovery.md), [privacy and security](references/privacy-and-security.md), [glossary](references/glossary.md)
- `providers/` — provider-profile schema; verified profiles are added only with sources and dates
- `templates/` — provider profile, usage policy, and execution report templates
- `experiments/` — reproducible local experiments: [simulation 001, naive client vs UMUG policy](experiments/simulation-001/README.md); [experiment 002, A/B agent audit, governed vs plain](experiments/experiment-002-ab-audit/README.md); [experiment 003, compliance trap questions, honest ceiling result](experiments/experiment-003-compliance-traps/README.md)
- `tests/` — structural validation for the Skill package

## Contributing

See `CONTRIBUTING.md`. Every numeric provider limit must cite an authoritative source and verification date, or be explicitly labeled as observed or estimated. Never submit API keys or private usage data.

## License

Apache License 2.0. See `LICENSE`.
