"""A simple Python web server built on the standard library."""

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8000


class RequestHandler(BaseHTTPRequestHandler):
    """Serve a greeting at ``/`` and a JSON health check at ``/health``."""

    def _send(self, status, body, content_type):
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "Hello, there!\n", "text/plain; charset=utf-8")
        elif self.path == "/health":
            self._send(200, json.dumps({"status": "ok"}), "application/json")
        else:
            self._send(404, "Not Found\n", "text/plain; charset=utf-8")


def make_server(host=DEFAULT_HOST, port=DEFAULT_PORT):
    """Create (but do not start) the HTTP server."""
    return ThreadingHTTPServer((host, port), RequestHandler)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args(argv)

    server = make_server(args.host, args.port)
    print(f"Serving on http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
