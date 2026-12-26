#!/usr/bin/env python3
"""Serve a live view of the sketch model and keep the plan drawings current."""

from __future__ import annotations

import importlib
import json
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

PIPELINE = Path(__file__).resolve().parent
ROOT = PIPELINE.parents[2]
CURRENT = PIPELINE.parent / "current"
DRAWINGS = CURRENT / "drawings"
sys.path.insert(0, str(ROOT / "cad"))
sys.path.insert(0, str(PIPELINE))
import make_plan  # noqa: E402
import model  # noqa: E402

HOST = "127.0.0.1"
PORT = 8765


def refresh_drawings() -> None:
    make_plan.ensure_drawings()
    for svg_name, png_name in (("plan.svg", "plan.png"), ("front.svg", "front.png")):
        svg = DRAWINGS / svg_name
        png = DRAWINGS / png_name
        if not svg.exists():
            continue
        if png.exists() and png.stat().st_mtime_ns >= svg.stat().st_mtime_ns:
            continue
        try:
            subprocess.run(["rsvg-convert", "-o", str(png), str(svg)], check=True)
        except (FileNotFoundError, subprocess.CalledProcessError):
            return


def watch_drawings() -> None:
    while True:
        try:
            refresh_drawings()
        except OSError:
            pass
        time.sleep(0.4)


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
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            self.send_bytes((PIPELINE / "viewer.html").read_bytes(), "text/html; charset=utf-8")
            return
        if path == "/scene.json":
            importlib.reload(model)
            self.send_bytes(json.dumps(model.scene()).encode(), "application/json")
            return
        if path in ("/plan.svg", "/front.svg", "/plan.png", "/front.png"):
            refresh_drawings()
            drawing = DRAWINGS / path.lstrip("/")
            if not drawing.exists():
                self.send_error(404)
                return
            content_type = "image/svg+xml" if drawing.suffix == ".svg" else "image/png"
            self.send_bytes(drawing.read_bytes(), content_type)
            return
        if path == "/rev":
            refresh_drawings()
            stamp = "-".join(
                str(source.stat().st_mtime_ns)
                for source in (
                    ROOT / "layout.toml",
                    ROOT / "cad" / "model.py",
                    PIPELINE / "viewer.html",
                    PIPELINE / "make_plan.py",
                    DRAWINGS / "plan.svg",
                )
            )
            self.send_bytes(stamp.encode(), "text/plain")
            return
        self.send_error(404)


def main() -> None:
    refresh_drawings()
    threading.Thread(target=watch_drawings, daemon=True).start()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"http://{HOST}:{PORT}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
