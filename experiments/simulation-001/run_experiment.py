"""UMUG simulation experiment: naive client vs UMUG policy.

Fixed workload: N=30 identical requests against the mock provider
(limit 10 accepted requests per 5 s rolling window = 120/min scaled).

Arm A (naive): all 30 fired concurrently; on HTTP 429 retry after a fixed
0.5 s, ignoring Retry-After, up to 60 attempts per task.

Arm B (UMUG policy): concurrency 1; pacing at safety_factor 0.5 of the
known limit (target 5 requests per 5 s -> 1.0 s spacing between request
starts); on 429 respect Retry-After, then exponential backoff
(1, 2, 4, 8 s scaled) with jitter; max 6 attempts per task.

Server state is reset between arms/runs. Each arm runs RUNS times.
Writes results.json next to this script and prints a summary table.

Reproduce:  python3 run_experiment.py
Standard library only; localhost only; no secrets.
"""

import concurrent.futures
import json
import os
import random
import statistics
import time
import urllib.error
import urllib.request

from mock_server import LIMIT, WINDOW_SECONDS, start_server

N_TASKS = 30
RUNS = 3
SAFETY_FACTOR = 0.5
# pacing interval so request rate = safety_factor * limit / window
PACING_SECONDS = WINDOW_SECONDS / (SAFETY_FACTOR * LIMIT)  # 1.0 s
NAIVE_RETRY_DELAY = 0.5
NAIVE_MAX_ATTEMPTS = 60
UMUG_MAX_ATTEMPTS = 6
UMUG_BACKOFF_BASE = [1, 2, 4, 8]  # scaled seconds


_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def post(url, payload):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with _OPENER.open(req, timeout=10) as resp:
            return resp.status, resp.headers, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, e.headers, json.loads(e.read() or b"{}")


def peak_rolling_rate(timestamps, window):
    """Max number of request starts in any `window`-second interval."""
    ts = sorted(timestamps)
    peak = 0
    j = 0
    for i, t in enumerate(ts):
        while ts[j] <= t - window:
            j += 1
        peak = max(peak, i - j + 1)
    return peak


def run_arm_a(base_url):
    """Naive: concurrent, fixed-delay retry, ignores Retry-After."""
    sent_at = []
    stats = {"requests_sent": 0, "http_429": 0, "retries": 0,
             "successes": 0, "failures": 0}
    lock = __import__("threading").Lock()

    def task(_):
        for attempt in range(NAIVE_MAX_ATTEMPTS):
            with lock:
                sent_at.append(time.monotonic())
                stats["requests_sent"] += 1
                if attempt:
                    stats["retries"] += 1
            status, _headers, _body = post(
                base_url + "/v1/chat/completions",
                {"model": "mock-model", "messages": [{"role": "user",
                                                      "content": "hi"}]})
            if status == 200:
                with lock:
                    stats["successes"] += 1
                return
            with lock:
                stats["http_429"] += 1
            time.sleep(NAIVE_RETRY_DELAY)
        with lock:
            stats["failures"] += 1

    start = time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=N_TASKS) as ex:
        list(ex.map(task, range(N_TASKS)))
    stats["wall_time_s"] = round(time.monotonic() - start, 3)
    stats["peak_requests_per_window"] = peak_rolling_rate(
        [t - start for t in sent_at], WINDOW_SECONDS)
    return stats


def run_arm_b(base_url, seed):
    """UMUG policy: concurrency 1, paced, Retry-After + backoff/jitter."""
    rng = random.Random(seed)
    sent_at = []
    stats = {"requests_sent": 0, "http_429": 0, "retries": 0,
             "successes": 0, "failures": 0}
    start = time.monotonic()
    next_slot = start
    for _ in range(N_TASKS):
        done = False
        for attempt in range(UMUG_MAX_ATTEMPTS):
            now = time.monotonic()
            if now < next_slot:
                time.sleep(next_slot - now)
            sent_at.append(time.monotonic())
            stats["requests_sent"] += 1
            if attempt:
                stats["retries"] += 1
            status, headers, _body = post(
                base_url + "/v1/chat/completions",
                {"model": "mock-model", "messages": [{"role": "user",
                                                      "content": "hi"}]})
            next_slot = sent_at[-1] + PACING_SECONDS
            if status == 200:
                stats["successes"] += 1
                done = True
                break
            stats["http_429"] += 1
            retry_after = float(headers.get("Retry-After") or 0)
            backoff = UMUG_BACKOFF_BASE[min(attempt,
                                            len(UMUG_BACKOFF_BASE) - 1)]
            wait = max(retry_after, backoff) + rng.uniform(0, 0.25 * backoff)
            next_slot = max(next_slot, time.monotonic() + wait)
        if not done:
            stats["failures"] += 1
    stats["wall_time_s"] = round(time.monotonic() - start, 3)
    stats["peak_requests_per_window"] = peak_rolling_rate(
        [t - start for t in sent_at], WINDOW_SECONDS)
    return stats


def summarize(runs):
    keys = ["requests_sent", "http_429", "retries", "successes",
            "failures", "wall_time_s", "peak_requests_per_window"]
    return {k: {"mean": round(statistics.mean(r[k] for r in runs), 2),
                "min": min(r[k] for r in runs),
                "max": max(r[k] for r in runs)} for k in keys}


def main():
    server, provider, base_url = start_server()
    print(f"Mock provider {base_url} limit={LIMIT}/{WINDOW_SECONDS}s "
          f"workload N={N_TASKS} runs/arm={RUNS}")
    results = {
        "parameters": {
            "n_tasks": N_TASKS, "runs_per_arm": RUNS,
            "limit_requests": LIMIT, "window_seconds": WINDOW_SECONDS,
            "safety_factor": SAFETY_FACTOR,
            "umug_pacing_seconds": PACING_SECONDS,
            "naive_retry_delay_s": NAIVE_RETRY_DELAY,
            "naive_max_attempts": NAIVE_MAX_ATTEMPTS,
            "umug_max_attempts": UMUG_MAX_ATTEMPTS,
            "quota_counts": "accepted requests only (modelling assumption)",
        },
        "arm_a_naive": [], "arm_b_umug": [],
    }
    try:
        for arm, fn in (("arm_a_naive", lambda i: run_arm_a(base_url)),
                        ("arm_b_umug", lambda i: run_arm_b(base_url, 42 + i))):
            for i in range(RUNS):
                post(base_url + "/reset", {})
                stats = fn(i)
                results[arm].append(stats)
                print(f"{arm} run {i + 1}: {stats}")
    finally:
        server.shutdown()

    results["summary"] = {
        "arm_a_naive": summarize(results["arm_a_naive"]),
        "arm_b_umug": summarize(results["arm_b_umug"]),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nWrote {out}")
    for arm in ("arm_a_naive", "arm_b_umug"):
        s = results["summary"][arm]
        print(arm, {k: v["mean"] for k, v in s.items()})


if __name__ == "__main__":
    main()
