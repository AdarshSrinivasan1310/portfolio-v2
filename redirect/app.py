"""Tiny redirect server for the old Render link.

Every request to adarsh-portfolio-587e.onrender.com is sent on to the new
site on Vercel, keeping the path, so old links (including the old resume
link and the /about/, /projects/, /contact/ pages) still land somewhere useful.

/healthz answers 200 "ok" without redirecting, for the uptime pinger that
keeps this free Render service awake.

Standard library only: nothing to install.
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TARGET = os.environ.get("TARGET_URL", "https://adarsh-srinivasan.vercel.app").rstrip("/")

# Old Django pages -> sections of the new one-page site.
ALIASES = {
    "/about": "/#about",
    "/projects": "/#work",
    "/contact": "/#contact",
    "/static/main/docs/resume.pdf": "/resume.pdf",
}


def destination(raw_path: str) -> str:
    path, _, query = raw_path.partition("?")
    key = path.rstrip("/") or "/"
    if key in ALIASES:
        return TARGET + ALIASES[key]
    return TARGET + path + (("?" + query) if query else "")


class Handler(BaseHTTPRequestHandler):
    def _respond(self, with_body: bool) -> None:
        if self.path.split("?")[0] == "/healthz":
            body = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if with_body:
                self.wfile.write(body)
            return

        dest = destination(self.path)
        body = f'<!doctype html><meta charset="utf-8"><title>Moved</title><a href="{dest}">Continue to {dest}</a>'.encode()
        # 302 (not 301) so browsers don't cache it forever: the target can change later.
        self.send_response(302)
        self.send_header("Location", dest)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if with_body:
            self.wfile.write(body)

    def do_GET(self):
        self._respond(True)

    def do_HEAD(self):
        self._respond(False)

    def log_message(self, *args):
        pass  # keep Render logs quiet


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    print(f"Redirecting everything to {TARGET} on port {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
