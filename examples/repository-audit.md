# Example: Repository Audit

> Founding principle: "Free for everyone, provider-neutral, community-driven."
> This example uses no specific provider. Where a limit matters, it refers to
> *your provider profile* — the evidence you recorded for your own account.

## Scenario

An agent audits a repository it has never seen: map the structure, find the
entry points, check how tests and configuration are organized, and produce a
findings report. The risk is a long, unfocused exploration that re-reads the
same files and burns context without producing evidence.

## Complexity class

**Complex** — multi-module inspection with staged findings. Work sequentially
by default, with a checkpoint after each stage. Complexity is a reason to
stage the work, not to multiply model calls.

## Policy setup

- Identify provider, model, and endpoint type; record unknowns.
- Limits: start from your provider profile. Anything not verified against an
  authoritative source stays `unknown`; no numeric limit is assumed.
- Unknown-limit mode: conservative — concurrency 1, no parallel model calls,
  no subagents by default.
- Safety factor `0.50` against any verified limit; it is a configurable
  starting point, not a safety guarantee.
- Read-only scope: the audit inspects and reports; it does not modify code,
  and batching must never mix authorization scopes.
- Retry: `Retry-After` first, then bounded backoff with jitter; stop and
  report after the retry budget.

## Governed execution, step by step

1. **Baseline first.** Record repository state (branch/commit if available),
   top-level layout, and the audit questions to answer. This baseline is the
   first checkpoint.
2. **Map before reading.** List directories and file names before opening
   file contents. Most structure questions are answered by names, manifests,
   and configuration files alone.
3. **Inspect in stages.** Stage 1: entry points and build/test configuration.
   Stage 2: core modules. Stage 3: tests and documentation. Checkpoint
   findings after each stage; later stages reuse earlier findings instead of
   re-reading.
4. **Read excerpts, not everything.** Open the relevant sections of large
   files. Keep exact evidence (paths, symbols, quoted configuration) for each
   finding; discard the rest from working context.
5. **Batch independent lookups.** Group read-only searches whose failures
   would remain individually visible. Never batch in a way that hides which
   lookup failed.
6. **Stop at scope boundaries.** If the audit reaches credentials, private
   data, or systems outside the agreed scope, stop and report rather than
   exploring further.
7. **Report with unknowns.** Findings cite evidence; usage metrics that the
   platform does not expose are reported as `unknown`.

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
- Token budget: staged inspection; excerpts over full files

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
- Duplicate operations avoided: stage checkpoints reused; no file re-read
- Checkpoints completed: 3 (baseline, structure, core modules)
- Work resumed from prior state: yes, from stage checkpoints

Status: Completed

Limitations and unknowns: audit is read-only and partial by design;
provider limits and token usage not exposed.
Security notes: no secrets read, printed, or logged; scope boundary kept.
Next action: owner reviews findings and decides any follow-up work.
```

## Waste patterns avoided

- Reading every file in full before knowing the repository's shape.
- Repeating the same searches in each stage.
- Carrying entire file contents in context when a cited excerpt suffices.
- Spawning parallel subagents that each re-map the same repository.
- Presenting estimates of usage or savings as measured facts.
