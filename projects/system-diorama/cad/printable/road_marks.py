"""Flat painted road markings for the printable city deck.

The printed road stays smooth. After OpenSCAD export, upward road and parking
triangles are split along the marking outlines so the painted preview can color
those faces. The split adds no height and no recess.
"""

from __future__ import annotations

from dataclasses import dataclass

try:
    import numpy as np
except ModuleNotFoundError:  # pragma: no cover - only needed when imprinting STL triangles
    np = None  # type: ignore[assignment]

from .common import load_context

# Paint-preview sizes. Crosswalk bars run parallel to the front road.
CW_BARS = 5
CW_BAR_W = 0.60
CW_GAP = 0.50
CW_LEN = 6.4
STOP_W = 0.40
CENTER_DASH = 1.75
CENTER_GAP = 1.25
CENTER_STROKE = 0.30
PARK_STROKE = 0.35


@dataclass(frozen=True)
class FlatMark:
    name: str
    x0: float
    y0: float
    x1: float
    y1: float
    z: float


def road_mark_specs() -> list[FlatMark]:
    """Axis-aligned marking rectangles in assembled world coordinates."""
    L, _hw, _drive = load_context()
    road = L.road
    monument = L.monument
    left_exit, right_exit = L.left_exit, L.right_exit
    z_road = float(L.plinth["h"]) + L.road_h
    marks: list[FlatMark] = []

    cw_span = CW_BARS * CW_BAR_W + (CW_BARS - 1) * CW_GAP
    cw_x0 = float(monument["cx"]) - CW_LEN / 2.0
    cw_x1 = cw_x0 + CW_LEN
    cw_y0 = float(road["front"]) + (float(road["width"]) - cw_span) / 2.0

    cl_l, cl_f, cl_r, cl_b, cl_rad = L.cycle_centerline
    marks.extend(
        _straight_centerline_dashes(cl_l, cl_f, cl_r, cl_b, cl_rad, z_road, skip_x=(cw_x0 - 0.4, cw_x1 + 0.4))
    )

    for i in range(CW_BARS):
        y0 = cw_y0 + i * (CW_BAR_W + CW_GAP)
        marks.append(FlatMark(f"crosswalk-{i + 1}", cw_x0, y0, cw_x1, y0 + CW_BAR_W, z_road))

    marks.append(
        FlatMark(
            "stopbar-left",
            float(road["left"]) - 1.0 - STOP_W / 2.0,
            float(left_exit["y"]) + 0.9,
            float(road["left"]) - 1.0 + STOP_W / 2.0,
            float(left_exit["y"]) + float(left_exit["d"]) - 0.9,
            z_road,
        )
    )
    fillet_cy = float(L.front_right_fillet[1])
    marks.append(
        FlatMark(
            "stopbar-right",
            float(right_exit["x"]) + 0.9,
            fillet_cy - STOP_W / 2.0,
            float(right_exit["x"]) + float(right_exit["w"]) - 0.9,
            fillet_cy + STOP_W / 2.0,
            z_road,
        )
    )

    for lot in L.data.get("parking", []):
        marks.extend(_parking_marks(lot, L.walk_z(float(lot["x"]) + float(lot["w"]) / 2.0) - 0.20))

    return marks


def imprint_flat_road_marks(tris: np.ndarray) -> np.ndarray:
    """Split upward deck faces along marking outlines. Height stays unchanged."""
    if np is None:
        raise ImportError(
            "numpy is required to imprint flat road markings on the city deck STL"
        )
    marks = road_mark_specs()
    if tris.size == 0 or not marks:
        return tris

    out: list[np.ndarray] = []
    for tri in tris:
        out.extend(_split_triangle(tri, marks))
    snapped = np.asarray(out, dtype=np.float32)
    repaired = _repair_t_junctions(snapped)
    return np.asarray(repaired, dtype=np.float32)


def _parking_marks(lot: dict, z_lot: float) -> list[FlatMark]:
    x, y, w, d = float(lot["x"]), float(lot["y"]), float(lot["w"]), float(lot["d"])
    stalls = int(lot.get("stalls", 4))
    aisle = lot.get("aisle", "south")
    inset = 0.55
    half = PARK_STROKE / 2.0
    marks: list[FlatMark] = []
    if w >= d:
        for i in range(1, stalls):
            xx = x + w * i / stalls
            marks.append(FlatMark(f"parking-stall-{i}", xx - half, y + inset, xx + half, y + d - inset, z_lot))
        yy = y + d - inset if aisle == "south" else y + inset
        marks.append(FlatMark("parking-entry", x + inset, yy - half, x + w - inset, yy + half, z_lot))
    else:
        for i in range(1, stalls):
            yy = y + d * i / stalls
            marks.append(FlatMark(f"parking-stall-{i}", x + inset, yy - half, x + w - inset, yy + half, z_lot))
        xx = x + w - inset if aisle == "west" else x + inset
        marks.append(FlatMark("parking-entry", xx - half, y + inset, xx + half, y + d - inset, z_lot))
    return marks


def _straight_centerline_dashes(
    left: float,
    front: float,
    right: float,
    back: float,
    rad: float,
    z: float,
    skip_x: tuple[float, float] | None = None,
) -> list[FlatMark]:
    half = CENTER_STROKE / 2.0
    marks: list[FlatMark] = []
    straights = [
        ("x", left + rad, right - rad, front, True),
        ("x", left + rad, right - rad, back, True),
        ("y", front + rad, back - rad, left, False),
        ("y", front + rad, back - rad, right, False),
    ]
    n = 0
    for _axis, a0, a1, fixed, along_x in straights:
        pos = a0
        while pos + CENTER_DASH <= a1 + 1e-6:
            dash_x0, dash_x1 = (pos, pos + CENTER_DASH) if along_x else (fixed - half, fixed + half)
            overlaps_crosswalk = (
                along_x
                and abs(fixed - front) < 0.2
                and skip_x is not None
                and dash_x1 >= skip_x[0]
                and dash_x0 <= skip_x[1]
            )
            if not overlaps_crosswalk:
                n += 1
                if along_x:
                    marks.append(FlatMark(f"centerline-{n}", pos, fixed - half, pos + CENTER_DASH, fixed + half, z))
                else:
                    marks.append(FlatMark(f"centerline-{n}", fixed - half, pos, fixed + half, pos + CENTER_DASH, z))
            pos += CENTER_DASH + CENTER_GAP
    return marks


def _split_triangle(tri: np.ndarray, marks: list[FlatMark]) -> list[np.ndarray]:
    normal = np.cross(tri[1] - tri[0], tri[2] - tri[0])
    nlen = float(np.linalg.norm(normal))
    if nlen < 1e-9 or abs(float(normal[2]) / nlen) < 0.90:
        return [tri]

    z = float(np.mean(tri[:, 2]))
    overlapping = [m for m in marks if abs(m.z - z) <= 0.08 and _tri_overlaps_mark(tri, m)]
    if not overlapping:
        return [tri]

    remainders = [tri[:, :2].astype(np.float64)]
    pieces: list[np.ndarray] = []
    upward = normal[2] > 0
    for mark in overlapping:
        next_remainders: list[np.ndarray] = []
        for poly in remainders:
            inside, outside = _split_poly_by_rect(poly, mark)
            if inside is not None:
                pieces.extend(_fan_tris(inside, tri, upward=upward))
            next_remainders.extend(outside)
        remainders = next_remainders
    for poly in remainders:
        pieces.extend(_fan_tris(poly, tri, upward=upward))
    return pieces or [tri]


def _tri_overlaps_mark(tri: np.ndarray, mark: FlatMark) -> bool:
    xs, ys = tri[:, 0], tri[:, 1]
    if xs.max() < mark.x0 or xs.min() > mark.x1 or ys.max() < mark.y0 or ys.min() > mark.y1:
        return False
    return True


def _split_poly_by_rect(poly: np.ndarray, mark: FlatMark) -> tuple[np.ndarray | None, list[np.ndarray]]:
    inside = poly
    outside: list[np.ndarray] = []
    planes = (
        ("x", mark.x0, True),
        ("x", mark.x1, False),
        ("y", mark.y0, True),
        ("y", mark.y1, False),
    )
    for axis, value, keep_greater in planes:
        if inside is None or len(inside) < 3:
            break
        kept, rejected = _clip_halfplane(inside, axis, value, keep_greater)
        if rejected is not None:
            outside.append(rejected)
        inside = kept
    if inside is not None and len(inside) < 3:
        inside = None
    return inside, outside


def _clip_halfplane(
    poly: np.ndarray, axis: str, value: float, keep_greater: bool
) -> tuple[np.ndarray | None, np.ndarray | None]:
    idx = 0 if axis == "x" else 1

    def inside(pt: np.ndarray) -> bool:
        return pt[idx] >= value - 1e-9 if keep_greater else pt[idx] <= value + 1e-9

    kept: list[np.ndarray] = []
    rejected: list[np.ndarray] = []
    prev = poly[-1]
    prev_in = inside(prev)
    for cur in poly:
        cur_in = inside(cur)
        if cur_in:
            if not prev_in:
                hit = _intersect_axis(prev, cur, idx, value)
                kept.append(hit)
                rejected.append(hit)
            kept.append(cur)
        else:
            if prev_in:
                hit = _intersect_axis(prev, cur, idx, value)
                kept.append(hit)
                rejected.append(hit)
            rejected.append(cur)
        prev, prev_in = cur, cur_in

    kept_poly = _clean_poly(kept)
    rejected_poly = _clean_poly(rejected)
    return kept_poly, rejected_poly


def _intersect_axis(a: np.ndarray, b: np.ndarray, idx: int, value: float) -> np.ndarray:
    denom = float(b[idx] - a[idx])
    t = 0.0 if abs(denom) < 1e-12 else (value - float(a[idx])) / denom
    t = min(1.0, max(0.0, t))
    return a + t * (b - a)


def _clean_poly(pts: list[np.ndarray]) -> np.ndarray | None:
    if not pts:
        return None
    cleaned: list[np.ndarray] = []
    for pt in pts:
        if not cleaned or float(np.linalg.norm(pt - cleaned[-1])) > 1e-7:
            cleaned.append(pt)
    if len(cleaned) >= 2 and float(np.linalg.norm(cleaned[0] - cleaned[-1])) <= 1e-7:
        cleaned.pop()
    if len(cleaned) < 3:
        return None
    return np.asarray(cleaned, dtype=np.float64)


def _fan_tris(poly: np.ndarray, source: np.ndarray, *, upward: bool) -> list[np.ndarray]:
    if poly is None or len(poly) < 3:
        return []
    area = 0.0
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        area += x1 * y2 - x2 * y1
    ccw = area > 0
    if upward != ccw:
        poly = poly[::-1]
    tris: list[np.ndarray] = []
    origin = poly[0]
    for i in range(1, len(poly) - 1):
        pts = (origin, poly[i], poly[i + 1])
        tri = np.array(
            [[pt[0], pt[1], _plane_z(source, float(pt[0]), float(pt[1]))] for pt in pts],
            dtype=np.float64,
        )
        if float(np.linalg.norm(np.cross(tri[1] - tri[0], tri[2] - tri[0]))) > 1e-8:
            tris.append(tri)
    return tris


def _plane_z(source: np.ndarray, x: float, y: float) -> float:
    normal = np.cross(source[1] - source[0], source[2] - source[0])
    if abs(float(normal[2])) < 1e-12:
        return float(np.mean(source[:, 2]))
    return float(
        source[0, 2]
        - (normal[0] * (x - source[0, 0]) + normal[1] * (y - source[0, 1])) / normal[2]
    )


def _repair_t_junctions(tris: np.ndarray) -> np.ndarray:
    """Insert missing edge vertices so split road faces stay manifold."""
    if tris.size == 0:
        return tris
    verts = np.unique(tris.reshape(-1, 3), axis=0)
    cell = 1.0
    buckets: dict[tuple[int, int, int], list[np.ndarray]] = {}
    for vert in verts:
        key = (int(np.floor(float(vert[0]) / cell)), int(np.floor(float(vert[1]) / cell)), int(np.floor(float(vert[2]) / cell)))
        buckets.setdefault(key, []).append(vert)

    repaired: list[np.ndarray] = []
    for tri in tris:
        extras = [
            _points_on_open_segment(tri[i], tri[(i + 1) % 3], buckets, cell)
            for i in range(3)
        ]
        if not any(extras):
            repaired.append(tri)
            continue
        repaired.extend(_subdivide_triangle(tri, extras))
    return np.asarray(repaired, dtype=np.float32)


def _points_on_open_segment(
    a: np.ndarray,
    b: np.ndarray,
    buckets: dict[tuple[int, int, int], list[np.ndarray]],
    cell: float,
) -> list[np.ndarray]:
    ab = b - a
    length2 = float(np.dot(ab, ab))
    if length2 < 1e-16:
        return []
    mins = np.minimum(a, b) - 1e-4
    maxs = np.maximum(a, b) + 1e-4
    i0, j0, k0 = (int(np.floor(v / cell)) for v in mins)
    i1, j1, k1 = (int(np.floor(v / cell)) for v in maxs)
    found: list[tuple[float, np.ndarray]] = []
    seen: set[tuple[float, float, float]] = set()
    for i in range(i0, i1 + 1):
        for j in range(j0, j1 + 1):
            for k in range(k0, k1 + 1):
                for pt in buckets.get((i, j, k), ()):
                    t = float(np.dot(pt - a, ab) / length2)
                    if t <= 1e-6 or t >= 1.0 - 1e-6:
                        continue
                    proj = a + t * ab
                    if float(np.linalg.norm(pt - proj)) > 2e-5:
                        continue
                    key = (float(pt[0]), float(pt[1]), float(pt[2]))
                    if key in seen:
                        continue
                    seen.add(key)
                    found.append((t, pt))
    found.sort(key=lambda item: item[0])
    return [pt for _t, pt in found]


def _subdivide_triangle(tri: np.ndarray, extras: list[list[np.ndarray]]) -> list[np.ndarray]:
    """Split a triangle so every T-junction vertex stays on the boundary."""
    if not any(extras):
        tri_out = np.asarray(tri, dtype=np.float32)
        if float(np.linalg.norm(np.cross(tri_out[1] - tri_out[0], tri_out[2] - tri_out[0]))) <= 1e-8:
            return []
        return [tri_out]

    v0, v1, v2 = tri
    if extras[0]:
        p = extras[0][0]
        rest = extras[0][1:]
        left = _subdivide_triangle(np.array([v0, p, v2], dtype=np.float32), [[], [], extras[2]])
        right = _subdivide_triangle(np.array([p, v1, v2], dtype=np.float32), [rest, extras[1], []])
        return left + right
    if extras[1]:
        p = extras[1][0]
        rest = extras[1][1:]
        left = _subdivide_triangle(np.array([v0, v1, p], dtype=np.float32), [extras[0], [], []])
        right = _subdivide_triangle(np.array([v0, p, v2], dtype=np.float32), [[], rest, extras[2]])
        return left + right
    p = extras[2][0]
    rest = extras[2][1:]
    left = _subdivide_triangle(np.array([v0, v1, p], dtype=np.float32), [extras[0], [], rest])
    right = _subdivide_triangle(np.array([v1, v2, p], dtype=np.float32), [extras[1], [], []])
    return left + right
