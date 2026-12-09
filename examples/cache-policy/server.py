"""Minimal local demonstration of public and private cache policies."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class CachePolicyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/public":
            body = b"Public demo content\n"
            policy = "public, max-age=60"
        elif self.path == "/private":
            body = b"Synthetic private response\n"
            policy = "private, no-store"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", policy)
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8080), CachePolicyHandler) as server:
        server.serve_forever()
