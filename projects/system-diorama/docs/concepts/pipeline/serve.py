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
MODEL_PATH = ROOT / "cad" / "model.py"
DIORAMA_DIR = ROOT / "cad" / "diorama"
PLAN_PATH = PIPELINE / "make_plan.py"
DRAWINGS_DIR = PIPELINE / "drawings"
LAYOUT_PATH = ROOT / "layout.toml"
sys.path.insert(0, str(ROOT / "cad"))
sys.path.insert(0, str(PIPELINE))
import make_plan  # noqa: E402
import model  # noqa: E402

HOST = "127.0.0.1"
PORT = 8765

MODEL_RELOAD_ORDER = (
    "diorama.palette",
    "diorama.geometry",
    "diorama.layout",
    "diorama.city",
    "diorama.hardware",
    "diorama.scad",
    "diorama",
    "model",
)
PLAN_RELOAD_ORDER = (
    "drawings.canvas",
    "drawings.plan",
    "drawings.front",
    "drawings",
    "make_plan",
)


def _model_sources() -> list[Path]:
    return [MODEL_PATH, *sorted(DIORAMA_DIR.glob("*.py"))]


def _plan_sources() -> list[Path]:
    return [PLAN_PATH, *sorted(DRAWINGS_DIR.glob("*.py"))]


def _max_mtime(paths: list[Path]) -> int | None:
    stamps = [_mtime(p) for p in paths]
    valid = [s for s in stamps if s is not None]
    return max(valid) if valid else None


def _mtime(path: Path) -> int | None:
    try:
        return path.stat().st_mtime_ns
    except OSError:
        return None


_lock = threading.Lock()
_model_mtime = _max_mtime(_model_sources())
_plan_mtime = _max_mtime(_plan_sources())
_last_scene = json.dumps(model.scene()).encode()
_last_rev = ""
_last_error = ""


def log_skip(exc: BaseException) -> None:
    global _last_error
    message = f"{type(exc).__name__}: {exc}"
    if message != _last_error:
        print(f"live reload skipped: {message}", flush=True)
        _last_error = message


def clear_skip() -> None:
    global _last_error
    _last_error = ""


def _reload_modules(names: tuple[str, ...]) -> None:
    for name in names:
        if name in sys.modules:
            importlib.reload(sys.modules[name])


def reload_sources() -> None:
    """Reload model/diorama and make_plan/drawings packages when any source changes."""
    global model, make_plan, _model_mtime, _plan_mtime

    model_sources = _model_sources()
    model_mtime = _max_mtime(model_sources)
    if model_mtime is not None and model_mtime != _model_mtime:
        for path in model_sources:
            compile(path.read_text(), str(path), "exec")
        _reload_modules(MODEL_RELOAD_ORDER)
        model = sys.modules["model"]
        make_plan.model = model
        _model_mtime = model_mtime

    plan_sources = _plan_sources()
    plan_mtime = _max_mtime(plan_sources)
    if plan_mtime is not None and plan_mtime != _plan_mtime:
        for path in plan_sources:
            compile(path.read_text(), str(path), "exec")
        _reload_modules(PLAN_RELOAD_ORDER)
        make_plan = sys.modules["make_plan"]
        make_plan.model = model
        _plan_mtime = plan_mtime


def refresh_drawings() -> None:
    make_plan.ensure_drawings()
    for svg_name, png_name in (("plan.svg", "plan.png"), ("front.svg", "front.png")):
        svg = DRAWINGS / svg_name
        png = DRAWINGS / png_name
        if not svg.exists():
            continue
        if png.exists() and png.stat().st_mtime_ns >= svg.stat().st_mtime_ns:
            continue
        tmp = png.with_name(png.name + ".tmp")
        try:
            subprocess.run(["rsvg-convert", "-o", str(tmp), str(svg)], check=True)
            tmp.replace(png)
        except (FileNotFoundError, subprocess.CalledProcessError, OSError):
            if tmp.exists():
                tmp.unlink()
            return


def current_scene() -> bytes:
    global _last_scene
    reload_sources()
    _last_scene = json.dumps(model.scene()).encode()
    clear_skip()
    return _last_scene


def current_rev() -> str:
    global _last_rev
    reload_sources()
    refresh_drawings()
    stamps = []
    for source in (
        LAYOUT_PATH,
        *_model_sources(),
        PIPELINE / "viewer.html",
        *_plan_sources(),
        DRAWINGS / "plan.svg",
    ):
        mtime = _mtime(source)
        if mtime is None:
            if _last_rev:
                return _last_rev
            raise FileNotFoundError(source)
        stamps.append(str(mtime))
    _last_rev = "-".join(stamps)
    clear_skip()
    return _last_rev


def watch_drawings() -> None:
    while True:
        try:
            with _lock:
                reload_sources()
                refresh_drawings()
        except Exception as exc:
            log_skip(exc)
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

    def send_unavailable(self) -> None:
        self.send_error(503, "Live model is reloading")

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        try:
            if path in ("/", "/index.html"):
                self.send_bytes((PIPELINE / "viewer.html").read_bytes(), "text/html; charset=utf-8")
                return
            if path == "/scene.json":
                with _lock:
                    try:
                        body = current_scene()
                    except Exception as exc:
                        log_skip(exc)
                        self.send_unavailable()
                        return
                self.send_bytes(body, "application/json")
                return
            if path in ("/plan.svg", "/front.svg", "/plan.png", "/front.png"):
                with _lock:
                    try:
                        reload_sources()
                        refresh_drawings()
                    except Exception as exc:
                        log_skip(exc)
                    drawing = DRAWINGS / path.lstrip("/")
                    if not drawing.exists():
                        self.send_error(404)
                        return
                    body = drawing.read_bytes()
                content_type = "image/svg+xml" if drawing.suffix == ".svg" else "image/png"
                self.send_bytes(body, content_type)
                return
            if path == "/rev":
                with _lock:
                    try:
                        stamp = current_rev()
                    except Exception as exc:
                        log_skip(exc)
                        if not _last_rev:
                            self.send_unavailable()
                            return
                        stamp = _last_rev
                self.send_bytes(stamp.encode(), "text/plain")
                return
            self.send_error(404)
        except Exception as exc:
            log_skip(exc)
            if not self.wfile.closed:
                try:
                    self.send_unavailable()
                except Exception:
                    pass


def main() -> None:
    try:
        with _lock:
            refresh_drawings()
            current_rev()
    except Exception as exc:
        log_skip(exc)
    threading.Thread(target=watch_drawings, daemon=True).start()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"http://{HOST}:{PORT}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
