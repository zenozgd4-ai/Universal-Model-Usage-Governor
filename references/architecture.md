# Architecture

UMUG has two complementary layers. V1 is a behavioral Skill: provider-aware policies, pacing guidance, token budgeting, retry/recovery rules, task planning, checkpointing, security rules, provider reference profiles, and standard execution reports. Its effectiveness depends on the agent, platform, tools, and execution environment.

V2 is a separate runtime Gateway between applications/agents and providers. It can enforce scheduling, budgets, concurrency, retry/backoff, accounting, and optional routing for requests that actually pass through it. It cannot control requests that bypass it, and it cannot know exact provider-side usage or limits unless the provider exposes them or the user supplies them.

Build and validate V1 first; design its policy concepts so V2 can implement them later without rewriting the principles.

## Six functional modules

1. **Provider Profiler** — provider/model identity, protocol, RPM/TPM/RPD/TPD, concurrency, context and output limits, spending budget, rate-limit headers, Retry-After and usage-reporting support, documentation URL, verification date, evidence type, and confidence. Unknown limits stay unknown.
2. **Usage Scheduler** — request timing and concurrency, rolling/fixed windows when known, safety margins, queuing instead of uncontrolled parallelism, shared-limit coordination when a shared runtime exists, provider cooldowns, and jitter. An in-process limiter cannot enforce a global account limit across independent clients without shared coordination.
3. **Token Budget Manager** — input estimation with provider-aware tokenization where possible, output reservation and budgets, avoiding repeated unchanged context, concise structured outputs when adequate, checkpoints, and actual usage tracking when metadata is returned. Rough estimates are never presented as exact counts.
4. **Retry and Recovery** — Retry-After and documented headers first, bounded exponential backoff with jitter otherwise, error-class distinction, stop conditions, non-idempotent safety, and idempotency keys when supported.
5. **Task Optimizer** — complexity classification, relevant-only inspection, safe batching, duplicate avoidance, staged checkpoints, focused tests during implementation and broader tests at milestones, restrained subagent/parallel use, and capability-appropriate model selection only when routing is enabled.
6. **Usage Monitor and Reporter** — requests, estimated vs actual tokens, delays, rate-limit events, retries, concurrency, cost and remaining budget only when reliable, checkpoints, and unknowns. Reports never expose credentials or sensitive prompt content by default.

## Design principles

Model-agnostic; provider-aware; conservative by default; evidence-based; no fabricated limits; graceful degradation; task efficiency before request speed; state preservation; security and privacy; user control; observable decisions; honest scope.
