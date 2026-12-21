# Glossary

Founding principle: "Free for everyone, provider-neutral, community-driven."
Shared terms keep provider profiles, policies, and reports comparable across
providers and agent platforms.

## Core concepts

- **Governor** — the policy and tooling that pace, budget, retry, and report
  model usage. In V1 it is behavioral guidance (a Skill); in V2, a runtime
  Gateway enforcing policy for requests that pass through it.
- **Skill (V1)** — a reusable instruction package an agent follows. It guides
  behavior; it cannot control hidden platform-internal calls or requests
  outside its visibility.
- **Gateway / Runtime Controller (V2)** — a software layer between
  applications/agents and providers that can enforce scheduling, budgets,
  concurrency, and retry policy for requests routed through it. It cannot
  control requests that bypass it.
- **Provider profile** — the recorded evidence for one provider/model:
  identity, protocol, limits, headers, documentation source, verification
  date, and evidence classification. See `templates/provider-profile.yaml`.
- **Operating limit** — `verified_limit × safety_factor`; the target the
  governor manages to, below the verified provider limit.
- **Safety factor** — configurable fraction of a verified limit used as the
  operating target. `0.50` is a conservative proposed starting point, not a
  guarantee.
- **Starter policy** — conservative configurable pacing used while limits are
  unknown. It is an operating choice, never a provider limit.
- **Checkpoint** — persisted, concise task state (done, pending, commands and
  outcomes, decisions) that lets work resume without repeating completed
  stages.
- **Execution report** — the standard evidence-based summary of a task:
  limit evidence, operating policy, observed usage, efficiency, status,
  limitations, and next action. See `templates/execution-report.md`.

## Limit terms

- **RPM / TPM** — requests / tokens per minute.
- **RPD / TPD** — requests / tokens per day, where applicable.
- **Concurrency** — simultaneous in-flight requests.
- **Context window** — maximum tokens a model accepts per request, as
  documented for that model.
- **Retry-After** — provider-supplied delay before retrying; always takes
  precedence over local backoff schedules.
- **Backoff with jitter** — increasing retry delays with randomized spread,
  avoiding synchronized retry bursts.
- **Cooldown** — a pause after rate-limit feedback before resuming, usually
  at a reduced operating rate.

## Evidence classifications

Every limit and metric carries one of these labels; never upgrade a label
without stronger evidence:

- **`documented`** — explicitly published by an authoritative provider
  source, recorded with source and verification date.
- **`account_observed`** — shown in the user's account dashboard or returned
  by the account's API.
- **`runtime_observed`** — measured from actual responses or headers.
- **`user_configured`** — explicitly supplied by the user.
- **`estimated`** — inferred from observations or assumptions, labeled with
  those assumptions.
- **`unknown`** — not available or not verified. Unknown stays unknown; it
  is never silently converted into a number.

Reports distinguish estimates from measured values, and unavailable metrics
are reported as `unknown` or `not exposed` rather than invented.
