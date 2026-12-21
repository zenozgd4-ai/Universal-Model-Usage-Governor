# Retry and Recovery

Founding principle: "Free for everyone, provider-neutral, community-driven."
Recovery means recovering safely **within** provider limits and terms —
never retrying around them.

## Provider instructions take precedence

1. Respect `Retry-After` whenever the provider supplies it.
2. Parse documented provider rate-limit headers where they exist.
3. Only when no authoritative delay is available, fall back to a configured
   backoff policy.

A provider-specific adapter may require a different strategy; the provider's
documented behavior wins over any generic schedule in this document.

## Example fallback schedule

When no provider instruction exists, a conservative configurable example is
exponential backoff with jitter:

- 15 seconds
- 30 seconds
- 60 seconds
- 120 seconds
- 240 seconds

This is an **example policy, not a universal requirement** and not any
provider's limit. Add jitter to avoid synchronized retry bursts, bound both
the number of attempts and the total elapsed retry time, and make the
schedule configurable. After the retry budget is exhausted, pause and report
rather than retrying indefinitely.

## Classify the failure before retrying

Different failures need different responses:

- **Rate limit** — pause, respect cooldown, reduce the operating rate, and
  resume gradually (see `rate-limit-strategies.md`).
- **Transient server error** — bounded backoff with jitter is appropriate.
- **Authentication or authorization error** — stop and report; retrying
  cannot fix credentials, and repeated attempts may lock an account.
- **Invalid request** — fix the request; do not resend it unchanged.
- **Quota or budget exhaustion** — stop and report; this is a user decision
  point, not a retry condition.
- **Ambiguous outcome** — if a non-idempotent operation may already have
  succeeded, do not repeat it blindly. Verify state first, and use
  idempotency keys when the provider or API supports them.

## Preserve progress

- Checkpoint completed work so a pause or failure never forces repeated
  stages.
- Record retry events (count, delays, error class) when observable; report
  them as `unknown` when the platform does not expose them.
- Explain, in the execution report, why the governor delayed, retried,
  paused, or stopped. Observable behavior is part of the policy, not an
  afterthought.
