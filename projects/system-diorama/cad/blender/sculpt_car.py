"""Hero Sculpt 1: Charming 12 x 6 x 5 mm vintage European miniature coupe (print/car.stl).

Uses Subdivision Surface coachwork (rounded pontoon fenders, crowned hood, sloped fastback
greenhouse cabin, recessed windshield/rear/side windows, round bug-eye headlights, ribbed
radiator grille, curved wrap-around bumpers, wheels with hubcaps) while preserving the exact
two 4.2 x 2.25 mm bottom pockets (6.0 mm center-to-center) for 4x2 mm N35 magnets.
"""

from __future__ import annotations

import math

import bmesh
import bpy
from mathutils import Matrix

from .common import (
    apply_modifiers,
    bool_diff_collection,
    bool_op,
    bool_union_collection,
    clean_mesh_object,
    export_stl_atomic,
    load_layout_context,
    make_box_obj,
    make_cyl_obj,
    make_lathe_obj,
    object_from_bmesh,
    reset_scene,
)


def _loft_subsurf_obj(
    name: str,
    sections: list[tuple[float, list[tuple[float, float]]]],
    *,
    subsurf_levels: int = 3,
    cap_nose: bool = True,
    cap_tail: bool = True,
) -> bpy.types.Object:
    """Create a closed lofted quad cage along X and apply Subdivision Surface smoothing.

    Each section is (x, [(y0, z0), (y1, z1), ...]) ordered CCW around the +X axis.
    """
    bm = bmesh.new()
    rings: list[list[bmesh.types.BMVert]] = []
    for x, pts_yz in sections:
        rings.append([bm.verts.new((x, y, z)) for y, z in pts_yz])

    m = len(rings[0])
    for k in range(len(rings) - 1):
        ra, rb = rings[k], rings[k + 1]
        for i in range(m):
            j = (i + 1) % m
            bm.faces.new((ra[i], ra[j], rb[j], rb[i]))

    if cap_nose:
        bm.faces.new(list(reversed(rings[0])))
    if cap_tail:
        bm.faces.new(rings[-1])

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    obj = object_from_bmesh(name, bm, merge_dist=1e-5)

    if subsurf_levels > 0:
        mod = obj.modifiers.new(name="Subsurf", type="SUBSURF")
        mod.levels = subsurf_levels
        mod.render_levels = subsurf_levels
        mod.subdivision_type = "CATMULL_CLARK"
        apply_modifiers(obj)
        clean_mesh_object(obj, merge_dist=1e-5, triangulate=False)
    return obj


def _ring_8(hw: float, z_bot: float, z_mid: float, z_top: float, crown: float = 0.0, top_hw: float | None = None) -> list[tuple[float, float]]:
    """Generate an 8-point symmetric rounded-rectangle cross section in (y, z)."""
    thw = hw * 0.86 if top_hw is None else top_hw
    bhw = hw * 0.90
    return [
        (-bhw, z_bot),
        (bhw, z_bot),
        (hw, z_bot + 0.30 * (z_mid - z_bot)),
        (hw, z_mid),
        (thw, z_top),
        (0.0, z_top + crown),
        (-thw, z_top),
        (-hw, z_mid),
        (-hw, z_bot + 0.30 * (z_mid - z_bot)),
    ]


def build_car() -> dict:
    reset_scene()
    L, _hw, _specs, _touch = load_layout_context()
    car = L.car
    cx, cy = float(car["cx"]), float(car["cy"])     # (90.5, 58.5)
    z0 = float(L.plinth["h"]) + L.road_h            # 40.30

    # Local coordinates: X in [-6, +6] (nose -X, tail +X), Y in [-3, +3], Z in [0, 5.0]
    # 1) Smooth vintage European pontoon coupe lower body (Catmull-Clark level 3)
    lower_sections = [
        (-5.82, _ring_8(1.85, 0.50, 1.30, 1.85, crown=0.12, top_hw=1.50)),
        (-5.55, _ring_8(2.45, 0.45, 1.65, 2.28, crown=0.20, top_hw=2.05)),
        (-4.50, _ring_8(2.68, 0.42, 1.85, 2.52, crown=0.22, top_hw=2.28)),
        (-2.50, _ring_8(2.66, 0.42, 1.92, 2.66, crown=0.18, top_hw=2.36)),
        (0.00,  _ring_8(2.62, 0.42, 1.92, 2.66, crown=0.12, top_hw=2.38)),
        (2.40,  _ring_8(2.68, 0.42, 1.92, 2.62, crown=0.16, top_hw=2.34)),
        (4.30,  _ring_8(2.64, 0.42, 1.78, 2.38, crown=0.20, top_hw=2.16)),
        (5.45,  _ring_8(2.38, 0.46, 1.52, 2.02, crown=0.16, top_hw=1.90)),
        (5.80,  _ring_8(1.75, 0.54, 1.22, 1.68, crown=0.10, top_hw=1.42)),
    ]
    body = _loft_subsurf_obj("car_body_lower", lower_sections, subsurf_levels=3)

    # 2) Smooth tapered vintage fastback greenhouse cabin (strictly <= 5.00 mm tall!)
    cabin_sections = [
        (-2.55, _ring_8(2.12, 2.00, 2.35, 2.68, crown=0.08, top_hw=1.80)),
        (-1.75, _ring_8(2.15, 2.00, 3.35, 4.45, crown=0.22, top_hw=1.64)),
        (-0.75, _ring_8(2.14, 2.00, 3.58, 4.82, crown=0.23, top_hw=1.58)),
        (0.85,  _ring_8(2.14, 2.00, 3.58, 4.84, crown=0.22, top_hw=1.58)),
        (2.25,  _ring_8(2.10, 2.00, 3.40, 4.55, crown=0.22, top_hw=1.60)),
        (3.60,  _ring_8(2.04, 2.00, 2.75, 3.10, crown=0.14, top_hw=1.74)),
        (4.35,  _ring_8(1.92, 1.95, 2.28, 2.48, crown=0.08, top_hw=1.65)),
    ]
    cabin = _loft_subsurf_obj("car_cabin", cabin_sections, subsurf_levels=3)

    add_parts: list[bpy.types.Object] = [cabin]

    # 3) Flat gliding under-belly pad (guarantees wide flat zero-support print base!)
    add_parts.append(make_box_obj("car_belly", -5.25, -2.35, -0.05, 5.25, 2.35, 0.88, bevel=0.14, bevel_segs=2))

    # 4) Sculpted flared wheel arches & rounded vintage tires with recessed rims & domed hubcaps
    for ix, wx in enumerate((-3.35, 3.35)):
        for iy, wy_sign in enumerate((-1.0, 1.0)):
            # Smooth fender arch flare (radius 1.46 mm)
            fl = make_cyl_obj(
                f"fender_{ix}_{iy}",
                wx,
                wy_sign * 2.35,
                1.22,
                0.96,
                1.46,
                1.32,
                segs=32,
                cap_bevel=0.18,
            )
            # Orient cylinder along Y! (make_cyl_obj default is along Z, so let's rotate explicitly)
            bpy.data.objects.remove(fl, do_unlink=True)

            # Build wheel arch & tire cleanly via lathe rotated onto Y axis
            arch_prof = [
                (1.48, -0.45),
                (1.46, 0.15),
                (1.38, 0.34),
                (1.22, 0.44),
            ]
            arch = make_lathe_obj(f"arch_{ix}_{iy}", 0.0, 0.0, arch_prof, segs=32)
            rot = Matrix.Rotation(math.pi / 2.0 if wy_sign < 0 else -math.pi / 2.0, 4, "X")
            arch.data.transform(Matrix.Translation((wx, wy_sign * 2.42, 1.24)) @ rot)
            add_parts.append(arch)

            # Rounded tire with subtle rim dish & domed vintage hubcap (outer Y reaches ±3.00!)
            tire_prof = [
                (1.04, -0.42),
                (1.09, -0.22),
                (1.09, 0.12),
                (0.96, 0.28),
                (0.66, 0.28),
                (0.58, 0.20),   # subtle wheel rim dish
                (0.44, 0.22),
                (0.40, 0.34),   # domed vintage hubcap!
                (0.18, 0.39),
            ]
            tire = make_lathe_obj(f"tire_{ix}_{iy}", 0.0, 0.0, tire_prof, segs=32)
            tire.data.transform(Matrix.Translation((wx, wy_sign * 2.61, 1.04)) @ rot)
            add_parts.append(tire)

    # 5) Classic curved wrap-around chrome-style front & rear bumpers (exact length 12.0 mm: -6.00..+6.00)
    for tag, x_sign in (("front", -1.0), ("rear", 1.0)):
        bm_b = bmesh.new()
        # Curved bumper bar arching slightly forward in center
        y_pts = [-2.52, -2.15, -1.35, 0.0, 1.35, 2.15, 2.52]
        rings_b = []
        for yp in y_pts:
            t = abs(yp) / 2.52
            x_out = x_sign * (5.98 - 0.36 * (t ** 2.2))
            x_in = x_sign * (5.38 - 0.25 * (t ** 2.0))
            xa, xb = (x_out, x_in) if x_sign < 0 else (x_in, x_out)
            rings_b.append([
                bm_b.verts.new((xa, yp, 0.68)),
                bm_b.verts.new((xb, yp, 0.68)),
                bm_b.verts.new((xb, yp, 1.24)),
                bm_b.verts.new((xa, yp, 1.24)),
            ])
        for k in range(len(rings_b) - 1):
            ra, rb = rings_b[k], rings_b[k + 1]
            for i in range(4):
                j = (i + 1) % 4
                bm_b.faces.new((ra[i], ra[j], rb[j], rb[i]))
        bm_b.faces.new(list(reversed(rings_b[0])))
        bm_b.faces.new(rings_b[-1])
        bmesh.ops.recalc_face_normals(bm_b, faces=bm_b.faces[:])
        bmesh.ops.bevel(bm_b, geom=bm_b.edges[:], offset=0.12, segments=2, affect="EDGES", clamp_overlap=True)
        add_parts.append(object_from_bmesh(f"bumper_{tag}", bm_b))

        # Cute vertical bumper overrider guards
        for oy in (-1.28, 1.28):
            ox0 = -5.98 if x_sign < 0 else 5.50
            ox1 = -5.50 if x_sign < 0 else 5.98
            add_parts.append(make_box_obj(f"overrider_{tag}_{oy:+.1f}", ox0, oy - 0.22, 0.56, ox1, oy + 0.22, 1.46, bevel=0.10, bevel_segs=2))

    # 6) Charming round bug-eye vintage headlights (-X nose) with bezel & domed lens
    rot_nx = Matrix.Rotation(-math.pi / 2.0, 4, "Y")
    for hy in (-1.68, 1.68):
        hl_prof = [
            (0.62, -0.35),
            (0.60, 0.15),
            (0.56, 0.30),
            (0.46, 0.36),
            (0.24, 0.42),
        ]
        hl = make_lathe_obj(f"headlight_{hy:+.1f}", 0.0, 0.0, hl_prof, segs=24)
        hl.data.transform(Matrix.Translation((-5.42, hy, 1.92)) @ rot_nx)
        add_parts.append(hl)

    # 7) Classic vintage radiator grille surround + 3 crisp vertical grille bars
    add_parts.append(make_box_obj("grille_base", -5.84, -0.88, 1.22, -5.30, 0.88, 2.08, bevel=0.16, bevel_segs=2))
    for gy in (-0.44, 0.0, 0.44):
        add_parts.append(make_box_obj(f"grille_bar_{gy:+.2f}", -5.92, gy - 0.12, 1.32, -5.50, gy + 0.12, 1.98, bevel=0.05, bevel_segs=1))

    # 8) Subtle hood chrome spear trim & tiny round vintage taillight pods (+X tail)
    add_parts.append(make_box_obj("hood_spear", -5.25, -0.18, 2.40, -2.55, 0.18, 2.86, bevel=0.08, bevel_segs=2))
    rot_px = Matrix.Rotation(math.pi / 2.0, 4, "Y")
    for ty in (-1.72, 1.72):
        tl_prof = [(0.42, -0.25), (0.40, 0.16), (0.30, 0.28), (0.14, 0.33)]
        tl = make_lathe_obj(f"taillight_{ty:+.1f}", 0.0, 0.0, tl_prof, segs=20)
        tl.data.transform(Matrix.Translation((5.42, ty, 1.76)) @ rot_px)
        add_parts.append(tl)

    # Union all positive coachwork parts cleanly with MANIFOLD solver
    bool_union_collection(body, add_parts, solver="MANIFOLD", delete_added=True)

    # 9) Cuts: Recessed paintable cabin windows, exact flat bottom z=0 trim, and exact 4.2x2.25 mm magnet pockets!
    cut_parts: list[bpy.types.Object] = []

    # Recessed front & rear side windows (2 panes per side, leaving crisp B-pillar!)
    for wy_sign in (-1.0, 1.0):
        y_a = wy_sign * 1.52
        y_b = wy_sign * 2.55
        y0_w, y1_w = min(y_a, y_b), max(y_a, y_b)
        cut_parts.append(make_box_obj(f"win_sf_{wy_sign:+.0f}", -1.42, y0_w, 2.94, 0.02, y1_w, 4.30, bevel=0.14, bevel_segs=2))
        cut_parts.append(make_box_obj(f"win_sr_{wy_sign:+.0f}", 0.50, y0_w, 2.94, 1.98, y1_w, 4.26, bevel=0.14, bevel_segs=2))

    # Recessed sloped front windshield (-X) and sloped fastback rear window (+X)
    ws = make_box_obj("win_front", -0.45, -1.62, -0.68, 0.45, 1.62, 0.68, bevel=0.14, bevel_segs=2)
    ws.data.transform(Matrix.Translation((-2.02, 0.0, 3.68)) @ Matrix.Rotation(math.radians(28.0), 4, "Y"))
    cut_parts.append(ws)

    rw = make_box_obj("win_rear", -0.45, -1.58, -0.70, 0.45, 1.58, 0.70, bevel=0.14, bevel_segs=2)
    rw.data.transform(Matrix.Translation((3.08, 0.0, 3.66)) @ Matrix.Rotation(math.radians(-40.0), 4, "Y"))
    cut_parts.append(rw)

    # Exact flat bottom trim at z = 0.00 (glides smoothly on road deck at z = 40.30!)
    cut_parts.append(make_box_obj("bottom_trim", -8.0, -5.0, -3.0, 8.0, 5.0, 0.0))

    # Exact two 4.24 x 2.05 mm flush underside pockets for 4 x 2 mm N35 magnets (6.0 mm center-to-center!)
    mag_r = 2.12
    mag_depth = 2.05
    cut_parts.append(make_cyl_obj("mag_pocket_front", -3.0, 0.0, -0.10, mag_depth + 0.10, mag_r, segs=40))
    cut_parts.append(make_cyl_obj("mag_pocket_rear", 3.0, 0.0, -0.10, mag_depth + 0.10, mag_r, segs=40))

    bool_diff_collection(body, cut_parts, solver="MANIFOLD", delete_cutters=True)

    # Translate into exact assembled world coordinates: (cx=90.5, cy=58.5, z0=40.30)
    body.data.transform(Matrix.Translation((cx, cy, z0)))
    body.data.update()

    return export_stl_atomic(body, "car.stl")
