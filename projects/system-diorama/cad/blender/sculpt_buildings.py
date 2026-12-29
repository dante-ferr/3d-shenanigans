"""Artistic Blender sculpt & architectural polish for all 19 remaining bldg_*.stl blocks.

Reads clean OpenSCAD baselines from cad/blender/base_scad/, applies:
- 100% untouched bottom keyed base plate, SW keying lug, Option A snap dimples,
  mirrored underside assembly code, and bottom LED aperture (z <= z_base + 0.45 mm)
- Selective architectural micro-beveling (0.15-0.19 mm) on sharp exterior edges
- Sculpted roofs strictly within layout.toml heights (stepped tile courses, standing-seam
  ribs, gable bargeboards, ridge rolls, pitched dormer hoods + recessed dormer panes,
  and chunky molded chimneys with Ø 1.3 mm clay pots)
- Sculpted facades strictly within each building's layout.toml footprint (corner stone
  quoins, arched window keystones, bracketed window hoods, eave dentil courses, 45°
  sloped ribbed ground-floor awnings, and cyber-tech trim accents on LW and Tower T)
- Guaranteed zero-collision OLED PCB slot, rear cavity & front window on LW, and
  re-cleared arch tenon sockets on stop-8, stop-9, T, and stop-3.
"""

from __future__ import annotations

import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from .common import (
    BASE_SCAD_DIR,
    bool_diff_collection,
    bool_union_collection,
    export_stl_atomic,
    import_stl,
    load_layout_context,
    make_box_obj,
    make_cyl_obj,
    make_extruded_poly_obj,
    make_prism_obj,
    object_from_bmesh,
    reset_scene,
    selective_micro_bevel,
)
from printable.city import BUILDING_GROUPS, SHARED_LIGHT_PASSAGES, BuildingSpec, _faces_touching

# Buildings that wear standing-seam ribs vs stepped shingle/tile courses (varied across neighbors!)
STANDING_SEAM_BIDS = {
    "stop-1", "stop-4", "stop-7", "B", "N9", "W4", "P2", "P4", "P7",
}

# Tall/hero buildings that wear engraved vertical cybernetic PCB wall traces on their corner piers
HERO_PCB_TRACE_BIDS = {
    "stop-1", "stop-2", "stop-3", "stop-4", "stop-5",
    "stop-8", "stop-9", "stop-10", "T", "LE",
}

ARCH_POCKETS_BY_BID: dict[str, tuple[float, float, float, float, float, float]] = {
    "stop-8": (67.75, 12.60, 49.35, 67.75 + 4.50, 12.60 + 1.80, 49.35 + 2.70),
    "stop-9": (67.75, 24.60, 49.35, 67.75 + 4.50, 24.60 + 1.80, 49.35 + 2.70),
    "T":      (110.75, 51.60, 50.20, 110.75 + 4.50, 51.60 + 1.80, 50.20 + 5.00),
    "stop-3": (110.75, 63.60, 50.20, 110.75 + 4.50, 63.60 + 1.80, 50.20 + 5.00),
}

ARCH_EXCLUSIONS_BY_BID: dict[str, list[tuple[str, float, float, float, float]]] = {
    "stop-8": [("N", 65.5, 74.5, 46.4, 54.2)],
    "stop-9": [("S", 65.5, 74.5, 46.4, 54.2)],
    "T":      [("N", 108.5, 117.5, 46.2, 58.2)],
    "stop-3": [("S", 108.5, 117.5, 46.2, 58.2)],
}


def _roof_height_for(b: BuildingSpec) -> float:
    if b.roof == "mansard":
        return min(max(b.h * 0.20, 3.0), 5.6)
    if b.roof == "tower":
        return min(max(b.h * 0.14, 3.4), 4.2)
    if b.roof == "stepped":
        return min(max(b.h * 0.12, 2.4), 3.6)
    if b.roof in ("gable_x", "gable_y"):
        span = b.d if b.roof == "gable_x" else b.w
        return min(max(span * 0.32, 2.4), b.h * 0.38, 4.4)
    return min(max(min(b.w, b.d) * 0.30, 2.4), b.h * 0.36, 4.2)


def _rotate_objs_xy(objs: list[bpy.types.Object], cx: float, cy: float, rot_deg: float) -> None:
    """Bake a CCW XY rotation about (cx, cy) into each object's mesh."""
    if abs(rot_deg) < 1e-12 or not objs:
        return
    transform = (
        Matrix.Translation((cx, cy, 0.0))
        @ Matrix.Rotation(math.radians(rot_deg), 4, "Z")
        @ Matrix.Translation((-cx, -cy, 0.0))
    )
    for obj in objs:
        obj.data.transform(transform)
        obj.data.update()


def _in_arch_exclusion(bid: str, face: str, x0: float, x1: float, z0: float, z1: float) -> bool:
    excls = ARCH_EXCLUSIONS_BY_BID.get(bid)
    if not excls or face not in ("S", "N"):
        return False
    return any(ef == face and x1 > ex0 and x0 < ex1 and z1 > ez0 and z0 < ez1 for ef, ex0, ex1, ez0, ez1 in excls)


def _face_box(
    name: str,
    b: BuildingSpec,
    face: str,
    u0: float,
    u1: float,
    z0: float,
    z1: float,
    embed: float,
    proud_from_outer: float = 0.0,
    *,
    bevel: float = 0.06,
    bevel_segs: int = 1,
) -> bpy.types.Object | None:
    """Create a beveled box on a building face strictly staying inside [b.x..b.x+b.w, b.y..b.y+b.d].

    proud_from_outer=0.0 means the outer face sits flush at the layout.toml footprint boundary
    (which is 0.40 mm proud of the inset wall face!). embed extends inward into the solid wall.
    """
    if u1 - u0 < 0.22 or z1 - z0 < 0.22:
        return None
    if face == "S":
        return make_box_obj(name, b.x + u0, b.y + proud_from_outer, z0, b.x + u1, b.y + embed, z1, bevel=bevel, bevel_segs=bevel_segs)
    if face == "N":
        return make_box_obj(name, b.x + u0, b.y + b.d - embed, z0, b.x + u1, b.y + b.d - proud_from_outer, z1, bevel=bevel, bevel_segs=bevel_segs)
    if face == "W":
        return make_box_obj(name, b.x + proud_from_outer, b.y + u0, z0, b.x + embed, b.y + u1, z1, bevel=bevel, bevel_segs=bevel_segs)
    return make_box_obj(name, b.x + b.w - embed, b.y + u0, z0, b.x + b.w - proud_from_outer, b.y + u1, z1, bevel=bevel, bevel_segs=bevel_segs)


def _make_sloped_awning(name: str, b: BuildingSpec, face: str, u_c: float, aw_w: float, z_bot: float, z_top: float) -> bpy.types.Object:
    """Create a 45-deg zero-support sloped awning + scalloped rib front strictly inside footprint."""
    # Wall inset is 0.40 mm; awning spans from embed=0.65 mm inside wall out to outer footprint edge (0.0)
    h = z_top - z_bot
    u0, u1 = u_c - aw_w / 2.0, u_c + aw_w / 2.0
    if face == "S":
        # Poly in (Y, Z) extruded along X: front bottom lip (y=0, z_bot) -> sloped back top (y=0.65, z_top)
        poly = [(b.y + 0.65, z_bot - 0.10), (b.y + 0.02, z_bot), (b.y + 0.02, z_bot + h * 0.36), (b.y + 0.65, z_top)]
        return make_extruded_poly_obj(name, poly, axis="X", start=b.x + u0, length=aw_w, bevel=0.06, bevel_segs=1)
    if face == "N":
        poly = [(b.y + b.d - 0.65, z_bot - 0.10), (b.y + b.d - 0.65, z_top), (b.y + b.d - 0.02, z_bot + h * 0.36), (b.y + b.d - 0.02, z_bot)]
        return make_extruded_poly_obj(name, poly, axis="X", start=b.x + u0, length=aw_w, bevel=0.06, bevel_segs=1)
    if face == "W":
        poly = [(b.x + 0.65, z_bot - 0.10), (b.x + 0.02, z_bot), (b.x + 0.02, z_bot + h * 0.36), (b.x + 0.65, z_top)]
        return make_extruded_poly_obj(name, poly, axis="Y", start=b.y + u0, length=aw_w, bevel=0.06, bevel_segs=1)
    poly = [(b.x + b.w - 0.65, z_bot - 0.10), (b.x + b.w - 0.65, z_top), (b.x + b.w - 0.02, z_bot + h * 0.36), (b.x + b.w - 0.02, z_bot)]
    return make_extruded_poly_obj(name, poly, axis="Y", start=b.y + u0, length=aw_w, bevel=0.06, bevel_segs=1)


def _add_plateau_detail(
    pid: str,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    z_top: float,
    adds: list[bpy.types.Object],
    cuts: list[bpy.types.Object],
    *,
    style: str = "skylight",
    depth: float = 0.50,
    margin: float = 0.55,
    rib_w: float = 0.50,
    exclude_rect: tuple[float, float, float, float] | None = None,
) -> None:
    """Carve crisp architectural skylight/louver coffers into a flat roof plateau strictly <= z_top."""
    pw, pd = x1 - x0, y1 - y0
    if pw < 1.8 or pd < 1.8:
        return

    def _hits_excl(ax0: float, ay0: float, ax1: float, ay1: float) -> bool:
        if exclude_rect is None:
            return False
        ex0, ey0, ex1, ey1 = exclude_rect
        return ax1 > ex0 and ax0 < ex1 and ay1 > ey0 and ay0 < ey1

    # Beveled perimeter coping / crown rim flush with z_top
    adds.append(
        make_box_obj(
            f"{pid}_plat_rim",
            x0 - 0.14, y0 - 0.14, z_top - 0.44,
            x1 + 0.14, y1 + 0.14, z_top,
            bevel=0.10, bevel_segs=2,
        )
    )

    ix0, ix1 = x0 + margin, x1 - margin
    iy0, iy1 = y0 + margin, y1 - margin
    iw, id_ = ix1 - ix0, iy1 - iy0
    if iw < 0.72 or id_ < 0.72:
        return

    if style == "louver":
        # Parallel louver slots (like LW's signature roof vents) oriented across the longer axis
        if iw >= id_:
            n_slots = max(1, min(6, int((iw + rib_w) // 1.45)))
            slot_w = (iw - (n_slots - 1) * rib_w) / n_slots
            if slot_w >= 0.65:
                for i in range(n_slots):
                    sx0 = ix0 + i * (slot_w + rib_w)
                    sy0, sy1 = iy0, iy1
                    if _hits_excl(sx0, sy0, sx0 + slot_w, sy1) and exclude_rect is not None:
                        sy1 = min(sy1, exclude_rect[1])
                    if sy1 - sy0 >= 0.72:
                        cuts.append(
                            make_box_obj(
                                f"{pid}_louver_{i}",
                                sx0, sy0, z_top - depth,
                                sx0 + slot_w, sy1, z_top + 0.15,
                                bevel=0.05, bevel_segs=1,
                            )
                        )
        else:
            n_slots = max(1, min(6, int((id_ + rib_w) // 1.45)))
            slot_d = (id_ - (n_slots - 1) * rib_w) / n_slots
            if slot_d >= 0.65:
                for j in range(n_slots):
                    sy0 = iy0 + j * (slot_d + rib_w)
                    sx0, sx1 = ix0, ix1
                    if _hits_excl(sx0, sy0, sx1, sy0 + slot_d) and exclude_rect is not None:
                        sx0 = max(sx0, exclude_rect[2])
                    if sx1 - sx0 >= 0.72:
                        cuts.append(
                            make_box_obj(
                                f"{pid}_louver_{j}",
                                sx0, sy0, z_top - depth,
                                sx1, sy0 + slot_d, z_top + 0.15,
                                bevel=0.05, bevel_segs=1,
                            )
                        )
    else:
        # Coffered skylight grid (nx x ny recessed panes with crisp cross-mullions)
        nx = max(1, min(4, int((iw + rib_w) // 1.85)))
        ny = max(1, min(4, int((id_ + rib_w) // 1.85)))
        cell_w = (iw - (nx - 1) * rib_w) / nx
        cell_d = (id_ - (ny - 1) * rib_w) / ny
        if cell_w < 0.68:
            nx = 1
            cell_w = iw
        if cell_d < 0.68:
            ny = 1
            cell_d = id_
        for i in range(nx):
            for j in range(ny):
                cx0 = ix0 + i * (cell_w + rib_w)
                cy0 = iy0 + j * (cell_d + rib_w)
                if _hits_excl(cx0, cy0, cx0 + cell_w, cy0 + cell_d):
                    continue
                cuts.append(
                    make_box_obj(
                        f"{pid}_sky_{i}_{j}",
                        cx0, cy0, z_top - depth,
                        cx0 + cell_w, cy0 + cell_d, z_top + 0.15,
                        bevel=0.05, bevel_segs=1,
                    )
                )


def _make_sloped_rib(
    name: str,
    p0: tuple[float, float, float],
    p1: tuple[float, float, float],
    half_w: float,
    out_vec: tuple[float, float, float],
) -> bpy.types.Object:
    """Create a watertight trapezoidal standing-seam / hip-ridge rib from p0 to p1."""
    bm = bmesh.new()
    dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
    # Horizontal tangent perpendicular to rib projection in XY
    hlen = math.hypot(dx, dy)
    if hlen < 1e-6:
        tx, ty = 1.0, 0.0
    else:
        tx, ty = -dy / hlen, dx / hlen
    ox, oy, oz = out_vec
    # Base sits slightly embedded (-0.12*out) so union is 100% watertight; crown protrudes +out_vec
    v0 = bm.verts.new((p0[0] - tx * half_w - ox * 0.45, p0[1] - ty * half_w - oy * 0.45, p0[2] - oz * 0.45))
    v1 = bm.verts.new((p0[0] + tx * half_w - ox * 0.45, p0[1] + ty * half_w - oy * 0.45, p0[2] - oz * 0.45))
    v2 = bm.verts.new((p0[0] + tx * (half_w * 0.62) + ox, p0[1] + ty * (half_w * 0.62) + oy, p0[2] + oz))
    v3 = bm.verts.new((p0[0] - tx * (half_w * 0.62) + ox, p0[1] - ty * (half_w * 0.62) + oy, p0[2] + oz))
    v4 = bm.verts.new((p1[0] - tx * half_w - ox * 0.45, p1[1] - ty * half_w - oy * 0.45, p1[2] - oz * 0.45))
    v5 = bm.verts.new((p1[0] + tx * half_w - ox * 0.45, p1[1] + ty * half_w - oy * 0.45, p1[2] - oz * 0.45))
    v6 = bm.verts.new((p1[0] + tx * (half_w * 0.62) + ox, p1[1] + ty * (half_w * 0.62) + oy, p1[2] + oz))
    v7 = bm.verts.new((p1[0] - tx * (half_w * 0.62) + ox, p1[1] - ty * (half_w * 0.62) + oy, p1[2] + oz))
    for f in [
        (v0, v3, v2, v1),
        (v4, v5, v6, v7),
        (v0, v1, v5, v4),
        (v1, v2, v6, v5),
        (v2, v3, v7, v6),
        (v3, v0, v4, v7),
    ]:
        bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return object_from_bmesh(name, bm)


def _add_roof_details(b: BuildingSpec, body_h: float, roof_h: float, adds: list[bpy.types.Object], cuts: list[bpy.types.Object]) -> None:
    """Sculpt rich 0.4 mm-printable roof character strictly inside [b.x..b.x+b.w, b.y..b.y+b.d, z_roof..z_top]."""
    z0 = b.z_base + body_h
    z_top = b.z_base + b.h
    eave_h = min(0.75, roof_h * 0.25)
    zr = z0 + eave_h
    h_top = max(roof_h - eave_h, 0.8)
    z_peak = zr + h_top
    pid = b.bid

    if b.roof in ("gable_x", "gable_y"):
        along_x = (b.roof == "gable_x")
        length = b.w if along_x else b.d
        span = b.d if along_x else b.w
        half_s = span / 2.0

        # 1) Beveled rounded ridge cap roll along full roof peak (strictly <= z_top!)
        if along_x:
            adds.append(make_box_obj(f"{pid}_ridge", b.x + 0.08, b.y + half_s - 0.36, z_peak - 0.48, b.x + b.w - 0.08, b.y + half_s + 0.36, min(z_peak, z_top), bevel=0.14, bevel_segs=2))
        else:
            adds.append(make_box_obj(f"{pid}_ridge", b.x + half_s - 0.36, b.y + 0.08, z_peak - 0.48, b.x + half_s + 0.36, b.y + b.d - 0.08, min(z_peak, z_top), bevel=0.14, bevel_segs=2))

        # 2) Gable bargeboard / verge trim strips framing both triangular gable ends (inset 0.04 mm -> zero neighbor pinch!)
        bb_t = 0.44
        z_bb_top = min(z_peak - 0.06, z_top - 0.06)
        for end_idx, end_off in enumerate((0.06, length - bb_t - 0.06)):
            for side in (-1.0, 1.0):
                if along_x:
                    xa = b.x + end_off
                    ye = b.y + (0.04 if side < 0 else b.d - 0.04)
                    yp = b.y + half_s
                    poly = [
                        (ye, zr - 0.05),
                        (ye - side * 0.16, zr + 0.28),
                        (yp, z_bb_top),
                        (yp, z_peak - 0.40),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_bb_{end_idx}_{side:+.0f}", poly, axis="X", start=xa, length=bb_t, bevel=0.05, bevel_segs=1))
                else:
                    ya = b.y + end_off
                    xe = b.x + (0.04 if side < 0 else b.w - 0.04)
                    xp = b.x + half_s
                    poly = [
                        (xe, zr - 0.05),
                        (xe - side * 0.16, zr + 0.28),
                        (xp, z_bb_top),
                        (xp, z_peak - 0.40),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_bb_{end_idx}_{side:+.0f}", poly, axis="Y", start=ya, length=bb_t, bevel=0.05, bevel_segs=1))

        # 3) Either crisp standing-seam ribs OR proud stepped terracotta/slate courses + pan-tile ribs!
        if pid in STANDING_SEAM_BIDS:
            n_ribs = max(3, int(round((length - 1.6) / 1.55)) + 1)
            for k in range(n_ribs):
                u = 0.85 + k * (length - 1.70) / max(n_ribs - 1, 1)
                rw = 0.38
                if along_x:
                    poly = [
                        (b.y + 0.12, zr - 0.05),
                        (b.y + b.d - 0.12, zr - 0.05),
                        (b.y + b.d - 0.12, zr + 0.26),
                        (b.y + half_s, min(z_peak - 0.02, z_top)),
                        (b.y + 0.12, zr + 0.26),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_rib_{k}", poly, axis="X", start=b.x + u - rw / 2.0, length=rw, bevel=0.04, bevel_segs=1))
                else:
                    poly = [
                        (b.x + 0.12, zr - 0.05),
                        (b.x + b.w - 0.12, zr - 0.05),
                        (b.x + b.w - 0.12, zr + 0.26),
                        (b.x + half_s, min(z_peak - 0.02, z_top)),
                        (b.x + 0.12, zr + 0.26),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_rib_{k}", poly, axis="Y", start=b.y + u - rw / 2.0, length=rw, bevel=0.04, bevel_segs=1))
        else:
            # Proud stepped tile courses (protruding +0.22 mm above base slope!) + pan-tile vertical ribs
            n_courses = 4 if h_top >= 2.0 else 3
            for k in range(n_courses):
                t0 = k / n_courses
                t1 = min(0.96, (k + 0.90) / n_courses)
                za = zr + t0 * h_top
                zb = zr + t1 * h_top
                s_a = min(half_s - 0.06, half_s * (1.0 - t0) + 0.10)
                s_b = max(0.28, half_s * (1.0 - t1))
                z_lip_a = min(za + 0.22, z_top - 0.18)
                z_lip_b = min(zb + 0.08, z_top - 0.04)
                if along_x:
                    poly = [
                        (b.y + half_s - s_a, max(zr - 0.06, za - 0.10)),
                        (b.y + half_s + s_a, max(zr - 0.06, za - 0.10)),
                        (b.y + half_s + s_a, z_lip_a),
                        (b.y + half_s + s_b, z_lip_b),
                        (b.y + half_s - s_b, z_lip_b),
                        (b.y + half_s - s_a, z_lip_a),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_tile_{k}", poly, axis="X", start=b.x + 0.36, length=b.w - 0.72, bevel=0.04, bevel_segs=1))
                else:
                    poly = [
                        (b.x + half_s - s_a, max(zr - 0.06, za - 0.10)),
                        (b.x + half_s + s_a, max(zr - 0.06, za - 0.10)),
                        (b.x + half_s + s_a, z_lip_a),
                        (b.x + half_s + s_b, z_lip_b),
                        (b.x + half_s - s_b, z_lip_b),
                        (b.x + half_s - s_a, z_lip_a),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_tile_{k}", poly, axis="Y", start=b.y + 0.36, length=b.d - 0.72, bevel=0.04, bevel_segs=1))

            # Crisp vertical pan-tile ribs across both slopes (like monument terracotta!)
            n_ribs = max(4, int(round((length - 1.4) / 1.35)) + 1)
            for k in range(n_ribs):
                u = 0.75 + k * (length - 1.50) / max(n_ribs - 1, 1)
                rw = 0.34
                if along_x:
                    poly = [
                        (b.y + 0.14, zr - 0.04),
                        (b.y + b.d - 0.14, zr - 0.04),
                        (b.y + b.d - 0.14, zr + 0.24),
                        (b.y + half_s, min(z_peak - 0.02, z_top)),
                        (b.y + 0.14, zr + 0.24),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_pantile_{k}", poly, axis="X", start=b.x + u - rw / 2.0, length=rw, bevel=0.04, bevel_segs=1))
                else:
                    poly = [
                        (b.x + 0.14, zr - 0.04),
                        (b.x + b.w - 0.14, zr - 0.04),
                        (b.x + b.w - 0.14, zr + 0.24),
                        (b.x + half_s, min(z_peak - 0.02, z_top)),
                        (b.x + 0.14, zr + 0.24),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_pantile_{k}", poly, axis="Y", start=b.y + u - rw / 2.0, length=rw, bevel=0.04, bevel_segs=1))

    elif b.roof in ("hip", "tower"):
        ins_x = min(b.w * 0.34, h_top * 0.95) if b.roof == "hip" else min(b.w * 0.42, h_top * 0.85)
        ins_y = min(b.d * 0.34, h_top * 0.95) if b.roof == "hip" else min(b.d * 0.42, h_top * 0.85)
        faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]

        # 1) Proud stepped hip roof tile courses (protruding clearly outside base OpenSCAD hip slope!)
        n_courses = 4 if h_top >= 2.2 else 3
        for k in range(n_courses):
            t0 = k / n_courses
            t1 = min(0.95, (k + 0.88) / n_courses)
            za = zr + t0 * h_top
            zb = zr + t1 * h_top
            # Outward step at bottom of each course (+0.22 mm proud of slope, clamped inside footprint!)
            ix_a = max(0.05, t0 * ins_x - 0.20)
            iy_a = max(0.05, t0 * ins_y - 0.20)
            ix_b = max(0.05, t1 * ins_x - 0.04)
            iy_b = max(0.05, t1 * ins_y - 0.04)
            z_bot_c = max(zr - 0.04, za - 0.06)
            z_top_c = min(zb + 0.06, z_top - 0.14)
            if z_top_c <= z_bot_c + 0.15:
                continue
            verts = [
                (b.x + ix_a, b.y + iy_a, z_bot_c),
                (b.x + b.w - ix_a, b.y + iy_a, z_bot_c),
                (b.x + b.w - ix_a, b.y + b.d - iy_a, z_bot_c),
                (b.x + ix_a, b.y + b.d - iy_a, z_bot_c),
                (b.x + ix_b, b.y + iy_b, z_top_c),
                (b.x + b.w - ix_b, b.y + iy_b, z_top_c),
                (b.x + b.w - ix_b, b.y + b.d - iy_b, z_top_c),
                (b.x + ix_b, b.y + b.d - iy_b, z_top_c),
            ]
            adds.append(make_prism_obj(f"{pid}_htile_{k}", verts, faces, bevel=0.05, bevel_segs=1))

        # 2) Crisp radiating standing-seam / pan-tile ribs on all 4 hip slopes (strictly inside footprint & <= z_top!)
        cx_h, cy_h = b.x + b.w / 2.0, b.y + b.d / 2.0
        top_w = b.w - 2.0 * ins_x
        top_d = b.d - 2.0 * ins_y
        z_rib_top = min(z_peak - 0.22, z_top - 0.22)
        n_ribs_x = max(2, min(7, int(round((b.w - 2.0) / 1.85))))
        for i in range(n_ribs_x):
            u = 0.0 if n_ribs_x == 1 else (-0.42 + 0.84 * i / (n_ribs_x - 1))
            xb = cx_h + u * (b.w - 2.0)
            xt = cx_h + u * max(top_w - 0.5, 0.25)
            for sy_sign in (-1.0, 1.0):
                yb = cy_h + sy_sign * (b.d / 2.0 - 0.24)
                yt = cy_h + sy_sign * (top_d / 2.0 + 0.06)
                adds.append(
                    _make_sloped_rib(
                        f"{pid}_hrib_fb_{i}_{sy_sign:+.0f}",
                        (xb, yb, zr + 0.14),
                        (xt, yt, z_rib_top),
                        half_w=0.19,
                        out_vec=(0.0, sy_sign * 0.14, 0.18),
                    )
                )
        n_ribs_y = max(2, min(7, int(round((b.d - 2.0) / 1.85))))
        for i in range(n_ribs_y):
            u = 0.0 if n_ribs_y == 1 else (-0.42 + 0.84 * i / (n_ribs_y - 1))
            yb = cy_h + u * (b.d - 2.0)
            yt = cy_h + u * max(top_d - 0.5, 0.25)
            for sx_sign in (-1.0, 1.0):
                xb = cx_h + sx_sign * (b.w / 2.0 - 0.24)
                xt = cx_h + sx_sign * (top_w / 2.0 + 0.06)
                adds.append(
                    _make_sloped_rib(
                        f"{pid}_hrib_lr_{i}_{sx_sign:+.0f}",
                        (xb, yb, zr + 0.14),
                        (xt, yt, z_rib_top),
                        half_w=0.19,
                        out_vec=(sx_sign * 0.14, 0.0, 0.18),
                    )
                )

        # 3) 4 diagonal hip corner ridge rolls framing every hip roof (strictly inside footprint & <= z_top!)
        for sx_sign in (-1.0, 1.0):
            for sy_sign in (-1.0, 1.0):
                p0 = (
                    cx_h + sx_sign * (b.w / 2.0 - 0.34),
                    cy_h + sy_sign * (b.d / 2.0 - 0.34),
                    zr + 0.14,
                )
                p1 = (
                    cx_h + sx_sign * (top_w / 2.0 + 0.06),
                    cy_h + sy_sign * (top_d / 2.0 + 0.06),
                    z_rib_top,
                )
                adds.append(
                    _make_sloped_rib(
                        f"{pid}_hridge_{sx_sign:+.0f}_{sy_sign:+.0f}",
                        p0, p1,
                        half_w=0.22,
                        out_vec=(sx_sign * 0.11, sy_sign * 0.11, 0.18),
                    )
                )

        # 4) Detailed top plateau: skylight grid or louvered crown (strictly <= z_top!)
        if b.roof == "tower":
            # Crisp beveled cyber-architectural spire finial cap on Tower T (strictly <= z_top!)
            adds.append(
                make_box_obj(
                    f"{pid}_hcrest",
                    b.x + ins_x - 0.22, b.y + ins_y - 0.22, z_peak - 0.46,
                    b.x + b.w - ins_x + 0.22, b.y + b.d - ins_y + 0.22, min(z_peak, z_top),
                    bevel=0.14, bevel_segs=2,
                )
            )
            adds.append(make_box_obj(f"{pid}_cap_inner", cx_h - 0.95, cy_h - 0.95, z_peak - 0.55, cx_h + 0.95, cy_h + 0.95, z_top, bevel=0.16, bevel_segs=2))
            # Recessed cross-slot beacon detail on top of tower cap
            cuts.append(make_box_obj(f"{pid}_cap_slot_x", cx_h - 0.65, cy_h - 0.22, z_top - 0.36, cx_h + 0.65, cy_h + 0.22, z_top + 0.12))
            cuts.append(make_box_obj(f"{pid}_cap_slot_y", cx_h - 0.22, cy_h - 0.65, z_top - 0.36, cx_h + 0.22, cy_h + 0.65, z_top + 0.12))
        else:
            plat_style = "louver" if b.bid in ("LE", "stop-8", "P5", "E9") else "skylight"
            chim_excl = None
            if b.chimney and b.w >= 7.0 and b.d >= 6.5:
                ch_x = b.x + b.w * 0.25 - 0.75
                ch_y = b.y + b.d * 0.72 - 0.75
                chim_excl = (ch_x - 0.35, ch_y - 0.35, ch_x + 1.85, ch_y + 1.85)
            _add_plateau_detail(
                pid,
                b.x + ins_x, b.y + ins_y,
                b.x + b.w - ins_x, b.y + b.d - ins_y,
                min(z_peak, z_top),
                adds, cuts,
                style=plat_style,
                depth=0.48,
                margin=0.48 if min(top_w, top_d) >= 3.0 else 0.36,
                rib_w=0.46,
                exclude_rect=chim_excl,
            )

    elif b.roof in ("mansard", "lw"):
        ins = min(b.w * 0.16, b.d * 0.16, 2.2)
        ins2 = ins + min(b.w * 0.08, b.d * 0.08, 1.0)
        h_lower = h_top * 0.76
        z_belt = zr + h_lower

        # Beveled mansard cornice belt between lower steep slope and upper cap
        adds.append(
            make_box_obj(
                f"{pid}_mbelt",
                b.x + ins - 0.24, b.y + ins - 0.24, z_belt - 0.22,
                b.x + b.w - ins + 0.24, b.y + b.d - ins + 0.24, z_belt + 0.36,
                bevel=0.12, bevel_segs=2,
            )
        )

        # 4 corner finial pips on mansard belt corners (cleanly seated inside mbelt top -> zero corner pinch!)
        for cx_f in (b.x + ins - 0.06, b.x + b.w - ins - 0.58):
            for cy_f in (b.y + ins - 0.06, b.y + b.d - ins - 0.58):
                adds.append(
                    make_box_obj(
                        f"{pid}_mfin_{cx_f:.0f}_{cy_f:.0f}",
                        cx_f, cy_f, z_belt - 0.04,
                        cx_f + 0.64, cy_f + 0.64, min(z_belt + 0.62, z_top),
                        bevel=0.10, bevel_segs=2,
                    )
                )

        # Refined dormers: pitched triangular gable hoods + crisp recessed dormer window panes!
        n_dorm = 3 if b.w >= 15.0 else (2 if b.w >= 9.5 else 1)
        dorm_w = min(2.4, (b.w - 2.4) / max(n_dorm, 1) * 0.55)
        dorm_h = min(h_lower * 0.72, 2.5)
        if dorm_w >= 1.2 and dorm_h >= 1.2:
            for k in range(n_dorm):
                cx_d = b.x + b.w * (k + 0.5) / n_dorm
                hood_h = min(0.65, (z_belt - (zr + 0.2 + dorm_h)) + 0.45)
                hood_h = max(hood_h, 0.40)
                # South & North dormer pitched pediment hoods + recessed window panes
                z_dh = zr + 0.2 + dorm_h - 0.12
                hood_poly = [
                    (cx_d - dorm_w / 2.0 - 0.18, z_dh),
                    (cx_d + dorm_w / 2.0 + 0.18, z_dh),
                    (cx_d, min(z_dh + hood_h, z_belt + 0.30)),
                ]
                adds.append(make_extruded_poly_obj(f"{pid}_dhood_s_{k}", hood_poly, axis="Y", start=b.y + 0.04, length=ins + 0.85, bevel=0.05, bevel_segs=1))
                adds.append(make_extruded_poly_obj(f"{pid}_dhood_n_{k}", hood_poly, axis="Y", start=b.y + b.d - ins - 0.89, length=ins + 0.85, bevel=0.05, bevel_segs=1))
                # Recessed dormer window panes (0.50 mm deep, clear of LW's OLED slot at y=53.55!)
                win_dw = dorm_w * 0.54
                win_dh = dorm_h * 0.54
                if win_dw >= 0.70 and win_dh >= 0.70:
                    cuts.append(make_box_obj(f"{pid}_dwin_s_{k}", cx_d - win_dw / 2.0, b.y - 0.10, zr + 0.46, cx_d + win_dw / 2.0, b.y + 0.65, zr + 0.46 + win_dh, bevel=0.05, bevel_segs=1))
                    cuts.append(make_box_obj(f"{pid}_dwin_n_{k}", cx_d - win_dw / 2.0, b.y + b.d - 0.65, zr + 0.46, cx_d + win_dw / 2.0, b.y + b.d + 0.10, zr + 0.46 + win_dh, bevel=0.05, bevel_segs=1))

            # Standing-seam mansard ribs cleanly placed between dormers along S & N slopes
            for k in range(n_dorm + 1):
                rx = b.x + (0.65 if k == 0 else (b.w - 0.65 if k == n_dorm else b.w * k / n_dorm))
                poly_s = [
                    (b.y + 0.06, zr - 0.04),
                    (b.y + ins + 0.04, z_belt - 0.04),
                    (b.y + ins + 0.30, z_belt - 0.15),
                    (b.y + 0.35, zr - 0.04),
                ]
                adds.append(make_extruded_poly_obj(f"{pid}_mrib_s_{k}", poly_s, axis="X", start=rx - 0.19, length=0.38, bevel=0.04, bevel_segs=1))
                poly_n = [
                    (b.y + b.d - 0.06, zr - 0.04),
                    (b.y + b.d - 0.35, zr - 0.04),
                    (b.y + b.d - ins - 0.30, z_belt - 0.15),
                    (b.y + b.d - ins - 0.04, z_belt - 0.04),
                ]
                adds.append(make_extruded_poly_obj(f"{pid}_mrib_n_{k}", poly_n, axis="X", start=rx - 0.19, length=0.38, bevel=0.04, bevel_segs=1))

            # Standing-seam mansard ribs along W & E slopes for EVERY mansard!
            n_sribs = max(2, int(round((b.d - 1.4) / 2.4)) + 1)
            for k in range(n_sribs):
                ry = b.y + 0.65 + k * (b.d - 1.30) / max(n_sribs - 1, 1)
                poly_w = [
                    (b.x + 0.06, zr - 0.04),
                    (b.x + ins + 0.04, z_belt - 0.04),
                    (b.x + ins + 0.30, z_belt - 0.15),
                    (b.x + 0.35, zr - 0.04),
                ]
                adds.append(make_extruded_poly_obj(f"{pid}_mrib_w_{k}", poly_w, axis="Y", start=ry - 0.19, length=0.38, bevel=0.04, bevel_segs=1))
                poly_e = [
                    (b.x + b.w - 0.06, zr - 0.04),
                    (b.x + b.w - 0.35, zr - 0.04),
                    (b.x + b.w - ins - 0.30, z_belt - 0.15),
                    (b.x + b.w - ins - 0.04, z_belt - 0.04),
                ]
                adds.append(make_extruded_poly_obj(f"{pid}_mrib_e_{k}", poly_e, axis="Y", start=ry - 0.19, length=0.38, bevel=0.04, bevel_segs=1))

            if b.d >= 16.0:
                n_sd = 3 if b.d >= 22.0 else 2
                for k in range(n_sd):
                    cy_d = b.y + b.d * (k + 0.5) / n_sd
                    z_dh = zr + 0.2 + dorm_h - 0.12
                    hood_h = max(min(0.65, (z_belt - (zr + 0.2 + dorm_h)) + 0.45), 0.40)
                    hood_poly = [
                        (cy_d - dorm_w / 2.0 - 0.18, z_dh),
                        (cy_d + dorm_w / 2.0 + 0.18, z_dh),
                        (cy_d, min(z_dh + hood_h, z_belt + 0.30)),
                    ]
                    adds.append(make_extruded_poly_obj(f"{pid}_dhood_w_{k}", hood_poly, axis="X", start=b.x + 0.04, length=ins + 0.85, bevel=0.05, bevel_segs=1))
                    adds.append(make_extruded_poly_obj(f"{pid}_dhood_e_{k}", hood_poly, axis="X", start=b.x + b.w - ins - 0.89, length=ins + 0.85, bevel=0.05, bevel_segs=1))
                    win_dw = dorm_w * 0.54
                    win_dh = dorm_h * 0.54
                    if win_dw >= 0.70 and win_dh >= 0.70:
                        cuts.append(make_box_obj(f"{pid}_dwin_w_{k}", b.x - 0.10, cy_d - win_dw / 2.0, zr + 0.46, b.x + 0.65, cy_d + win_dw / 2.0, zr + 0.46 + win_dh, bevel=0.05, bevel_segs=1))
                        cuts.append(make_box_obj(f"{pid}_dwin_e_{k}", b.x + b.w - 0.65, cy_d - win_dw / 2.0, zr + 0.46, b.x + b.w + 0.10, cy_d + win_dw / 2.0, zr + 0.46 + win_dh, bevel=0.05, bevel_segs=1))

        # Top mansard plateau detail (leave LW's existing OpenSCAD top louver vents untouched!)
        if b.roof == "mansard":
            plat_style = "louver" if b.bid in ("stop-2", "P8", "P1") else "skylight"
            _add_plateau_detail(
                pid,
                b.x + ins2, b.y + ins2,
                b.x + b.w - ins2, b.y + b.d - ins2,
                min(z_peak, z_top),
                adds, cuts,
                style=plat_style,
                depth=0.46,
                margin=0.46 if min(b.w - 2 * ins2, b.d - 2 * ins2) >= 3.0 else 0.34,
                rib_w=0.46,
            )

    elif b.roof == "stepped":
        parapet_h = min(h_top * 0.70, 1.8)
        z_par = zr + parapet_h
        # Complete 4-sided beveled coping rim around stepped parapet + 4 corner pier caps
        adds.append(make_box_obj(f"{pid}_par_cope_s", b.x + 0.22, b.y + 0.18, z_par - 0.34, b.x + b.w - 0.22, b.y + 0.95, z_par + 0.18, bevel=0.10, bevel_segs=2))
        adds.append(make_box_obj(f"{pid}_par_cope_n", b.x + 0.22, b.y + b.d - 0.95, z_par - 0.34, b.x + b.w - 0.22, b.y + b.d - 0.18, z_par + 0.18, bevel=0.10, bevel_segs=2))
        adds.append(make_box_obj(f"{pid}_par_cope_w", b.x + 0.18, b.y + 0.22, z_par - 0.34, b.x + 0.95, b.y + b.d - 0.22, z_par + 0.18, bevel=0.10, bevel_segs=2))
        adds.append(make_box_obj(f"{pid}_par_cope_e", b.x + b.w - 0.95, b.y + 0.22, z_par - 0.34, b.x + b.w - 0.18, b.y + b.d - 0.22, z_par + 0.18, bevel=0.10, bevel_segs=2))
        for cx_c in (b.x + 0.20, b.x + b.w - 1.45):
            for cy_c in (b.y + 0.20, b.y + b.d - 1.45):
                adds.append(make_box_obj(f"{pid}_pier_{cx_c:.0f}_{cy_c:.0f}", cx_c, cy_c, z_par - 0.16, cx_c + 1.25, cy_c + 1.25, min(z_par + 0.62, z_top), bevel=0.12, bevel_segs=2))

        # Sculpted front & back attic pediment crest moldings
        attic_w = b.w * 0.52
        ax0 = b.x + (b.w - attic_w) / 2.0
        adds.append(make_box_obj(f"{pid}_attic_cap_s", ax0 - 0.18, b.y + 0.08, z_top - 0.42, ax0 + attic_w + 0.18, b.y + 1.38, z_top, bevel=0.10, bevel_segs=2))
        adds.append(make_box_obj(f"{pid}_attic_cap_n", ax0 - 0.18, b.y + b.d - 1.38, z_top - 0.42, ax0 + attic_w + 0.18, b.y + b.d - 0.08, z_top, bevel=0.10, bevel_segs=2))

        # Rich recessed skylight atrium & louver coffer deck across the inner stepped roof plateau!
        ins_s = 1.1
        if b.w > 3.5 and b.d > 3.5:
            _add_plateau_detail(
                pid,
                b.x + ins_s, b.y + ins_s,
                b.x + b.w - ins_s, b.y + b.d - ins_s,
                min(z_peak, z_top),
                adds, cuts,
                style="skylight" if b.bid == "stop-3" else "louver",
                depth=0.55,
                margin=0.65 if b.w >= 12.0 else 0.48,
                rib_w=0.55 if b.w >= 12.0 else 0.46,
            )

    # 4) Sculpted chunky chimney crown + Ø 1.30 mm clay chimney pot(s) where chimney=True (strictly <= z_top!)
    if b.chimney and b.roof in ("gable_x", "gable_y", "hip") and b.w >= 7.0 and b.d >= 6.5:
        ch_w = 1.50
        ch_x = b.x + b.w * 0.25 - ch_w / 2.0
        ch_y = b.y + b.d * 0.72 - ch_w / 2.0
        ch_z_base = z0 + 0.30
        ch_z_cap = min(z0 + max(roof_h - 0.40, 1.2) + 0.25, z_top - 0.65)
        if ch_z_cap > ch_z_base + 0.50:
            # Molded chimney crown collar
            adds.append(
                make_box_obj(
                    f"{pid}_chim_cap",
                    ch_x - 0.16, ch_y - 0.16, ch_z_cap - 0.38,
                    ch_x + ch_w + 0.16, ch_y + ch_w + 0.16, ch_z_cap,
                    bevel=0.10, bevel_segs=2,
                )
            )
            # Chunky cylindrical clay chimney pot (Ø 1.28 mm, strictly <= z_top!)
            pot_h = min(0.62, z_top - ch_z_cap)
            if pot_h >= 0.35:
                adds.append(
                    make_cyl_obj(
                        f"{pid}_chim_pot",
                        ch_x + ch_w / 2.0, ch_y + ch_w / 2.0,
                        ch_z_cap - 0.08, pot_h + 0.08,
                        0.64, 0.56, segs=18, cap_bevel=0.08,
                    )
                )


def _make_bldg_window_cut(
    name: str,
    b: BuildingSpec,
    face: str,
    u_c: float,
    z_fl: float,
    win_w: float,
    win_h: float,
    wall_t: float,
    arched: bool,
) -> bpy.types.Object:
    """Create a clean rectangular or arched window re-cut volume for any building face."""
    # Offset +0.025 mm outward from OpenSCAD's exact aperture to avoid coplanar MANIFOLD slivers.
    eps = 0.025
    hw = win_w / 2.0 + eps
    z0 = -eps
    if arched:
        arch_r = hw
        rect_h = max(win_h - (win_w / 2.0), 0.5)
        n_arc = 18
        poly_2d: list[tuple[float, float]] = [(-hw, z0), (hw, z0)]
        for i in range(n_arc + 1):
            ang = math.pi * i / n_arc
            poly_2d.append((arch_r * math.cos(ang), rect_h + arch_r * math.sin(ang)))
    else:
        poly_2d = [(-hw, z0), (hw, z0), (hw, win_h + eps), (-hw, win_h + eps)]

    bm = bmesh.new()
    if face == "S":
        v_out = [bm.verts.new((b.x + u_c + du, b.y - 0.45, z_fl + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((b.x + u_c + du, b.y + wall_t + 0.45, z_fl + dz)) for du, dz in poly_2d]
    elif face == "N":
        v_out = [bm.verts.new((b.x + u_c + du, b.y + b.d + 0.45, z_fl + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((b.x + u_c + du, b.y + b.d - wall_t - 0.45, z_fl + dz)) for du, dz in poly_2d]
    elif face == "W":
        v_out = [bm.verts.new((b.x - 0.45, b.y + u_c + du, z_fl + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((b.x + wall_t + 0.45, b.y + u_c + du, z_fl + dz)) for du, dz in poly_2d]
    else:  # "E"
        v_out = [bm.verts.new((b.x + b.w + 0.45, b.y + u_c + du, z_fl + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((b.x + b.w - wall_t - 0.45, b.y + u_c + du, z_fl + dz)) for du, dz in poly_2d]

    bm.faces.new(v_out)
    bm.faces.new(list(reversed(v_in)))
    n = len(poly_2d)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([v_out[i], v_out[j], v_in[j], v_in[i]])
    return object_from_bmesh(name, bm)


def _add_bldg_window_detail(
    prefix: str,
    b: BuildingSpec,
    face: str,
    u_c: float,
    z_fl: float,
    win_w: float,
    win_h: float,
    body_h: float,
    arched: bool,
    wall_is_flush: bool,
    adds: list[bpy.types.Object],
) -> None:
    """Add LW-grade European window detailing (45° sill, jambs, pedimented hood / archivolt + keystone)."""
    # Free faces are inset 0.40 mm so proud=0.0 stays strictly within layout.toml footprint (+0.40 mm proud of wall).
    # Touching faces rising above a shorter neighbor are flush at footprint edge -> project +0.24 mm above neighbor.
    bias = -0.24 if wall_is_flush else 0.0
    embed = 0.68
    hw = win_w / 2.0
    z_eave_lim = b.z_base + body_h - 0.10

    # 1) Molded projecting sill with 45° self-supporting underside (starts 0.06 mm inside 0.40 wall face)
    sill_prof = [
        (embed, z_fl - 0.44),
        (0.46 + bias, z_fl - 0.44),
        (0.0 + bias, z_fl - 0.12),
        (0.0 + bias, z_fl - 0.02),
        (embed, z_fl - 0.02),
    ]
    adds.append(_make_lw_window_molding_extrude(f"{prefix}_sill", b, face, u_c, win_w + 0.72, sill_prof, bevel=0.04))

    # 2) Left & right vertical jamb casings (extend 0.12 mm into archivolt/hood to avoid tangent pinch edges)
    jamb_z1 = z_fl + (win_h - hw + 0.12 if arched else win_h + 0.08)
    for side_tag, u0, u1 in (
        ("L", u_c - hw - 0.28, u_c - hw + 0.04),
        ("R", u_c + hw - 0.04, u_c + hw + 0.28),
    ):
        j_obj = _face_box(
            f"{prefix}_jamb_{side_tag}",
            b, face, u0, u1, z_fl - 0.06, jamb_z1,
            embed=embed, proud_from_outer=0.10 + bias, bevel=0.04, bevel_segs=1,
        )
        if j_obj:
            adds.append(j_obj)

    # 3) Crown: archivolt + proud keystone on arched windows; 45° stepped pedimented hood on rectangular windows
    if arched:
        z_spring = z_fl + win_h - hw
        adds.append(
            _make_lw_archivolt(
                f"{prefix}_arch", b, face, u_c, z_spring,
                r_in=hw - 0.05, r_out=hw + 0.28, embed=embed, proud=0.08 + bias, n_segs=12,
            )
        )
        kz0 = z_fl + win_h - 0.12
        kz1 = min(z_fl + win_h + 0.56, z_eave_lim)
        if kz1 - kz0 >= 0.30:
            k_obj = _face_box(
                f"{prefix}_key",
                b, face, u_c - 0.32, u_c + 0.32,
                kz0, kz1, embed=embed, proud_from_outer=0.0 + bias, bevel=0.05, bevel_segs=1,
            )
            if k_obj:
                adds.append(k_obj)
    else:
        hz1 = min(z_fl + win_h + 0.46, z_eave_lim)
        if hz1 - (z_fl + win_h) >= 0.26:
            hood_prof = [
                (embed, z_fl + win_h - 0.02),
                (0.46 + bias, z_fl + win_h - 0.02),
                (0.0 + bias, z_fl + win_h + 0.28),
                (0.0 + bias, hz1),
                (embed, hz1),
            ]
            adds.append(_make_lw_window_molding_extrude(f"{prefix}_hood", b, face, u_c, win_w + 0.80, hood_prof, bevel=0.04))
            cz0 = hz1 - 0.08
            cz1 = min(hz1 + 0.24, z_eave_lim)
            if cz1 - cz0 >= 0.16:
                cap_obj = _face_box(
                    f"{prefix}_cap",
                    b, face, u_c - win_w * 0.34, u_c + win_w * 0.34,
                    cz0, cz1, embed=embed, proud_from_outer=0.06 + bias, bevel=0.04, bevel_segs=1,
                )
                if cap_obj:
                    adds.append(cap_obj)


def _make_pcb_trace_cut(
    name: str,
    b: BuildingSpec,
    face: str,
    pts_uz: list[tuple[float, float]],
    width: float,
    depth: float,
    pad_r: float,
) -> list[bpy.types.Object]:
    """Build a single continuous mitered bmesh groove strip + non-coplanar circular via pads."""
    out: list[bpy.types.Object] = []
    hw = width / 2.0
    out_ext = 0.25  # extends 0.25 mm proud outside the face so MANIFOLD cut is clean

    def _pt(u_val: float, dep: float, z_val: float) -> tuple[float, float, float]:
        if face == "S":
            return (b.x + u_val, b.y + dep, z_val)
        if face == "N":
            return (b.x + u_val, b.y + b.d - dep, z_val)
        if face == "W":
            return (b.x + dep, b.y + u_val, z_val)
        return (b.x + b.w - dep, b.y + u_val, z_val)

    # 1) Single continuous mitered ribbon polygon for the entire polyline (ZERO overlapping segments!)
    #    pts_uz is strictly monotonic in Z: [(u_bot, z_start), (u_bot, z_mid0), (u_top, z_mid1), (u_top, z_end)]
    left_side: list[tuple[float, float]] = []
    right_side: list[tuple[float, float]] = []
    for i, (u, z) in enumerate(pts_uz):
        # Compute mitered horizontal half-width offset along U
        if i == 0 or i == len(pts_uz) - 1:
            du_off = hw
        else:
            # Slight miter compensation at the dogleg bend (~20 deg from vertical)
            du_off = hw * 1.04
        left_side.append((u - du_off, z))
        right_side.append((u + du_off, z))
    poly = left_side + list(reversed(right_side))
    bm = bmesh.new()
    v_out = [bm.verts.new(_pt(u, -out_ext, z)) for u, z in poly]
    v_in = [bm.verts.new(_pt(u, depth, z)) for u, z in poly]
    bm.faces.new(v_out)
    bm.faces.new(list(reversed(v_in)))
    n_p = len(poly)
    for k in range(n_p):
        kn = (k + 1) % n_p
        bm.faces.new([v_out[k], v_out[kn], v_in[kn], v_in[k]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    out.append(object_from_bmesh(f"{name}_strip", bm))

    # 2) Circular via pads at start and end of trace (+0.025 mm deeper so back faces are NEVER coplanar!)
    n_cyl = 14
    pad_depth = depth + 0.025
    for pi, (pu, pz) in enumerate((pts_uz[0], pts_uz[-1])):
        bm_p = bmesh.new()
        ring_out = []
        ring_in = []
        for k in range(n_cyl):
            ang = 2.0 * math.pi * k / n_cyl
            uu = pu + pad_r * math.cos(ang)
            zz = pz + pad_r * math.sin(ang)
            ring_out.append(bm_p.verts.new(_pt(uu, -out_ext - 0.02, zz)))
            ring_in.append(bm_p.verts.new(_pt(uu, pad_depth, zz)))
        bm_p.faces.new(ring_out)
        bm_p.faces.new(list(reversed(ring_in)))
        for k in range(n_cyl):
            kn = (k + 1) % n_cyl
            bm_p.faces.new([ring_out[k], ring_out[kn], ring_in[kn], ring_in[k]])
        bmesh.ops.recalc_face_normals(bm_p, faces=bm_p.faces[:])
        out.append(object_from_bmesh(f"{name}_pad{pi}", bm_p))

    return out


def _add_hero_pcb_wall_traces(
    b: BuildingSpec,
    touch: dict[str, float],
    body_h: float,
    cuts: list[bpy.types.Object],
) -> None:
    """Engrave subtle 0.56 mm wide x 0.42 mm deep vertical PCB wall traces + via pads on hero building piers."""
    pid = b.bid
    trace_w = 0.55
    trace_d = 0.44
    pad_r = 0.38

    for face in ("S", "N", "W", "E"):
        span = b.w if face in ("S", "N") else b.d
        blocked_h = touch[face]
        # Skip faces that are blocked by a touching neighbor over most of their height (e.g. LE West)
        z_start = max(b.z_base + 2.2, b.z_base + blocked_h + 1.4)
        z_end = b.z_base + body_h - 1.5
        # Stagger W/E Z spans inside S/N Z spans so corner-pier via pads can NEVER touch adjacent faces!
        if face in ("W", "E"):
            z_start += 0.9
            z_end -= 0.9
        if z_end - z_start < 4.0:
            continue

        z_mid0 = z_start + (z_end - z_start) * 0.46
        z_mid1 = z_mid0 + 0.55

        for side_idx, is_right in enumerate((False, True)):
            # Stay >= 0.465 mm clear of corner seam (> 0.44 mm depth!) and cleanly on the 1.15 mm pilaster
            u_bot = (span - 0.74) if is_right else 0.74
            u_top = (span - 0.84) if is_right else 0.84
            if face in ("S", "N"):
                u_min = min(u_bot, u_top) - pad_r
                u_max = max(u_bot, u_top) + pad_r
                if _in_arch_exclusion(pid, face, b.x + u_min, b.x + u_max, z_start - pad_r, z_end + pad_r):
                    continue
            pts = [
                (u_bot, z_start),
                (u_bot, z_mid0),
                (u_top, z_mid1),
                (u_top, z_end),
            ]
            cuts.extend(_make_pcb_trace_cut(f"{pid}_pcb_{face}_{side_idx}", b, face, pts, trace_w, trace_d, pad_r))


def _add_facade_details(
    b: BuildingSpec,
    touch: dict[str, float],
    body_h: float,
    adds: list[bpy.types.Object],
    cuts: list[bpy.types.Object],
) -> None:
    """Add corner quoins / hero PCB traces, eave dentils, LW-grade windows, and sloped awnings."""
    pid = b.bid
    pil = min(1.15, b.w * 0.16, b.d * 0.16)
    wall_t = 1.45 if min(b.w, b.d) >= 7.0 else 1.25
    floor_pitch = 4.6 if body_h >= 12.0 else 4.2
    n_floors = max(1, int((body_h - 1.4) // floor_pitch))
    actual_pitch = (body_h - 1.6) / n_floors

    # 1) Alternating beveled corner stone quoin teeth on cottages/fillers/apron buildings
    #    (Tall/hero buildings keep sleek pilasters for engraved cybernetic PCB wall traces!)
    if body_h >= 5.0 and b.bid not in HERO_PCB_TRACE_BIDS:
        z_q = b.z_base + 1.65
        q_idx = 0
        while z_q + 1.05 <= b.z_base + body_h - 0.95:
            qh = 0.88
            long_leg = min(pil + 0.65, b.w * 0.25, b.d * 0.25)
            short_leg = min(pil + 0.28, b.w * 0.19, b.d * 0.19)
            lx, ly = (long_leg, short_leg) if (q_idx % 2 == 0) else (short_leg, long_leg)
            c_ins = 0.05
            for cx_idx, is_east in enumerate((False, True)):
                for cy_idx, is_north in enumerate((False, True)):
                    rel_z = z_q - b.z_base
                    if (not is_east and touch["W"] > rel_z) or (is_east and touch["E"] > rel_z):
                        continue
                    if (not is_north and touch["S"] > rel_z) or (is_north and touch["N"] > rel_z):
                        continue
                    qx0 = (b.x + b.w - lx) if is_east else (b.x + c_ins)
                    qx1 = (b.x + b.w - c_ins) if is_east else (b.x + lx)
                    qy0 = (b.y + b.d - ly) if is_north else (b.y + c_ins)
                    qy1 = (b.y + b.d - c_ins) if is_north else (b.y + ly)
                    face_ns = "N" if is_north else "S"
                    if _in_arch_exclusion(pid, face_ns, qx0, qx1, z_q, z_q + qh):
                        continue
                    adds.append(make_box_obj(f"{pid}_quoin_{q_idx}_{cx_idx}_{cy_idx}", qx0, qy0, z_q, qx1, qy1, z_q + qh, bevel=0.09, bevel_segs=1))
            z_q += 1.95
            q_idx += 1

    # 2) Cyber-tech stepped armor chevron ribs on Tower T's corner pilasters (clear of data-conduit grooves!)
    if b.bid == "T":
        for fl in range(n_floors):
            zf = b.z_base + 1.55 + fl * actual_pitch
            if zf + 0.65 > b.z_base + body_h - 0.8:
                break
            # Subtle chamfered corner armor bands wrapping the tower string courses
            adds.append(make_box_obj(f"T_band_{fl}", b.x + 0.02, b.y + 0.02, zf - 0.52, b.x + b.w - 0.02, b.y + b.d - 0.02, zf - 0.14, bevel=0.08, bevel_segs=1))

    # 3) Per-face eave dentils, LW-grade sculpted windows, and 45-deg sloped ribbed doorway awnings
    for face in ("S", "N", "W", "E"):
        span = b.w if face in ("S", "N") else b.d
        blocked_h = touch[face]
        wall_is_flush = blocked_h > 1.0
        avail_span = span - 2.0 * max(pil, 1.2)
        if avail_span < 2.2:
            continue

        # Chunky cornice dentil blocks right below eave (z = body_h - 0.42 .. body_h + 0.04)
        if body_h > blocked_h + 1.5 and span >= 6.5:
            n_dent = max(3, int(round((span - 2.6) / 1.55)) + 1)
            for di in range(n_dent):
                ud = 1.35 + di * (span - 2.70) / max(n_dent - 1, 1)
                if face in ("S", "N") and _in_arch_exclusion(pid, face, b.x + ud - 0.4, b.x + ud + 0.4, b.z_base + body_h - 0.55, b.z_base + body_h + 0.1):
                    continue
                d_obj = _face_box(
                    f"{pid}_dent_{face}_{di}",
                    b, face, ud - 0.34, ud + 0.34,
                    b.z_base + body_h - 0.46, b.z_base + body_h + 0.05,
                    embed=0.62, proud_from_outer=0.04, bevel=0.06, bevel_segs=1,
                )
                if d_obj:
                    adds.append(d_obj)

        # Window bays (exact same math as city.py!)
        if avail_span >= 12.0:
            n_bays = 4 if b.bid == "stop-7" else 3
        elif avail_span >= 6.2:
            n_bays = 2
        else:
            n_bays = 1

        bay_step = avail_span / n_bays
        win_w = min(max(bay_step * 0.46, 1.35), 2.1)
        win_h = min(max(actual_pitch * 0.56, 1.65), 2.55)
        u_start = (span - avail_span) / 2.0

        for fl in range(n_floors):
            z_fl = b.z_base + 1.4 + fl * actual_pitch
            if (z_fl - b.z_base) < blocked_h + 0.6:
                continue
            if z_fl + win_h > b.z_base + body_h - 0.6:
                continue

            is_belfry = b.roof == "tower" and fl == n_floors - 1
            use_arch = (b.window_style == "arch") or is_belfry or (b.window_style == "paired" and fl == n_floors - 1)
            fh = win_h * 1.18 if is_belfry else win_h
            if z_fl + fh > b.z_base + body_h - 0.4:
                fh = max(b.z_base + body_h - 0.5 - z_fl, 1.4)

            for bi in range(n_bays):
                u_c = u_start + (bi + 0.5) * bay_step
                is_door = (fl == 0 and b.has_awning_side == face and bi == n_bays // 2)
                if face in ("S", "N"):
                    wx0, wx1 = b.x + u_c - win_w / 2.0, b.x + u_c + win_w / 2.0
                    wz0 = (b.z_base + 0.4) if is_door else z_fl
                    wz1 = (b.z_base + 0.4 + min(actual_pitch * 0.72, 2.9)) if is_door else (z_fl + fh)
                    if _in_arch_exclusion(pid, face, wx0, wx1, wz0, wz1):
                        continue

                if is_door:
                    dw = min(win_w + 0.35, 2.3)
                    dh = min(actual_pitch * 0.72, 2.9)
                    dz = b.z_base + 0.4
                    aw_w = dw + 0.85
                    aw_z0 = dz + dh + 0.08
                    aw_z1 = aw_z0 + 0.78
                    if aw_z1 <= b.z_base + body_h - 0.15:
                        adds.append(_make_sloped_awning(f"{pid}_awn_{face}_{bi}", b, face, u_c, aw_w, aw_z0, aw_z1))
                else:
                    _add_bldg_window_detail(
                        f"{pid}_w{face}_{fl}_{bi}", b, face, u_c, z_fl,
                        win_w=win_w, win_h=fh, body_h=body_h,
                        arched=use_arch, wall_is_flush=wall_is_flush, adds=adds,
                    )
                    cuts.append(
                        _make_bldg_window_cut(
                            f"{pid}_wcut_{face}_{fl}_{bi}", b, face, u_c, z_fl,
                            win_w=win_w, win_h=fh, wall_t=wall_t, arched=use_arch,
                        )
                    )

    # 4) Engraved vertical cybernetic PCB wall traces on tall/hero building corner piers
    if b.bid in HERO_PCB_TRACE_BIDS:
        _add_hero_pcb_wall_traces(b, touch, body_h, cuts)


def _make_lw_window_cut(
    name: str,
    face: str,
    x: float,
    y: float,
    w: float,
    d: float,
    u_c: float,
    fl_z: float,
    win_w: float,
    win_h: float,
    rear_wall: float,
    arched: bool,
) -> bpy.types.Object:
    """Create a clean rectangular or arched window re-cut volume for LW's open W/N/E windows."""
    # Offset +0.025 mm outward from OpenSCAD's exact aperture to avoid coplanar MANIFOLD slivers.
    eps = 0.025
    hw = win_w / 2.0 + eps
    z0 = -eps
    if arched:
        arch_r = hw
        rect_h = max(win_h - (win_w / 2.0), 0.5)
        n_arc = 18
        poly_2d: list[tuple[float, float]] = [(-hw, z0), (hw, z0)]
        for i in range(n_arc + 1):
            ang = math.pi * i / n_arc
            poly_2d.append((arch_r * math.cos(ang), rect_h + arch_r * math.sin(ang)))
    else:
        poly_2d = [(-hw, z0), (hw, z0), (hw, win_h + eps), (-hw, win_h + eps)]

    bm = bmesh.new()
    if face == "W":
        v_out = [bm.verts.new((x - 0.55, y + u_c + du, fl_z + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((x + rear_wall + 0.45, y + u_c + du, fl_z + dz)) for du, dz in poly_2d]
    elif face == "E":
        v_out = [bm.verts.new((x + w + 0.55, y + u_c + du, fl_z + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((x + w - rear_wall - 0.45, y + u_c + du, fl_z + dz)) for du, dz in poly_2d]
    else:  # "N"
        v_out = [bm.verts.new((x + u_c + du, y + d + 0.55, fl_z + dz)) for du, dz in poly_2d]
        v_in = [bm.verts.new((x + u_c + du, y + d - rear_wall - 0.45, fl_z + dz)) for du, dz in poly_2d]

    bm.faces.new(v_out)
    bm.faces.new(list(reversed(v_in)))
    n = len(poly_2d)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([v_out[i], v_out[j], v_in[j], v_in[i]])
    return object_from_bmesh(name, bm)


def _make_lw_window_molding_extrude(
    name: str,
    b: BuildingSpec,
    face: str,
    u_c: float,
    width: float,
    prof_yz: list[tuple[float, float]],
    *,
    bevel: float = 0.05,
) -> bpy.types.Object:
    """Extrude a 2D (depth_from_outer, z) profile along a face of LW.

    depth_from_outer > 0 is inside the building footprint; < 0 is proud outside.
    """
    u0 = u_c - width / 2.0
    if face == "S":
        poly = [(b.y + dep, z) for dep, z in prof_yz]
        return make_extruded_poly_obj(name, poly, axis="X", start=b.x + u0, length=width, bevel=bevel, bevel_segs=1)
    if face == "N":
        poly = [(b.y + b.d - dep, z) for dep, z in reversed(prof_yz)]
        return make_extruded_poly_obj(name, poly, axis="X", start=b.x + u0, length=width, bevel=bevel, bevel_segs=1)
    if face == "W":
        poly = [(b.x + dep, z) for dep, z in prof_yz]
        return make_extruded_poly_obj(name, poly, axis="Y", start=b.y + u0, length=width, bevel=bevel, bevel_segs=1)
    poly = [(b.x + b.w - dep, z) for dep, z in reversed(prof_yz)]
    return make_extruded_poly_obj(name, poly, axis="Y", start=b.y + u0, length=width, bevel=bevel, bevel_segs=1)


def _make_lw_archivolt(
    name: str,
    b: BuildingSpec,
    face: str,
    u_c: float,
    z_spring: float,
    r_in: float,
    r_out: float,
    embed: float,
    proud: float,
    n_segs: int = 12,
) -> bpy.types.Object:
    """Build a crisp semicircular archivolt molding around an arched LW window."""
    bm = bmesh.new()

    def _pt(u_val: float, dep: float, z_val: float) -> tuple[float, float, float]:
        if face == "S":
            return (b.x + u_val, b.y + dep, z_val)
        if face == "N":
            return (b.x + u_val, b.y + b.d - dep, z_val)
        if face == "W":
            return (b.x + dep, b.y + u_val, z_val)
        return (b.x + b.w - dep, b.y + u_val, z_val)

    rings: list[list[bmesh.types.BMVert]] = []
    for i in range(n_segs + 1):
        ang = math.pi * i / n_segs
        ca, sa = math.cos(ang), math.sin(ang)
        u_in, z_in = u_c + r_in * ca, z_spring + r_in * sa
        u_out, z_out = u_c + r_out * ca, z_spring + r_out * sa
        # 4-vertex cross-section (back-in, back-out, front-out, front-in)
        rings.append([
            bm.verts.new(_pt(u_in, embed, z_in)),
            bm.verts.new(_pt(u_out, embed, z_out)),
            bm.verts.new(_pt(u_out, proud, z_out)),
            bm.verts.new(_pt(u_in, proud, z_in)),
        ])

    for i in range(n_segs):
        r0, r1 = rings[i], rings[i + 1]
        for k in range(4):
            kn = (k + 1) % 4
            bm.faces.new([r0[k], r0[kn], r1[kn], r1[k]])
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return object_from_bmesh(name, bm)


def _add_lw_window_detail(
    prefix: str,
    lw_spec: BuildingSpec,
    face: str,
    u_c: float,
    fl_z: float,
    win_w: float,
    win_h: float,
    arched: bool,
    closed_recess: bool,
    adds: list[bpy.types.Object],
) -> None:
    """Add rich European window detailing (sill, jambs, hood/archivolt/keystone, mullions) to one LW window."""
    # LW's East wall is flush at x + w (no 0.40 mm inset), whereas S/W/N walls are inset 0.40 mm.
    bias = -0.32 if face == "E" else 0.0
    embed = 0.82
    hw = win_w / 2.0

    # 1) Molded projecting sill with 45° self-supporting underside
    sill_prof = [
        (embed, fl_z - 0.56),
        (0.38 + bias, fl_z - 0.56),
        (-0.08 + bias, fl_z - 0.14),
        (-0.08 + bias, fl_z - 0.02),
        (embed, fl_z - 0.02),
    ]
    adds.append(_make_lw_window_molding_extrude(f"{prefix}_sill", lw_spec, face, u_c, win_w + 0.84, sill_prof, bevel=0.05))

    # 2) Left & right vertical jamb casings
    jamb_z1 = fl_z + (win_h - hw + 0.04 if arched else win_h + 0.04)
    for side_tag, u0, u1 in (
        ("L", u_c - hw - 0.34, u_c - hw + 0.02),
        ("R", u_c + hw - 0.02, u_c + hw + 0.34),
    ):
        j_obj = _face_box(
            f"{prefix}_jamb_{side_tag}",
            lw_spec, face, u0, u1, fl_z - 0.04, jamb_z1,
            embed=embed, proud_from_outer=0.06 + bias, bevel=0.05, bevel_segs=1,
        )
        if j_obj:
            adds.append(j_obj)

    # 3) Crown: archivolt + tapered keystone on arched upper floor; pedimented hood on rectangular floors
    if arched:
        z_spring = fl_z + win_h - hw
        adds.append(
            _make_lw_archivolt(
                f"{prefix}_arch", lw_spec, face, u_c, z_spring,
                r_in=hw - 0.06, r_out=hw + 0.34, embed=embed, proud=0.04 + bias, n_segs=12,
            )
        )
        # Sculpted proud keystone at the arch crown
        k_obj = _face_box(
            f"{prefix}_key",
            lw_spec, face, u_c - 0.36, u_c + 0.36,
            fl_z + win_h - 0.14, fl_z + win_h + 0.68,
            embed=embed, proud_from_outer=-0.06 + bias, bevel=0.06, bevel_segs=1,
        )
        if k_obj:
            adds.append(k_obj)
    else:
        # Pedimented lintel hood with 45° support-free underside
        hood_prof = [
            (embed, fl_z + win_h - 0.02),
            (0.38 + bias, fl_z + win_h - 0.02),
            (-0.08 + bias, fl_z + win_h + 0.36),
            (-0.08 + bias, fl_z + win_h + 0.56),
            (embed, fl_z + win_h + 0.56),
        ]
        adds.append(_make_lw_window_molding_extrude(f"{prefix}_hood", lw_spec, face, u_c, win_w + 0.92, hood_prof, bevel=0.05))
        # Subtle stepped pediment crown cap centered over the hood
        cap_obj = _face_box(
            f"{prefix}_cap",
            lw_spec, face, u_c - win_w * 0.36, u_c + win_w * 0.36,
            fl_z + win_h + 0.50, fl_z + win_h + 0.80,
            embed=embed, proud_from_outer=0.02 + bias, bevel=0.06, bevel_segs=1,
        )
        if cap_obj:
            adds.append(cap_obj)

    # 4) Crisp recessed cross mullion & transom for closed South windows (fused to the solid backing wall!)
    if closed_recess and face == "S":
        # Vertical mullion (0.38 mm wide, recessed inside the 0.70 mm closed window bay)
        m_v = _face_box(
            f"{prefix}_mulV", lw_spec, "S",
            u_c - 0.19, u_c + 0.19, fl_z - 0.04, fl_z + win_h + 0.02,
            embed=0.84, proud_from_outer=0.44, bevel=0.03, bevel_segs=1,
        )
        if m_v:
            adds.append(m_v)
        # Horizontal transom (at arch springline for arched windows, ~56% height for rectangular)
        z_tr = (fl_z + win_h - hw) if arched else (fl_z + win_h * 0.56)
        m_h = _face_box(
            f"{prefix}_mulH", lw_spec, "S",
            u_c - hw - 0.04, u_c + hw + 0.04, z_tr - 0.19, z_tr + 0.19,
            embed=0.84, proud_from_outer=0.44, bevel=0.03, bevel_segs=1,
        )
        if m_h:
            adds.append(m_h)


def _oct_ring_xz(x0: float, x1: float, z0: float, z1: float, clip: float) -> list[tuple[float, float]]:
    """Return 8 CCW (x, z) points for a 45°-chamfered octagon bounding [x0..x1] x [z0..z1]."""
    c = min(clip, (x1 - x0) * 0.35, (z1 - z0) * 0.35)
    return [
        (x0 + c, z0),
        (x1 - c, z0),
        (x1, z0 + c),
        (x1, z1 - c),
        (x1 - c, z1),
        (x0 + c, z1),
        (x0, z1 - c),
        (x0, z0 + c),
    ]


def _build_lw_oled_frame(
    y: float,
    win_x: float,
    win_z: float,
    win_w: float,
    win_h: float,
    adds: list[bpy.types.Object],
) -> None:
    """Build a sleek, sculpted, non-squary Art-Deco portrait frame around LW's 0.96" OLED.

    All overhangs are <= 45° (zero supports), all ridges >= 0.62 mm sturdy, and back embed
    stops at y + 0.90 mm (0.65 mm clear of the OLED PCB slot at y + 1.55 mm).
    """
    win_cx = win_x + win_w / 2.0
    win_cz = win_z + win_h / 2.0

    # 1) Continuous 7-station lofted octagonal molding loop (45°-chamfered outer silhouette,
    #    two-stage faceted bevel profile, 45° self-supporting bottom sill & inner top chamfer).
    #    Inner rings (0 & 6) extend slightly inside the OLED opening so LW_oled_win_recut
    #    slices cleanly through solid material with zero grazing/tangent edges.
    stations: list[tuple[float, list[tuple[float, float]]]] = [
        # (y_coord, 8-pt ring)
        (y + 0.90, _oct_ring_xz(win_x + 0.25, win_x + win_w - 0.25, win_z + 0.25, win_z + win_h - 0.25, 0.12)),
        (y + 0.90, _oct_ring_xz(win_x - 1.92, win_x + win_w + 1.92, win_z - 1.66, win_z + win_h + 1.92, 1.65)),
        (y + 0.36, _oct_ring_xz(win_x - 1.92, win_x + win_w + 1.92, win_z - 1.66, win_z + win_h + 1.92, 1.65)),
        (y - 0.14, _oct_ring_xz(win_x - 1.62, win_x + win_w + 1.62, win_z - 1.15, win_z + win_h + 1.64, 1.42)),
        (y - 0.65, _oct_ring_xz(win_x - 1.28, win_x + win_w + 1.28, win_z - 0.64, win_z + win_h + 1.36, 1.15)),
        (y - 0.65, _oct_ring_xz(win_x - 0.62, win_x + win_w + 0.62, win_z - 0.02, win_z + win_h + 0.72, 0.58)),
        (y + 0.05, _oct_ring_xz(win_x + 0.25, win_x + win_w - 0.25, win_z + 0.25, win_z + win_h - 0.25, 0.12)),
    ]
    bm = bmesh.new()
    v_rings = [[bm.verts.new((px, y_st, pz)) for px, pz in ring] for y_st, ring in stations]
    n_st = len(v_rings)
    n_pt = 8
    for s in range(n_st):
        r0 = v_rings[s]
        r1 = v_rings[(s + 1) % n_st]
        for i in range(n_pt):
            j = (i + 1) % n_pt
            bm.faces.new([r0[i], r0[j], r1[j], r1[i]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    adds.append(object_from_bmesh("LW_oled_frame_loop", bm))

    # 2) Gracefully tapered Art-Deco faceted pediment crown (echoes main stepped-sunburst frame)
    z_c0 = win_z + win_h + 0.85
    z_c1 = win_z + win_h + 2.25
    bm_cr = bmesh.new()
    back_cr = [
        bm_cr.verts.new((win_cx - 4.70, y + 0.75, z_c0)),
        bm_cr.verts.new((win_cx + 4.70, y + 0.75, z_c0)),
        bm_cr.verts.new((win_cx + 3.40, y + 0.75, z_c0 + 0.90)),
        bm_cr.verts.new((win_cx + 1.55, y + 0.75, z_c1)),
        bm_cr.verts.new((win_cx - 1.55, y + 0.75, z_c1)),
        bm_cr.verts.new((win_cx - 3.40, y + 0.75, z_c0 + 0.90)),
    ]
    front_cr = [
        bm_cr.verts.new((win_cx - 4.05, y - 0.78, z_c0 + 0.25)),
        bm_cr.verts.new((win_cx + 4.05, y - 0.78, z_c0 + 0.25)),
        bm_cr.verts.new((win_cx + 2.85, y - 0.78, z_c0 + 0.92)),
        bm_cr.verts.new((win_cx + 1.15, y - 0.78, z_c1 - 0.22)),
        bm_cr.verts.new((win_cx - 1.15, y - 0.78, z_c1 - 0.22)),
        bm_cr.verts.new((win_cx - 2.85, y - 0.78, z_c0 + 0.92)),
    ]
    bm_cr.faces.new(list(reversed(back_cr)))
    bm_cr.faces.new(front_cr)
    for i in range(6):
        j = (i + 1) % 6
        bm_cr.faces.new([back_cr[i], back_cr[j], front_cr[j], front_cr[i]])
    bmesh.ops.recalc_face_normals(bm_cr, faces=bm_cr.faces[:])
    adds.append(object_from_bmesh("LW_oled_crown_pediment", bm_cr))

    # 3 subtle radiating sunburst crest ribs (>= 0.62 mm sturdy, echoing main frame's rays)
    for ri, (dx_bot, dx_top, z_top_add) in enumerate(((-1.95, -2.55, -0.18), (0.0, 0.0, 0.14), (1.95, 2.55, -0.18))):
        bm_r = bmesh.new()
        hw_r = 0.32
        zb_r = z_c0 + 0.32
        zt_r = z_c1 + z_top_add
        rb = [
            bm_r.verts.new((win_cx + dx_bot - hw_r, y + 0.35, zb_r)),
            bm_r.verts.new((win_cx + dx_bot + hw_r, y + 0.35, zb_r)),
            bm_r.verts.new((win_cx + dx_top + hw_r, y + 0.35, zt_r)),
            bm_r.verts.new((win_cx + dx_top - hw_r, y + 0.35, zt_r)),
        ]
        rf = [
            bm_r.verts.new((win_cx + dx_bot - hw_r * 0.80, y - 0.92, zb_r + 0.15)),
            bm_r.verts.new((win_cx + dx_bot + hw_r * 0.80, y - 0.92, zb_r + 0.15)),
            bm_r.verts.new((win_cx + dx_top + hw_r * 0.72, y - 0.92, zt_r - 0.12)),
            bm_r.verts.new((win_cx + dx_top - hw_r * 0.72, y - 0.92, zt_r - 0.12)),
        ]
        bm_r.faces.new(list(reversed(rb)))
        bm_r.faces.new(rf)
        for i in range(4):
            j = (i + 1) % 4
            bm_r.faces.new([rb[i], rb[j], rf[j], rf[i]])
        bmesh.ops.recalc_face_normals(bm_r, faces=bm_r.faces[:])
        adds.append(object_from_bmesh(f"LW_oled_crown_ray_{ri}", bm_r))

    # 3) Tapered corbel bottom sill (45° underside slope in Y-Z and X-Z -> zero supports!)
    z_s_top = win_z - 0.52
    z_s_bot = win_z - 1.66
    bm_s = bmesh.new()
    bs_back = [
        bm_s.verts.new((win_cx - 4.90, y + 0.65, z_s_top)),
        bm_s.verts.new((win_cx + 4.90, y + 0.65, z_s_top)),
        bm_s.verts.new((win_cx + 3.10, y + 0.65, z_s_bot)),
        bm_s.verts.new((win_cx - 3.10, y + 0.65, z_s_bot)),
    ]
    bs_front = [
        bm_s.verts.new((win_cx - 4.25, y - 0.82, z_s_top)),
        bm_s.verts.new((win_cx + 4.25, y - 0.82, z_s_top)),
        bm_s.verts.new((win_cx + 2.60, y - 0.82, z_s_bot + 0.62)),
        bm_s.verts.new((win_cx - 2.60, y - 0.82, z_s_bot + 0.62)),
    ]
    bm_s.faces.new(list(reversed(bs_back)))
    bm_s.faces.new(bs_front)
    for i in range(4):
        j = (i + 1) % 4
        bm_s.faces.new([bs_back[i], bs_back[j], bs_front[j], bs_front[i]])
    bmesh.ops.recalc_face_normals(bm_s, faces=bm_s.faces[:])
    adds.append(object_from_bmesh("LW_oled_sill_corbel", bm_s))

    # 4) Sleek tapered Art-Deco side cheek accents (45° top/bottom tapers, echoes main side handles!)
    for side_tag, sgn, x_in in (("L", -1.0, win_x - 1.15), ("R", 1.0, win_x + win_w + 1.15)):
        bm_ch = bmesh.new()
        x_mid = x_in + sgn * 0.68
        x_tip = x_in + sgn * 1.02
        # 6-point elongated hexagonal cheek in (X, Z), tapered at 45° top and bottom
        back_ch = [
            bm_ch.verts.new((x_in, y + 0.55, win_cz - 3.70)),
            bm_ch.verts.new((x_tip, y + 0.55, win_cz - 2.55)),
            bm_ch.verts.new((x_tip, y + 0.55, win_cz + 2.55)),
            bm_ch.verts.new((x_in, y + 0.55, win_cz + 3.70)),
        ]
        front_ch = [
            bm_ch.verts.new((x_in, y - 0.78, win_cz - 2.85)),
            bm_ch.verts.new((x_mid, y - 0.78, win_cz - 2.05)),
            bm_ch.verts.new((x_mid, y - 0.78, win_cz + 2.05)),
            bm_ch.verts.new((x_in, y - 0.78, win_cz + 2.85)),
        ]
        if sgn < 0:
            back_ch.reverse()
            front_ch.reverse()
        bm_ch.faces.new(list(reversed(back_ch)))
        bm_ch.faces.new(front_ch)
        for i in range(4):
            j = (i + 1) % 4
            bm_ch.faces.new([back_ch[i], back_ch[j], front_ch[j], front_ch[i]])
        bmesh.ops.recalc_face_normals(bm_ch, faces=bm_ch.faces[:])
        adds.append(object_from_bmesh(f"LW_oled_cheek_{side_tag}", bm_ch))


def _add_lw_details(lw: dict, z_base: float, hw, adds: list[bpy.types.Object], cuts: list[bpy.types.Object]) -> None:
    """Add crisp cyber-civic architectural details to LW while keeping OLED PCB & window 100% clear."""
    x, y, w, d, h = float(lw["x"]), float(lw["y"]), float(lw["w"]), float(lw["d"]), float(lw["h"])
    roof_h = 5.5
    body_h = h - roof_h   # 28.5
    lw_spec = BuildingSpec(
        bid="LW", x=x, y=y, w=w, d=d, h=h, z_base=z_base, z_deck_bot=39.3,
        roof="lw", window_style="rect",
    )

    win_w = float(lw["display_w"]) + 0.4
    win_h = float(lw["display_h"]) + 0.4
    win_x = x + (w - win_w) / 2.0
    win_z = min(max(z_base + (h - win_h) / 2.0 - 0.8, z_base + 2.0), z_base + body_h - win_h - 1.0)

    # 1) Mansard dormers with pitched hoods & recessed panes + standing-seam ribs (from roof helper!)
    _add_roof_details(lw_spec, body_h, roof_h, adds, cuts)

    # 2) Chunky civic cornice dentil brackets under LW's grand mansard eave on S, W, N faces
    z_eave = z_base + body_h
    for face in ("S", "N", "W"):
        span = w if face in ("S", "N") else d
        n_d = 11 if span >= 28.0 else 9
        for di in range(n_d):
            ud = 2.4 + di * (span - 4.8) / (n_d - 1)
            # Keep South dentils clear of the sculpted OLED portrait crown
            if face == "S" and (win_x - 2.4 <= x + ud <= win_x + win_w + 2.4):
                continue
            d_obj = _face_box(
                f"LW_dent_{face}_{di}", lw_spec, face,
                ud - 0.42, ud + 0.42, z_eave - 1.25, z_eave - 0.72,
                embed=0.68, proud_from_outer=0.04, bevel=0.07, bevel_segs=1,
            )
            if d_obj:
                adds.append(d_obj)

    # 3) Sleek, sculpted, non-squary Art-Deco portrait frame around LW's front 0.96" OLED window
    _build_lw_oled_frame(y, win_x, win_z, win_w, win_h, adds)

    # 4) Rich European window detailing on ALL LW windows:
    #    - 6 closed South recessed windows (sills, jambs, pedimented hoods / archivolts + keystones, cross mullions)
    for wi, wx_u in enumerate((4.2, w - 4.2)):
        for fl_idx, fl_z in enumerate((z_base + 3.4, z_base + 11.2, z_base + 20.4)):
            _add_lw_window_detail(
                f"LW_wS_{wi}_{fl_idx}", lw_spec, "S", wx_u, fl_z,
                win_w=2.0, win_h=3.2, arched=(fl_idx == 2), closed_recess=True, adds=adds,
            )

    #    - Open backlit West, North, and East windows (sills, jambs, pedimented hoods / archivolts + keystones)
    rear_wall = 2.0
    for face, blocked in (("W", 0.0), ("N", 0.0), ("E", 12.8)):
        span = d if face in ("W", "E") else w
        n_bays = 4 if span >= 28.0 else 3
        avail = span - 4.4
        step = avail / n_bays
        for fl_idx, fl_z in enumerate((z_base + 3.4, z_base + 11.2, z_base + 20.4)):
            if (fl_z - z_base) < blocked:
                continue
            for bi in range(n_bays):
                u_c = 2.2 + (bi + 0.5) * step
                if face in ("W", "E") and (y + u_c) < y + 5.2:
                    continue
                is_arched = (fl_idx == 2)
                _add_lw_window_detail(
                    f"LW_w{face}_{bi}_{fl_idx}", lw_spec, face, u_c, fl_z,
                    win_w=2.0, win_h=3.0, arched=is_arched, closed_recess=False, adds=adds,
                )
                # Re-open W/N/E windows cleanly (preserving arched tops on upper floor!)
                cuts.append(
                    _make_lw_window_cut(
                        f"LW_{face.lower()}win_{bi}_{fl_idx}",
                        face, x, y, w, d, u_c, fl_z, 2.0, 3.0, rear_wall, arched=is_arched,
                    )
                )

    # 5) MANDATORY OLED CLEARANCE RE-CUTS (guarantees lw_vs_oled_pcb == 0.000 mm^3!)
    pcb_slot_w = hw.OLED_PCB_W + 0.5   # 27.5 mm
    pcb_slot_x = x + (w - pcb_slot_w) / 2.0
    pcb_top_rel = (h - hw.OLED_PCB_H) / 2.0 + hw.OLED_PCB_H + 0.4  # 32.4 mm
    cuts.append(make_box_obj("LW_oled_pcb_recut", pcb_slot_x - 0.01, y + 1.54, z_base - 1.50, pcb_slot_x + pcb_slot_w + 0.01, y + 3.76, z_base + pcb_top_rel + 0.01))
    rear_x = x + rear_wall
    rear_w = w - 2.0 * rear_wall
    cuts.append(make_box_obj("LW_oled_rear_recut", rear_x, y + 3.40, z_base - 1.50, rear_x + rear_w, y + d - 2.0, z_base + body_h - 0.5))
    cuts.append(make_box_obj("LW_oled_win_recut", win_x, y - 1.60, win_z, win_x + win_w, y + 2.50, win_z + win_h))


def build_building_group(group_name: str) -> dict:
    """Refine one modular bldg_*.stl block from base_scad/ and atomically export to print/."""
    if group_name == "bldg_monument":
        from .sculpt_monument import build_monument
        return build_monument()

    reset_scene()
    L, hw, all_specs, touch_list = load_layout_context()
    spec_by_id = {b.bid: b for b in all_specs}
    members = BUILDING_GROUPS[group_name]
    lw_data = L.load_west
    lw_z = L.walk_z(lw_data["x"] + lw_data["w"] / 2.0)

    # Compute minimum z_base in this block so we NEVER touch keyed base/dimples/codes below z_base + 0.45!
    z_bases = [lw_z if bid == "LW" else spec_by_id[bid].z_base for bid in members]
    z_protect = min(z_bases) + 0.45

    src_stl = BASE_SCAD_DIR / f"{group_name}.stl"
    obj = import_stl(src_stl, name=group_name)

    # Build edge filter to avoid beveling edges inside LW's OLED slot/cavity or inside arch sockets
    def edge_filter(v0: Vector, v1: Vector) -> bool:
        mid = 0.5 * (v0 + v1)
        if "LW" in members:
            lx, ly, lw_w, lw_d = float(lw_data["x"]), float(lw_data["y"]), float(lw_data["w"]), float(lw_data["d"])
            # Skip interior OLED PCB slot & rear cavity edges
            if (lx + 1.2 < mid.x < lx + lw_w - 1.2) and (ly + 1.2 < mid.y < ly + lw_d - 1.4):
                return False
            # Skip OLED front window edges so aperture stays exact
            win_w = float(lw_data["display_w"]) + 0.4
            win_x = lx + (lw_w - win_w) / 2.0
            if (win_x - 0.3 < mid.x < win_x + win_w + 0.3) and mid.y < ly + 1.6 and mid.z < lw_z + 27.5:
                return False
        for bid in members:
            if bid in ARCH_POCKETS_BY_BID:
                ax0, ay0, az0, ax1, ay1, az1 = ARCH_POCKETS_BY_BID[bid]
                if ax0 - 0.4 <= mid.x <= ax1 + 0.4 and ay0 - 0.4 <= mid.y <= ay1 + 0.4 and az0 - 0.4 <= mid.z <= az1 + 0.4:
                    return False
        if group_name in SHARED_LIGHT_PASSAGES:
            for px0, py0, pz0, px1, py1, pz1 in SHARED_LIGHT_PASSAGES[group_name]:
                if px0 - 0.4 <= mid.x <= px1 + 0.4 and py0 - 0.4 <= mid.y <= py1 + 0.4 and pz0 - 0.4 <= mid.z <= pz1 + 0.4:
                    return False
        return True

    # 1) Selective architectural micro-bevel on sharp exterior edges strictly above z_protect!
    selective_micro_bevel(
        obj,
        z_protect=z_protect,
        offset=0.16,
        segments=2,
        angle_deg=38.0,
        edge_filter=edge_filter,
    )

    # 2) Build procedural sculpted roofs & facade relief for every member in this block
    adds: list[bpy.types.Object] = []
    cuts: list[bpy.types.Object] = []

    for bid in members:
        if bid == "LW":
            _add_lw_details(lw_data, lw_z, hw, adds, cuts)
            continue

        b = spec_by_id[bid]
        touch = _faces_touching(b, touch_list)
        roof_h = _roof_height_for(b)
        body_h = b.h - roof_h
        n_adds, n_cuts = len(adds), len(cuts)

        _add_roof_details(b, body_h, roof_h, adds, cuts)
        _add_facade_details(b, touch, body_h, adds, cuts)

        # Re-open T's north door after the armor-band union. The band sits across
        # the lower door reveal; the arched baseline opening must stay clear.
        if bid == "T" and b.has_awning_side == "N":
            dw, dh, dz = 2.3, 2.9, b.z_base + 0.4
            rect_h = max(dh - dw / 2.0, 0.5)
            cx = b.x + b.w / 2.0
            # Cut through the hollow interior so the armor-band slab cannot plug the doorway.
            y0, y1 = b.y + 1.45, b.y + b.d + 0.45
            cuts.append(make_box_obj("T_north_door_rect", cx - dw / 2.0, y0, dz, cx + dw / 2.0, y1, dz + rect_h))
            cuts.append(make_cyl_obj("T_north_door_arch", cx, dz + rect_h, y0, y1 - y0, dw / 2.0, segs=16, axis="Y"))

        # Re-clear arch pocket if this building hosts an arch tenon socket
        if bid in ARCH_POCKETS_BY_BID:
            ax0, ay0, az0, ax1, ay1, az1 = ARCH_POCKETS_BY_BID[bid]
            cuts.append(make_box_obj(f"{bid}_arch_pocket_recut", ax0, ay0, az0, ax1, ay1, az1))

        if abs(b.rot_deg) > 1e-12:
            _rotate_objs_xy(
                adds[n_adds:] + cuts[n_cuts:],
                b.x + b.w / 2.0,
                b.y + b.d / 2.0,
                b.rot_deg,
            )

    # Re-clear shared-light internal wall passages on touching clusters (e.g. stop-2+W2, stop-4+W4, stop-5+S5, stop-7+E7, N9+E9, P1-P3, P7+P8)
    if group_name in SHARED_LIGHT_PASSAGES:
        for i, (px0, py0, pz0, px1, py1, pz1) in enumerate(SHARED_LIGHT_PASSAGES[group_name]):
            cuts.append(make_box_obj(f"{group_name}_shared_light_passage_{i}", px0, py0, pz0, px1, py1, pz1))

    # 3) MANIFOLD boolean union of all sculpted ornaments, then MANIFOLD difference of cuts (dormer panes, OLED/arch recuts)
    if adds:
        bool_union_collection(obj, adds, solver="MANIFOLD", delete_added=True)
    if cuts:
        bool_diff_collection(obj, cuts, solver="MANIFOLD", delete_cutters=True)

    return export_stl_atomic(obj, f"{group_name}.stl")
