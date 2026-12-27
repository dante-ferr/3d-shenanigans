"""Pure 2D/3D geometry primitives, polygon operations, and grid packers."""

from __future__ import annotations

import math
from typing import Callable

from .palette import Color

Point2D = tuple[float, float]


# ---------------------------------------------------------------------------
# Primitive part constructors
# ---------------------------------------------------------------------------

def box(
    x: float, y: float, z: float, w: float, d: float, h: float, color: Color, rot_deg: float = 0.0,
) -> dict:
    if abs(rot_deg) <= 1e-12:
        return {"kind": "box", "x": x, "y": y, "z": z, "w": w, "d": d, "h": h, "color": color}
    cx, cy = x + w / 2.0, y + d / 2.0
    rad = math.radians(rot_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    corners = [(-w / 2.0, -d / 2.0), (w / 2.0, -d / 2.0), (w / 2.0, d / 2.0), (-w / 2.0, d / 2.0)]
    xy = [(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca) for dx, dy in corners]
    verts = [[px, py, z] for px, py in xy] + [[px, py, z + h] for px, py in xy]
    faces = [
        [0, 3, 2, 1],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 7],
    ]
    return mesh(verts, faces, color)


def cyl(x: float, y: float, z: float, r: float, h: float, color: Color) -> dict:
    return {"kind": "cyl", "x": x, "y": y, "z": z, "r": r, "h": h, "color": color}


def tube(
    x: float,
    y: float,
    z: float,
    r_outer: float,
    r_inner: float,
    h: float,
    color: Color,
    a0: float = 0.0,
    a1: float | None = None,
) -> dict:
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


def disk(x: float, y: float, z: float, r: float, h: float, color: Color, a0: float, a1: float) -> dict:
    return {"kind": "disk", "x": x, "y": y, "z": z, "r": r, "h": h, "a0": a0, "a1": a1, "color": color}


def pocket(
    x: float,
    y: float,
    z: float,
    r: float,
    h: float,
    color: Color,
    a0: float,
    a1: float,
    cutouts: list[dict] | None = None,
) -> dict:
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


def ramp(
    x: float,
    y: float,
    z: float,
    run: float,
    d: float,
    rise: float,
    h: float,
    color: Color,
    high: str = "left",
) -> dict:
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


def mesh(vertices: list[list[float]], faces: list[list[int]], color: Color) -> dict:
    return {"kind": "mesh", "vertices": vertices, "faces": faces, "color": color}


def tri_prism(x: float, w: float, yz: list[Point2D], color: Color) -> dict:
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
    color: Color,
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


# ---------------------------------------------------------------------------
# 2D polygon utilities
# ---------------------------------------------------------------------------

def clean_poly(points: list[Point2D]) -> list[Point2D]:
    cleaned: list[Point2D] = []
    for point in points:
        if not cleaned or math.hypot(point[0] - cleaned[-1][0], point[1] - cleaned[-1][1]) > 1e-6:
            cleaned.append(point)
    if len(cleaned) > 1 and math.hypot(cleaned[0][0] - cleaned[-1][0], cleaned[0][1] - cleaned[-1][1]) <= 1e-6:
        cleaned.pop()
    return cleaned


def poly_area(points: list[Point2D]) -> float:
    area = 0.0
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        area += x1 * y2 - x2 * y1
    return 0.5 * area


def _intersect(a: Point2D, b: Point2D, inside: Callable[[Point2D], bool]) -> Point2D:
    ax, ay = a
    bx, by = b
    for _ in range(24):
        mx, my = (ax + bx) / 2, (ay + by) / 2
        if inside((mx, my)) == inside(a):
            ax, ay = mx, my
        else:
            bx, by = mx, my
    return ((ax + bx) / 2, (ay + by) / 2)


def clip_halfplane(points: list[Point2D], inside: Callable[[Point2D], bool]) -> list[Point2D]:
    if not points:
        return []
    out: list[Point2D] = []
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
    return clean_poly(out)


def clip_poly_x(
    points: list[Point2D],
    x_min: float | None = None,
    x_max: float | None = None,
) -> list[Point2D]:
    clipped = clean_poly(points)
    if x_min is not None:
        clipped = clip_halfplane(clipped, lambda p, x_min=x_min: p[0] >= x_min - 1e-9)
    if x_max is not None:
        clipped = clip_halfplane(clipped, lambda p, x_max=x_max: p[0] <= x_max + 1e-9)
    return clipped


def clip_poly_y(
    points: list[Point2D],
    y_min: float | None = None,
    y_max: float | None = None,
) -> list[Point2D]:
    clipped = clean_poly(points)
    if y_min is not None:
        clipped = clip_halfplane(clipped, lambda p, y_min=y_min: p[1] >= y_min - 1e-9)
    if y_max is not None:
        clipped = clip_halfplane(clipped, lambda p, y_max=y_max: p[1] <= y_max + 1e-9)
    return clipped


def subtract_rect(points: list[Point2D], cut: dict) -> list[list[Point2D]]:
    x0, y0 = cut["x"], cut["y"]
    x1, y1 = cut["x"] + cut["w"], cut["y"] + cut["d"]
    remaining = clean_poly(points)
    kept: list[list[Point2D]] = []
    tests = (
        lambda p: p[0] <= x0 + 1e-9,
        lambda p: p[0] >= x1 - 1e-9,
        lambda p: p[1] <= y0 + 1e-9,
        lambda p: p[1] >= y1 - 1e-9,
    )
    for test in tests:
        if len(remaining) < 3:
            break
        outside = clip_halfplane(remaining, test)
        if len(outside) >= 3 and abs(poly_area(outside)) > 1e-6:
            kept.append(outside)
        remaining = clip_halfplane(remaining, lambda p, test=test: not test(p))
    return kept


def subtract_rects(points: list[Point2D], cutouts: list[dict]) -> list[list[Point2D]]:
    pieces = [clean_poly(points)]
    for cut in cutouts:
        next_pieces: list[list[Point2D]] = []
        for piece in pieces:
            next_pieces.extend(subtract_rect(piece, cut))
        pieces = next_pieces
    return [piece for piece in pieces if len(piece) >= 3 and abs(poly_area(piece)) > 1e-6]


def extrude_convex(points: list[Point2D], z: float, h: float, color: Color) -> dict | None:
    pts = clean_poly(points)
    if len(pts) < 3 or abs(poly_area(pts)) <= 1e-6:
        return None
    if poly_area(pts) < 0:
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


def _cross(a: Point2D, b: Point2D, c: Point2D) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _point_in_triangle(point: Point2D, a: Point2D, b: Point2D, c: Point2D) -> bool:
    c1 = _cross(a, b, point)
    c2 = _cross(b, c, point)
    c3 = _cross(c, a, point)
    has_neg = c1 < -1e-9 or c2 < -1e-9 or c3 < -1e-9
    has_pos = c1 > 1e-9 or c2 > 1e-9 or c3 > 1e-9
    return not (has_neg and has_pos)


def ear_clip(points: list[Point2D]) -> tuple[list[Point2D], list[list[int]]]:
    pts = clean_poly(points)
    if len(pts) < 3:
        return pts, []
    if poly_area(pts) < 0:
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
            if any(_point_in_triangle(pts[j], a, b, c) for j in idx if j not in (i0, i1, i2)):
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


# ---------------------------------------------------------------------------
# Mesh / extrusion builders
# ---------------------------------------------------------------------------

def add_polygon(parts: list[dict], points: list[Point2D], z: float, h: float, color: Color) -> None:
    pts, faces = ear_clip(points)
    for i, j, k in faces:
        solid = extrude_convex([pts[i], pts[j], pts[k]], z, h, color)
        if solid:
            parts.append(solid)


def add_extruded(
    parts: list[dict],
    polygons: list[list[Point2D]],
    z: float,
    h: float,
    color: Color,
    cutouts: list[dict] | None = None,
) -> None:
    for polygon in polygons:
        for piece in subtract_rects(polygon, cutouts or []):
            solid = extrude_convex(piece, z, h, color)
            if solid:
                parts.append(solid)


def add_sloped_polygon(
    parts: list[dict],
    points: list[Point2D],
    z_fn: Callable[[float, float], float],
    h: float,
    color: Color,
) -> None:
    pts, faces = ear_clip(points)
    for i, j, k in faces:
        tri = [pts[i], pts[j], pts[k]]
        if poly_area(tri) < 0:
            tri = list(reversed(tri))
        z0 = [z_fn(x, y) for x, y in tri]
        verts = [[x, y, z] for (x, y), z in zip(tri, z0)] + [[x, y, z + h] for (x, y), z in zip(tri, z0)]
        parts.append(
            mesh(
                verts,
                [[3, 4, 5], [0, 2, 1], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]],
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
    color: Color,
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


def fill_grid_boxes(
    parts: list[dict],
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    step: float,
    predicate: Callable[[float, float], bool],
    z: float,
    h: float,
    color: Color,
) -> None:
    """Sample a 2D region on a regular grid and greedily merge matching cells into boxes."""
    cols = int(round((x1 - x0) / step))
    rows = int(round((y1 - y0) / step))
    needed = [
        [predicate(x0 + (col + 0.5) * step, y0 + (row + 0.5) * step) for col in range(cols)]
        for row in range(rows)
    ]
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
            parts.append(box(x0 + col * step, y0 + row * step, z, width * step, height * step, h, color))


# ---------------------------------------------------------------------------
# Arc, ring, and 2D spatial queries
# ---------------------------------------------------------------------------

def arc_points(cx: float, cy: float, r: float, a0: float, a1: float, n: int = 16) -> list[Point2D]:
    return [
        (cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n))
        for i in range(n + 1)
    ]


def ring_quads(cx: float, cy: float, r_outer: float, r_inner: float, a0: float, a1: float, n: int = 16):
    outer = arc_points(cx, cy, r_outer, a0, a1, n)
    inner = arc_points(cx, cy, r_inner, a0, a1, n)
    return [[outer[i], outer[i + 1], inner[i + 1], inner[i]] for i in range(n)]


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
    outline = clean_poly(outline)
    cx = (left + right) / 2
    cy = (front + back) / 2
    return [[(cx, cy), outline[i], outline[(i + 1) % len(outline)]] for i in range(len(outline))]


def in_rounded_rect(x: float, y: float, left: float, front: float, right: float, back: float, rad: float) -> bool:
    if x < left or x > right or y < front or y > back:
        return False
    cx = left + rad if x < left + rad else right - rad if x > right - rad else x
    cy = front + rad if y < front + rad else back - rad if y > back - rad else y
    return (x - cx) ** 2 + (y - cy) ** 2 <= rad ** 2 + 1e-9


def point_in_poly(x: float, y: float, points: list[Point2D]) -> bool:
    inside = False
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        if (y1 > y) != (y2 > y):
            at_x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < at_x:
                inside = not inside
    return inside


def dist_to_poly(x: float, y: float, points: list[Point2D]) -> float:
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
