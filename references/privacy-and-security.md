# Privacy and Security

Founding principle: "Free for everyone, provider-neutral, community-driven."
Security is a core requirement of UMUG, not an optional feature. Making the
most of permitted resources never justifies exposing credentials or data.

## Credentials

- Never print, log, commit, or reproduce API keys, bearer tokens, passwords,
  or other secrets — including in execution reports, issues, and examples.
- Read credentials from approved secret stores or environment variables.
- Never ask users to paste API keys into prompts or public issues.
- Redact secrets from exceptions and diagnostic output before sharing them.
- Protect stored usage records and configuration like other sensitive data.

## Data minimization

- Avoid logging full prompts or responses by default; log the metadata
  needed for accounting (counts, timestamps, error classes), not content.
- Make telemetry opt-in or clearly configurable, and minimize retention of
  request content.
- Do not send sensitive data to a provider without user authorization and
  provider terms appropriate to that data.
- Do not use a free or trial endpoint for production or sensitive workloads
  unless its terms and security posture explicitly permit that use.
- Reports must not expose credentials or sensitive prompt content; unavailable
  or sensitive metrics are reported as `unknown` or omitted with a note.

## Provider and model switching

Automatic fallback is disabled by default. Switching provider or model can
change cost, privacy and data-processing terms, quality, tool support,
context limits, data region, and required credentials — and can violate an
explicit user restriction.

- Require explicit user approval by default, or a pre-approved route the
  user configured.
- Show the destination provider/model before switching where practical.
- Never transfer secrets or hidden context to a new provider unnecessarily.
- Never silently downgrade or switch providers because a request was
  rate-limited. A pause with state preserved is preferable to an unapproved
  switch.

## Trust boundaries

Document the trust boundary of each adapter and runtime component: what it
can see, what it stores, and what it cannot control. A behavioral Skill
cannot control hidden platform-internal calls; a Gateway sees only requests
that pass through it. State these boundaries honestly instead of implying
complete visibility or enforcement.

UMUG is not a quota-evasion tool: no bypassing provider limits, no account
rotation or sharing to evade restrictions, no hiding usage, and no
automatically incurring cost without authorization.
