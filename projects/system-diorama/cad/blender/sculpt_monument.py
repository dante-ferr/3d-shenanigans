"""Hero Sculpt 2: 4-column classical fluted pavilion (print/bldg_monument.stl).

Preserves the exact OpenSCAD keyed 1.0 mm base plate, SW keying lug, Option A snap dimples,
mirrored underside 'M' assembly code, and LED #11 upward-collar recess from base_scad/, while
replacing the upper temple with museum-grade Blender-sculpted classical architecture:
- Beveled stepped stylobate podium & refined central courtyard uplight medallion
- 4 fluted classical columns (Attic torus/scotia bases, entasis taper, 12 concave flutes,
  astragal necking, curved echinus, corner Ionic bolster volutes, beveled abacus)
- Stepped beveled architrave, continuous dentil frieze & geison crown cornice
- Crisply stepped tiled/ribbed hipped roof crown with diagonal hip ridge rolls & crest finial
"""

from __future__ import annotations

import math

import bmesh
import bpy
from mathutils import Matrix

from .common import (
    BASE_SCAD_DIR,
    bool_diff_collection,
    bool_op,
    bool_union_collection,
    export_stl_atomic,
    import_stl,
    load_layout_context,
    make_box_obj,
    make_cyl_obj,
    make_lathe_obj,
    make_prism_obj,
    object_from_bmesh,
    reset_scene,
)


def _make_classical_column(idx: int, xc: float, yc: float, col_z0: float, col_r: float, col_h: float) -> list[bpy.types.Object]:
    """Sculpt one classical fluted column with Attic base, entasis, 12 flutes, and Ionic/Doric capital."""
    parts: list[bpy.types.Object] = []

    # 1) Beveled square pedestal plinth (4.15 x 4.15 x 0.90 mm)
    parts.append(
        make_box_obj(
            f"col_plinth_{idx}",
            xc - 2.08, yc - 2.08, col_z0 - 0.15,
            xc + 2.08, yc + 2.08, col_z0 + 0.85,
            bevel=0.16, bevel_segs=2,
        )
    )

    # 2) Lathe profile: Molded Attic Base + Fluted Entasis Shaft + Astragal & Echinus Capital
    z_base_start = col_z0 + 0.78
    z_flute_0 = col_z0 + 1.85
    z_flute_1 = col_z0 + col_h - 2.05
    z_cap_top = col_z0 + col_h - 0.65

    profile: list[tuple[float, float]] = [
        # Attic Base (lower torus -> scotia concave -> upper torus -> fillet)
        (col_r + 0.26, z_base_start),
        (col_r + 0.34, z_base_start + 0.18),
        (col_r + 0.28, z_base_start + 0.34),
        (col_r + 0.10, z_base_start + 0.50),
        (col_r + 0.20, z_base_start + 0.68),
        (col_r + 0.16, z_base_start + 0.82),
        (col_r + 0.03, z_base_start + 0.94),
        (col_r - 0.01, z_flute_0),
    ]

    # Fluted shaft with gentle classical entasis (swell at 1/3 height, graceful taper to necking)
    n_shaft_steps = 12
    for s in range(1, n_shaft_steps + 1):
        t = s / n_shaft_steps
        zz = z_flute_0 + t * (z_flute_1 - z_flute_0)
        # Subtle classical entasis curve
        entasis = 0.045 * math.sin(math.pi * t)
        r_shaft = (col_r - 0.01) * (1.0 - 0.12 * t) + entasis
        profile.append((r_shaft, zz))

    r_neck = profile[-1][0]
    # Capital: astragal ring -> necking -> curved echinus flare (printable >= 45 deg slope!)
    profile.extend([
        (r_neck + 0.12, z_flute_1 + 0.16),
        (r_neck + 0.03, z_flute_1 + 0.30),
        (r_neck + 0.16, z_flute_1 + 0.55),
        (r_neck + 0.36, z_flute_1 + 0.85),
        (r_neck + 0.54, z_flute_1 + 1.15),
        (r_neck + 0.60, z_cap_top),
    ])

    def flute_fn(theta: float, z: float) -> float:
        # 12 crisp classical concave flutes cleanly tapered in/out at shaft ends
        if z <= z_flute_0 + 0.12 or z >= z_flute_1 - 0.12:
            return 0.0
        # Smoothly ramp flute depth over 0.45 mm at top and bottom (rounded flute terminations!)
        fade_bot = min(1.0, (z - (z_flute_0 + 0.12)) / 0.42)
        fade_top = min(1.0, ((z_flute_1 - 0.12) - z) / 0.42)
        fade = math.sin(0.5 * math.pi * min(fade_bot, fade_top))
        # Concave flute channel with narrow crisp arris fillet between flutes
        wave = max(0.0, math.cos(12.0 * theta))
        return -0.17 * fade * (wave ** 1.35)

    parts.append(make_lathe_obj(f"col_shaft_{idx}", xc, yc, profile, segs=60, flute_fn=flute_fn))

    # 3) Ionic bolster volute cushions tucked cleanly under the abacus (along Y axis -> crisp on front & back!)
    vol_z = col_z0 + col_h - 1.05
    rot_y = Matrix.Rotation(math.pi / 2.0, 4, "X")
    for vx_sign in (-1.0, 1.0):
        vol_prof = [
            (0.46, -1.95),
            (0.54, -1.78),
            (0.44, -1.40),
            (0.42, 1.40),
            (0.54, 1.78),
            (0.46, 1.95),
        ]
        vol = make_lathe_obj(f"col_volute_{idx}_{vx_sign:+.0f}", 0.0, 0.0, vol_prof, segs=20)
        vol.data.transform(Matrix.Translation((xc + vx_sign * 1.56, yc, vol_z)) @ rot_y)
        parts.append(vol)

    # 4) Beveled square abacus slab (4.35 x 4.35 x 0.78 mm)
    parts.append(
        make_box_obj(
            f"col_abacus_{idx}",
            xc - 2.18, yc - 2.18, col_z0 + col_h - 0.72,
            xc + 2.18, yc + 2.18, col_z0 + col_h + 0.08,
            bevel=0.16, bevel_segs=2,
        )
    )
    return parts


def _make_tiled_hipped_roof(cx: float, cy: float, rw: float, rd: float, z0: float, z_top: float) -> list[bpy.types.Object]:
    """Build a crisply stepped terracotta-tiled hipped roof crown with hip ridge rolls & finial."""
    parts: list[bpy.types.Object] = []
    rh = z_top - z0
    ins = 2.65
    top_w = rw - 2.0 * ins
    top_d = rd - 2.0 * ins

    # Main solid hipped core (starts cleanly at z0 so 100% of slope faces sit above preview_colors split!)
    core_verts = [
        (cx - rw / 2.0 + 0.14, cy - rd / 2.0 + 0.14, z0 - 0.04),
        (cx + rw / 2.0 - 0.14, cy - rd / 2.0 + 0.14, z0 - 0.04),
        (cx + rw / 2.0 - 0.14, cy + rd / 2.0 - 0.14, z0 - 0.04),
        (cx - rw / 2.0 + 0.14, cy + rd / 2.0 - 0.14, z0 - 0.04),
        (cx - top_w / 2.0, cy - top_d / 2.0, z_top - 0.25),
        (cx + top_w / 2.0, cy - top_d / 2.0, z_top - 0.25),
        (cx + top_w / 2.0, cy + top_d / 2.0, z_top - 0.25),
        (cx - top_w / 2.0, cy + top_d / 2.0, z_top - 0.25),
    ]
    core_faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    parts.append(make_prism_obj("mon_roof_core", core_verts, core_faces, bevel=0.10, bevel_segs=2))

    # 4 crisp stepped shingle/tile courses wrapping around all 4 sloped faces (all strictly above z0!)
    n_courses = 4
    h_span = (z_top - 0.28) - (z0 + 0.06)
    for k in range(n_courses):
        t0 = k / n_courses
        t1 = (k + 0.88) / n_courses
        za = (z0 + 0.06) + t0 * h_span
        zb = (z0 + 0.06) + t1 * h_span
        hw_a = rw / 2.0 - t0 * ins + 0.05
        hd_a = rd / 2.0 - t0 * ins + 0.05
        hw_b = rw / 2.0 - t1 * ins - 0.05
        hd_b = rd / 2.0 - t1 * ins - 0.05
        cv = [
            (cx - hw_a, cy - hd_a, za),
            (cx + hw_a, cy - hd_a, za),
            (cx + hw_a, cy + hd_a, za),
            (cx - hw_a, cy + hd_a, za),
            (cx - hw_b, cy - hd_b, zb),
            (cx + hw_b, cy - hd_b, zb),
            (cx + hw_b, cy + hd_b, zb),
            (cx - hw_b, cy + hd_b, zb),
        ]
        parts.append(make_prism_obj(f"mon_tile_course_{k}", cv, core_faces, bevel=0.06, bevel_segs=1))

    # Crisp standing-seam ribs radiating down the front/back and side roof slopes (0.4 mm printable!)
    n_ribs_x = 11
    for i in range(n_ribs_x):
        u = -0.44 + 0.88 * i / (n_ribs_x - 1)
        x_bot = cx + u * (rw - 2.4)
        x_top_r = cx + u * (top_w - 0.6)
        for sy_sign in (-1.0, 1.0):
            yb = cy + sy_sign * (rd / 2.0 - 0.08)
            yt = cy + sy_sign * (top_d / 2.0 + 0.05)
            bm = bmesh.new()
            r_half = 0.22
            p0 = (x_bot, yb, z0 + 0.14)
            p1 = (x_top_r, yt, z_top - 0.25)
            v0 = bm.verts.new((p0[0] - r_half, p0[1], p0[2] - 0.10))
            v1 = bm.verts.new((p0[0] + r_half, p0[1], p0[2] - 0.10))
            v2 = bm.verts.new((p0[0] + r_half * 0.6, p0[1] + sy_sign * 0.22, p0[2] + 0.20))
            v3 = bm.verts.new((p0[0] - r_half * 0.6, p0[1] + sy_sign * 0.22, p0[2] + 0.20))
            v4 = bm.verts.new((p1[0] - r_half, p1[1], p1[2] - 0.10))
            v5 = bm.verts.new((p1[0] + r_half, p1[1], p1[2] - 0.10))
            v6 = bm.verts.new((p1[0] + r_half * 0.6, p1[1] + sy_sign * 0.18, p1[2] + 0.18))
            v7 = bm.verts.new((p1[0] - r_half * 0.6, p1[1] + sy_sign * 0.18, p1[2] + 0.18))
            for f in [(v0, v3, v2, v1), (v4, v5, v6, v7), (v0, v1, v5, v4), (v1, v2, v6, v5), (v2, v3, v7, v6), (v3, v0, v4, v7)]:
                bm.faces.new(f)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            parts.append(object_from_bmesh(f"mon_rib_fb_{i}_{sy_sign:+.0f}", bm))

    n_ribs_y = 6
    for i in range(n_ribs_y):
        u = -0.40 + 0.80 * i / (n_ribs_y - 1)
        y_bot = cy + u * (rd - 2.4)
        y_top_r = cy + u * (top_d - 0.6)
        for sx_sign in (-1.0, 1.0):
            xb = cx + sx_sign * (rw / 2.0 - 0.08)
            xt = cx + sx_sign * (top_w / 2.0 + 0.05)
            bm = bmesh.new()
            r_half = 0.22
            p0 = (xb, y_bot, z0 + 0.14)
            p1 = (xt, y_top_r, z_top - 0.25)
            v0 = bm.verts.new((p0[0], p0[1] - r_half, p0[2] - 0.10))
            v1 = bm.verts.new((p0[0], p0[1] + r_half, p0[2] - 0.10))
            v2 = bm.verts.new((p0[0] + sx_sign * 0.22, p0[1] + r_half * 0.6, p0[2] + 0.20))
            v3 = bm.verts.new((p0[0] + sx_sign * 0.22, p0[1] - r_half * 0.6, p0[2] + 0.20))
            v4 = bm.verts.new((p1[0], p1[1] - r_half, p1[2] - 0.10))
            v5 = bm.verts.new((p1[0], p1[1] + r_half, p1[2] - 0.10))
            v6 = bm.verts.new((p1[0] + sx_sign * 0.18, p1[1] + r_half * 0.6, p1[2] + 0.18))
            v7 = bm.verts.new((p1[0] + sx_sign * 0.18, p1[1] - r_half * 0.6, p1[2] + 0.18))
            for f in [(v0, v3, v2, v1), (v4, v5, v6, v7), (v0, v1, v5, v4), (v1, v2, v6, v5), (v2, v3, v7, v6), (v3, v0, v4, v7)]:
                bm.faces.new(f)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            parts.append(object_from_bmesh(f"mon_rib_lr_{i}_{sx_sign:+.0f}", bm))

    # 4 diagonal corner hip ridge rolls framing the 4 terracotta roof hips
    for sx_sign in (-1.0, 1.0):
        for sy_sign in (-1.0, 1.0):
            p0 = (cx + sx_sign * (rw / 2.0 - 0.14), cy + sy_sign * (rd / 2.0 - 0.14), z0 + 0.12)
            p1 = (cx + sx_sign * (top_w / 2.0 + 0.04), cy + sy_sign * (top_d / 2.0 + 0.04), z_top - 0.22)
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            hlen = math.hypot(dx, dy)
            tx, ty = -dy / hlen, dx / hlen
            rhw = 0.28
            ox, oy, oz = sx_sign * 0.14, sy_sign * 0.14, 0.22
            bm = bmesh.new()
            v0 = bm.verts.new((p0[0] - tx * rhw - ox * 0.4, p0[1] - ty * rhw - oy * 0.4, p0[2] - 0.10))
            v1 = bm.verts.new((p0[0] + tx * rhw - ox * 0.4, p0[1] + ty * rhw - oy * 0.4, p0[2] - 0.10))
            v2 = bm.verts.new((p0[0] + tx * rhw * 0.65 + ox, p0[1] + ty * rhw * 0.65 + oy, p0[2] + oz))
            v3 = bm.verts.new((p0[0] - tx * rhw * 0.65 + ox, p0[1] - ty * rhw * 0.65 + oy, p0[2] + oz))
            v4 = bm.verts.new((p1[0] - tx * rhw - ox * 0.4, p1[1] - ty * rhw - oy * 0.4, p1[2] - 0.10))
            v5 = bm.verts.new((p1[0] + tx * rhw - ox * 0.4, p1[1] + ty * rhw - oy * 0.4, p1[2] - 0.10))
            v6 = bm.verts.new((p1[0] + tx * rhw * 0.65 + ox, p1[1] + ty * rhw * 0.65 + oy, p1[2] + oz))
            v7 = bm.verts.new((p1[0] - tx * rhw * 0.65 + ox, p1[1] - ty * rhw * 0.65 + oy, p1[2] + oz))
            for f in [(v0, v3, v2, v1), (v4, v5, v6, v7), (v0, v1, v5, v4), (v1, v2, v6, v5), (v2, v3, v7, v6), (v3, v0, v4, v7)]:
                bm.faces.new(f)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            parts.append(object_from_bmesh(f"mon_hip_ridge_{sx_sign:+.0f}_{sy_sign:+.0f}", bm))

    # Molded top crown rim + stepped coffered classical lantern deck (strictly <= z_top = 60.10!)
    parts.append(
        make_box_obj(
            "mon_roof_crest",
            cx - top_w / 2.0 - 0.18, cy - top_d / 2.0 - 0.18, z_top - 0.44,
            cx + top_w / 2.0 + 0.18, cy + top_d / 2.0 + 0.18, z_top - 0.14,
            bevel=0.12, bevel_segs=2,
        )
    )
    lantern_w = top_w - 2.70
    lantern_d = top_d - 2.30
    lantern_cap = make_box_obj(
        "mon_roof_lantern_cap",
        cx - lantern_w / 2.0, cy - lantern_d / 2.0, z_top - 0.56,
        cx + lantern_w / 2.0, cy + lantern_d / 2.0, z_top,
        bevel=0.12, bevel_segs=2,
    )
    # Carve a crisp 4 x 2 classical coffered skylight grid into the lantern deck (0.40 mm deep)
    nx_c, ny_c = 4, 2
    rib_c = 0.62
    mar_c = 0.72
    iw_c = lantern_w - 2.0 * mar_c
    id_c = lantern_d - 2.0 * mar_c
    cw_c = (iw_c - (nx_c - 1) * rib_c) / nx_c
    cd_c = (id_c - (ny_c - 1) * rib_c) / ny_c
    coffer_cuts: list[bpy.types.Object] = []
    for i in range(nx_c):
        for j in range(ny_c):
            x_c0 = (cx - lantern_w / 2.0 + mar_c) + i * (cw_c + rib_c)
            y_c0 = (cy - lantern_d / 2.0 + mar_c) + j * (cd_c + rib_c)
            coffer_cuts.append(
                make_box_obj(
                    f"mon_coffer_{i}_{j}",
                    x_c0, y_c0, z_top - 0.40,
                    x_c0 + cw_c, y_c0 + cd_c, z_top + 0.15,
                    bevel=0.05, bevel_segs=1,
                )
            )
    bool_diff_collection(lantern_cap, coffer_cuts, solver="MANIFOLD", delete_cutters=True)
    parts.append(lantern_cap)
    return parts


def build_monument() -> dict:
    reset_scene()
    L, _hw, _specs, _touch = load_layout_context()
    m = L.monument
    pose = L.monument_pose
    cx, cy = float(m["cx"]), float(m["cy"])
    court_z = float(pose["court_z"])          # 40.70
    pw, pd = float(m["platform_w"]), float(m["platform_d"])
    col_r, col_h = float(m["column_r"]), float(m["column_h"])
    sx, sy = float(m["span_x"]), float(m["span_y"])
    rw, rd = float(pose["roof_w"]), float(pose["roof_d"])
    rz, rh = float(pose["roof_z"]), float(m["roof_h"])
    z_top = rz + rh                           # 60.10

    # 1) Preserve 100% untouched OpenSCAD keyed base plate, SW lug, Option A snap dimples,
    #    underside 'M' assembly code, and Ø 8.10 mm LED #11 upward collar clearance recess!
    base = import_stl(BASE_SCAD_DIR / "bldg_monument.stl", name="monument_base")
    clip_base = make_box_obj(
        "clip_mon_base",
        cx - pw / 2.0 - 2.0, cy - pd / 2.0 - 2.0, court_z - 2.0,
        cx + pw / 2.0 + 2.0, cy + pd / 2.0 + 2.0, court_z + 0.62,
    )
    bool_op(base, clip_base, operation="INTERSECT", solver="MANIFOLD", delete_cutter=True)

    # 2) Build sculpted upper podium step + central classical uplight medallion
    podium_upper = make_box_obj(
        "podium_step_2",
        cx - pw / 2.0 + 0.95, cy - pd / 2.0 + 0.95, court_z + 0.45,
        cx + pw / 2.0 - 0.95, cy + pd / 2.0 - 0.95, court_z + 1.24,
        bevel=0.18, bevel_segs=2,
    )
    # Beveled outer collar ring of the recessed central courtyard medallion
    med_prof = [
        (3.65, court_z + 1.05),
        (3.55, court_z + 1.38),
        (3.22, court_z + 1.62),
        (2.85, court_z + 1.64),
        (2.75, court_z + 1.48),
        (2.75, court_z + 1.05),
    ]
    med_ring = make_lathe_obj("medallion_ring", cx, cy, med_prof, segs=40)
    bool_op(podium_upper, med_ring, operation="UNION", solver="MANIFOLD", delete_cutter=True)

    # Subtract exact LED #11 collar clearance (r=4.05 up to court_z+0.55=41.25) & Ø4.8 mm uplight aperture
    podium_cuts = [
        make_cyl_obj("led11_collar_clr", cx, cy, court_z + 0.25, 0.40, 4.08, segs=36),
        make_cyl_obj("uplight_aperture", cx, cy, court_z + 0.40, 1.80, 2.42, segs=36),
    ]
    bool_diff_collection(podium_upper, podium_cuts, solver="MANIFOLD", delete_cutters=True)

    # Sculpted chamfered compass-cross & domed center ring sitting cleanly above the LED #11 collar (z >= 41.55!)
    med_cross = [
        make_box_obj("med_bar_x", cx - 2.65, cy - 0.38, court_z + 0.88, cx + 2.65, cy + 0.38, court_z + 1.42, bevel=0.10, bevel_segs=2),
        make_box_obj("med_bar_y", cx - 0.38, cy - 2.65, court_z + 0.88, cx + 0.38, cy + 2.65, court_z + 1.42, bevel=0.10, bevel_segs=2),
        make_cyl_obj("med_hub", cx, cy, court_z + 0.88, 0.64, 1.02, 0.86, segs=24, cap_bevel=0.12),
    ]
    bool_union_collection(podium_upper, med_cross, solver="MANIFOLD", delete_added=True)

    # 3) All 4 fluted classical columns + stepped beveled entablature + front clock + ribbed hipped roof
    upper_parts: list[bpy.types.Object] = [podium_upper]
    col_z0 = court_z + 1.20
    c_idx = 0
    for dx in (-sx / 2.0, sx / 2.0):
        for dy in (-sy / 2.0, sy / 2.0):
            upper_parts.extend(_make_classical_column(c_idx, cx + dx, cy + dy, col_z0, col_r, col_h))
            c_idx += 1

    # Stepped beveled architrave, frieze, dentil band, and geison crown cornice (ending at rz+2.10 = 58.00!)
    upper_parts.append(
        make_box_obj(
            "entab_architrave",
            cx - rw / 2.0 + 0.65, cy - rd / 2.0 + 0.65, rz - 0.05,
            cx + rw / 2.0 - 0.65, cy + rd / 2.0 - 0.65, rz + 0.68,
            bevel=0.14, bevel_segs=2,
        )
    )
    upper_parts.append(
        make_box_obj(
            "entab_taenia",
            cx - rw / 2.0 + 0.42, cy - rd / 2.0 + 0.42, rz + 0.56,
            cx + rw / 2.0 - 0.42, cy + rd / 2.0 - 0.42, rz + 1.38,
            bevel=0.14, bevel_segs=2,
        )
    )
    # Chunky classical dentil blocks tucked under the projecting cornice on all 4 sides (zero supports!)
    dentil_z0, dentil_z1 = rz + 1.08, rz + 1.48
    n_dent_x = 13
    for i in range(n_dent_x):
        dx_d = cx - (rw / 2.0 - 1.1) + i * (rw - 2.2) / (n_dent_x - 1)
        upper_parts.append(make_box_obj(f"dent_s_{i}", dx_d - 0.36, cy - rd / 2.0 + 0.08, dentil_z0, dx_d + 0.36, cy - rd / 2.0 + 0.50, dentil_z1, bevel=0.06, bevel_segs=1))
        upper_parts.append(make_box_obj(f"dent_n_{i}", dx_d - 0.36, cy + rd / 2.0 - 0.50, dentil_z0, dx_d + 0.36, cy + rd / 2.0 - 0.08, dentil_z1, bevel=0.06, bevel_segs=1))
    n_dent_y = 8
    for i in range(n_dent_y):
        dy_d = cy - (rd / 2.0 - 1.3) + i * (rd - 2.6) / (n_dent_y - 1)
        upper_parts.append(make_box_obj(f"dent_w_{i}", cx - rw / 2.0 + 0.08, dy_d - 0.36, dentil_z0, cx - rw / 2.0 + 0.50, dy_d + 0.36, dentil_z1, bevel=0.06, bevel_segs=1))
        upper_parts.append(make_box_obj(f"dent_e_{i}", cx + rw / 2.0 - 0.50, dy_d - 0.36, dentil_z0, cx + rw / 2.0 - 0.08, dy_d + 0.36, dentil_z1, bevel=0.06, bevel_segs=1))

    # Projecting crown cornice (strictly rz + 1.32 .. rz + 2.12 = 58.02 -> crisp stone/roof color split!)
    upper_parts.append(
        make_box_obj(
            "entab_cornice",
            cx - rw / 2.0, cy - rd / 2.0, rz + 1.32,
            cx + rw / 2.0, cy + rd / 2.0, rz + 2.12,
            bevel=0.18, bevel_segs=2,
        )
    )

    # Crisply stepped tiled/ribbed hipped roof crown (z = rz + 2.14 .. z_top = 60.10 -> 100% terracotta!)
    upper_parts.extend(_make_tiled_hipped_roof(cx, cy, rw, rd, rz + 2.14, z_top))

    # MANIFOLD-union everything onto the untouched OpenSCAD base!
    bool_union_collection(base, upper_parts, solver="MANIFOLD", delete_added=True)
    return export_stl_atomic(base, "bldg_monument.stl")
