#!/usr/bin/env python3
"""Photograph the sketch model from three desk cameras."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

CONCEPTS = Path(__file__).resolve().parents[1]
ROOT = CONCEPTS.parents[1]
OUT = CONCEPTS / "current" / "photos"
sys.path.insert(0, str(ROOT / "cad"))
import model  # noqa: E402


def cameras(layout: dict) -> dict[str, tuple[str, str, str]]:
    plinth = layout["plinth"]
    apron = layout["apron"]
    cx = plinth["w"] / 2
    cy = (apron["y"] + plinth["d"]) / 2
    return {
        "photo-front-right": ("p", f"{cx:.1f},{cy - 8:.1f},48,58,0,28,560", "1600,1000"),
        "photo-front-left": ("p", f"{cx:.1f},{cy - 8:.1f},48,58,0,-28,560", "1600,1000"),
        "photo-front": ("p", f"{cx:.1f},{cy:.1f},80,50,0,0,580", "1600,1000"),
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    layout = model.load_layout()
    with tempfile.TemporaryDirectory() as tmp:
        scad = model.write_scad(Path(tmp) / "massing.scad", layout)
        for name, (projection, camera, imgsize) in cameras(layout).items():
            print(model.render_png(scad, OUT / f"{name}.png", projection, camera, imgsize))


if __name__ == "__main__":
    main()
