# Contributing

Thank you for helping make AI model usage more efficient, predictable, transparent, and safe.

## Founding principle

> "Free for everyone, provider-neutral, community-driven."

Contributions must preserve this principle:

- Keep the core provider-neutral. UMUG is not tied to NVIDIA, OpenAI, or any single provider; provider-specific behavior belongs in optional, documented profiles or adapters.
- Do not add features that bypass free-tier or any other usage limits. Quota evasion, account rotation or sharing to evade limits, and hiding usage from providers are out of scope and will not be merged.
- Help developers make the most of permitted resources, transparently and safely, for the whole AI-agent developer community.

## Rules

- Every numeric provider limit must have an authoritative source and verification date, or be explicitly labeled as observed or estimated. Unknown limits stay unknown.
- Do not submit API keys, account screenshots containing secrets, or private usage data. Never paste credentials into issues or pull requests.
- Include tests for code changes and explain provider-specific assumptions.
- Avoid claims that the Skill guarantees zero rate-limit errors or controls requests outside its visibility.
- Preserve provider-neutral behavior in the core; keep provider-specific behavior in modular profiles/adapters.
- Document breaking changes. Changes affecting security, privacy, billing, or automatic provider switching require maintainer review.

## Contribution areas

Provider profile maintenance, documentation verification, token estimation, rate-limit header parsers, scheduling algorithms, retry/recovery strategies, agent-platform compatibility tests, Runtime Gateway adapters, security reviews, reproducible benchmarks, and translations.

Benchmarks must describe workload, provider, model, date, account tier, configuration, and measurement method. Do not compare unlike workloads.
