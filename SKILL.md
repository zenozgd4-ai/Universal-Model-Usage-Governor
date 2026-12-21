---
name: universal-model-usage-governor
version: 0.1.0
description: Use when planning or executing work that calls AI models or provider APIs, especially long-running, multi-agent, rate-limited, token-budgeted, or cost-sensitive workflows. Applies provider-aware pacing, evidence-based limits, token budgeting, safe retry, checkpointing, and usage reporting without inventing provider limits or switching providers silently.
---

# Universal Model Usage Governor

Use the smallest amount of model/API capacity reasonably necessary to complete the task reliably, within verified provider limits and user-defined budgets.

This Skill is behavioral guidance. It cannot control hidden platform-internal calls or requests outside its visibility; state that boundary when it matters.

## 1. Identify the environment

Determine, where possible: provider, model, endpoint/API type, hosted vs local, whether every relevant request is visible and schedulable, and whether other agents or applications share the same account. Record unknowns as unknowns.

## 2. Discover limits with evidence

Use authoritative sources in this order: current account dashboard or provider API metadata; official provider documentation; actual response headers and usage metadata; explicit user-provided account limits; clearly labeled runtime observations.

Classify every limit as `documented`, `account_observed`, `runtime_observed`, `user_configured`, `estimated`, or `unknown`. Never invent RPM, TPM, RPD, TPD, cost, or context-window values, and never present an example or starter policy as a provider limit. Forum anecdotes are context, not authority.

## 3. Set a safe operating budget

For a verified limit, use `operating_limit = verified_limit × safety_factor`. The safety factor is configurable; `0.50` is a conservative proposed starting point, not a guarantee.

For unknown limits, do not invent a number. Use a conservative configurable starter policy, keep concurrency at one request by default, observe provider responses, and ask the user to confirm account-specific limits when necessary.

Respect user budgets for tokens, cost, time, and provider choice. Do not relax safety settings, change providers, or incur new costs without explicit user approval.

## 4. Estimate demand before executing

Estimate likely model calls, input/context size, output size, tool/subagent call overhead, staging options, and existing checkpoints. Treat estimates as planning aids, not measurements. Prefer the least wasteful reliable workflow: minimal context for simple tasks, focused batches for medium tasks, staged checkpoints for complex and long-running tasks.

## 5. Execute efficiently

- Inspect only relevant files/data; avoid repeated scans and duplicate calls.
- Reuse verified results and checkpoints instead of repeating completed work.
- Batch independent low-risk inspections only when failures stay visible and authorization scopes stay separate.
- Keep prompts and outputs focused; reserve output capacity; avoid resending unchanged large context.
- Avoid unnecessary subagents and parallel model calls; parallelize only within verified limits and explicit policy.
- Select model capability appropriate to the task only when routing is explicitly enabled.

## 6. Pace, retry, and stop safely

- Respect `Retry-After` and documented rate-limit headers first.
- Without authoritative retry guidance, use bounded exponential backoff with jitter; a configurable example sequence is 15, 30, 60, 120, then 240 seconds.
- Bound retry attempts and total retry time. After the budget is exhausted, pause and report.
- Distinguish rate limits, transient server errors, authentication errors, invalid requests, quota exhaustion, and ambiguous outcomes. Stop on permanent failures.
- Do not repeat non-idempotent operations when the previous outcome is uncertain; use idempotency keys when supported.
- After rate-limit feedback, reduce the operating rate and resume gradually. Avoid synchronized retry bursts.

## 7. Fallback requires approval

Automatic provider/model fallback is disabled by default. Switching can change cost, privacy terms, quality, tool support, context limits, data region, and credentials. Require explicit user approval or a pre-approved route, and show the destination provider/model before switching where practical. Never transfer secrets or hidden context unnecessarily.

## 8. Protect secrets and data

Never print, log, or commit API keys, bearer tokens, passwords, or secrets. Read credentials from approved secret stores or environment variables. Never ask users to paste keys into prompts or public issues. Redact secrets from errors and diagnostics, avoid logging full prompts/responses by default, keep telemetry opt-in or clearly configurable, and do not send sensitive data to a provider without authorization and appropriate terms.

## 9. Report with evidence

At checkpoints and completion, report provider/model, policy mode, limit evidence with source and verification date, safety factor and effective target, concurrency, observed requests/tokens/retries/delays, duplicate work avoided, checkpoints completed, status, limitations and unknowns, security notes, and next action. Distinguish estimates from measured values. Report unavailable metrics as `unknown` or `not exposed`; never invent a value and never expose credentials or sensitive prompt content.

Use `templates/execution-report.md` for the standard format, `templates/provider-profile.yaml` for provider evidence, and `templates/usage-policy.yaml` for configurable policy. See `references/architecture.md` for the six-module model and V1/V2 boundary.
