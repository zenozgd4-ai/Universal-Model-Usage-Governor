# Rate-Limit Strategies

Founding principle: "Free for everyone, provider-neutral, community-driven."
UMUG helps you operate **within** legitimate provider limits efficiently. It
is never a tool to bypass, evade, or hide usage from those limits.

## Know which limit you are managing

Providers enforce different kinds of limits, and they are not interchangeable:

- **RPM** — requests per minute.
- **TPM** — tokens per minute.
- **RPD / TPD** — requests or tokens per day, where applicable.
- **Concurrency** — simultaneous in-flight requests.
- **Context and output limits** — per-request size ceilings.
- **Spending or credit budgets** — where the provider exposes them.

Window semantics also differ: fixed windows, rolling windows, and burst
allowances behave differently, and a limit may apply per model, per project,
per organization, or per account. Never assume one provider's semantics
describe another's, and never assume a published example matches your
account.

## Evidence before numbers

Classify every limit before acting on it: `documented`,
`account_observed`, `runtime_observed`, `user_configured`, `estimated`, or
`unknown` (see `glossary.md`). Discover limits in this order: account
dashboard or provider API metadata, official documentation, response headers
and usage metadata, explicit user-provided limits, then clearly labeled
runtime observations. Forum anecdotes are context, not authority.

An `unknown` limit stays unknown. Do not silently convert it into an assumed
number; use a conservative configurable starter policy instead, and never
describe that starter policy as a provider limit.

## Operating target and safety margin

For a verified limit:

```text
operating_limit = verified_limit × safety_factor
```

The safety factor is configurable; `0.50` is a proposed conservative starting
point, not a guarantee of safety. Example: a verified limit of 60 RPM with a
0.50 factor gives a 30 RPM operating target for requests the governor
manages. The numbers in this example illustrate the arithmetic only; they
are not any provider's limit.

For unknown limits: keep concurrency low (normally one request at a time),
pace conservatively, observe provider responses, and ask the user to confirm
account-specific limits when the task needs more throughput.

## Scheduling

- Queue requests instead of launching uncontrolled parallel calls.
- Limit concurrency by default; parallelize only within verified limits and
  explicit policy.
- Respect provider cooldown instructions and documented rate-limit headers.
- Add jitter so retries and queued requests do not synchronize into bursts.
- Coordinate shared limits across workers when a shared runtime exists. An
  in-process limiter cannot enforce an account-wide limit across independent
  applications or machines without centralized coordination — say so plainly
  when that boundary matters.

## Adaptive response to feedback

Rate limiting is feedback, not just failure:

1. Respect the provider's cooldown information (`Retry-After` first).
2. Pause affected requests.
3. Reduce the operating rate.
4. Resume gradually after the cooldown.
5. Record the event and the revised operating estimate, labeled as
   runtime-observed or estimated — not as a newly "discovered" provider
   limit.

Refresh the provider profile when the account plan or the provider's
published limits change; record the source and verification date each time.

## Honest scope

A behavioral Skill can guide pacing; it cannot control hidden
platform-internal calls or requests made outside its visibility. A runtime
Gateway can enforce policy only for requests that pass through it. Neither
can guarantee that a provider will never return a rate-limit response.
