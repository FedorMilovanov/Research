#!/usr/bin/env python3
"""Serve the one-message Telegram post copy page for Justin, First Apology 67.

The page is generated from telegram_justin_apol67_plain.md. It contains the
regular channel post (one message, under Telegram's 4096-character message
limit), with copy controls for formatted paste, bot HTML, and selection.
It does not serve the longer L2 research article or publish to Telegram.
"""

from __future__ import annotations

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
POST_PAGE = ROOT / "SUNO_HYMNS" / "SUNO" / "telegram_justin_apol67_plain.html"


class PreviewHandler(BaseHTTPRequestHandler):
    server_version = "JustinTelegramPostPreview/1.0"

    def log_message(self, format: str, *args: object) -> None:
        print(f"[Telegram post preview] {self.address_string()} - {format % args}", flush=True)

    def _send(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_HEAD(self) -> None:
        self.do_GET()

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/favicon.ico":
            self._send(204, "image/x-icon", b"")
            return
        if path == "/healthz":
            self._send(200, "text/plain; charset=utf-8", b"ok\n")
            return
        if path not in ("/", "/index.html", "/telegram_justin_apol67_plain.html"):
            self._send(404, "text/plain; charset=utf-8", b"Not found\n")
            return

        try:
            page = POST_PAGE.read_bytes()
        except OSError as error:
            self._send(500, "text/plain; charset=utf-8", f"Cannot read post preview: {error}\n".encode())
            return
        self._send(200, "text/html; charset=utf-8", page)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    if not POST_PAGE.is_file():
        raise SystemExit(f"Telegram post copy page not found: {POST_PAGE}")

    server = ThreadingHTTPServer((args.host, args.port), PreviewHandler)
    server.daemon_threads = True
    print(f"Serving regular Telegram post preview from {POST_PAGE} on {args.host}:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping Telegram post preview", flush=True)
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
