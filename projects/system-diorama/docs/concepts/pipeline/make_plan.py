#!/usr/bin/env python3
"""Render a to-scale plan and front elevation from layout.toml via drawings/."""

from __future__ import annotations

import sys
from pathlib import Path

CONCEPTS = Path(__file__).resolve().parents[1]
ROOT = CONCEPTS.parents[1]
LAYOUT = ROOT / "layout.toml"
CAD_DIR = ROOT / "cad"
DRAWINGS_DIR = Path(__file__).resolve().parent / "drawings"
OUT = CONCEPTS / "current" / "drawings"
sys.path.insert(0, str(CAD_DIR))
import model  # noqa: E402
from diorama import DioramaLayout  # noqa: E402
from drawings import FrontDrawing, PlanDrawing, write_atomic  # noqa: E402


def load_layout() -> dict:
    return model.load_layout()


def plan_svg(layout: dict | DioramaLayout) -> str:
    return PlanDrawing(DioramaLayout.ensure(layout)).render()


def front_svg(layout: dict | DioramaLayout) -> str:
    return FrontDrawing(DioramaLayout.ensure(layout)).render()


def write_drawings(layout: dict | DioramaLayout | None = None) -> tuple[Path, Path]:
    inst = DioramaLayout.ensure(layout)
    inst.assert_stops_centered()
    OUT.mkdir(parents=True, exist_ok=True)
    plan = OUT / "plan.svg"
    front = OUT / "front.svg"
    write_atomic(plan, PlanDrawing(inst).render())
    write_atomic(front, FrontDrawing(inst).render())
    return plan, front


def _source_paths() -> list[Path]:
    paths = [LAYOUT, CAD_DIR / "model.py", Path(__file__).resolve()]
    paths.extend(sorted((CAD_DIR / "diorama").glob("*.py")))
    paths.extend(sorted(DRAWINGS_DIR.glob("*.py")))
    return paths


def drawings_stale() -> bool:
    newest = max(path.stat().st_mtime_ns for path in _source_paths())
    for name in ("plan.svg", "front.svg"):
        path = OUT / name
        if not path.exists() or path.stat().st_mtime_ns < newest:
            return True
    return False


def ensure_drawings() -> None:
    if drawings_stale():
        write_drawings()


def main() -> None:
    write_drawings()


if __name__ == "__main__":
    main()
