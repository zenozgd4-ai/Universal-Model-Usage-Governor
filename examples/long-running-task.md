# Example: Long-Running Task

> Founding principle: "Free for everyone, provider-neutral, community-driven."
> This example uses no specific provider. Where a limit matters, it refers to
> *your provider profile* — the evidence you recorded for your own account.

## Scenario

A multi-stage migration or remediation runs over many sessions: baseline,
staged implementation, verification at milestones, and possible pauses when
capacity is constrained or a human decision is needed. The main risks are
repeating completed work after an interruption and losing track of what was
verified.

## Complexity class

**Long-running** — persist concise state, record completed and pending work,
store exact commands and test outcomes, resume from the last verified
checkpoint, and stop at authorization boundaries.

## Policy setup

- Identify provider, model, and endpoint type per session; a resumed session
  may run under a different account or model — record what changed.
- Limits: whatever your provider profile documents, with source and
  verification date. Unverified limits stay `unknown`; never carry an
  assumed number across sessions as if it were a fact.
- Safety factor `0.50` against verified limits (configurable starting
  point, not a guarantee); unknown limits mean conservative pacing and
  concurrency 1.
- Budgets: user-defined token/cost/time budgets persist across sessions;
  relaxing them needs explicit user approval.
- Fallback: disabled by default in every session; no silent provider switch
  to "keep going" during a pause.
- Retry: `Retry-After` first, bounded backoff with jitter, then pause and
  report — a long task pauses safely instead of retrying indefinitely.

## Governed execution, step by step

1. **Write the plan as checkpoints.** Each checkpoint has acceptance criteria
   (for example, named tests passing) and is small enough to verify.
2. **Checkpoint state, not transcripts.** After each stage, persist: what is
   done, what is pending, exact commands run and their outcomes, decisions
   taken, and open questions. Keep it concise and evidence-based.
3. **Resume from state.** A new session reads the checkpoint summary, not the
   full history, and re-verifies only what may have changed.
4. **Focused tests during stages, broad tests at milestones.** Record both
   results with the checkpoint they belong to.
5. **Degrade gracefully.** On rate-limit feedback, reduce the operating rate
   and resume gradually. On exhausted quota or persistent failure, pause,
   save state, and report — progress is preserved, not lost.
6. **Stop at authorization boundaries.** Publishing, merging, spending, or
   switching providers waits for the user's explicit approval, however long
   the task has run.
7. **Report per checkpoint and at completion**, with unknowns marked
   `unknown` rather than reconstructed after the fact.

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
- Token budget: checkpoint summaries instead of full history

Observed usage:
- Requests: unknown (not exposed to the agent)
- Estimated input tokens: unknown
- Actual input tokens: unknown
- Estimated output tokens: unknown
- Actual output tokens: unknown
- Rate-limit events: unknown
- Retry count: unknown
- Delayed requests: unknown

Task efficiency:
- Duplicate operations avoided: completed stages not repeated after resume
- Checkpoints completed: 4 of 6 planned
- Work resumed from prior state: yes, from checkpoint 3 summary

Status: Paused

Limitations and unknowns: usage telemetry not exposed; remaining stages
need a user decision before proceeding.
Security notes: state file contains no credentials or prompt content.
Next action: user approves stage 5 scope; resume from checkpoint 4.
```

## Waste patterns avoided

- Restarting from scratch after an interruption.
- Re-reading unchanged materials every session.
- Re-running broad verification at every small step.
- Retrying through a quota or rate-limit wall instead of pausing with state
  saved.
- Quietly switching provider or model mid-task to avoid a pause.
- Losing the distinction between verified results and earlier estimates.
