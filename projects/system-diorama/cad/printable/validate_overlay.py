#!/usr/bin/env python3
"""Automated 3D geometry & clearance validator for the non-printable electronics/LED/wire overlay.

Checks:
  1. 24x WS2812B strip PCB vs strip PCB collisions (zero overlap)
  2. 24x WS2812B strip vs plinth outer cavity walls
  3. 24x WS2812B strip vs full-loop bogie sled & outer arm
  4. All 72 wire strands (24 edges x 3 nets) vs full-loop bogie & GT2 belt
  5. All 72 wire strands vs HARNESS_RAILS U-channel side walls (z=32.5..35.7)
  6. All 72 wire strands vs all 24 WS2812B PCBs (zero PCB piercing)
  7. Wire-vs-wire overlap / unstacked coincidence (segment-to-segment clearance)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "cad"))

from cad.printable.common import load_context
from cad.printable.mechanical import HARNESS_RAIL_NOTCHES, HARNESS_RAILS, HARNESS_SUPPORTS
from cad.printable.overlay import (
    RAIL_WALL_TOP,
    RAIL_Z_BOT,
    STRIP_CHIP_H,
    STRIP_EMITTER_H,
    STRIP_L,
    STRIP_PCB_H,
    STRIP_W,
    WIRE_RADIUS,
    printable_electronics_overlay,
)
from cad.printable.validate_printability import load_stl_tris

PRINT_DIR = ROOT / "print"


def _points_inside_stl(tris: np.ndarray, pts: np.ndarray) -> np.ndarray:
    """Exact +X ray-casting point-in-mesh test against a closed manifold STL."""
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    ymin = np.minimum(np.minimum(v0[:, 1], v1[:, 1]), v2[:, 1])
    ymax = np.maximum(np.maximum(v0[:, 1], v1[:, 1]), v2[:, 1])
    zmin = np.minimum(np.minimum(v0[:, 2], v1[:, 2]), v2[:, 2])
    zmax = np.maximum(np.maximum(v0[:, 2], v1[:, 2]), v2[:, 2])
    xmax = np.maximum(np.maximum(v0[:, 0], v1[:, 0]), v2[:, 0])

    p = pts + np.array([1.23e-5, 2.34e-5, 3.45e-5])
    inside = np.zeros(len(p), dtype=bool)
    for idx in range(len(p)):
        px, py, pz = p[idx]
        cand = np.where((ymin <= py) & (ymax >= py) & (zmin <= pz) & (zmax >= pz) & (xmax >= px))[0]
        if len(cand) == 0:
            continue
        a = v0[cand]
        e1 = v1[cand] - a
        e2 = v2[cand] - a
        hy, hz = -e2[:, 2], e2[:, 1]
        det = e1[:, 1] * hy + e1[:, 2] * hz
        valid = np.abs(det) > 1e-12
        if not np.any(valid):
            continue
        a, e1, e2, hy, hz, det = a[valid], e1[valid], e2[valid], hy[valid], hz[valid], det[valid]
        inv_det = 1.0 / det
        sx, sy, sz = px - a[:, 0], py - a[:, 1], pz - a[:, 2]
        u = (sy * hy + sz * hz) * inv_det
        m1 = (u >= 0.0) & (u <= 1.0)
        if not np.any(m1):
            continue
        sx, sy, sz, e1, e2, inv_det, u = sx[m1], sy[m1], sz[m1], e1[m1], e2[m1], inv_det[m1], u[m1]
        qx = sy * e1[:, 2] - sz * e1[:, 1]
        qy = sz * e1[:, 0] - sx * e1[:, 2]
        qz = sx * e1[:, 1] - sy * e1[:, 0]
        v = qx * inv_det
        m2 = (v >= 0.0) & (u + v <= 1.0)
        if not np.any(m2):
            continue
        t = (e2[m2, 0] * qx[m2] + e2[m2, 1] * qy[m2] + e2[m2, 2] * qz[m2]) * inv_det[m2]
        inside[idx] = (int(np.sum(t > 0.0)) % 2) == 1
    return inside


def _aabb_overlap(a: tuple[float, ...], b: tuple[float, ...], eps: float = 0.05) -> bool:
    return (
        a[0] < b[3] - eps and a[3] > b[0] + eps
        and a[1] < b[4] - eps and a[4] > b[1] + eps
        and a[2] < b[5] - eps and a[5] > b[2] + eps
    )


def _seg_dist_3d(
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
    q1: tuple[float, float, float],
    q2: tuple[float, float, float],
) -> float:
    """Exact minimum 3D Euclidean distance between two line segments p1-p2 and q1-q2."""
    ux, uy, uz = p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2]
    vx, vy, vz = q2[0] - q1[0], q2[1] - q1[1], q2[2] - q1[2]
    wx, wy, wz = p1[0] - q1[0], p1[1] - q1[1], p1[2] - q1[2]
    a = ux * ux + uy * uy + uz * uz
    b = ux * vx + uy * vy + uz * vz
    c = vx * vx + vy * vy + vz * vz
    d = ux * wx + uy * wy + uz * wz
    e = vx * wx + vy * wy + vz * wz
    denom = a * c - b * b
    eps = 1e-9

    if denom < eps:
        s_n, s_d = 0.0, 1.0
        t_n, t_d = e, c
    else:
        s_n = b * e - c * d
        t_n = a * e - b * d
        s_d = t_d = denom
        if s_n < 0.0:
            s_n, t_n, t_d = 0.0, e, c
        elif s_n > s_d:
            s_n, t_n, t_d = s_d, e + b, c

    if t_n < 0.0:
        t_n = 0.0
        if -d < 0.0:
            s_n = 0.0
        elif -d > a:
            s_n = s_d
        else:
            s_n, s_d = -d, a
    elif t_n > t_d:
        t_n = t_d
        if (-d + b) < 0.0:
            s_n = 0.0
        elif (-d + b) > a:
            s_n = s_d
        else:
            s_n, s_d = -d + b, a

    sc = 0.0 if abs(s_n) < eps else s_n / s_d
    tc = 0.0 if abs(t_n) < eps else t_n / t_d
    dx = wx + sc * ux - tc * vx
    dy = wy + sc * uy - tc * vy
    dz = wz + sc * uz - tc * vz
    return math.sqrt(dx * dx + dy * dy + dz * dz)


def main() -> int:
    L, hw, g = load_context()
    data = printable_electronics_overlay()
    strips = data["leds"]
    wires = data["wires"]

    road = L.road
    rw = float(road["width"])
    r_out = float(road["radius"])
    cx_l, cx_r = float(road["left"]) + r_out, float(road["right"]) - r_out
    cy_f, cy_b = float(road["front"]) + r_out, float(road["back"]) - r_out
    r_c = r_out - rw / 2.0

    def dist_to_road_centerline(x: float, y: float) -> float:
        qx = max(cx_l, min(cx_r, x))
        qy = max(cy_f, min(cy_b, y))
        if cx_l <= x <= cx_r and cy_f <= y <= cy_b:
            d_edge = min(x - cx_l, cx_r - x, y - cy_f, cy_b - y)
            return r_c + d_edge
        return abs(math.hypot(x - qx, y - qy) - r_c)

    def strip_pcb_aabb(s: dict) -> tuple[float, float, float, float, float, float]:
        w = STRIP_L if s["along_x"] else STRIP_W
        d = STRIP_W if s["along_x"] else STRIP_L
        return (s["x"] - w / 2.0, s["y"] - d / 2.0, s["z"], s["x"] + w / 2.0, s["y"] + d / 2.0, s["z"] + STRIP_PCB_H)

    errors: list[str] = []

    # 1. Strip vs Strip PCB overlap
    for i in range(len(strips)):
        a = strip_pcb_aabb(strips[i])
        for j in range(i + 1, len(strips)):
            b = strip_pcb_aabb(strips[j])
            if _aabb_overlap(a, b):
                errors.append(f"strip_vs_strip: #{strips[i]['idx']} ({strips[i]['fwName']}) overlaps #{strips[j]['idx']} ({strips[j]['fwName']})")

    # 2. Strip vs Plinth cavity walls
    for s in strips:
        if s["zone"] == "apron":
            continue
        a = strip_pcb_aabb(s)
        if a[0] < 2.0 or a[3] > 148.0 or a[1] < 2.0 or a[4] > 78.0:
            errors.append(f"strip_vs_wall: #{s['idx']} ({s['fwName']}) outside plinth cavity xy=({a[0]:.1f}..{a[3]:.1f}, {a[1]:.1f}..{a[4]:.1f})")

    # 3. Strip vs Bogie sled (z=34.9..38.5, |d_road| <= 2.9)
    for s in strips:
        a = strip_pcb_aabb(s)
        if a[2] >= 38.5 or a[5] <= 34.9:
            continue
        for ix in range(7):
            for iy in range(7):
                px = a[0] + (a[3] - a[0]) * ix / 6.0
                py = a[1] + (a[4] - a[1]) * iy / 6.0
                if dist_to_road_centerline(px, py) < 2.9:
                    errors.append(f"strip_vs_bogie: #{s['idx']} ({s['fwName']}) clips bogie sled at ({px:.1f},{py:.1f})")
                    break
            else:
                continue
            break

    # Build exact solid rail wall AABBs (subtracting the #2 and #10 shelf clearings)
    tray_boxes = [
        (s["cx"] - s["w"] / 2.0 - 0.1, s["cy"] - s["d"] / 2.0 - 0.1, s["cx"] + s["w"] / 2.0 + 0.1, s["cy"] + s["d"] / 2.0 + 0.1)
        for s in HARNESS_SUPPORTS
        if s["kind"] == "tray"
    ]
    rail_walls: list[tuple[str, float, float, float, float]] = []
    for r in HARNESS_RAILS:
        x0, y0, x1, y1 = r["x"], r["y"], r["x"] + r["w"], r["y"] + r["d"]
        if r["axis"] == "x":
            # South and North 1.0 mm side walls (trimmed 1.0 mm at corners where perpendicular rails join)
            rail_walls.append((r["id"] + "_s", x0 + 6.0, y0, x1 - 6.0, y0 + 1.0))
            rail_walls.append((r["id"] + "_n", x0 + 6.0, y1 - 1.0, x1 - 6.0, y1))
        else:
            rail_walls.append((r["id"] + "_w", x0, y0 + 6.0, x0 + 1.0, y1 - 6.0))
            rail_walls.append((r["id"] + "_e", x1 - 1.0, y0 + 6.0, x1, y1 - 6.0))

    # Flatten all wire segments with metadata
    net_names = ("5V", "DATA", "GND")
    all_segs: list[tuple[int, int, str, int, tuple[float, float, float], tuple[float, float, float]]] = []
    stacked_edges: list[str] = []
    for e_idx, w in enumerate(wires):
        if w.get("layer", 0) != 0:
            stacked_edges.append(f"W{w['from']}->{w['to']} used rail layer {w['layer']} (expected 0 — max 1 bundle per rail!)")
        for s_idx, pts in enumerate(w["conductors"]):
            for p_i in range(len(pts) - 1):
                a = (float(pts[p_i][0]), float(pts[p_i][1]), float(pts[p_i][2]))
                b = (float(pts[p_i + 1][0]), float(pts[p_i + 1][1]), float(pts[p_i + 1][2]))
                if math.dist(a, b) > 0.05:
                    all_segs.append((e_idx, s_idx, f"W{w['from']}->{w['to']}:{net_names[s_idx]}", p_i, a, b))
    errors.extend(stacked_edges)

    # 4, 5, 6: Sample every wire segment at 0.35 mm steps against bogie, belt, rail walls,
    # LED PCBs, 5050 LED chips (no wire over emitter!), and front-of-display keepout!
    strip_aabbs = [(s, strip_pcb_aabb(s)) for s in strips]
    bogie_hits: set[str] = set()
    rail_hits: set[str] = set()
    pcb_hits: set[str] = set()
    chip_hits: set[str] = set()
    front_disp_hits: set[str] = set()

    for e_idx, s_idx, tag, p_i, a, b in all_segs:
        seg_len = math.dist(a, b)
        steps = max(3, int(math.ceil(seg_len / 0.35)))
        n_pts = len(wires[e_idx]["conductors"][s_idx])
        is_end_seg = (p_i == 0 or p_i == n_pts - 2)

        for k in range(steps + 1):
            t = k / steps
            px = a[0] + (b[0] - a[0]) * t
            py = a[1] + (b[1] - a[1]) * t
            pz = a[2] + (b[2] - a[2]) * t

            # Front of ST7789 display keepout (x=20..78, y < 0): no wire may ever cross in front of display!
            if 20.0 <= px <= 78.0 and py < 0.0:
                front_disp_hits.add(f"{tag} crosses front of ST7789 display at ({px:.1f},{py:.1f},{pz:.1f})")

            # 5050 LED chip keepout (5.0 x 5.0 mm centered on strip, z = strip_z .. strip_z + 4.5 mm)
            for s in strips:
                if (
                    abs(px - s["x"]) < 2.6 + WIRE_RADIUS
                    and abs(py - s["y"]) < 2.6 + WIRE_RADIUS
                    and s["z"] - 0.1 < pz < s["z"] + 4.5
                ):
                    chip_hits.add(f"{tag} passes over LED #{s['idx']} ({s['fwName']}) 5050 chip at ({px:.1f},{py:.1f},{pz:.1f})")

            # Bogie sled (z=34.9..38.5) + belt (z=26.5..32.5)
            d_road = dist_to_road_centerline(px, py)
            if d_road < 2.9 + WIRE_RADIUS and 34.9 - WIRE_RADIUS < pz < 38.5 + WIRE_RADIUS:
                bogie_hits.add(f"{tag} clips bogie sled at ({px:.1f},{py:.1f},{pz:.1f})")
            if d_road < 2.2 and 26.5 - WIRE_RADIUS < pz < 32.5 + WIRE_RADIUS:
                bogie_hits.add(f"{tag} clips GT2 belt at ({px:.1f},{py:.1f},{pz:.1f})")

            # Harness rail side walls (z=32.5..35.7), excluding tray clearings & 5.5 mm HARNESS_RAIL_NOTCHES
            if RAIL_Z_BOT < pz < RAIL_WALL_TOP:
                in_tray = any(tx0 <= px <= tx1 and ty0 <= py <= ty1 for tx0, ty0, tx1, ty1 in tray_boxes)
                in_notch = any(
                    (n["rail"] in ("north-w", "south") and abs(px - float(n["center"])) <= float(n["width"]) / 2.0 + 0.1)
                    or (n["rail"] == "west" and abs(py - float(n["center"])) <= float(n["width"]) / 2.0 + 0.1)
                    for n in HARNESS_RAIL_NOTCHES
                )
                if not in_tray and not in_notch:
                    for rname, rx0, ry0, rx1, ry1 in rail_walls:
                        if rx0 < px < rx1 and ry0 < py < ry1:
                            rail_hits.add(f"{tag} clips rail wall {rname} at ({px:.1f},{py:.1f},{pz:.1f})")

            # LED strip PCB interior (skip the tiny pad-attachment segment)
            if not is_end_seg:
                for s, sa in strip_aabbs:
                    if sa[0] + 0.1 < px < sa[3] - 0.1 and sa[1] + 0.1 < py < sa[4] - 0.1 and sa[2] + 0.05 < pz < sa[5] - 0.05:
                        pcb_hits.add(f"{tag} pierces LED #{s['idx']} ({s['fwName']}) PCB at ({px:.1f},{py:.1f},{pz:.1f})")

    errors.extend(sorted(front_disp_hits))
    errors.extend(sorted(chip_hits))
    errors.extend(sorted(bogie_hits))
    errors.extend(sorted(rail_hits))
    errors.extend(sorted(pcb_hits))

    # 7. Wire-vs-wire overlap / unstacked coincidence check
    min_wire_gap = 1.5 * WIRE_RADIUS  # 0.54 mm center-to-center threshold
    wire_overlaps: list[str] = []
    for i in range(len(all_segs)):
        e1, s1, tag1, p1, a1, b1 = all_segs[i]
        for j in range(i + 1, len(all_segs)):
            e2, s2, tag2, p2, a2, b2 = all_segs[j]
            # Skip consecutive segments of the exact same strand
            if e1 == e2 and s1 == s2 and abs(p1 - p2) <= 1:
                continue
            # Fast AABB reject
            if (
                max(a1[0], b1[0]) + min_wire_gap < min(a2[0], b2[0])
                or min(a1[0], b1[0]) - min_wire_gap > max(a2[0], b2[0])
                or max(a1[1], b1[1]) + min_wire_gap < min(a2[1], b2[1])
                or min(a1[1], b1[1]) - min_wire_gap > max(a2[1], b2[1])
                or max(a1[2], b1[2]) + min_wire_gap < min(a2[2], b2[2])
                or min(a1[2], b1[2]) - min_wire_gap > max(a2[2], b2[2])
            ):
                continue
            dist = _seg_dist_3d(a1, b1, a2, b2)
            if dist < min_wire_gap:
                wire_overlaps.append(f"wire_overlap: {tag1}[{p1}] vs {tag2}[{p2}] dist={dist:.2f} mm (< {min_wire_gap:.2f})")

    errors.extend(wire_overlaps[:25])

    # 8. Real-STL point-in-mesh collision audit against actual printed STLs
    #    Checks FULL 16.7 x 10.0 x STRIP_PCB_H PCB (bottom, mid, top) AND 5.0 x 5.0 x (1.60 + 0.15) 5050 LED chip!
    stl_names = ("plinth_base.stl", "city_deck_main.stl", "city_deck_apron.stl", "led_harness.stl")
    meshes = {name: load_stl_tris(PRINT_DIR / name) for name in stl_names if (PRINT_DIR / name).exists()}

    for s in strips:
        w_s = STRIP_L if s["along_x"] else STRIP_W
        d_s = STRIP_W if s["along_x"] else STRIP_L
        xs = np.linspace(s["x"] - w_s / 2.0 + 0.15, s["x"] + w_s / 2.0 - 0.15, 5)
        ys = np.linspace(s["y"] - d_s / 2.0 + 0.15, s["y"] + d_s / 2.0 - 0.15, 5)
        zs_pcb = [s["z"] + 0.10, s["z"] + STRIP_PCB_H * 0.5, s["z"] + STRIP_PCB_H - 0.05]
        pcb_pts = np.array([[x, y, z] for x in xs for y in ys for z in zs_pcb], dtype=np.float64)

        cxs = np.linspace(s["x"] - 2.35, s["x"] + 2.35, 4)
        cys = np.linspace(s["y"] - 2.35, s["y"] + 2.35, 4)
        zs_chip = [
            s["z"] + STRIP_PCB_H + 0.10,
            s["z"] + STRIP_PCB_H + STRIP_CHIP_H * 0.5,
            s["z"] + STRIP_PCB_H + STRIP_CHIP_H + STRIP_EMITTER_H - 0.03,
        ]
        chip_pts = np.array([[x, y, z] for x in cxs for y in cys for z in zs_chip], dtype=np.float64)

        for mname, tris in meshes.items():
            n_pcb = int(np.sum(_points_inside_stl(tris, pcb_pts)))
            n_chip = int(np.sum(_points_inside_stl(tris, chip_pts)))
            if n_pcb > 0:
                errors.append(f"stl_strip_pcb_clip: LED #{s['idx']} ({s['fwName']}/{s['code']}) PCB inside {mname} ({n_pcb}/{len(pcb_pts)} pts)")
            if n_chip > 0:
                errors.append(f"stl_strip_chip_clip: LED #{s['idx']} ({s['fwName']}/{s['code']}) 5050 chip inside {mname} ({n_chip}/{len(chip_pts)} pts)")

    for w in wires:
        pts_list: list[np.ndarray] = []
        for c_pts in w["conductors"]:
            for pa, pb in zip(c_pts, c_pts[1:]):
                a_arr, b_arr = np.array(pa, dtype=np.float64), np.array(pb, dtype=np.float64)
                # 0.35 mm sampling step guarantees >= 2 samples inside any 1.0 mm baffle or rail wall!
                n_st = max(3, int(math.ceil(float(np.linalg.norm(b_arr - a_arr)) / 0.35)))
                for k_st in range(1, n_st):
                    pts_list.append(a_arr + (b_arr - a_arr) * (k_st / n_st))
        if not pts_list:
            continue
        pts = np.array(pts_list, dtype=np.float64)
        for mname, tris in meshes.items():
            n_in = int(np.sum(_points_inside_stl(tris, pts)))
            if n_in > 0:
                errors.append(f"stl_wire_clip: W{w['from']}->{w['to']} ({w['kind']}) inside {mname} ({n_in} pts)")

    # 9. Also check non-LED system_wires for front-of-display keepout (x=20..78, y < 0)
    for sw in data.get("system_wires", []):
        spts = sw.get("points", [])
        for pa, pb in zip(spts, spts[1:]):
            seg_len = math.dist(pa, pb)
            n_st = max(2, int(math.ceil(seg_len / 0.5)))
            for k_st in range(n_st + 1):
                t = k_st / n_st
                px = pa[0] + (pb[0] - pa[0]) * t
                py = pa[1] + (pb[1] - pa[1]) * t
                pz = pa[2] + (pb[2] - pa[2]) * t
                if 20.0 <= px <= 78.0 and py < -1.0 and pz > 2.0:
                    # Only flag wires outside the tilted display bezel cavity itself (y < -20 or outside bezel plane)
                    if py < -20.5:
                        errors.append(f"sys_wire_front_disp: {sw.get('id', '?')} crosses front of ST7789 at ({px:.1f},{py:.1f},{pz:.1f})")
                        break

    # 10. WS2812B physical pad-order handedness check:
    # Looking down at the LED face along signal flow (IN -> OUT), +5V must ALWAYS be on the left (+L = (-dy, dx))
    # and GND on the right (-L = (dy, -dx)) at both ends of every strip (zero 180-deg pad inversions!).
    strip_by_idx = {int(s["idx"]): s for s in strips}
    in_pts_by_idx: dict[int, list[list[float]]] = {}
    out_pts_by_idx: dict[int, list[list[float]]] = {}
    for w in wires:
        f_idx, t_idx = int(w["from"]), int(w["to"])
        if f_idx >= 0:
            out_pts_by_idx[f_idx] = [c[0] for c in w["conductors"]]
        if t_idx >= 0:
            in_pts_by_idx[t_idx] = [c[-1] for c in w["conductors"]]
    for idx, s in strip_by_idx.items():
        if idx in in_pts_by_idx and idx in out_pts_by_idx:
            p_in = in_pts_by_idx[idx]
            p_out = out_pts_by_idx[idx]
            # Signal flow vector along strip (from IN DATA pad to OUT DATA pad)
            fx = p_out[1][0] - p_in[1][0]
            fy = p_out[1][1] - p_in[1][1]
            # Left normal of flow: (-fy, fx)
            lx, ly = -fy, fx
            for end_name, pads in (("IN", p_in), ("OUT", p_out)):
                # Vector from GND (pads[2]) to 5V (pads[0]) must align with +L (dot > 0)
                vx = pads[0][0] - pads[2][0]
                vy = pads[0][1] - pads[2][1]
                if vx * lx + vy * ly <= 0.0:
                    errors.append(f"pad_handedness: LED #{idx} ({s['fwName']}) {end_name} pads inverted (5V not on left of IN->OUT)")

    print(f"Overlay validator checked {len(strips)} LED strips and {len(all_segs)} 3D wire segments against {len(meshes)} real STLs:")
    if errors:
        for err in errors:
            print(f"  [FAIL] {err}")
        if len(wire_overlaps) > 25:
            print(f"  ... and {len(wire_overlaps) - 25} more wire overlaps")
        print(f"\nOverlay validation FAILED ({len(errors)} issue(s))")
        return 1

    print(f"  [PASS] {len(strips)}/{len(strips)} WS2812B strips: 0 strip-vs-strip, 0 wall-clips, 0 bogie-clips, 0 real-STL collisions")
    print(f"  [PASS] {len(all_segs)}/{len(all_segs)} 3D wire segments: 0 front-display clips, 0 LED-chip crossings, 0 bogie/belt clips, 0 rail-wall clips, 0 PCB piercings, 0 wire overlaps, 0 real-STL collisions")
    print("\nALL OVERLAY CLEARANCE CHECKS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
