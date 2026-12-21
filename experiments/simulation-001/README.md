# UMUG Simulation 001 — Naive client vs UMUG policy (local mock provider)

A local, reproducible simulation. Nothing here talks to a real provider;
localhost only, Python standard library only, no secrets.

## Reproduce

```bash
python3 run_experiment.py
```

Runtime ≈ 2 minutes. Writes `results.json` (raw per-run data + summary)
and prints a summary table.

## Design

- **Mock provider** (`mock_server.py`): OpenAI-compatible-ish
  `POST /v1/chat/completions`. Known limit: **10 accepted requests per
  5-second rolling window** (scaled-down window for speed; equivalent to
  120 requests/minute). Over the limit: HTTP 429 with `Retry-After`.
  Success returns fake usage (100 prompt / 20 completion tokens).
  Server state resets between arms/runs (`POST /reset`); every request is
  logged server-side (`GET /log`).
- **Workload**: fixed N=30 identical requests, same for both arms.
- **Arm A (naive)**: all 30 fired concurrently; on 429 retry after a fixed
  0.5 s ignoring `Retry-After`, up to 60 attempts per task.
- **Arm B (UMUG policy)**: concurrency 1; pacing at safety_factor 0.5 of
  the known limit (target 5 requests/5 s → 1.0 s spacing); on 429 respect
  `Retry-After`, then exponential backoff (1/2/4/8 s, scaled) with jitter;
  max 6 attempts per task.
- **Runs**: 3 per arm. Metrics: requests sent (incl. retries), 429 count,
  retries, successes/failures, wall time, peak requests in any 5 s window.

## Modelling assumptions and limits

- Only *accepted* (200) requests count against the mock quota; 429
  attempts do not. Real providers differ — some count attempts, which
  would make the naive arm fare worse (retry storms can keep a window
  full).
- Scaled window (5 s instead of 60 s) and scaled backoff; ratios, not
  absolute times, are the transferable result.
- Single client, single known limit, no token (TPM) limit, no latency
  variance, no shared-account contention. Tokens are identical by design,
  so this experiment says nothing about token or cost savings.
- The naive arm eventually succeeds because its retry cap is generous and
  rejected attempts are free in this model. With a small retry cap or
  attempt-counting quota it would fail tasks instead.

## Headline result (this run; see results.json)

| Metric (mean of 3) | A naive | B UMUG |
|---|---:|---:|
| Requests sent | 330 | 30 |
| HTTP 429 | 300 | 0 |
| Retries | 300 | 0 |
| Successes / failures | 30 / 0 | 30 / 0 |
| Wall time | 10.11 s | 29.01 s |
| Peak requests / 5 s window | 210 | 5 |

Interpretation: pacing at half the known limit eliminates 429s and wasted
requests, at the cost of wall time. The naive arm is faster here only
because rejected attempts are free and unlimited retries are allowed;
it sends 11× the requests and peaks at 21× the provider limit.

Arabic report: [report-ar.md](report-ar.md)
