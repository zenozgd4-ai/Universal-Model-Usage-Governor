# Example: Research Workflow

> Founding principle: "Free for everyone, provider-neutral, community-driven."
> This example uses no specific provider. Where a limit matters, it refers to
> *your provider profile* — the evidence you recorded for your own account.

## Scenario

An agent researches a question across many sources: documentation, release
notes, and reference material. The waste risks are fetching the same source
repeatedly, loading full documents when an excerpt answers the question, and
blending anecdote with authoritative evidence.

## Complexity class

**Medium to complex**, depending on source count. Stage the work: define the
questions, gather sources, extract evidence, then synthesize once. Sequential
by default; parallel fetching only within verified limits and explicit
policy.

## Policy setup

- Identify provider, model, and endpoint type; record unknowns.
- Limits: from your provider profile, evidence-classified. Unverified stays
  `unknown`; no numeric limit is assumed to justify faster fetching.
- Unknown-limit mode: conservative pacing, concurrency 1 for model calls.
- Safety factor `0.50` against verified limits (configurable starting
  point, not a guarantee).
- Evidence rule: authoritative sources first (official documentation,
  provider dashboards); forum posts and anecdotes are context, labeled as
  such, never treated as limits or facts.
- Retry: `Retry-After` first, bounded backoff with jitter; a failing source
  is recorded as unavailable, not retried indefinitely.

## Governed execution, step by step

1. **Define the questions first.** Write down what must be answered and what
   would count as evidence. This bounds the search before any fetching.
2. **List candidate sources before reading.** Prefer official documentation
   and primary sources. Deduplicate the list so each source is fetched once.
3. **Extract, don't accumulate.** For each source, record the relevant
   excerpt, its URL, and the date checked. Discard the rest from working
   context instead of carrying full documents forward.
4. **Classify every claim.** Documented, account-observed,
   runtime-observed, user-configured, estimated, or unknown — the same
   evidence classes used for provider limits apply to research findings.
5. **Checkpoint the evidence table.** Synthesis works from the table, so an
   interrupted session resumes without re-fetching.
6. **Synthesize once.** One focused pass over the evidence table, citing
   sources, separating what is verified from what remains unknown.
7. **Report** usage and limitations with the standard template; unexposed
   metrics stay `unknown`.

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
- Token budget: excerpts and evidence table, not full documents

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
- Duplicate operations avoided: each source fetched once; evidence reused
- Checkpoints completed: 2 (source list, evidence table)
- Work resumed from prior state: no

Status: Completed

Limitations and unknowns: two sources unavailable and recorded as such;
provider limits and token usage not exposed.
Security notes: no credentials or private data sent to sources.
Next action: none; findings table retained for follow-up questions.
```

## Waste patterns avoided

- Fetching the same page repeatedly across sub-questions.
- Loading full documents into context for one relevant paragraph.
- Treating anecdotes or stale pages as authoritative, undated evidence.
- Re-synthesizing from scratch instead of from a checkpointed evidence
  table.
- Presenting estimated usage or coverage as measured fact.
