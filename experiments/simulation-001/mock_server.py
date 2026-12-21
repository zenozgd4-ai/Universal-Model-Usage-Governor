"""Mock model-provider server for the UMUG simulation experiment.

Python standard library only. Localhost only.

Behaviour
---------
- POST /v1/chat/completions  -> OpenAI-compatible-ish JSON response.
- Known limit: LIMIT requests per WINDOW_SECONDS rolling window
  (default 10 per 5 s, a scaled-down window so the experiment runs in
  minutes; equivalent to 120 requests/minute).
- Only *accepted* (HTTP 200) requests count against the quota. This is a
  documented modelling assumption: rejected (429) attempts do not consume
  quota. Real providers differ; some count attempts.
- When the quota is exhausted: HTTP 429 with a Retry-After header
  (seconds until the oldest accepted request leaves the window).
- Every request is logged server-side with timestamp and status.
- POST /reset clears state between experiment arms.
- GET /log returns the server-side request log as JSON.
"""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LIMIT = 10
WINDOW_SECONDS = 5.0


class MockProvider:
    def __init__(self, limit=LIMIT, window=WINDOW_SECONDS):
        self.limit = limit
        self.window = window
        self.lock = threading.Lock()
        self.accepted = []  # timestamps of accepted requests
        self.log = []       # {t, status} for every request

    def reset(self):
        with self.lock:
            self.accepted.clear()
            self.log.clear()

    def handle_completion(self):
        now = time.monotonic()
        with self.lock:
            self.accepted = [t for t in self.accepted if now - t < self.window]
            if len(self.accepted) < self.limit:
                self.accepted.append(now)
                self.log.append({"t": now, "status": 200})
                return 200, None
            retry_after = self.window - (now - self.accepted[0])
            self.log.append({"t": now, "status": 429})
            return 429, max(retry_after, 0.01)


def make_handler(provider):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # silence default logging
            pass

        def _send_json(self, code, obj, extra_headers=None):
            body = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            for k, v in (extra_headers or {}).items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            length = int(self.headers.get("Content-Length") or 0)
            if length:
                self.rfile.read(length)
            if self.path == "/reset":
                provider.reset()
                self._send_json(200, {"reset": True})
            elif self.path == "/v1/chat/completions":
                status, retry_after = provider.handle_completion()
                if status == 200:
                    self._send_json(200, {
                        "id": "mock-completion",
                        "object": "chat.completion",
                        "model": "mock-model",
                        "choices": [{"message": {"role": "assistant",
                                                  "content": "ok"}}],
                        "usage": {"prompt_tokens": 100,
                                  "completion_tokens": 20,
                                  "total_tokens": 120},
                    })
                else:
                    self._send_json(429, {
                        "error": {"type": "rate_limit_exceeded",
                                  "message": "mock rate limit"},
                    }, {"Retry-After": f"{retry_after:.3f}"})
            else:
                self._send_json(404, {"error": "not found"})

        def do_GET(self):
            if self.path == "/log":
                with provider.lock:
                    log = list(provider.log)
                self._send_json(200, {"log": log})
            else:
                self._send_json(404, {"error": "not found"})

    return Handler


def start_server(port=0):
    """Start the mock provider on localhost; returns (server, provider, url)."""
    provider = MockProvider()

    class Server(ThreadingHTTPServer):
        daemon_threads = True
        request_queue_size = 256  # accept the naive arm's concurrent burst

    server = Server(("127.0.0.1", port), make_handler(provider))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_address[1]}"
    return server, provider, url


if __name__ == "__main__":
    server, provider, url = start_server(port=8791)
    print(f"Mock provider at {url}  limit={provider.limit} "
          f"per {provider.window}s rolling window")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        server.shutdown()
