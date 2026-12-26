#!/usr/bin/env python3
"""Render hollow-plinth hardware fit views and verify mechanical clearances."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

CONCEPTS = Path(__file__).resolve().parents[1]
ROOT = CONCEPTS.parents[1]
OUT = CONCEPTS / "current" / "photos"
sys.path.insert(0, str(ROOT / "cad"))
import model  # noqa: E402


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    layout = model.load_layout()
    for line in model.check_hardware_clearances(layout):
        print(line)

    plinth = layout["plinth"]
    cx = plinth["w"] / 2.0
    cy = plinth["d"] / 2.0

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        scad_top = model.write_hardware_scad(tmp_path / "hardware_top.scad", layout, cutaway=False)
        scad_cut = model.write_hardware_scad(tmp_path / "hardware_cutaway.scad", layout, cutaway=True)
        print(model.render_png(scad_top, OUT / "hardware-top.png", "o", f"{cx:.1f},{cy:.1f},20,0,0,0,260", "1600,1000"))
        print(model.render_png(scad_cut, OUT / "hardware-cutaway.png", "p", f"{cx:.1f},{cy - 6:.1f},26,62,0,24,420", "1600,1000"))


if __name__ == "__main__":
    main()
