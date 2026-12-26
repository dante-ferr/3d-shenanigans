#!/usr/bin/env python3
"""Single 3D source for the diorama. Reads layout.toml.

The sketch is a massing model: position and size of the large parts only.
Colors are identification labels for the artist, not the sculpture palette.
"""

from __future__ import annotations

import json
import math
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = ROOT / "layout.toml"

# Identification colors. The artist chooses the finished palette.
PLINTH = (0.16, 0.16, 0.18)
GROUND = (0.78, 0.70, 0.52)
WALK = (0.74, 0.76, 0.78)
ROAD = (0.22, 0.24, 0.28)
COURT = GROUND
PARK = (0.46, 0.32, 0.58)
LOAD = (0.72, 0.58, 0.38)
LANTERN = (0.22, 0.72, 0.78)
SCREEN = (0.18, 0.42, 0.78)
FRAME = (0.30, 0.28, 0.26)
STOP = (0.82, 0.74, 0.56)
FILLER = (0.62, 0.70, 0.58)
TOWER = (0.28, 0.58, 0.62)
ARCH = (0.86, 0.68, 0.22)
MONUMENT = (0.82, 0.38, 0.46)
CLOCK = (0.92, 0.86, 0.62)
CAR = (0.90, 0.88, 0.82)
LAMP = (0.92, 0.78, 0.22)
MASS = STOP


STOP_CENTER_TOL_MM = 0.05


def load_layout() -> dict:
    with LAYOUT.open("rb") as fh:
        layout = tomllib.load(fh)
    assert_stops_centered(layout)
    return layout


def box(x, y, z, w, d, h, color) -> dict:
    return {"kind": "box", "x": x, "y": y, "z": z, "w": w, "d": d, "h": h, "color": color}


def cyl(x, y, z, r, h, color) -> dict:
    return {"kind": "cyl", "x": x, "y": y, "z": z, "r": r, "h": h, "color": color}


def tube(x, y, z, r_outer, r_inner, h, color, a0=0.0, a1=None) -> dict:
    return {
        "kind": "tube",
        "x": x,
        "y": y,
        "z": z,
        "r": r_outer,
        "r_inner": r_inner,
        "h": h,
        "a0": a0,
        "a1": 2 * math.pi if a1 is None else a1,
        "color": color,
    }


def disk(x, y, z, r, h, color, a0, a1) -> dict:
    return {
        "kind": "disk",
        "x": x,
        "y": y,
        "z": z,
        "r": r,
        "h": h,
        "a0": a0,
        "a1": a1,
        "color": color,
    }


def pocket(x, y, z, r, h, color, a0, a1, cutouts=None) -> dict:
    return {
        "kind": "pocket",
        "x": x,
        "y": y,
        "z": z,
        "r": r,
        "h": h,
        "a0": a0,
        "a1": a1,
        "cutouts": cutouts or [],
        "color": color,
    }


def ramp(x, y, z, run, d, rise, h, color, high="left") -> dict:
    return {
        "kind": "ramp",
        "x": x,
        "y": y,
        "z": z,
        "run": run,
        "d": d,
        "rise": rise,
        "h": h,
        "high": high,
        "color": color,
    }


def mesh(vertices: list[list[float]], faces: list[list[int]], color) -> dict:
    return {"kind": "mesh", "vertices": vertices, "faces": faces, "color": color}


def _clean_poly(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    cleaned: list[tuple[float, float]] = []
    for point in points:
        if not cleaned or math.hypot(point[0] - cleaned[-1][0], point[1] - cleaned[-1][1]) > 1e-6:
            cleaned.append(point)
    if len(cleaned) > 1 and math.hypot(cleaned[0][0] - cleaned[-1][0], cleaned[0][1] - cleaned[-1][1]) <= 1e-6:
        cleaned.pop()
    return cleaned


def _poly_area(points: list[tuple[float, float]]) -> float:
    area = 0.0
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        area += x1 * y2 - x2 * y1
    return 0.5 * area


def _clip_halfplane(
    points: list[tuple[float, float]],
    inside,
) -> list[tuple[float, float]]:
    if not points:
        return []
    out: list[tuple[float, float]] = []
    prev = points[-1]
    prev_in = inside(prev)
    for cur in points:
        cur_in = inside(cur)
        if cur_in:
            if not prev_in:
                out.append(_intersect(prev, cur, inside))
            out.append(cur)
        elif prev_in:
            out.append(_intersect(prev, cur, inside))
        prev, prev_in = cur, cur_in
    return _clean_poly(out)


def _intersect(a, b, inside) -> tuple[float, float]:
    ax, ay = a
    bx, by = b
    for _ in range(24):
        mx, my = (ax + bx) / 2, (ay + by) / 2
        if inside((mx, my)) == inside(a):
            ax, ay = mx, my
        else:
            bx, by = mx, my
    return ((ax + bx) / 2, (ay + by) / 2)


def _subtract_rect(
    points: list[tuple[float, float]],
    cut: dict,
) -> list[list[tuple[float, float]]]:
    x0, y0 = cut["x"], cut["y"]
    x1, y1 = cut["x"] + cut["w"], cut["y"] + cut["d"]
    remaining = _clean_poly(points)
    kept: list[list[tuple[float, float]]] = []
    tests = (
        lambda p: p[0] <= x0 + 1e-9,
        lambda p: p[0] >= x1 - 1e-9,
        lambda p: p[1] <= y0 + 1e-9,
        lambda p: p[1] >= y1 - 1e-9,
    )
    for test in tests:
        if len(remaining) < 3:
            break
        outside = _clip_halfplane(remaining, test)
        if len(outside) >= 3 and abs(_poly_area(outside)) > 1e-6:
            kept.append(outside)
        remaining = _clip_halfplane(remaining, lambda p, test=test: not test(p))
    return kept


def _subtract_rects(
    points: list[tuple[float, float]],
    cutouts: list[dict],
) -> list[list[tuple[float, float]]]:
    pieces = [_clean_poly(points)]
    for cut in cutouts:
        next_pieces: list[list[tuple[float, float]]] = []
        for piece in pieces:
            next_pieces.extend(_subtract_rect(piece, cut))
        pieces = next_pieces
    return [piece for piece in pieces if len(piece) >= 3 and abs(_poly_area(piece)) > 1e-6]


def _extrude_convex(points: list[tuple[float, float]], z: float, h: float, color) -> dict | None:
    pts = _clean_poly(points)
    if len(pts) < 3 or abs(_poly_area(pts)) <= 1e-6:
        return None
    if _poly_area(pts) < 0:
        pts = list(reversed(pts))
    verts: list[list[float]] = []
    faces: list[list[int]] = []
    n = len(pts)
    for x, y in pts:
        verts.append([x, y, z])
    for x, y in pts:
        verts.append([x, y, z + h])
    for i in range(1, n - 1):
        faces.append([n, n + i, n + i + 1])
        faces.append([0, i + 1, i])
    for i in range(n):
        j = (i + 1) % n
        faces.append([i, j, n + j, n + i])
    return mesh(verts, faces, color)


def _cross(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _point_in_triangle(
    point: tuple[float, float],
    a: tuple[float, float],
    b: tuple[float, float],
    c: tuple[float, float],
) -> bool:
    c1 = _cross(a, b, point)
    c2 = _cross(b, c, point)
    c3 = _cross(c, a, point)
    has_neg = c1 < -1e-9 or c2 < -1e-9 or c3 < -1e-9
    has_pos = c1 > 1e-9 or c2 > 1e-9 or c3 > 1e-9
    return not (has_neg and has_pos)


def _ear_clip(points: list[tuple[float, float]]) -> tuple[list[tuple[float, float]], list[list[int]]]:
    pts = _clean_poly(points)
    if len(pts) < 3:
        return pts, []
    if _poly_area(pts) < 0:
        pts = list(reversed(pts))
    idx = list(range(len(pts)))
    faces: list[list[int]] = []
    guard = 0
    while len(idx) > 3 and guard < 10000:
        guard += 1
        ear_found = False
        n = len(idx)
        for i in range(n):
            i0 = idx[(i - 1) % n]
            i1 = idx[i]
            i2 = idx[(i + 1) % n]
            a, b, c = pts[i0], pts[i1], pts[i2]
            if _cross(a, b, c) <= 1e-9:
                continue
            if any(
                _point_in_triangle(pts[j], a, b, c)
                for j in idx
                if j not in (i0, i1, i2)
            ):
                continue
            faces.append([i0, i1, i2])
            idx.pop(i)
            ear_found = True
            break
        if not ear_found:
            break
    if len(idx) == 3:
        faces.append(idx)
    return pts, faces


def add_polygon(parts: list[dict], points: list[tuple[float, float]], z: float, h: float, color) -> None:
    pts, faces = _ear_clip(points)
    for i, j, k in faces:
        solid = _extrude_convex([pts[i], pts[j], pts[k]], z, h, color)
        if solid:
            parts.append(solid)


def add_extruded(
    parts: list[dict],
    polygons: list[list[tuple[float, float]]],
    z: float,
    h: float,
    color,
    cutouts: list[dict] | None = None,
) -> None:
    for polygon in polygons:
        pieces = _subtract_rects(polygon, cutouts or [])
        for piece in pieces:
            solid = _extrude_convex(piece, z, h, color)
            if solid:
                parts.append(solid)


def arc_points(cx: float, cy: float, r: float, a0: float, a1: float, n: int = 16) -> list[tuple[float, float]]:
    return [
        (cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n))
        for i in range(n + 1)
    ]


def ring_quads(cx: float, cy: float, r_outer: float, r_inner: float, a0: float, a1: float, n: int = 16):
    outer = arc_points(cx, cy, r_outer, a0, a1, n)
    inner = arc_points(cx, cy, r_inner, a0, a1, n)
    return [
        [outer[i], outer[i + 1], inner[i + 1], inner[i]]
        for i in range(n)
    ]


def pocket_tris(cx: float, cy: float, r: float, a0: float, a1: float, n: int = 16):
    sx = -1 if math.cos(a0) + math.cos(a1) < 0 else 1
    sy = -1 if math.sin(a0) + math.sin(a1) < 0 else 1
    corner = (cx + sx * r, cy + sy * r)
    arc = arc_points(cx, cy, r, a0, a1, n)
    return [[corner, arc[i], arc[i + 1]] for i in range(n)]


def rounded_rect_tris(left: float, front: float, right: float, back: float, rad: float, n: int = 12):
    rad = max(rad, 0.2)
    cx0, cy0 = left + rad, front + rad
    cx1, cy1 = right - rad, front + rad
    cx2, cy2 = right - rad, back - rad
    cx3, cy3 = left + rad, back - rad
    outline = []
    outline += arc_points(cx0, cy0, rad, math.pi, 1.5 * math.pi, n)
    outline += arc_points(cx1, cy1, rad, 1.5 * math.pi, 2 * math.pi, n)[1:]
    outline += arc_points(cx2, cy2, rad, 0.0, 0.5 * math.pi, n)[1:]
    outline += arc_points(cx3, cy3, rad, 0.5 * math.pi, math.pi, n)[1:]
    outline = _clean_poly(outline)
    cx = (left + right) / 2
    cy = (front + back) / 2
    return [[(cx, cy), outline[i], outline[(i + 1) % len(outline)]] for i in range(len(outline))]


def walk_z(layout: dict, x: float, y: float | None = None) -> float:
    curb = layout["meta"]["curb_mm"]
    if y is not None and y < 0 and "apron" in layout:
        return apron_ground_z(layout, x, y) + curb
    z0 = layout["plinth"]["h"]
    terrace = layout["left_terrace"]
    end = terrace["x"] + terrace["w"]
    if x <= end:
        return z0 + terrace["rise"] + curb
    return z0 + curb


def display_pose(layout: dict) -> dict:
    """Landscape panel projecting from the front plinth wall, tilted back from vertical."""
    plinth = layout["plinth"]
    display = layout["display"]
    tilt = math.radians(display["tilt_deg"])
    border = display["frame_border"]
    module_w = display["module_w"]
    module_h = display["module_h"]
    frame_w = module_w + 2 * border
    frame_h = module_h + 2 * border
    frame_rise = frame_h * math.cos(tilt)
    frame_depth = frame_h * math.sin(tilt)
    x = display["x"]
    z = (plinth["h"] - frame_rise) / 2
    # Top of the frame meets the plinth face. The bottom projects forward.
    frame_y = -frame_depth
    module_y = frame_y + border * math.sin(tilt)
    module_z = z + border * math.cos(tilt)
    screen_dx = (module_w - display["screen_w"]) / 2
    screen_dh = (module_h - display["screen_h"]) / 2
    outer_y = -display["frame_thickness"] * math.cos(tilt)
    outer_z = display["frame_thickness"] * math.sin(tilt)
    return {
        "x": x,
        "y": frame_y,
        "z": z,
        "w": frame_w,
        "h": frame_h,
        "rise": frame_rise,
        "depth": frame_depth,
        "tilt": tilt,
        "thickness": display["frame_thickness"],
        "border": border,
        "module_x": x + border,
        "module_y": module_y,
        "module_z": module_z,
        "module_w": module_w,
        "module_h": module_h,
        "screen_x": x + border + screen_dx,
        "screen_y": module_y + screen_dh * math.sin(tilt) + outer_y,
        "screen_z": module_z + screen_dh * math.cos(tilt) + outer_z,
        "screen_w": display["screen_w"],
        "screen_h": display["screen_h"],
        "screen_rise": display["screen_h"] * math.cos(tilt),
        "screen_depth": display["screen_h"] * math.sin(tilt),
        "screen_thickness": display["thickness"],
    }


def monument_pose(layout: dict) -> dict:
    monument = layout["monument"]
    court_z = layout["plinth"]["h"] + layout["meta"]["curb_mm"]
    roof_z = court_z + 1.2 + monument["column_h"]
    roof_w = monument["span_x"] + 2 * monument["column_r"] + 2.4
    roof_d = monument["span_y"] + 2 * monument["column_r"] + 2.4
    clock_w = monument["clock_w"]
    clock_h = monument["clock_h"]
    clock_d = monument["clock_d"]
    return {
        "court_z": court_z,
        "roof_z": roof_z,
        "roof_w": roof_w,
        "roof_d": roof_d,
        "roof_x": monument["cx"] - roof_w / 2,
        "roof_y": monument["cy"] - roof_d / 2,
        "clock_x": monument["cx"] - clock_w / 2,
        "clock_y": monument["cy"] - roof_d / 2 - clock_d,
        "clock_z": roof_z + (monument["roof_h"] - clock_h) / 2,
        "clock_w": clock_w,
        "clock_h": clock_h,
        "clock_d": clock_d,
        "top": roof_z + monument["roof_h"],
    }


def tri_prism(
    x: float,
    w: float,
    yz: list[tuple[float, float]],
    color,
) -> dict:
    """Triangular prism extruded along X. ``yz`` holds the three side corners."""
    verts = [[x, y, z] for y, z in yz] + [[x + w, y, z] for y, z in yz]
    faces = [
        [0, 2, 1],
        [3, 4, 5],
        [0, 1, 4, 3],
        [1, 2, 5, 4],
        [2, 0, 3, 5],
    ]
    return mesh(verts, faces, color)


def panel_mesh(
    x: float,
    y: float,
    z: float,
    w: float,
    h: float,
    tilt: float,
    thickness: float,
    color,
) -> dict:
    """Thin panel. ``h`` runs up the face. ``tilt`` is lean back from vertical."""
    dy = h * math.sin(tilt)
    dz = h * math.cos(tilt)
    ny = -thickness * math.cos(tilt)
    nz = thickness * math.sin(tilt)
    verts = [
        [x, y, z],
        [x + w, y, z],
        [x + w, y + dy, z + dz],
        [x, y + dy, z + dz],
        [x, y + ny, z + nz],
        [x + w, y + ny, z + nz],
        [x + w, y + dy + ny, z + dz + nz],
        [x, y + dy + ny, z + dz + nz],
    ]
    faces = [
        [0, 1, 2, 3],
        [4, 7, 6, 5],
        [0, 4, 5, 1],
        [1, 5, 6, 2],
        [2, 6, 7, 3],
        [3, 7, 4, 0],
    ]
    return mesh(verts, faces, color)


def in_screen_bay(layout: dict, x: float, y: float) -> bool:
    if "apron" not in layout or y >= 0:
        return False
    pose = display_pose(layout)
    # The apron ends at the screen front. The bay is the screen footprint.
    # Triangular side walls follow the screen. The right sidewalk still meets the frame.
    return pose["x"] <= x < pose["x"] + pose["w"] and pose["y"] <= y <= 0.0


def add_plinth(parts: list[dict], layout: dict) -> None:
    plinth = layout["plinth"]
    apron = layout["apron"]
    pose = display_pose(layout)
    parts.append(box(plinth["x"], plinth["y"], 0, plinth["w"], plinth["d"], plinth["h"], PLINTH))
    # Leave a bay under the screen so the panel can hang from the plinth wall.
    # The apron ends at the screen front.
    left_w = pose["x"] - apron["x"]
    if left_w > 0:
        parts.append(box(apron["x"], apron["y"], 0, left_w, apron["d"], apron["h"], PLINTH))
    right_x = pose["x"] + pose["w"]
    terrace_x = apron_terrace_x(layout)
    low_w = terrace_x - right_x
    if low_w > 0:
        parts.append(box(right_x, apron["y"], 0, low_w, apron["d"], apron["h"], PLINTH))
    terrace_w = apron["x"] + apron["w"] - terrace_x
    if terrace_w > 0:
        parts.append(box(terrace_x, apron["y"], 0, terrace_w, apron["d"], plinth["h"], PLINTH))
    bay_front = pose["y"]
    if apron["y"] < bay_front - 1e-9:
        parts.append(box(pose["x"], apron["y"], 0, pose["w"], bay_front - apron["y"], apron["h"], PLINTH))
    # Triangular cheeks follow the tilted screen. The right sidewalk stays clear.
    cheek = 2.0
    screen_yz = [
        (pose["y"], pose["z"]),
        (0.0, pose["z"] + pose["rise"]),
        (0.0, pose["z"]),
    ]
    parts.append(tri_prism(pose["x"] - cheek, cheek, screen_yz, PLINTH))
    parts.append(tri_prism(pose["x"] + pose["w"] - cheek, cheek, screen_yz, PLINTH))
    parts.append(
        panel_mesh(
            pose["x"],
            pose["y"],
            pose["z"],
            pose["w"],
            pose["h"],
            pose["tilt"],
            pose["thickness"],
            FRAME,
        )
    )
    parts.append(
        panel_mesh(
            pose["screen_x"],
            pose["screen_y"],
            pose["screen_z"],
            pose["screen_w"],
            pose["screen_h"],
            pose["tilt"],
            pose["screen_thickness"],
            SCREEN,
        )
    )


def road_z(layout: dict, x: float) -> float:
    z0 = layout["plinth"]["h"]
    terrace = layout["left_terrace"]
    road_h = layout["meta"]["road_mm"]
    end = terrace["x"] + terrace["w"]
    ramp_start = end - terrace["ramp_run"]
    if x <= ramp_start:
        return z0 + terrace["rise"] + road_h
    if x >= end:
        return z0 + road_h
    t = (x - ramp_start) / terrace["ramp_run"]
    high = z0 + terrace["rise"] + road_h
    low = z0 + road_h
    return high + (low - high) * t


def add_building(parts: list[dict], item: dict, z0: float) -> None:
    parts.append(box(item["x"], item["y"], z0, item["w"], item["d"], item["h"], MASS))


def add_arch(parts: list[dict], arch: dict, z0: float) -> None:
    # A single lintel from building to building. The sidewalks stay clear.
    parts.append(
        box(
            arch["x"],
            arch["y"],
            z0 + arch["clear_h"],
            arch["w"],
            arch["d"],
            arch["h"] - arch["clear_h"],
            ARCH,
        )
    )


def corner_arcs(road: dict) -> tuple[tuple[float, float, float, float], ...]:
    rad = road["radius"]
    return (
        (road["left"] + rad, road["front"] + rad, math.pi, 1.5 * math.pi),
        (road["right"] - rad, road["front"] + rad, 1.5 * math.pi, 2 * math.pi),
        (road["right"] - rad, road["back"] - rad, 0.0, 0.5 * math.pi),
        (road["left"] + rad, road["back"] - rad, 0.5 * math.pi, math.pi),
    )


def add_road_cycle(parts: list[dict], road: dict, z: float, h: float, color) -> None:
    rad = road["radius"]
    parts.append(box(road["left"] + rad, road["front"], z, road["right"] - road["left"] - 2 * rad, road["width"], h, color))
    parts.append(box(road["left"] + rad, road["back"] - road["width"], z, road["right"] - road["left"] - 2 * rad, road["width"], h, color))
    parts.append(box(road["left"], road["front"] + rad, z, road["width"], road["back"] - road["front"] - 2 * rad, h, color))
    parts.append(box(road["right"] - road["width"], road["front"] + rad, z, road["width"], road["back"] - road["front"] - 2 * rad, h, color))
    inner_rad = max(rad - road["width"], 0.4)
    for cx, cy, a0, a1 in corner_arcs(road):
        add_extruded(parts, ring_quads(cx, cy, rad, inner_rad, a0, a1), z, h, color)


def add_walk_box(
    parts: list[dict],
    x: float,
    y: float,
    z: float,
    w: float,
    d: float,
    h: float,
    color,
    cutouts: list[dict] | None = None,
) -> None:
    if w <= 1e-6 or d <= 1e-6:
        return
    polygon = [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]
    add_extruded(parts, [polygon], z, h, color, cutouts)


def add_outer_sidewalk(
    parts: list[dict],
    road: dict,
    sidewalk: float,
    z: float,
    h: float,
    color,
    cutouts: list[dict] | None = None,
) -> None:
    rad = road["radius"]
    add_walk_box(parts, road["left"] + rad, road["front"] - sidewalk, z, road["right"] - road["left"] - 2 * rad, sidewalk, h, color, cutouts)
    add_walk_box(parts, road["left"] + rad, road["back"], z, road["right"] - road["left"] - 2 * rad, sidewalk, h, color, cutouts)
    add_walk_box(parts, road["left"] - sidewalk, road["front"] + rad, z, sidewalk, road["back"] - road["front"] - 2 * rad, h, color, cutouts)
    add_walk_box(parts, road["right"], road["front"] + rad, z, sidewalk, road["back"] - road["front"] - 2 * rad, h, color, cutouts)
    for cx, cy, a0, a1 in corner_arcs(road):
        add_extruded(parts, ring_quads(cx, cy, rad + sidewalk, rad, a0, a1), z, h, color, cutouts)


def add_inner_sidewalk(
    parts: list[dict],
    road: dict,
    sidewalk: float,
    z: float,
    h: float,
    color,
    cutouts: list[dict] | None = None,
) -> None:
    inner_l = road["left"] + road["width"]
    inner_r = road["right"] - road["width"]
    inner_f = road["front"] + road["width"]
    inner_b = road["back"] - road["width"]
    inner_rad = max(road["radius"] - road["width"], sidewalk + 0.4)
    add_walk_box(parts, road["left"] + road["radius"], inner_f, z, road["right"] - road["left"] - 2 * road["radius"], sidewalk, h, color, cutouts)
    add_walk_box(parts, road["left"] + road["radius"], inner_b - sidewalk, z, road["right"] - road["left"] - 2 * road["radius"], sidewalk, h, color, cutouts)
    add_walk_box(parts, inner_l, road["front"] + road["radius"], z, sidewalk, road["back"] - road["front"] - 2 * road["radius"], h, color, cutouts)
    add_walk_box(parts, inner_r - sidewalk, road["front"] + road["radius"], z, sidewalk, road["back"] - road["front"] - 2 * road["radius"], h, color, cutouts)
    for cx, cy, a0, a1 in corner_arcs(road):
        add_extruded(parts, ring_quads(cx, cy, inner_rad, max(inner_rad - sidewalk, 0.4), a0, a1), z, h, color, cutouts)


def add_corner_pockets(
    parts: list[dict],
    road: dict,
    sidewalk: float,
    z: float,
    h: float,
    color,
    cutouts: list[dict],
) -> None:
    outer = road["radius"] + sidewalk
    for cx, cy, a0, a1 in corner_arcs(road):
        add_extruded(parts, pocket_tris(cx, cy, outer, a0, a1), z, h, color, cutouts)


def add_court(parts: list[dict], road: dict, sidewalk: float, z: float, h: float, color) -> None:
    inner_l = road["left"] + road["width"]
    inner_r = road["right"] - road["width"]
    inner_f = road["front"] + road["width"]
    inner_b = road["back"] - road["width"]
    court_rad = max(road["radius"] - road["width"] - sidewalk, 0.4)
    add_extruded(
        parts,
        rounded_rect_tris(
            inner_l + sidewalk,
            inner_f + sidewalk,
            inner_r - sidewalk,
            inner_b - sidewalk,
            court_rad,
        ),
        z,
        h,
        color,
    )


def add_lamp(parts: list[dict], lamp: dict, z: float) -> None:
    parts.append(cyl(lamp["x"], lamp["y"], z, 0.35, 3.2, LAMP))
    parts.append(box(lamp["x"] - 0.45, lamp["y"] - 0.45, z + 3.2, 0.9, 0.9, 0.7, LAMP))


def in_rounded_rect(x: float, y: float, left: float, front: float, right: float, back: float, rad: float) -> bool:
    if x < left or x > right or y < front or y > back:
        return False
    cx = left + rad if x < left + rad else right - rad if x > right - rad else x
    cy = front + rad if y < front + rad else back - rad if y > back - rad else y
    return (x - cx) ** 2 + (y - cy) ** 2 <= rad ** 2 + 1e-9


def point_in_poly(x: float, y: float, points: list[tuple[float, float]]) -> bool:
    inside = False
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        if (y1 > y) != (y2 > y):
            at_x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < at_x:
                inside = not inside
    return inside


def dist_to_poly(x: float, y: float, points: list[tuple[float, float]]) -> float:
    if point_in_poly(x, y, points):
        return 0.0
    best = float("inf")
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        dx, dy = x2 - x1, y2 - y1
        length2 = dx * dx + dy * dy
        t = 0.0 if length2 <= 1e-12 else max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / length2))
        best = min(best, math.hypot(x - (x1 + t * dx), y - (y1 + t * dy)))
    return best


def apron_radius(layout: dict) -> float:
    return float(layout["apron"].get("radius", layout["road"]["radius"]))


def apron_front_west(layout: dict) -> float:
    """West edge of the apron front road. The display touches the sidewalk."""
    pose = display_pose(layout)
    return pose["x"] + pose["w"] + layout["meta"]["sidewalk_mm"]


def apron_curve_start_y(layout: dict) -> float:
    cross = next(road for road in layout["apron_road"] if road["name"] == "cross")
    radius = apron_radius(layout)
    half = layout["road"]["width"] / 2
    return cross["y"] + cross["d"] / 2 + (radius - half)


def apron_road_outline(layout: dict, grow: float = 0.0) -> list[tuple[float, float]]:
    """Apron road outline. Corners use the apron radius, optionally grown for a sidewalk."""
    cross = next(road for road in layout["apron_road"] if road["name"] == "cross")
    front = next(road for road in layout["apron_road"] if road["name"] == "front")
    exit_ = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "front-right")
    width = layout["road"]["width"]
    radius = apron_radius(layout)
    half = width / 2
    outer = radius + grow
    inner = max(radius - width - grow, 0.8)
    stem_cx = exit_["x"] + exit_["w"] / 2
    bar_cy = cross["y"] + cross["d"] / 2
    front_west = apron_front_west(layout)
    front_cx = front_west + front["w"] / 2
    right_c = (stem_cx - (radius - half), bar_cy + (radius - half))
    left_c = (front_cx + (radius - half), bar_cy - (radius - half))
    front_south = max(front["y"] - grow, layout["apron"]["y"])
    stem_north = apron_curve_start_y(layout)
    west = front_west - grow
    east_front = front_west + front["w"] + grow
    south_bar = cross["y"] - grow
    north_bar = cross["y"] + cross["d"] + grow
    east_stem = exit_["x"] + exit_["w"] + grow
    west_stem = exit_["x"] - grow
    outline: list[tuple[float, float]] = [(west, front_south), (east_front, front_south)]
    outline += arc_points(left_c[0], left_c[1], inner, math.pi, 0.5 * math.pi, 16)[1:]
    outline.append((right_c[0], south_bar))
    outline += arc_points(right_c[0], right_c[1], outer, 1.5 * math.pi, 2 * math.pi, 16)[1:]
    outline.append((east_stem, stem_north))
    outline.append((west_stem, stem_north))
    outline += arc_points(right_c[0], right_c[1], inner, 0.0, -0.5 * math.pi, 16)[1:]
    outline.append((left_c[0], north_bar))
    outline += arc_points(left_c[0], left_c[1], outer, 0.5 * math.pi, math.pi, 16)[1:]
    outline.append((west, front_south))
    return _clean_poly(outline)


def on_apron_road(layout: dict, x: float, y: float) -> bool:
    if "apron_road" not in layout:
        return False
    return point_in_poly(x, y, apron_road_outline(layout))


def on_road(layout: dict, x: float, y: float) -> bool:
    road = layout["road"]
    if in_rounded_rect(x, y, road["left"], road["front"], road["right"], road["back"], road["radius"]):
        return True
    curve_y = apron_curve_start_y(layout) if "apron_road" in layout else None
    for exit_ in layout["exit"]:
        y0 = curve_y if exit_["name"] == "front-right" and curve_y is not None else exit_["y"]
        if exit_["x"] <= x <= exit_["x"] + exit_["w"] and y0 <= y <= exit_["y"] + exit_["d"]:
            return True
    return on_apron_road(layout, x, y)


def cycle_centerline(layout: dict) -> tuple[float, float, float, float, float]:
    """Inset cycle edges and corner radius of the road centerline."""
    road = layout["road"]
    half = road["width"] / 2.0
    return (
        road["left"] + half,
        road["front"] + half,
        road["right"] - half,
        road["back"] - half,
        road["radius"] - half,
    )


def on_cycle_centerline(layout: dict, x: float, y: float, tol: float = STOP_CENTER_TOL_MM) -> bool:
    left, front, right, back, rad = cycle_centerline(layout)
    if abs(x - left) <= tol and front + rad - tol <= y <= back - rad + tol:
        return True
    if abs(x - right) <= tol and front + rad - tol <= y <= back - rad + tol:
        return True
    if abs(y - front) <= tol and left + rad - tol <= x <= right - rad + tol:
        return True
    if abs(y - back) <= tol and left + rad - tol <= x <= right - rad + tol:
        return True
    corners = (
        (left + rad, front + rad, math.pi, 1.5 * math.pi),
        (right - rad, front + rad, 1.5 * math.pi, 2.0 * math.pi),
        (right - rad, back - rad, 0.0, 0.5 * math.pi),
        (left + rad, back - rad, 0.5 * math.pi, math.pi),
    )
    for cx, cy, a0, a1 in corners:
        if abs(math.hypot(x - cx, y - cy) - rad) > tol:
            continue
        angle = math.atan2(y - cy, x - cx)
        if angle < 0:
            angle += 2.0 * math.pi
        if a0 - 1e-6 <= angle <= a1 + 1e-6:
            return True
    return False


def on_exit_centerline(layout: dict, x: float, y: float, tol: float = STOP_CENTER_TOL_MM) -> bool:
    for exit_ in layout.get("exit", []):
        if exit_["w"] >= exit_["d"]:
            cy = exit_["y"] + exit_["d"] / 2.0
            if abs(y - cy) <= tol and exit_["x"] - tol <= x <= exit_["x"] + exit_["w"] + tol:
                return True
        else:
            cx = exit_["x"] + exit_["w"] / 2.0
            if abs(x - cx) <= tol and exit_["y"] - tol <= y <= exit_["y"] + exit_["d"] + tol:
                return True
    return False


def stop_along_road_error(layout: dict, stop: dict) -> float:
    """How far the building center sits from its mark, measured along the road."""
    cx, cy = float(stop["cx"]), float(stop["cy"])
    bx = stop["x"] + stop["w"] / 2.0
    by = stop["y"] + stop["d"] / 2.0
    left, front, right, back, _rad = cycle_centerline(layout)
    if abs(cx - left) <= STOP_CENTER_TOL_MM or abs(cx - right) <= STOP_CENTER_TOL_MM:
        return abs(by - cy)
    if abs(cy - front) <= STOP_CENTER_TOL_MM or abs(cy - back) <= STOP_CENTER_TOL_MM:
        return abs(bx - cx)
    for exit_ in layout.get("exit", []):
        if exit_["w"] >= exit_["d"] and abs(cy - (exit_["y"] + exit_["d"] / 2.0)) <= STOP_CENTER_TOL_MM:
            return abs(bx - cx)
        if exit_["d"] > exit_["w"] and abs(cx - (exit_["x"] + exit_["w"] / 2.0)) <= STOP_CENTER_TOL_MM:
            return abs(by - cy)
    return min(abs(bx - cx), abs(by - cy))


def on_road_centerline(layout: dict, x: float, y: float, tol: float = STOP_CENTER_TOL_MM) -> bool:
    """True when the mark sits on a road and on that road's centerline."""
    if on_cycle_centerline(layout, x, y, tol) or on_exit_centerline(layout, x, y, tol):
        return True
    if not on_road(layout, x, y):
        return False
    left, front, right, back, _rad = cycle_centerline(layout)
    return (
        abs(x - left) <= tol
        or abs(x - right) <= tol
        or abs(y - front) <= tol
        or abs(y - back) <= tol
    )


def assert_stops_centered(layout: dict) -> None:
    """Fail if a car-stop mark leaves the road centerline or a stop drifts along the road."""
    errors = []
    for stop in layout["stop"]:
        mark = (float(stop["cx"]), float(stop["cy"]))
        if not on_road_centerline(layout, *mark):
            errors.append(f"stop {stop['id']} mark {mark} is off the road centerline")
        along = stop_along_road_error(layout, stop)
        if along > STOP_CENTER_TOL_MM:
            errors.append(
                f"stop {stop['id']} building center is {along:.2f} mm off its car-stop mark along the road"
            )
    if errors:
        raise ValueError("stops must stay centered on their roads: " + "; ".join(errors))


def dist_to_rect(x: float, y: float, left: float, front: float, right: float, back: float) -> float:
    dx = 0.0 if left <= x <= right else min(abs(x - left), abs(x - right))
    dy = 0.0 if front <= y <= back else min(abs(y - front), abs(y - back))
    if left <= x <= right and front <= y <= back:
        return 0.0
    if left <= x <= right:
        return dy
    if front <= y <= back:
        return dx
    return math.hypot(dx, dy)


def dist_to_cycle_road(x: float, y: float, road: dict) -> float:
    if in_rounded_rect(x, y, road["left"], road["front"], road["right"], road["back"], road["radius"]):
        return 0.0
    rad = road["radius"]
    left, front, right, back = road["left"], road["front"], road["right"], road["back"]
    cx = min(max(x, left + rad), right - rad)
    cy = min(max(y, front + rad), back - rad)
    return max(math.hypot(x - cx, y - cy) - rad, 0.0)


def dist_to_road(layout: dict, x: float, y: float) -> float:
    road = layout["road"]
    dist = dist_to_cycle_road(x, y, road)
    curve_y = apron_curve_start_y(layout) if "apron_road" in layout else None
    for exit_ in layout["exit"]:
        y0 = curve_y if exit_["name"] == "front-right" and curve_y is not None else exit_["y"]
        dist = min(
            dist,
            dist_to_rect(x, y, exit_["x"], y0, exit_["x"] + exit_["w"], exit_["y"] + exit_["d"]),
        )
    if "apron_road" in layout:
        dist = min(dist, dist_to_poly(x, y, apron_road_outline(layout)))
    return dist


def fill_junction_sidewalks(
    parts: list[dict],
    layout: dict,
    z: float,
    h: float,
    color,
) -> None:
    sidewalk = layout["meta"]["sidewalk_mm"]
    plinth = layout["plinth"]
    road = layout["road"]
    terrace_end = layout["left_terrace"]["x"] + layout["left_terrace"]["w"]
    left_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "left")
    right_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "front-right")
    step = 0.25
    # Keep the fill on the cycle side of the terrace ramp. Derive the boxes
    # from the exits so a later layout change still covers both junctions.
    regions = (
        (
            terrace_end,
            left_exit["y"] - sidewalk - 2.0,
            left_exit["x"] + left_exit["w"] + 2.0,
            left_exit["y"] + left_exit["d"] + sidewalk + 2.0,
        ),
        (
            right_exit["x"] - sidewalk - 2.0,
            right_exit["y"],
            right_exit["x"] + right_exit["w"] + sidewalk + 2.0,
            road["front"] + road["radius"] + sidewalk,
        ),
    )
    for x0, y0, x1, y1 in regions:
        cols = int(round((x1 - x0) / step))
        rows = int(round((y1 - y0) / step))
        needed = [[False] * cols for _ in range(rows)]
        for row in range(rows):
            for col in range(cols):
                x = x0 + (col + 0.5) * step
                y = y0 + (row + 0.5) * step
                if not (0.0 <= x <= plinth["w"] and 0.0 <= y <= plinth["d"]):
                    continue
                if on_road(layout, x, y):
                    continue
                if dist_to_road(layout, x, y) <= sidewalk + 1e-6:
                    needed[row][col] = True
        used = [[False] * cols for _ in range(rows)]
        for row in range(rows):
            for col in range(cols):
                if not needed[row][col] or used[row][col]:
                    continue
                width = 1
                while col + width < cols and needed[row][col + width] and not used[row][col + width]:
                    width += 1
                height = 1
                grow = True
                while grow and row + height < rows:
                    for dx in range(width):
                        if not needed[row + height][col + dx] or used[row + height][col + dx]:
                            grow = False
                            break
                    if grow:
                        height += 1
                for dy in range(height):
                    for dx in range(width):
                        used[row + dy][col + dx] = True
                parts.append(
                    box(
                        x0 + col * step,
                        y0 + row * step,
                        z,
                        width * step,
                        height * step,
                        h,
                        color,
                    )
                )


def fill_apron_sidewalks(
    parts: list[dict],
    layout: dict,
    z: float,
    h: float,
    color,
    y0: float | None = None,
    y1: float | None = None,
) -> None:
    sidewalk = layout["meta"]["sidewalk_mm"]
    apron = layout["apron"]
    step = 0.25
    x0 = apron["x"]
    y0 = apron["y"] if y0 is None else y0
    x1 = apron["x"] + apron["w"]
    y1 = apron["y"] + apron["d"] if y1 is None else y1
    cols = int(round((x1 - x0) / step))
    rows = int(round((y1 - y0) / step))
    needed = [[False] * cols for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            x = x0 + (col + 0.5) * step
            y = y0 + (row + 0.5) * step
            if in_screen_bay(layout, x, y):
                continue
            if on_road(layout, x, y):
                continue
            if dist_to_road(layout, x, y) <= sidewalk + 1e-6:
                needed[row][col] = True
    used = [[False] * cols for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            if not needed[row][col] or used[row][col]:
                continue
            width = 1
            while col + width < cols and needed[row][col + width] and not used[row][col + width]:
                width += 1
            height = 1
            grow = True
            while grow and row + height < rows:
                for dx in range(width):
                    if not needed[row + height][col + dx] or used[row + height][col + dx]:
                        grow = False
                        break
                if grow:
                    height += 1
            for dy in range(height):
                for dx in range(width):
                    used[row + dy][col + dx] = True
            parts.append(
                box(
                    x0 + col * step,
                    y0 + row * step,
                    z,
                    width * step,
                    height * step,
                    h,
                    color,
                )
            )


def apron_ramp_high_x(layout: dict) -> float:
    exit_ = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "front-right")
    return float(exit_["x"])


def apron_ramp_low_x(layout: dict) -> float:
    """The ramp reaches the lower section at P4's left boundary."""
    p4 = next(item for item in layout["apron_filler"] if item.get("label") == "P4")
    return float(p4["x"])


def apron_terrace_x(layout: dict) -> float:
    """High land starts at F4's left boundary and runs to the front."""
    f4 = next(item for item in layout["apron_filler"] if item.get("label") == "F4")
    return float(f4["x"])


def apron_land_z(layout: dict, x: float, y: float) -> float:
    """Apron land height. Right of F4 the land matches the cycle."""
    if y >= 0 or x >= apron_terrace_x(layout) - 1e-9:
        return layout["plinth"]["h"]
    return layout["apron"]["h"]


def apron_road_z(layout: dict, x: float, y: float) -> float:
    """Road bed height. The apron road ramps down toward the display."""
    if y >= 0:
        return layout["plinth"]["h"]
    high = apron_ramp_high_x(layout)
    low = apron_ramp_low_x(layout)
    if x >= high:
        return layout["plinth"]["h"]
    if x <= low:
        return layout["apron"]["h"]
    t = (high - x) / (high - low)
    return layout["plinth"]["h"] + t * (layout["apron"]["h"] - layout["plinth"]["h"])


def apron_ground_z(layout: dict, x: float, y: float) -> float:
    """Apron walking surface. The ramp is the road and its sidewalks."""
    if y >= 0:
        return layout["plinth"]["h"]
    sidewalk = layout["meta"]["sidewalk_mm"]
    if on_road(layout, x, y) or dist_to_road(layout, x, y) <= sidewalk + 1e-6:
        return max(apron_land_z(layout, x, y), apron_road_z(layout, x, y))
    return apron_land_z(layout, x, y)


def _apron_sample_y(item: dict, y: float) -> float:
    """Keep a wall-touching apron mass on the apron side of y = 0."""
    if item["y"] < 0:
        return min(y, -1e-6)
    return y


def apron_item_z(layout: dict, item: dict) -> float:
    """Seat a mass on the land. A raised sidewalk stays beside the house."""
    return apron_item_land_z(layout, item)


def apron_item_land_z(layout: dict, item: dict) -> float:
    """Lowest land under a mass."""
    best = layout["plinth"]["h"]
    for i in range(5):
        for j in range(5):
            x = item["x"] + item["w"] * i / 4
            y = _apron_sample_y(item, item["y"] + item["d"] * j / 4)
            best = min(best, apron_land_z(layout, x, y))
    return best


def _clip_poly_y(
    points: list[tuple[float, float]],
    y_min: float | None = None,
    y_max: float | None = None,
) -> list[tuple[float, float]]:
    clipped = _clean_poly(points)
    if y_min is not None:
        clipped = _clip_halfplane(clipped, lambda p, y_min=y_min: p[1] >= y_min - 1e-9)
    if y_max is not None:
        clipped = _clip_halfplane(clipped, lambda p, y_max=y_max: p[1] <= y_max + 1e-9)
    return clipped


def _clip_poly_x(
    points: list[tuple[float, float]],
    x_min: float | None = None,
    x_max: float | None = None,
) -> list[tuple[float, float]]:
    clipped = _clean_poly(points)
    if x_min is not None:
        clipped = _clip_halfplane(clipped, lambda p, x_min=x_min: p[0] >= x_min - 1e-9)
    if x_max is not None:
        clipped = _clip_halfplane(clipped, lambda p, x_max=x_max: p[0] <= x_max + 1e-9)
    return clipped


def add_sloped_polygon(
    parts: list[dict],
    points: list[tuple[float, float]],
    z_fn,
    h: float,
    color,
) -> None:
    pts, faces = _ear_clip(points)
    for i, j, k in faces:
        tri = [pts[i], pts[j], pts[k]]
        if _poly_area(tri) < 0:
            tri = list(reversed(tri))
        z0 = [z_fn(x, y) for x, y in tri]
        verts = [[x, y, z] for (x, y), z in zip(tri, z0)]
        verts += [[x, y, z + h] for (x, y), z in zip(tri, z0)]
        parts.append(
            mesh(
                verts,
                [
                    [3, 4, 5],
                    [0, 2, 1],
                    [0, 1, 4, 3],
                    [1, 2, 5, 4],
                    [2, 0, 3, 5],
                ],
                color,
            )
        )


def add_cell_prism(
    parts: list[dict],
    x: float,
    y: float,
    w: float,
    d: float,
    z00: float,
    z10: float,
    z11: float,
    z01: float,
    h: float,
    color,
) -> None:
    verts = [
        [x, y, z00],
        [x + w, y, z10],
        [x + w, y + d, z11],
        [x, y + d, z01],
        [x, y, z00 + h],
        [x + w, y, z10 + h],
        [x + w, y + d, z11 + h],
        [x, y + d, z01 + h],
    ]
    parts.append(
        mesh(
            verts,
            [
                [4, 5, 6, 7],
                [0, 3, 2, 1],
                [0, 1, 5, 4],
                [1, 2, 6, 5],
                [2, 3, 7, 6],
                [3, 0, 4, 7],
            ],
            color,
        )
    )


def add_ramp_grid(
    parts: list[dict],
    layout: dict,
    inside,
    z_fn,
    h: float,
    color,
    step: float = 0.4,
) -> None:
    apron = layout["apron"]
    low = apron_ramp_low_x(layout)
    high = apron_ramp_high_x(layout)
    x = low
    while x < high - 1e-9:
        w = min(step, high - x)
        y = apron["y"]
        while y < -1e-9:
            d = min(step, -y)
            cx = x + w / 2
            cy = y + d / 2
            if inside(cx, cy):
                add_cell_prism(
                    parts,
                    x,
                    y,
                    w,
                    d,
                    z_fn(x, y),
                    z_fn(x + w, y),
                    z_fn(x + w, y + d),
                    z_fn(x, y + d),
                    h,
                    color,
                )
            y += step
        x += step


def add_apron_road_mesh(parts: list[dict], layout: dict) -> None:
    outline = apron_road_outline(layout)
    road_h = layout["meta"]["road_mm"]
    low = apron_ramp_low_x(layout)
    high = apron_ramp_high_x(layout)
    apron_road = _clip_poly_y(outline, y_max=0.0)
    add_polygon(parts, _clip_poly_x(apron_road, x_max=low), layout["apron"]["h"], road_h, ROAD)
    add_ramp_grid(
        parts,
        layout,
        lambda x, y: point_in_poly(x, y, apron_road),
        lambda x, y: apron_road_z(layout, x, y),
        road_h,
        ROAD,
    )
    add_polygon(parts, _clip_poly_x(apron_road, x_min=high), layout["plinth"]["h"], road_h, ROAD)
    plinth_road = _clip_poly_y(outline, y_min=0.0)
    add_polygon(parts, plinth_road, layout["plinth"]["h"], road_h, ROAD)


def add_apron_ramp_body(parts: list[dict], layout: dict) -> None:
    sidewalk = layout["meta"]["sidewalk_mm"]
    outline = _clip_poly_y(
        apron_road_outline(layout, sidewalk),
        y_min=layout["apron"]["y"],
        y_max=0.0,
    )
    high = apron_ramp_high_x(layout)
    apron = layout["apron"]
    low = apron_ramp_low_x(layout)
    step = 0.4
    x = low
    while x < high - 1e-9:
        w = min(step, high - x)
        y = apron["y"]
        while y < -1e-9:
            d = min(step, -y)
            cx = x + w / 2
            cy = y + d / 2
            if point_in_poly(cx, cy, outline):
                z00 = apron_road_z(layout, x, y)
                z10 = apron_road_z(layout, x + w, y)
                z11 = apron_road_z(layout, x + w, y + d)
                z01 = apron_road_z(layout, x, y + d)
                base = apron_land_z(layout, cx, cy)
                if max(z00, z10, z11, z01) > base + 1e-6:
                    parts.append(
                        mesh(
                            [
                                [x, y, base],
                                [x + w, y, base],
                                [x + w, y + d, base],
                                [x, y + d, base],
                                [x, y, z00],
                                [x + w, y, z10],
                                [x + w, y + d, z11],
                                [x, y + d, z01],
                            ],
                            [
                                [4, 5, 6, 7],
                                [0, 3, 2, 1],
                                [0, 1, 5, 4],
                                [1, 2, 6, 5],
                                [2, 3, 7, 6],
                                [3, 0, 4, 7],
                            ],
                            PLINTH,
                        )
                    )
            y += step
        x += step
    high_piece = _clip_poly_x(_clip_poly_x(outline, x_min=high), x_max=apron_terrace_x(layout))
    if len(high_piece) >= 3 and layout["plinth"]["h"] > layout["apron"]["h"] + 1e-6:
        add_polygon(parts, high_piece, layout["apron"]["h"], layout["plinth"]["h"] - layout["apron"]["h"], PLINTH)


def add_apron_sidewalk_ring(parts: list[dict], layout: dict) -> None:
    sidewalk = layout["meta"]["sidewalk_mm"]
    curb = layout["meta"]["curb_mm"]
    inner = apron_road_outline(layout)
    outer = apron_road_outline(layout, sidewalk)
    if len(inner) != len(outer) or len(inner) < 3:
        fill_apron_sidewalks(parts, layout, layout["apron"]["h"], curb, WALK)
        fill_apron_sidewalks(
            parts,
            layout,
            layout["plinth"]["h"],
            curb,
            WALK,
            y0=0.0,
            y1=apron_curve_start_y(layout) + sidewalk,
        )
        return
    n = len(inner)
    low = apron_ramp_low_x(layout)
    high = apron_ramp_high_x(layout)
    for i in range(n):
        quad = [outer[i], outer[(i + 1) % n], inner[(i + 1) % n], inner[i]]
        apron_piece = _clip_poly_y(quad, y_min=layout["apron"]["y"], y_max=0.0)
        if len(apron_piece) >= 3:
            cx = sum(p[0] for p in apron_piece) / len(apron_piece)
            cy = sum(p[1] for p in apron_piece) / len(apron_piece)
            if not in_screen_bay(layout, cx, cy):
                add_polygon(parts, _clip_poly_x(apron_piece, x_max=low), layout["apron"]["h"], curb, WALK)
                add_ramp_grid(
                    parts,
                    layout,
                    lambda x, y, piece=apron_piece: point_in_poly(x, y, piece),
                    lambda x, y: apron_road_z(layout, x, y),
                    curb,
                    WALK,
                )
                add_polygon(parts, _clip_poly_x(apron_piece, x_min=high), layout["plinth"]["h"], curb, WALK)
        plinth_piece = _clip_poly_y(quad, y_min=0.0)
        if len(plinth_piece) >= 3:
            add_polygon(parts, plinth_piece, layout["plinth"]["h"], curb, WALK)


def add_apron_roads(parts: list[dict], layout: dict) -> None:
    apron = layout["apron"]
    add_apron_ramp_body(parts, layout)
    add_apron_road_mesh(parts, layout)
    add_apron_sidewalk_ring(parts, layout)
    curb = layout["meta"]["curb_mm"]
    for item in layout.get("apron_filler", []):
        z = apron_item_z(layout, item)
        land = apron_item_land_z(layout, item)
        if z > land + 1e-6:
            parts.append(box(item["x"], item["y"], land, item["w"], item["d"], z - land, GROUND))
        parts.append(box(item["x"], item["y"], z, item["w"], item["d"], curb, GROUND))


def fill_apron_ground(parts: list[dict], layout: dict, z: float, h: float, color, x0: float, x1: float) -> None:
    """Cover apron land. Roads, sidewalks, and the screen bay stay clear."""
    sidewalk = layout["meta"]["sidewalk_mm"]
    apron = layout["apron"]
    step = 0.25
    y0 = apron["y"]
    y1 = 0.0
    cols = int(round((x1 - x0) / step))
    rows = int(round((y1 - y0) / step))
    needed = [[False] * cols for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            x = x0 + (col + 0.5) * step
            y = y0 + (row + 0.5) * step
            if in_screen_bay(layout, x, y):
                continue
            if on_road(layout, x, y):
                continue
            if dist_to_road(layout, x, y) <= sidewalk + 1e-6:
                continue
            needed[row][col] = True
    used = [[False] * cols for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            if not needed[row][col] or used[row][col]:
                continue
            width = 1
            while col + width < cols and needed[row][col + width] and not used[row][col + width]:
                width += 1
            height = 1
            grow = True
            while grow and row + height < rows:
                for dx in range(width):
                    if not needed[row + height][col + dx] or used[row + height][col + dx]:
                        grow = False
                        break
                if grow:
                    height += 1
            for dy in range(height):
                for dx in range(width):
                    used[row + dy][col + dx] = True
            parts.append(
                box(
                    x0 + col * step,
                    y0 + row * step,
                    z,
                    width * step,
                    height * step,
                    h,
                    color,
                )
            )


def build_parts(layout: dict) -> list[dict]:
    plinth = layout["plinth"]
    road = layout["road"]
    loads = layout["load"]
    monument = layout["monument"]
    car = layout["car"]
    z0 = plinth["h"]
    terrace = layout["left_terrace"]
    rise = terrace["rise"]
    terrace_end = terrace["x"] + terrace["w"]
    ramp_run = terrace["ramp_run"]
    ramp_start = terrace_end - ramp_run
    sidewalk = layout["meta"]["sidewalk_mm"]
    curb = layout["meta"]["curb_mm"]
    road_h = layout["meta"]["road_mm"]
    walk = z0 + curb
    road_top = z0 + road_h
    terrace_walk = z0 + rise + curb
    left_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "left")
    right_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "front-right")
    exit_cuts = [
        {
            "x": left_exit["x"],
            "y": left_exit["y"],
            "w": left_exit["w"],
            "d": left_exit["d"],
        },
        {
            "x": right_exit["x"],
            "y": right_exit["y"],
            "w": right_exit["w"],
            "d": right_exit["d"],
        },
    ]
    inner_l = road["left"] + road["width"]
    inner_r = road["right"] - road["width"]
    inner_f = road["front"] + road["width"]
    inner_b = road["back"] - road["width"]
    parts: list[dict] = []
    add_plinth(parts, layout)
    parts.extend(
        [
            box(0, 0, z0, ramp_start, left_exit["y"] - sidewalk, rise + curb, GROUND),
            box(0, left_exit["y"] + left_exit["d"] + sidewalk, z0, ramp_start, plinth["d"] - (left_exit["y"] + left_exit["d"] + sidewalk), rise + curb, GROUND),
            box(ramp_start, 0, z0, ramp_run, left_exit["y"] - sidewalk, rise + curb, GROUND),
            box(ramp_start, left_exit["y"] + left_exit["d"] + sidewalk, z0, ramp_run, plinth["d"] - (left_exit["y"] + left_exit["d"] + sidewalk), rise + curb, GROUND),
            box(terrace_end, 0, z0, right_exit["x"] - sidewalk - terrace_end, road["front"] - sidewalk, curb, GROUND),
            box(right_exit["x"] + right_exit["w"] + sidewalk, 0, z0, plinth["w"] - (right_exit["x"] + right_exit["w"] + sidewalk), road["front"] - sidewalk, curb, GROUND),
            box(terrace_end, road["back"] + sidewalk, z0, plinth["w"] - terrace_end, plinth["d"] - (road["back"] + sidewalk), curb, GROUND),
            box(road["right"] + sidewalk, road["front"] - sidewalk, z0, plinth["w"] - (road["right"] + sidewalk), road["back"] - road["front"] + 2 * sidewalk, curb, GROUND),
            box(layout["terrace"]["x"], layout["terrace"]["y"], terrace_walk, layout["terrace"]["w"], layout["terrace"]["d"], 0.4, GROUND),
        ]
    )
    add_court(parts, road, sidewalk, z0, curb, GROUND)
    add_corner_pockets(
        parts,
        road,
        sidewalk,
        z0,
        curb,
        GROUND,
        exit_cuts,
    )
    add_outer_sidewalk(
        parts,
        road,
        sidewalk,
        z0,
        curb,
        WALK,
        exit_cuts,
    )
    add_inner_sidewalk(parts, road, sidewalk, z0, curb, WALK, exit_cuts)
    add_road_cycle(parts, road, z0, road_h, ROAD)

    parts.append(box(left_exit["x"], left_exit["y"], z0 + rise, ramp_start - left_exit["x"], left_exit["d"], road_h, ROAD))
    parts.append(ramp(ramp_start, left_exit["y"], z0, ramp_run, left_exit["d"], rise, road_h, ROAD))
    if left_exit["x"] + left_exit["w"] > terrace_end:
        parts.append(box(terrace_end, left_exit["y"], z0, left_exit["x"] + left_exit["w"] - terrace_end, left_exit["d"], road_h, ROAD))
    # Exit sidewalks stop before the cycle road. The junction fill closes the
    # corner wraps without putting sidewalk on either road.
    left_walk_end = min(left_exit["x"] + left_exit["w"], road["left"] - sidewalk)
    left_ramp_end = min(ramp_start, left_walk_end)
    for side_y in (left_exit["y"] - sidewalk, left_exit["y"] + left_exit["d"]):
        if left_ramp_end > left_exit["x"]:
            add_walk_box(
                parts,
                left_exit["x"],
                side_y,
                z0 + rise,
                left_ramp_end - left_exit["x"],
                sidewalk,
                curb,
                WALK,
                exit_cuts,
            )
        if left_walk_end > ramp_start:
            parts.append(ramp(ramp_start, side_y, z0, min(ramp_run, left_walk_end - ramp_start), sidewalk, rise, curb, WALK))

    curve_y = apron_curve_start_y(layout)
    parts.append(box(right_exit["x"], curve_y, z0, right_exit["w"], right_exit["y"] + right_exit["d"] - curve_y, road_h, ROAD))
    right_walk_end = min(right_exit["y"] + right_exit["d"], road["front"] - sidewalk)
    right_walk_d = max(right_walk_end - curve_y, 0)
    add_walk_box(parts, right_exit["x"] - sidewalk, curve_y, z0, sidewalk, right_walk_d, curb, WALK, exit_cuts)
    add_walk_box(parts, right_exit["x"] + right_exit["w"], curve_y, z0, sidewalk, right_walk_d, curb, WALK, exit_cuts)
    fill_junction_sidewalks(parts, layout, z0, curb, WALK)
    add_apron_roads(parts, layout)
    fill_apron_ground(parts, layout, layout["apron"]["h"], curb, GROUND, layout["apron"]["x"], apron_terrace_x(layout))
    fill_apron_ground(
        parts,
        layout,
        layout["plinth"]["h"],
        curb,
        GROUND,
        apron_terrace_x(layout),
        layout["apron"]["x"] + layout["apron"]["w"],
    )

    for lot in layout.get("parking", []):
        add_parking = box(lot["x"], lot["y"], walk_z(layout, lot["x"] + lot["w"] / 2), lot["w"], lot["d"], 0.2, PARK)
        parts.append(add_parking)

    mx = monument["cx"] - monument["platform_w"] / 2
    my = monument["cy"] - monument["platform_d"] / 2
    pose = monument_pose(layout)
    court_z = pose["court_z"]
    parts.append(box(mx, my, court_z, monument["platform_w"], monument["platform_d"], 1.2, MONUMENT))
    for dx in (-monument["span_x"] / 2, monument["span_x"] / 2):
        for dy in (-monument["span_y"] / 2, monument["span_y"] / 2):
            parts.append(cyl(monument["cx"] + dx, monument["cy"] + dy, court_z + 1.2, monument["column_r"], monument["column_h"], MONUMENT))
    parts.append(box(pose["roof_x"], pose["roof_y"], pose["roof_z"], pose["roof_w"], pose["roof_d"], monument["roof_h"], MONUMENT))
    parts.append(box(pose["clock_x"], pose["clock_y"], pose["clock_z"], pose["clock_w"], pose["clock_d"], pose["clock_h"], CLOCK))

    for load in loads:
        load_z = walk_z(layout, load["x"] + load["w"] / 2)
        parts.append(box(load["x"], load["y"], load_z, load["w"], load["d"], load["h"], LOAD))
        if "lantern_w" in load:
            parts.append(
                box(
                    load["x"] + load["lantern_inset_x"],
                    load["y"] - 0.2,
                    load_z + load["lantern_inset_z"],
                    load["lantern_w"],
                    0.25,
                    load["lantern_h"],
                    LANTERN,
                )
            )
    for filler in layout["filler"]:
        color = TOWER if filler.get("kind") == "tower" else FILLER
        parts.append(
            box(
                filler["x"],
                filler["y"],
                walk_z(layout, filler["x"] + filler["w"] / 2, filler["y"] + filler["d"] / 2),
                filler["w"],
                filler["d"],
                filler["h"],
                color,
            )
        )
    for filler in layout.get("apron_filler", []):
        parts.append(
            box(
                filler["x"],
                filler["y"],
                apron_item_z(layout, filler) + layout["meta"]["curb_mm"],
                filler["w"],
                filler["d"],
                filler["h"],
                FILLER,
            )
        )
    for stop in layout["stop"]:
        parts.append(
            box(
                stop["x"],
                stop["y"],
                walk_z(layout, stop["x"] + stop["w"] / 2),
                stop["w"],
                stop["d"],
                stop["h"],
                STOP,
            )
        )
    for arch in layout["arch"]:
        add_arch(parts, arch, walk)
    for lamp in layout.get("lamp", []):
        add_lamp(parts, lamp, walk_z(layout, lamp["x"]))
    parts.append(
        box(
            car["cx"] - car["w"] / 2,
            car["cy"] - car["d"] / 2,
            road_z(layout, car["cx"]),
            car["w"],
            car["d"],
            car["h"],
            CAR,
        )
    )
    return parts


def scad_color(color: tuple[float, float, float]) -> str:
    r, g, b = color
    return f"[{r:.3f}, {g:.3f}, {b:.3f}]"


def to_scad(parts: list[dict]) -> str:
    lines = ["// Generated from layout.toml by cad/model.py. Do not edit.", "$fn = 36;", ""]
    for part in parts:
        color = scad_color(tuple(part["color"]))
        if part["kind"] == "box":
            lines.append(
                f"color({color}) translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
                f"cube([{part['w']:.3f}, {part['d']:.3f}, {part['h']:.3f}]);"
            )
        elif part["kind"] == "tube":
            tube_scad = (
                f"translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
                f"difference() {{ cylinder(h={part['h']:.3f}, r={part['r']:.3f}); "
                f"translate([0, 0, -0.05]) cylinder(h={part['h'] + 0.1:.3f}, r={part['r_inner']:.3f}); }}"
            )
            a0 = part.get("a0", 0.0)
            a1 = part.get("a1", 2 * math.pi)
            if abs((a1 - a0) - 2 * math.pi) > 1e-6:
                pad = 0.02
                angles = [a0, a1]
                step = math.pi / 2
                mark = math.ceil(a0 / step) * step
                while mark < a1 - 1e-9:
                    angles.append(mark)
                    mark += step
                xs = [0.0] + [part["r"] * math.cos(a) for a in angles]
                ys = [0.0] + [part["r"] * math.sin(a) for a in angles]
                clip_x = part["x"] + min(xs) - pad
                clip_y = part["y"] + min(ys) - pad
                clip_w = max(xs) - min(xs) + 2 * pad
                clip_d = max(ys) - min(ys) + 2 * pad
                tube_scad = (
                    f"intersection() {{ {tube_scad} "
                    f"translate([{clip_x:.3f}, {clip_y:.3f}, {part['z'] - 0.05:.3f}]) "
                    f"cube([{clip_w:.3f}, {clip_d:.3f}, {part['h'] + 0.1:.3f}]); }}"
                )
            lines.append(f"color({color}) {tube_scad}")
        elif part["kind"] == "disk":
            disk_scad = (
                f"translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
                f"cylinder(h={part['h']:.3f}, r={part['r']:.3f});"
            )
            pad = 0.02
            angles = [part["a0"], part["a1"]]
            xs = [0.0] + [part["r"] * math.cos(a) for a in angles]
            ys = [0.0] + [part["r"] * math.sin(a) for a in angles]
            clip_x = part["x"] + min(xs) - pad
            clip_y = part["y"] + min(ys) - pad
            lines.append(
                f"color({color}) intersection() {{ {disk_scad} "
                f"translate([{clip_x:.3f}, {clip_y:.3f}, {part['z'] - 0.05:.3f}]) "
                f"cube([{max(xs) - min(xs) + 2 * pad:.3f}, {max(ys) - min(ys) + 2 * pad:.3f}, {part['h'] + 0.1:.3f}]); }}"
            )
        elif part["kind"] == "pocket":
            sx = -1 if math.cos(part["a0"]) + math.cos(part["a1"]) < 0 else 1
            sy = -1 if math.sin(part["a0"]) + math.sin(part["a1"]) < 0 else 1
            x0 = part["x"] if sx > 0 else part["x"] - part["r"]
            y0 = part["y"] if sy > 0 else part["y"] - part["r"]
            cut = "".join(
                f" translate([{c['x']:.3f}, {c['y']:.3f}, {part['z'] - 0.05:.3f}]) "
                f"cube([{c['w']:.3f}, {c['d']:.3f}, {part['h'] + 0.1:.3f}]);"
                for c in part.get("cutouts", [])
            )
            lines.append(
                f"color({color}) difference() {{ translate([{x0:.3f}, {y0:.3f}, {part['z']:.3f}]) "
                f"cube([{part['r']:.3f}, {part['r']:.3f}, {part['h']:.3f}]); "
                f"translate([{part['x']:.3f}, {part['y']:.3f}, {part['z'] - 0.05:.3f}]) "
                f"cylinder(h={part['h'] + 0.1:.3f}, r={part['r']:.3f});{cut} }}"
            )
        elif part["kind"] == "mesh":
            pts = ", ".join(
                f"[{v[0]:.3f},{v[1]:.3f},{v[2]:.3f}]" for v in part["vertices"]
            )
            faces = ", ".join("[" + ", ".join(str(i) for i in face) + "]" for face in part["faces"])
            lines.append(f"color({color}) polyhedron(points=[{pts}], faces=[{faces}]);")
        elif part["kind"] == "ramp":
            x, y, z = part["x"], part["y"], part["z"]
            run, d, rise, h = part["run"], part["d"], part["rise"], part["h"]
            high = part.get("high", "left")
            left_top = z + rise + h if high == "left" else z + h
            right_top = z + h if high == "left" else z + rise + h
            lines.append(
                "color({color}) polyhedron(points=["
                f"[{x:.3f},{y:.3f},{z:.3f}],[{x + run:.3f},{y:.3f},{z:.3f}],"
                f"[{x + run:.3f},{y + d:.3f},{z:.3f}],[{x:.3f},{y + d:.3f},{z:.3f}],"
                f"[{x:.3f},{y:.3f},{left_top:.3f}],[{x + run:.3f},{y:.3f},{right_top:.3f}],"
                f"[{x + run:.3f},{y + d:.3f},{right_top:.3f}],[{x:.3f},{y + d:.3f},{left_top:.3f}]"
                "], faces=[[0,1,2,3],[4,7,6,5],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]]);".format(
                    color=color
                )
            )
        else:
            lines.append(
                f"color({color}) translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
                f"cylinder(h={part['h']:.3f}, r={part['r']:.3f});"
            )
    return "\n".join(lines) + "\n"


def scene(layout: dict | None = None) -> dict:
    layout = layout or load_layout()
    assert_stops_centered(layout)
    return {"units": "mm", "parts": build_parts(layout)}


def write_scad(path: Path, layout: dict | None = None) -> Path:
    layout = layout or load_layout()
    path.write_text(to_scad(build_parts(layout)))
    return path


def main() -> None:
    print(json.dumps(scene(), indent=2))


if __name__ == "__main__":
    main()
