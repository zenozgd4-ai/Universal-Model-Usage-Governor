# Token Budgeting

Founding principle: "Free for everyone, provider-neutral, community-driven."
Token budgeting is about using the smallest amount of model capacity
reasonably necessary — within the resources you are permitted to use.

## Estimate before sending

- Estimate input tokens before a request where a suitable tokenizer is
  available; prefer provider/model-specific tokenization when possible.
- Reserve capacity for the response: input plus reserved output must fit the
  model's context window and any per-request limits in your provider
  profile.
- Set an output budget appropriate to the task. Short, structured outputs
  are often adequate; long outputs should be a deliberate choice, not a
  default.
- Treat every estimate as an estimate. Do not claim exact token counts when
  only rough approximations are available, and label them as estimated in
  reports.

## Reduce input before optimizing speed

The cheapest token is the one never sent:

- **Inspect only what is relevant.** Map structure before reading contents;
  read excerpts of large files rather than whole files.
- **Do not resend unchanged context.** Replace repeated large context with a
  concise checkpoint summary that preserves the evidence decisions depend
  on.
- **Avoid duplicate inspection.** Record findings once and reuse them across
  stages and sessions.
- **Batch carefully.** Grouping independent low-risk lookups can save calls,
  but never batch in a way that hides failures or mixes authorization
  scopes.
- **Match capability to task.** Where routing is explicitly enabled, a
  smaller model may be appropriate for simple work; routing is never
  switched silently (see `privacy-and-security.md`).

## Track actuals when exposed

When the provider returns usage metadata, record actual input/output tokens
separately from estimates. When it does not, report usage as `unknown` or
`not exposed` — never reconstruct a precise-looking number from an estimate.

Cost follows the same rule: report estimated or actual cost only when
reliable pricing and usage data exist, and say which one it is. A gateway- or
platform-displayed figure is labeled with its source, not upgraded to a
provider billing fact.

## Budgets and stop conditions

- User-defined token, cost, and time budgets are hard inputs to the policy,
  not suggestions to relax when a task runs long.
- Estimate task demand up front (likely calls, context size, output size,
  tool/subagent overhead) and stage work that would exceed the budget.
- When a budget is reached, pause with state checkpointed and report.
  Relaxing a budget, changing providers, or incurring new cost requires
  explicit user approval.
- Complexity classification (simple / medium / complex / long-running)
  chooses the least wasteful reliable workflow; it is never an excuse to
  spend more calls. See the examples in `examples/`.
