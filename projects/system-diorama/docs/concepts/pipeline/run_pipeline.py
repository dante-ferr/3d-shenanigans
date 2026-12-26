#!/usr/bin/env python3
"""Rebuild the plan and three sketch photographs from layout.toml."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
CONCEPTS = PIPELINE.parent
ROOT = CONCEPTS.parents[1]
CURRENT = CONCEPTS / "current"


def run(script: Path) -> None:
    subprocess.run([sys.executable, str(script)], check=True, cwd=ROOT)


def convert(svg_name: str, png_name: str) -> None:
    subprocess.run(
        ["rsvg-convert", "-o", str(CURRENT / png_name), str(CURRENT / svg_name)],
        check=True,
    )


def main() -> None:
    CURRENT.mkdir(parents=True, exist_ok=True)
    run(PIPELINE / "make_plan.py")
    convert("plan.svg", "plan.png")
    convert("front.svg", "front.png")
    run(PIPELINE / "photograph.py")


if __name__ == "__main__":
    main()
