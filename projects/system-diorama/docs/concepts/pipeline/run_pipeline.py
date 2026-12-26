#!/usr/bin/env python3
"""Rebuild the plan, color-coded photographs, and artist prompts."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
CONCEPTS = PIPELINE.parent
ROOT = CONCEPTS.parents[1]
CURRENT = CONCEPTS / "current"
DRAWINGS = CURRENT / "drawings"
SKETCHES = CURRENT / "sketches"
STYLE = CURRENT / "style"
VIEWS = ("front-right", "front-left", "front")


def run(script: Path) -> None:
    subprocess.run([sys.executable, str(script)], check=True, cwd=ROOT)


def convert(svg_name: str, png_name: str) -> None:
    subprocess.run(
        ["rsvg-convert", "-o", str(DRAWINGS / png_name), str(DRAWINGS / svg_name)],
        check=True,
    )


def keep_style_refs() -> None:
    STYLE.mkdir(parents=True, exist_ok=True)
    for view in VIEWS:
        src = SKETCHES / f"sketch-{view}.png"
        dst = STYLE / f"style-{view}.png"
        if src.exists():
            shutil.copy2(src, dst)


def main() -> None:
    for folder in ("drawings", "photos", "sketches", "style", "prompts"):
        (CURRENT / folder).mkdir(parents=True, exist_ok=True)
    keep_style_refs()
    run(PIPELINE / "make_plan.py")
    convert("plan.svg", "plan.png")
    convert("front.svg", "front.png")
    run(PIPELINE / "photograph.py")
    run(PIPELINE / "artist_prompt.py")


if __name__ == "__main__":
    main()
