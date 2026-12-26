#!/usr/bin/env python3
"""Serve a live view of the sketch model."""

from __future__ import annotations

import importlib
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
ROOT = PIPELINE.parents[2]
sys.path.insert(0, str(ROOT / "cad"))
import model  # noqa: E402

HOST = "127.0.0.1"
PORT = 8765


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        return

    def send_bytes(self, body: bytes, content_type: str) -> None:
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            self.send_bytes((PIPELINE / "viewer.html").read_bytes(), "text/html; charset=utf-8")
            return
        if self.path == "/scene.json":
            importlib.reload(model)
            self.send_bytes(json.dumps(model.scene()).encode(), "application/json")
            return
        if self.path == "/rev":
            stamp = "-".join(
                str(path.stat().st_mtime_ns)
                for path in (ROOT / "layout.toml", ROOT / "cad" / "model.py", PIPELINE / "viewer.html")
            )
            self.send_bytes(stamp.encode(), "text/plain")
            return
        self.send_error(404)


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"http://{HOST}:{PORT}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
