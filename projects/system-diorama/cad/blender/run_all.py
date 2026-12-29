#!/usr/bin/env python3
"""Headless Blender pipeline runner for all 22 decorative System Diorama STLs.

Usage:
  blender --background --python projects/system-diorama/cad/blender/run_all.py
  blender --background --python projects/system-diorama/cad/blender/run_all.py -- --only car arches bldg_monument
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

CAD_DIR = Path(__file__).resolve().parents[1]
if str(CAD_DIR) not in sys.path:
    sys.path.insert(0, str(CAD_DIR))

from blender.common import ensure_base_scad_snapshot
from blender.sculpt_arches import build_arches
from blender.sculpt_buildings import build_building_group
from blender.sculpt_car import build_car
from blender.sculpt_display_frame import build_display_frame
from blender.sculpt_monument import build_monument
from blender.sculpt_plinth import build_plinth
from printable.city import BUILDING_GROUPS

ALL_DECORATIVE_PARTS = ["plinth_base", "display_frame", "car", "bldg_monument", "arches"] + [
    g for g in BUILDING_GROUPS if g != "bldg_monument"
]


def main() -> int:
    # Blender passes script args after '--'
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Run Blender sculpt-polish pipeline on decorative STLs.")
    parser.add_argument("--only", nargs="+", choices=ALL_DECORATIVE_PARTS, help="Specific parts to build.")
    args = parser.parse_args(argv)

    ensure_base_scad_snapshot()
    targets = args.only or ALL_DECORATIVE_PARTS
    t0 = time.time()
    print(f"Running Blender sculpt-polish pipeline for {len(targets)} decorative part(s)...\n")

    for name in targets:
        if name == "plinth_base":
            build_plinth()
        elif name == "display_frame":
            build_display_frame()
        elif name == "car":
            build_car()
        elif name == "bldg_monument":
            build_monument()
        elif name == "arches":
            build_arches()
        else:
            build_building_group(name)

    elapsed = time.time() - t0
    print(f"\nCompleted {len(targets)} decorative STL(s) in {elapsed:.1f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
