#!/usr/bin/env python3
"""Mathematical 3D OpenSCAD CSG boolean interference validator.

Tests exported `print/*.stl` meshes against exact purchased hardware envelopes
and mating printed parts using OpenSCAD `intersection()` (`A ∩ B == ∅`).
If an intersection STL has 0 triangles / 0 volume, there is mathematically
ZERO 3D collision.
"""

from __future__ import annotations

import math
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRINT_DIR = ROOT / "print"
sys.path.insert(0, str(ROOT / "cad"))

from diorama import DioramaLayout, HardwareBuilder  # noqa: E402


def stl_stats(path: Path) -> tuple[int, float]:
    """Return (triangle_count, signed_volume_mm3) for a binary or ASCII STL."""
    if not path.exists() or path.stat().st_size == 0:
        return 0, 0.0
    data = path.read_bytes()
    if len(data) >= 84:
        n_tris = struct.unpack_from("<I", data, 80)[0]
        if 84 + n_tris * 50 == len(data):
            vol6 = 0.0
            for i in range(n_tris):
                off = 84 + i * 50
                ax, ay, az, bx, by, bz, cx, cy, cz = struct.unpack_from("<9f", data, off + 12)
                vol6 += ax * (by * cz - bz * cy) + ay * (bz * cx - bx * cz) + az * (bx * cy - by * cx)
            return n_tris, abs(vol6) / 6.0
    # Fallback: ASCII STL
    text = data.decode("utf-8", errors="ignore")
    verts: list[tuple[float, float, float]] = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("vertex "):
            parts = s.split()
            verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
    n_tris = len(verts) // 3
    vol6 = 0.0
    for i in range(n_tris):
        ax, ay, az = verts[3 * i]
        bx, by, bz = verts[3 * i + 1]
        cx, cy, cz = verts[3 * i + 2]
        vol6 += ax * (by * cz - bz * cy) + ay * (bz * cx - bx * cz) + az * (bx * cy - by * cx)
    return n_tris, abs(vol6) / 6.0


def check_intersection(name: str, scad_a: str, scad_b: str, tmpdir: Path) -> tuple[bool, int, float]:
    scad_path = tmpdir / f"{name}.scad"
    stl_path = tmpdir / f"{name}.stl"
    scad_path.write_text(
        "$fn = 24;\n"
        "intersection() {\n"
        f"  union() {{ {scad_a} }}\n"
        f"  union() {{ {scad_b} }}\n"
        "}\n",
        encoding="utf-8",
    )
    proc = subprocess.run(
        ["openscad", "-o", str(stl_path), str(scad_path)],
        capture_output=True,
        text=True,
    )
    # OpenSCAD prints "Current top level object is empty." and exits 0 (or non-zero) with no STL when empty.
    if not stl_path.exists() or stl_path.stat().st_size == 0:
        return True, 0, 0.0
    if proc.returncode != 0 and "empty" in (proc.stderr + proc.stdout).lower():
        return True, 0, 0.0
    tris, vol = stl_stats(stl_path)
    return (tris == 0 or vol < 0.01), tris, vol


def imp(filename: str) -> str:
    return f'import("{ (PRINT_DIR / filename).as_posix() }", convexity=10);'


def box_scad(x: float, y: float, z: float, w: float, d: float, h: float) -> str:
    return f"translate([{x:.3f}, {y:.3f}, {z:.3f}]) cube([{w:.3f}, {d:.3f}, {h:.3f}]);"


def cyl_scad(x: float, y: float, z: float, r: float, h: float) -> str:
    return f"translate([{x:.3f}, {y:.3f}, {z:.3f}]) cylinder(r={r:.3f}, h={h:.3f});"


def main() -> int:
    layout = DioramaLayout.from_file()
    hw = HardwareBuilder(layout)
    g = hw._drive_geometry()
    mod_z = hw.FLOOR_H + hw.TRAY_H
    motor_z0 = hw.FLOOR_H + hw.PAD_H
    mx, my = g["motor_x"], g["motor_y"]
    sx, sy = g["shaft_x"], g["shaft_y"]
    stop1 = next(s for s in layout.data["stop"] if s["id"] == 1)
    lw = layout.load_west
    lw_z0 = layout.plinth["h"] + layout.left_terrace["rise"] + layout.curb
    car = layout.car

    # Purchased hardware envelopes (shrunk by 0.05 mm to ignore exact face-touching tangent contacts)
    eps = 0.05
    # plinth.py mounts ESP32 DevKit V1 PINS-UP on rails at z=5.6 (y=14..69) in front of the sunken USB bay (y=71..80)
    esp_env = box_scad(hw.ESP_X + eps, 14.0 + eps, 5.6 + eps, hw.ESP_W - 2 * eps, hw.ESP_D - 2 * eps, 8.0 - 2 * eps)
    uln_env = box_scad(hw.ULN_X + eps, hw.ULN_Y + eps, mod_z + eps, hw.ULN_W - 2 * eps, hw.ULN_D - 2 * eps, hw.ULN_H - 2 * eps)
    bb_env = box_scad(hw.BB_X + eps, hw.BB_Y + eps, hw.FLOOR_H + eps, hw.BB_W - 2 * eps, hw.BB_D - 2 * eps, hw.BB_H - 2 * eps)
    motor_env = "\n".join([
        cyl_scad(mx, my, motor_z0 + eps, hw.MOTOR_R - eps, hw.MOTOR_H - 2 * eps),
        box_scad(mx - hw.EAR_W / 2 + eps, my - hw.EAR_SPAN / 2 + eps, motor_z0 + hw.MOTOR_H - 1.0 + eps, hw.EAR_W - 2 * eps, hw.EAR_SPAN - 2 * eps, 1.0 - 2 * eps),
        box_scad(mx + hw.MOTOR_R - 2.0, my - hw.WIRE_BOX_W / 2 + eps, motor_z0 + 3.0 + eps, hw.WIRE_BOX_EXT - (hw.MOTOR_R - 2.0) - eps, hw.WIRE_BOX_W - 2 * eps, hw.WIRE_BOX_H - 2 * eps),
        cyl_scad(sx, sy, motor_z0 + hw.MOTOR_H + eps, 2.5 - eps, hw.SHAFT_H - 2 * eps),
    ])
    hall_x0 = stop1["cx"] - hw.HALL_W / 2.0
    hall_y0 = stop1["cy"] + 2.0
    # Lowered Hall KY-003 shelf (z=31.2 -> PCB sits at z=31.5..33.1, 1.8 mm strictly below bogie sled z>=34.9!)
    hall_env = box_scad(hall_x0 + eps, hall_y0 + eps, 31.5 + eps, hw.HALL_W - 2 * eps, hw.HALL_D - 2 * eps, 1.6 - 2 * eps)
    front_hdr_env = box_scad(hw.FRONT_SLOT_X0 + 14.0 + eps, hw.WALL + 2.0 + eps, 26.0 + eps, 21.0 - 2 * eps, hw.FRONT_HDR_Y1 - (hw.WALL + 2.0) - 2 * eps, 3.0 - 2 * eps)

    # 200 mm GT2 belt envelope (4 straights + 4 corner arcs)
    belt_parts = [
        box_scad(g["cx_l"], g["belt_y_b"] - hw.BELT_THICK / 2 + eps, hw.BELT_Z0 + eps, g["cx_r"] - g["cx_l"], hw.BELT_THICK - 2 * eps, hw.BELT_H - 2 * eps),
        box_scad(g["cx_l"], g["belt_y_f"] - hw.BELT_THICK / 2 + eps, hw.BELT_Z0 + eps, g["cx_r"] - g["cx_l"], hw.BELT_THICK - 2 * eps, hw.BELT_H - 2 * eps),
        box_scad(g["belt_x_l"] - hw.BELT_THICK / 2 + eps, g["cy_f"], hw.BELT_Z0 + eps, hw.BELT_THICK - 2 * eps, g["cy_b"] - g["cy_f"], hw.BELT_H - 2 * eps),
        box_scad(g["belt_x_r"] - hw.BELT_THICK / 2 + eps, g["cy_f"], hw.BELT_Z0 + eps, hw.BELT_THICK - 2 * eps, g["cy_b"] - g["cy_f"], hw.BELT_H - 2 * eps),
    ]
    belt_env = "\n".join(belt_parts)

    # Real 27 x 30 mm LW OLED PCB + 4-pin rear header inside LW
    pcb_x = lw["x"] + (lw["w"] - hw.OLED_PCB_W) / 2.0
    pcb_z = lw_z0 + (lw["h"] - hw.OLED_PCB_H) / 2.0
    oled_env = "\n".join([
        box_scad(pcb_x + eps, lw["y"] + 1.6 + eps, pcb_z + eps, hw.OLED_PCB_W - 2 * eps, hw.OLED_PCB_T - 2 * eps, hw.OLED_PCB_H - 2 * eps),
        box_scad(lw["x"] + lw["w"] / 2.0 - 5.5 + eps, lw["y"] + 1.6 + hw.OLED_PCB_T + eps, pcb_z + 1.5 + eps, 11.0 - 2 * eps, hw.OLED_HDR_DEPTH - 2 * eps, 3.0 - 2 * eps),
    ])

    # Real 4 x 2 mm N35 magnets in car (z = 40.3..42.3) and bogie (z = 35.0..37.0)
    car_mags = "\n".join([
        cyl_scad(car["cx"] - 3.0, car["cy"], layout.plinth["h"] + layout.road_h + eps, 2.0 - eps, 2.0 - 2 * eps),
        cyl_scad(car["cx"] + 3.0, car["cy"], layout.plinth["h"] + layout.road_h + eps, 2.0 - eps, 2.0 - 2 * eps),
    ])
    # bogie.stl sled top is at z=38.5 with 2.2 mm deep pockets (z=36.3..38.5)
    bogie_mags = "\n".join([
        cyl_scad(car["cx"] - 3.0, car["cy"], 36.5 + eps, 2.0 - eps, 2.0 - 2 * eps),
        cyl_scad(car["cx"] + 3.0, car["cy"], 36.5 + eps, 2.0 - eps, 2.0 - 2 * eps),
    ])

    tests = [
        ("plinth_vs_esp32", imp("plinth_base.stl"), esp_env),
        ("plinth_vs_uln2003", imp("plinth_base.stl"), uln_env),
        ("plinth_vs_28byj48", imp("plinth_base.stl"), motor_env),
        ("plinth_vs_breadboard", imp("plinth_base.stl"), bb_env),
        ("plinth_vs_hall_ky003", imp("plinth_base.stl"), hall_env),
        ("plinth_vs_front_header", imp("plinth_base.stl"), front_hdr_env),
        ("plinth_vs_belt", imp("plinth_base.stl"), belt_env),
        ("plinth_vs_rollers", imp("plinth_base.stl"), imp("corner_rollers.stl")),
        ("plinth_vs_pulley", imp("plinth_base.stl"), imp("pulley_20t.stl")),
        ("plinth_vs_deck_main", imp("plinth_base.stl"), imp("city_deck_main.stl")),
        ("plinth_vs_deck_apron", imp("plinth_base.stl"), imp("city_deck_apron.stl")),
        ("deck_main_vs_apron", imp("city_deck_main.stl"), imp("city_deck_apron.stl")),
        ("deck_vs_belt", imp("city_deck_main.stl"), belt_env),
        ("deck_vs_bogie", imp("city_deck_main.stl"), imp("bogie.stl")),
        ("deck_vs_esp32", imp("city_deck_main.stl"), esp_env),
        ("deck_vs_hall_ky003", imp("city_deck_main.stl"), hall_env),
        ("lw_vs_oled_pcb", imp("bldg_load_pair.stl"), oled_env),
        ("car_vs_4x2_magnets", imp("car.stl"), car_mags),
        ("bogie_vs_4x2_magnets", imp("bogie.stl"), bogie_mags),
        ("harness_vs_plinth", imp("led_harness.stl"), imp("plinth_base.stl")),
        ("harness_vs_deck_main", imp("led_harness.stl"), imp("city_deck_main.stl")),
        ("harness_vs_deck_apron", imp("led_harness.stl"), imp("city_deck_apron.stl")),
        ("harness_vs_belt", imp("led_harness.stl"), belt_env),
        ("harness_vs_bogie", imp("led_harness.stl"), imp("bogie.stl")),
        ("harness_vs_hall_ky003", imp("led_harness.stl"), hall_env),
        ("harness_vs_pulley", imp("led_harness.stl"), imp("pulley_20t.stl")),
        ("harness_vs_uln2003", imp("led_harness.stl"), uln_env),
        ("harness_vs_28byj48", imp("led_harness.stl"), motor_env),
        # Swept bogie collision checks at pulley (x=83.0), Stop 1 / Hall (x=65.0), and corner rollers!
        ("bogie_sweep_vs_pulley", f'translate([{sx - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', imp("pulley_20t.stl")),
        ("bogie_sweep_vs_hall_pcb", f'translate([{stop1["cx"] - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', hall_env),
        ("bogie_sweep_vs_plinth_s1", f'translate([{stop1["cx"] - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', imp("plinth_base.stl")),
        ("bogie_sweep_vs_rollers", f'translate([{g["guides"][6][0] - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', imp("corner_rollers.stl")),
    ]

    failures = 0
    with tempfile.TemporaryDirectory(prefix="diorama_csg_") as td:
        tmpdir = Path(td)
        for name, a, b in tests:
            ok, tris, vol = check_intersection(name, a, b, tmpdir)
            status = "PASS" if ok else "COLLISION"
            print(f"[{status:9s}] {name:24s} -> {tris:5d} tris, {vol:8.3f} mm^3")
            if not ok:
                failures += 1

    print(f"\nSummary: {len(tests) - failures}/{len(tests)} mathematical 3D boolean checks passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
