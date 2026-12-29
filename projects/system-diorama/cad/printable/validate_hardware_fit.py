#!/usr/bin/env python3
"""Mathematical 3D OpenSCAD CSG boolean interference validator.

Tests exported `print/*.stl` meshes against exact purchased hardware envelopes
and mating printed parts using OpenSCAD `intersection()` (`A ∩ B == ∅`).
If an intersection STL has 0 triangles / 0 volume, there is mathematically
ZERO 3D collision.

The `bogie_path_vs_*` checks clamp `bogie.stl` to the belt every 1 mm around
the whole 200 mm loop, turned to the belt tangent, and test the union of those
poses against every static part. The path mesh is cached under
`$XDG_CACHE_HOME/system-diorama/` until `bogie.stl` or the belt geometry changes.
"""

from __future__ import annotations

import hashlib
import math
import os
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


def _blender_manifold_intersect(name: str, scad_a: str, scad_b: str, tmpdir: Path) -> tuple[bool, int, float]:
    """Exact Blender MANIFOLD 3D boolean fallback when OpenSCAD CGAL crashes on a complex STL."""
    import re
    def _to_stl(scad_src: str, tag: str) -> Path:
        m = re.fullmatch(r'\s*import\("([^"]+)",\s*convexity=\d+\);\s*', scad_src)
        if m:
            return Path(m.group(1))
        sp = tmpdir / f"{name}_{tag}.scad"
        op = tmpdir / f"{name}_{tag}.stl"
        sp.write_text(f"$fn = 24;\nunion() {{ {scad_src} }}\n", encoding="utf-8")
        subprocess.run(["openscad", "-o", str(op), str(sp)], check=True, capture_output=True, text=True)
        return op

    stl_a = _to_stl(scad_a, "a")
    stl_b = _to_stl(scad_b, "b")
    expr = (
        "import bpy, bmesh\n"
        "bpy.ops.wm.read_factory_settings(use_empty=True)\n"
        f"bpy.ops.wm.stl_import(filepath={str(stl_a)!r})\n"
        "a = bpy.context.selected_objects[0]\n"
        f"bpy.ops.wm.stl_import(filepath={str(stl_b)!r})\n"
        "b = bpy.context.selected_objects[0]\n"
        "m = a.modifiers.new('Bool', 'BOOLEAN')\n"
        "m.operation = 'INTERSECT'\n"
        "m.solver = 'EXACT'\n"
        "m.object = b\n"
        "bpy.context.view_layer.objects.active = a\n"
        "bpy.ops.object.modifier_apply(modifier=m.name)\n"
        "bm = bmesh.new()\n"
        "bm.from_mesh(a.data)\n"
        "print(f'BLENDER_BOOL {len(bm.faces)} {abs(bm.calc_volume()):.6f}')\n"
        "bm.free()\n"
    )
    res = subprocess.run(["blender", "--background", "--python-expr", expr], capture_output=True, text=True)
    for line in (res.stdout + "\n" + res.stderr).splitlines():
        if line.startswith("BLENDER_BOOL "):
            _, f_s, v_s = line.split()
            tris, vol = int(f_s), float(v_s)
            return (tris == 0 or vol < 0.01), tris, vol
    raise RuntimeError(f"Blender MANIFOLD boolean failed for '{name}':\n{res.stderr.strip()}")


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
    diag = (proc.stderr or "") + (proc.stdout or "")
    diag_l = diag.lower()
    # Never silently treat a CGAL mesh crash as "empty intersection" — run exact Blender MANIFOLD boolean instead!
    if "not closed" in diag_l or "not a valid 2-manifold" in diag_l or "error:" in diag_l:
        return _blender_manifold_intersect(name, scad_a, scad_b, tmpdir)
    # OpenSCAD prints "Current top level object is empty." when A ∩ B == ∅.
    if not stl_path.exists() or stl_path.stat().st_size == 0:
        if "empty" in diag_l:
            return True, 0, 0.0
        raise RuntimeError(f"OpenSCAD produced no STL for '{name}' without reporting empty:\n{diag.strip()}")
    if proc.returncode != 0 and "empty" in diag_l:
        return True, 0, 0.0
    tris, vol = stl_stats(stl_path)
    return (tris == 0 or vol < 0.01), tris, vol


def imp(filename: str) -> str:
    return f'import("{ (PRINT_DIR / filename).as_posix() }", convexity=10);'


def box_scad(x: float, y: float, z: float, w: float, d: float, h: float) -> str:
    return f"translate([{x:.3f}, {y:.3f}, {z:.3f}]) cube([{w:.3f}, {d:.3f}, {h:.3f}]);"


def cyl_scad(x: float, y: float, z: float, r: float, h: float) -> str:
    return f"translate([{x:.3f}, {y:.3f}, {z:.3f}]) cylinder(r={r:.3f}, h={h:.3f});"


PATH_STEP_MM = 1.0


def belt_loop_poses(g: dict, step: float = PATH_STEP_MM) -> list[tuple[float, float, float]]:
    """Belt centerline points (x, y, outward normal in degrees) spaced <= `step` mm around the whole loop."""
    r = g["r_belt"]
    cx_l, cx_r, cy_f, cy_b = g["cx_l"], g["cx_r"], g["cy_f"], g["cy_b"]
    arc_len = r * math.pi / 2.0
    # Back straight runs -X from the back-right corner, then the loop continues counterclockwise.
    segments = [
        ("line", (cx_r, cy_b + r), (cx_l, cy_b + r), 90.0, cx_r - cx_l),
        ("arc", (cx_l, cy_b), 90.0, 180.0, arc_len),
        ("line", (cx_l - r, cy_b), (cx_l - r, cy_f), 180.0, cy_b - cy_f),
        ("arc", (cx_l, cy_f), 180.0, 270.0, arc_len),
        ("line", (cx_l, cy_f - r), (cx_r, cy_f - r), 270.0, cx_r - cx_l),
        ("arc", (cx_r, cy_f), 270.0, 360.0, arc_len),
        ("line", (cx_r + r, cy_f), (cx_r + r, cy_b), 0.0, cy_b - cy_f),
        ("arc", (cx_r, cy_b), 0.0, 90.0, arc_len),
    ]
    poses: list[tuple[float, float, float]] = []
    for kind, a, b, c, length in segments:
        n = max(1, math.ceil(length / step))
        for i in range(n):
            t = i / n
            if kind == "line":
                poses.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, c))
            else:
                ang = b + (c - b) * t
                poses.append((a[0] + r * math.cos(math.radians(ang)), a[1] + r * math.sin(math.radians(ang)), ang))
    return poses


def bogie_path_scad(g: dict, rest_x: float, rest_y: float, chunk: int = 8) -> str:
    """Union of `bogie.stl` clamped to every sampled belt point, turned to the local belt tangent."""
    poses = belt_loop_poses(g)
    body = (
        f"translate([p[0], p[1], 0]) rotate([0, 0, p[2]]) translate([{-rest_x:.3f}, {-rest_y:.3f}, 0]) "
        f"{imp('bogie.stl')}"
    )
    # Small nested unions keep CGAL from re-merging one ever-growing polyhedron 200 times.
    groups = []
    for i in range(0, len(poses), chunk):
        pts = ", ".join(f"[{x:.3f}, {y:.3f}, {a - 90.0:.3f}]" for x, y, a in poses[i : i + chunk])
        groups.append(f"  for (p = [{pts}]) {body}")
    return "union() {\n" + "\n".join(groups) + "\n}"


def render_scad(scad: str, out: Path) -> None:
    src = out.with_suffix(".scad")
    src.write_text(scad + "\n", encoding="utf-8")
    proc = subprocess.run(["openscad", "-o", str(out), str(src)], capture_output=True, text=True)
    if proc.returncode != 0 or not out.exists() or out.stat().st_size == 0:
        raise RuntimeError(f"OpenSCAD failed to render {out.name}:\n{proc.stderr}")


def bogie_path_stl(g: dict, rest_x: float, rest_y: float) -> Path:
    """Render the full-loop bogie path once per bogie mesh + belt geometry; later runs reuse the cached STL."""
    scad = bogie_path_scad(g, rest_x, rest_y)
    key = hashlib.sha256((PRINT_DIR / "bogie.stl").read_bytes() + scad.encode()).hexdigest()[:16]
    cache_dir = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "system-diorama"
    out = cache_dir / f"bogie_path_{key}.stl"
    if out.exists() and out.stat().st_size > 0:
        return out
    cache_dir.mkdir(parents=True, exist_ok=True)
    print("Rendering full-loop bogie path (CGAL, several minutes; cached afterwards)...", flush=True)
    tmp = cache_dir / f"bogie_path_{key}.tmp.stl"
    render_scad(scad, tmp)
    tmp.with_suffix(".scad").unlink(missing_ok=True)
    tmp.replace(out)
    return out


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
    hall_y0 = stop1["cy"] + 4.0
    # Lowered & shifted-back Hall KY-003 shelf (y=62.5..77.5, z=31.5..33.1; clears bogie sled AND A3144 tip!)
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

    # Real 27 x 30 mm LW OLED PCB + 14 x 25 mm front glass + 4-pin rear header inside LW
    # Aligned to LW's front window cutout (win_z = 48.80..74.20 -> glass 49.00..74.00, PCB 46.50..76.50)
    lw_h = float(lw["h"])
    lw_body_h = lw_h - 5.5
    win_h = float(lw["display_h"]) + 0.4
    win_z = min(max(lw_z0 + (lw_h - win_h) / 2.0 - 0.8, lw_z0 + 2.0), lw_z0 + lw_body_h - win_h - 1.0)
    glass_x = lw["x"] + (lw["w"] - hw.OLED_GLASS_W) / 2.0
    glass_z = win_z + (win_h - hw.OLED_GLASS_H) / 2.0
    pcb_x = lw["x"] + (lw["w"] - hw.OLED_PCB_W) / 2.0
    pcb_z = glass_z - (hw.OLED_PCB_H - hw.OLED_GLASS_H) / 2.0
    oled_env = "\n".join([
        box_scad(pcb_x + eps, lw["y"] + 1.6 + eps, pcb_z + eps, hw.OLED_PCB_W - 2 * eps, hw.OLED_PCB_T - 2 * eps, hw.OLED_PCB_H - 2 * eps),
        box_scad(glass_x + eps, lw["y"] + 0.3 + eps, glass_z + eps, hw.OLED_GLASS_W - 2 * eps, 1.3 - 2 * eps, hw.OLED_GLASS_H - 2 * eps),
        box_scad(lw["x"] + lw["w"] / 2.0 - 5.5 + eps, lw["y"] + 1.6 + hw.OLED_PCB_T + eps, pcb_z + 1.5 + eps, 11.0 - 2 * eps, hw.OLED_HDR_DEPTH - 2 * eps, 3.0 - 2 * eps),
    ])

    # Real 4 x 2 mm N35 magnets in car (z = 40.3..42.3) and bogie (z = 35.0..37.0)
    car_mags = "\n".join([
        cyl_scad(car["cx"] - 3.0, car["cy"], layout.plinth["h"] + layout.road_h + eps, 2.0 - eps, 2.0 - 2 * eps),
        cyl_scad(car["cx"] + 3.0, car["cy"], layout.plinth["h"] + layout.road_h + eps, 2.0 - eps, 2.0 - 2 * eps),
    ])
    # Real 2.0" ST7789 SPI display module (51 x 35 mm PCB in rear recess + 40.8 x 30.6 mm glass in bezel window)
    pose = layout.display_pose
    tilt_deg = math.degrees(pose["tilt"])
    t_frame = 4.4
    st7789_pcb_x = (pose["w"] - pose["module_w"]) / 2.0
    st7789_pcb_z = (pose["h"] - 35.0) / 2.0
    st7789_scr_x = (pose["w"] - pose["screen_w"]) / 2.0
    st7789_scr_z = (pose["h"] - pose["screen_h"]) / 2.0
    st7789_env = (
        f"translate([{pose['x']:.3f}, {pose['y']:.3f}, {pose['z']:.3f}]) "
        f"rotate([-{tilt_deg:.3f}, 0, 0]) {{\n"
        f"  {box_scad(st7789_pcb_x + eps, -(t_frame - 1.8) + eps, st7789_pcb_z + eps, pose['module_w'] - 2 * eps, 1.6 - 2 * eps, 35.0 - 2 * eps)}\n"
        f"  {box_scad(st7789_scr_x + eps, -t_frame + eps, st7789_scr_z + eps, pose['screen_w'] - 2 * eps, 1.8 - 2 * eps, pose['screen_h'] - 2 * eps)}\n"
        f"}}"
    )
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
        ("plinth_vs_se_cellar", imp("plinth_base.stl"), imp("se_cellar.stl")),
        ("deck_main_vs_se_cellar", imp("city_deck_main.stl"), imp("se_cellar.stl")),
        ("deck_apron_vs_se_cellar", imp("city_deck_apron.stl"), imp("se_cellar.stl")),
        ("plinth_vs_display_frame", imp("plinth_base.stl"), imp("display_frame.stl")),
        ("apron_vs_display_frame", imp("city_deck_apron.stl"), imp("display_frame.stl")),
        ("display_frame_vs_st7789", imp("display_frame.stl"), st7789_env),
        ("deck_main_vs_apron", imp("city_deck_main.stl"), imp("city_deck_apron.stl")),
        ("deck_vs_belt", imp("city_deck_main.stl"), belt_env),
        ("deck_vs_bogie", imp("city_deck_main.stl"), imp("bogie.stl")),
        ("deck_vs_esp32", imp("city_deck_main.stl"), esp_env),
        ("deck_vs_hall_ky003", imp("city_deck_main.stl"), hall_env),
        ("lw_vs_oled_pcb", imp("bldg_load_pair.stl"), oled_env),
        ("deck_vs_oled", imp("city_deck_main.stl"), oled_env),
        ("car_vs_4x2_magnets", imp("car.stl"), car_mags),
        ("bogie_vs_4x2_magnets", imp("bogie.stl"), bogie_mags),
        ("harness_vs_plinth", imp("led_harness.stl"), imp("plinth_base.stl")),
        ("harness_vs_deck_main", imp("led_harness.stl"), imp("city_deck_main.stl")),
        ("harness_vs_deck_apron", imp("led_harness.stl"), imp("city_deck_apron.stl")),
        ("harness_vs_belt", imp("led_harness.stl"), belt_env),
        ("harness_vs_bogie", imp("led_harness.stl"), imp("bogie.stl")),
        ("harness_vs_hall_ky003", imp("led_harness.stl"), hall_env),
        ("harness_vs_pulley", imp("led_harness.stl"), imp("pulley_20t.stl")),
        ("harness_vs_rollers", imp("led_harness.stl"), imp("corner_rollers.stl")),
        ("harness_vs_uln2003", imp("led_harness.stl"), uln_env),
        ("harness_vs_28byj48", imp("led_harness.stl"), motor_env),
        # Swept bogie collision checks at pulley (x=83.0), Stop 1 / Hall (x=65.0), and corner rollers!
        ("bogie_sweep_vs_pulley", f'translate([{sx - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', imp("pulley_20t.stl")),
        ("bogie_sweep_vs_hall_pcb", f'translate([{stop1["cx"] - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', hall_env),
        ("bogie_sweep_vs_plinth_s1", f'translate([{stop1["cx"] - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', imp("plinth_base.stl")),
        ("bogie_sweep_vs_rollers", f'translate([{g["guides"][6][0] - car["cx"]:.3f}, 0, 0]) {imp("bogie.stl")}', imp("corner_rollers.stl")),
        # West-straight swept bogie sled (x=50.6..56.4, y=32..48, z=34.9..38.5) vs led_harness #13 chimney!
        ("bogie_west_vs_harness", box_scad(50.6 + eps, 32.0 + eps, 34.9 + eps, 5.8 - 2 * eps, 16.0 - 2 * eps, 3.6 - 2 * eps), imp("led_harness.stl")),
        # Real 16.7 x 10.0 x 2.0 mm WS2812B strip-fit checks inside LW terrace pocket + all 6 group-LED chambers/cradles!
        ("strip_00_lw_in_deck", box_scad(19.0 - 8.35 + eps, 70.5 - 5.0 + eps, 40.30 + eps, 16.7 - 2 * eps, 10.0 - 2 * eps, 2.35 - 2 * eps), imp("city_deck_main.stl")),
        ("strip_03_b1w2_in_harness", box_scad(87.3 - 8.35 + eps, 68.5 - 5.0 + eps, 33.75 + eps, 16.7 - 2 * eps, 10.0 - 2 * eps, 2.0 - 2 * eps), imp("led_harness.stl")),
        ("strip_08_s5rf_in_harness", box_scad(138.7 - 5.0 + eps, 19.3 - 8.35 + eps, 33.75 + eps, 10.0 - 2 * eps, 16.7 - 2 * eps, 2.0 - 2 * eps), imp("led_harness.stl")),
        ("strip_10_apron_e2_in_harness", box_scad(121.5 - 8.35 + eps, -11.0 - 5.0 + eps, 10.05 + eps, 16.7 - 2 * eps, 10.0 - 2 * eps, 2.0 - 2 * eps), imp("led_harness.stl")),
        ("strip_11_apron_e1_in_harness", box_scad(99.0 - 8.35 + eps, -11.0 - 5.0 + eps, 10.05 + eps, 16.7 - 2 * eps, 10.0 - 2 * eps, 2.0 - 2 * eps), imp("led_harness.stl")),
        ("strip_16_apron_w_in_harness", box_scad(11.0 - 8.35 + eps, -10.5 - 5.0 + eps, 10.05 + eps, 16.7 - 2 * eps, 10.0 - 2 * eps, 2.0 - 2 * eps), imp("led_harness.stl")),
        ("strip_18_n9e9_in_harness", box_scad(66.2 - 5.0 + eps, 40.2 - 8.35 + eps, 35.15 + eps, 10.0 - 2 * eps, 16.7 - 2 * eps, 2.0 - 2 * eps), imp("led_harness.stl")),
    ]

    # Full-loop bogie path: every obstacle the clamped bogie can pass while the belt makes one revolution.
    path_obstacles = [
        ("plinth", imp("plinth_base.stl")),
        ("rollers", imp("corner_rollers.stl")),
        ("pulley", imp("pulley_20t.stl")),
        ("28byj48", motor_env),
        ("hall_ky003", hall_env),
        ("esp32", esp_env),
        ("uln2003", uln_env),
        ("breadboard", bb_env),
        ("front_header", front_hdr_env),
        ("deck_main", imp("city_deck_main.stl")),
        ("deck_apron", imp("city_deck_apron.stl")),
        ("harness", imp("led_harness.stl")),
    ]

    failures = 0
    with tempfile.TemporaryDirectory(prefix="diorama_csg_") as td:
        tmpdir = Path(td)
        path_stl = bogie_path_stl(g, car["cx"], g["belt_y_b"])
        path_imp = f'import("{path_stl.as_posix()}", convexity=10);'
        tests += [(f"bogie_path_vs_{name}", path_imp, obstacle) for name, obstacle in path_obstacles]
        print(f"Bogie path: {len(belt_loop_poses(g))} poses around the {g['belt_perimeter']:.1f} mm belt loop.")
        for name, a, b in tests:
            ok, tris, vol = check_intersection(name, a, b, tmpdir)
            status = "PASS" if ok else "COLLISION"
            print(f"[{status:9s}] {name:28s} -> {tris:5d} tris, {vol:8.3f} mm^3")
            if not ok:
                failures += 1

    print(f"\nSummary: {len(tests) - failures}/{len(tests)} mathematical 3D boolean checks passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
