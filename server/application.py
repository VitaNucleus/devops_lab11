"""HTTP application for the CI/CD laboratory."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 8000
INDEX_FILE = Path(__file__).with_name("index.html")


class TestMe:
    """Provide methods for the unit-test exercise."""

    def take_five(self):
        """Return the value checked by the unit test."""
        return 5

    def port(self):
        """Return the HTTP server port."""
        return PORT


class Handler(BaseHTTPRequestHandler):
    """Serve the application page and the readiness endpoint."""

    def do_GET(self):  # pylint: disable=invalid-name
        """Handle an HTTP GET request."""
        if self.path == "/healthz":
            body = b"ok\n"
            content_type = "text/plain; charset=utf-8"
        elif self.path == "/":
            body = INDEX_FILE.read_bytes()
            content_type = "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", PORT), Handler) as server:
        print(f"Serving at port {PORT}", flush=True)
        server.serve_forever()
