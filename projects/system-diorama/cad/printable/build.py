#!/usr/bin/env python3
"""Build CLI for all printable modular STL parts and painted verification previews."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from cad.printable.city import (
    BUILDING_GROUPS,
    generate_building_block_scad,
    generate_city_deck_apron_scad,
    generate_city_deck_main_scad,
    generate_city_deck_scad,
)
from cad.printable.common import (
    PREVIEW_DIR,
    PRINT_DIR,
    SCAD_OUT_DIR,
    export_scad_to_stl,
    inspect_stl,
    render_preview_png,
)
from cad.printable.mechanical import generate_mechanical_scad
from cad.printable.plinth import generate_plinth_scad

MECHANICAL_PARTS = ["pulley_20t", "corner_rollers", "bogie", "car", "arches", "led_harness"]
BUILDING_PARTS = list(BUILDING_GROUPS.keys())
ALL_PARTS = ["plinth_base", "city_deck_main", "city_deck_apron", *BUILDING_PARTS, *MECHANICAL_PARTS]


def scad_for_part(name: str) -> str:
    if name == "plinth_base":
        return generate_plinth_scad()
    if name == "city_deck_main":
        return generate_city_deck_main_scad()
    if name == "city_deck_apron":
        return generate_city_deck_apron_scad()
    if name == "city_deck":
        return generate_city_deck_scad()
    if name in BUILDING_GROUPS:
        return generate_building_block_scad(name)
    if name in MECHANICAL_PARTS:
        return generate_mechanical_scad(name)
    raise ValueError(f"Unknown part: {name}")


def build_part(name: str) -> dict:
    return export_scad_to_stl(scad_for_part(name), name)


def write_colored_scads() -> None:
    """Refresh colored .scad sources in scad_out/ without modifying print/*.stl."""
    SCAD_OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name in ALL_PARTS:
        (SCAD_OUT_DIR / f"{name}.scad").write_text(scad_for_part(name), encoding="utf-8")


def render_previews() -> None:
    """Write preview_colors.json and render multi-angle painted OpenSCAD preview PNGs."""
    from cad.printable.palette import generate_preview_colors_json

    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    SCAD_OUT_DIR.mkdir(parents=True, exist_ok=True)

    colors_path = generate_preview_colors_json()
    print(f"[JSON] {colors_path.relative_to(PRINT_DIR.parent)}")

    write_colored_scads()

    # Full painted assembly wrapper (plinth + split city decks + all 20 modular blocks + car + arches)
    asm_parts = ["plinth_base", "city_deck_main", "city_deck_apron", *BUILDING_PARTS, "car", "arches"]
    lines = [
        f'include <{(SCAD_OUT_DIR / f"{p}.scad").resolve()}>'
        for p in asm_parts
        if (SCAD_OUT_DIR / f"{p}.scad").exists()
    ]
    asm_scad = SCAD_OUT_DIR / "_preview_assembly.scad"
    asm_scad.write_text("\n".join(lines) + "\n", encoding="utf-8")

    plinth_scad = SCAD_OUT_DIR / "plinth_base.scad"
    deck_scad = SCAD_OUT_DIR / "city_deck.scad"
    car_scad = SCAD_OUT_DIR / "car.scad"

    views: list[tuple[Path, str, str, str]] = [
        (asm_scad, "01_assembly_front.png", "75,-360,210,75,30,38", "1400,900"),
        (asm_scad, "02_assembly_front_right.png", "340,-270,220,75,30,36", "1400,900"),
        (asm_scad, "03_assembly_front_left.png", "-190,-270,220,75,30,36", "1400,900"),
        (asm_scad, "04_assembly_back_usb.png", "20,380,145,60,40,26", "1400,900"),
        (asm_scad, "05_closeup_center_city.png", "92,-130,135,92,42,50", "1400,900"),
        (asm_scad, "06_closeup_lw_and_apron.png", "15,-185,140,28,38,48", "1400,900"),
        (asm_scad, "10_closeup_systown.png", "96,-145,42,96,0,32", "1400,900"),
    ]
    if deck_scad.exists():
        views.append((deck_scad, "11_city_deck_sockets_props.png", "260,-230,225,75,32,36", "1400,900"))
        views.append((deck_scad, "12_city_deck_underside_leds.png", "75,30,-320,75,30,36", "1400,900"))
    if plinth_scad.exists():
        views.append((plinth_scad, "07_plinth_interior_top.png", "75,30,380,75,30,16", "1400,900"))
        views.append((plinth_scad, "08_plinth_back_usb_bay.png", "45,320,105,65,45,18", "1400,900"))
    if car_scad.exists():
        views.append((car_scad, "09_closeup_car.png", "115,30,58,90.5,58.5,42.5", "1000,800"))

    for scad_file, png_name, cam, size in views:
        if scad_file.exists():
            out_png = PREVIEW_DIR / png_name
            render_preview_png(scad_file, out_png, cam, imgsize=size)
            print(f"[PNG] {out_png.relative_to(PRINT_DIR.parent)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build modular printable System Diorama STL files.")
    parser.add_argument(
        "--part",
        action="append",
        choices=ALL_PARTS,
        help="Build specific part(s). Defaults to all parts.",
    )
    parser.add_argument("--buildings", action="store_true", help="Build all 20 modular bldg_*.stl blocks.")
    parser.add_argument("--previews", action="store_true", help="Render multi-angle painted preview PNGs.")
    parser.add_argument(
        "--previews-only",
        action="store_true",
        help="Only write preview_colors.json and render painted PNGs (leaves print/*.stl untouched).",
    )
    parser.add_argument("--inspect", action="store_true", help="Inspect existing STLs in print/.")
    args = parser.parse_args()

    if args.inspect:
        for stl in sorted(PRINT_DIR.glob("*.stl")):
            print(inspect_stl(stl))
        return

    if args.previews_only:
        render_previews()
        return

    if args.part:
        targets = args.part
    elif args.buildings:
        targets = BUILDING_PARTS
    else:
        targets = ALL_PARTS

    for name in targets:
        build_part(name)

    if args.previews:
        render_previews()


if __name__ == "__main__":
    main()
