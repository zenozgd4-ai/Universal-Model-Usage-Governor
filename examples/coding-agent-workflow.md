# Example: Coding-Agent Workflow

> Founding principle: "Free for everyone, provider-neutral, community-driven."
> This example uses no specific provider. Where a limit matters, it refers to
> *your provider profile* — the evidence you recorded for your own account.

## Scenario

A coding agent must fix a contained bug in a repository: inspect a few related
files, implement the fix, and run the relevant tests. The agent calls a hosted
model through an API; the account's exact rate limits have not been verified.

## Complexity class

**Medium** — several related files, one contained change, focused tests, one
checkpoint report. No subagents and no parallel model calls are needed.

## Policy setup

- Identify provider, model, and endpoint type; record what is unknown.
- Limits: `unknown` (no authoritative source checked yet). Do not invent an
  RPM/TPM figure; record the limit as unknown in your provider profile.
- Unknown-limit mode: conservative starter policy from
  `templates/usage-policy.yaml` — concurrency 1, no parallel calls.
- Safety factor `0.50` applies only once a limit is verified
  (`operating_limit = verified_limit × safety_factor`); it is a proposed
  conservative starting point, not a guarantee.
- Fallback to another provider/model: disabled; switching needs explicit
  user approval.
- Retry: respect `Retry-After` first; otherwise bounded exponential backoff
  with jitter (see `references/retry-and-recovery.md`).

## Governed execution, step by step

1. **Estimate demand.** Likely a handful of model calls: one to plan from the
   bug report, a few during implementation, one to summarize. Note the
   estimate as an estimate, not a measurement.
2. **Inspect narrowly.** Read the failing test and the module it exercises
   first. Expand only when evidence points elsewhere. Record file paths and
   findings in a checkpoint note so nothing is re-read unchanged.
3. **Batch low-risk inspection.** Independent read-only lookups (file reads,
   searches) can be grouped in one step when failures stay visible and
   authorization scopes stay separate.
4. **Implement in one focused change.** Keep the prompt/context to the
   relevant files plus the checkpoint note; do not resend the whole
   repository each turn.
5. **Test focused first.** Run the affected test file during implementation;
   run the broader suite once at the checkpoint, not after every edit.
6. **Handle failures by class.** A rate-limit response means pause, respect
   any cooldown, and resume at a reduced rate. An authentication error means
   stop and report — retrying cannot fix it.
7. **Report.** Use the execution-report template; unavailable metrics stay
   `unknown`.

## Checkpoint report (illustrative)

```text
Universal Model Usage Governor — Execution Report

Provider: (as recorded in your provider profile)
Model: (as recorded in your provider profile)
Endpoint type: hosted API
Policy mode: adaptive, unknown-limit conservative

Limit evidence:
- RPM: unknown
- TPM: unknown
- Daily limits: unknown
- Concurrency: unknown (operating at 1 by policy)
- Source / verification date: none yet — not verified

Operating policy:
- Safety factor: 0.50 (applies once a limit is verified)
- Effective request target: unknown — conservative starter pacing
- Max concurrency: 1
- Token budget: focused context; output reserved

Observed usage:
- Requests: unknown (not exposed to the agent)
- Estimated input tokens: unknown
- Actual input tokens: unknown
- Estimated output tokens: unknown
- Actual output tokens: unknown
- Rate-limit events: 0 observed
- Retry count: 0
- Delayed requests: unknown

Task efficiency:
- Duplicate operations avoided: repository re-scan avoided via checkpoint note
- Checkpoints completed: 1
- Work resumed from prior state: no

Status: Completed

Limitations and unknowns: provider limits and token usage not exposed;
no savings claim is made without a comparable baseline.
Security notes: no credentials printed or logged.
Next action: verify account limits in the provider dashboard and record
them, with source and date, in the provider profile.
```

## Waste patterns avoided

- Re-scanning the whole repository on every turn.
- Parallel subagents for a task one sequential pass can finish.
- Resending unchanged large context instead of a checkpoint summary.
- Running the full test suite after every small edit.
- Aggressive immediate retries after a rate-limit response.
- Inventing a provider limit to justify a faster pace.
