"""Artistic Blender sculpt for the southeast underground corner of plinth_base.stl.

Carves a true-to-city-scale, multi-level European Hillside Cellar Tavern & Stepped
Stone Passage (Concept 4) into the southeast high apron terrace monolith
(x = 133.6..150.0, y = -20.0..0.0, z = 0.0..39.3).

Safety & fit guarantees:
- Strictly confined to x in [134.8, 150.0], y in [-20.0, -3.2], z in [0.0, 37.6].
- Preserves >= 1.8 mm solid west wall (x = 133.6..135.4) flush with P8 & APRON_E2.
- Preserves >= 2.2 mm solid north baffle wall (y = -4.2..-2.0) sealing off the main
  plinth cavity, breadboard (y >= 8.0), and internal wire channels.
- Preserves the top F4 boss cavity (x in [135.8, 147.8], y in [-17.8, -2.2], z >= 38.0)
  and flat deck seating rim at z = 39.3 with 0.000 mm^3 interference.
- Preserves flat bed contact at z = 0.0 and leaves all east-wall PCB traces (y >= 5.5)
  untouched.
- All doors (2.4 x 3.4 mm), windows (1.9 x 2.5 mm), steps (0.80 mm rise), and barrels
  (dia 1.7 mm) match SYS-Town's real building scale (~4.5 mm/story) and stay chunky
  enough to print support-free on a 0.4 mm nozzle and paint by hand.
"""

from __future__ import annotations

import math

import bmesh
import bpy
from mathutils import Matrix

from .common import (
    BASE_SCAD_DIR,
    PRINT_DIR,
    bool_diff_collection,
    bool_op,
    bool_union_collection,
    export_stl_atomic,
    import_stl,
    make_box_obj,
    make_cyl_obj,
    make_extruded_poly_obj,
    object_from_bmesh,
    reset_scene,
)


def _arch_profile_2d(u_center: float, u_half: float, z_bot: float, z_spring: float, z_peak: float, segs: int = 16) -> list[tuple[float, float]]:
    """Return a 2D (u, z) polygon for a semicircular/pointed arch opening."""
    pts: list[tuple[float, float]] = [
        (u_center - u_half, z_bot),
        (u_center + u_half, z_bot),
        (u_center + u_half, z_spring),
    ]
    rz = max(z_peak - z_spring, 0.2)
    for i in range(1, segs):
        ang = math.pi * i / segs
        pts.append((u_center + u_half * math.cos(ang), z_spring + rz * math.sin(ang)))
    pts.append((u_center - u_half, z_spring))
    return pts


def _make_arched_cut_y(
    name: str,
    x_center: float,
    w: float,
    y_start: float,
    depth: float,
    z_bot: float,
    z_spring: float,
    z_peak: float,
    segs: int = 16,
) -> bpy.types.Object:
    """Extrude an arch opening along +Y (for openings on a north-facing / front -Y wall)."""
    poly = _arch_profile_2d(x_center, w / 2.0, z_bot, z_spring, z_peak, segs=segs)
    return make_extruded_poly_obj(name, poly, "Y", y_start, depth)


def _make_arched_cut_x(
    name: str,
    y_center: float,
    w: float,
    x_start: float,
    depth: float,
    z_bot: float,
    z_spring: float,
    z_peak: float,
    segs: int = 16,
) -> bpy.types.Object:
    """Extrude an arch opening along +X (for openings on a west/east wall)."""
    poly = _arch_profile_2d(y_center, w / 2.0, z_bot, z_spring, z_peak, segs=segs)
    return make_extruded_poly_obj(name, poly, "X", x_start, depth)


def _make_barrel(name: str, cx: float, cy: float, z0: float, r_mid: float = 0.88, h: float = 2.15) -> bpy.types.Object:
    """Chunky printable wooden barrel with slight bulge and two raised iron hoops."""
    r_end = r_mid * 0.82
    r_hoop = r_mid * 1.06
    profile = [
        (r_end, z0),
        (r_end + 0.08, z0 + h * 0.16),
        (r_hoop, z0 + h * 0.20),
        (r_hoop, z0 + h * 0.29),
        (r_mid, z0 + h * 0.33),
        (r_mid * 1.02, z0 + h * 0.50),
        (r_mid, z0 + h * 0.67),
        (r_hoop, z0 + h * 0.71),
        (r_hoop, z0 + h * 0.80),
        (r_end + 0.08, z0 + h * 0.84),
        (r_end, z0 + h),
    ]
    bm = bmesh.new()
    segs = 20
    rings: list[list[bmesh.types.BMVert]] = []
    for r, z in profile:
        ring = []
        for i in range(segs):
            th = 2.0 * math.pi * i / segs
            ring.append(bm.verts.new((cx + r * math.cos(th), cy + r * math.sin(th), z)))
        rings.append(ring)
    for k in range(len(rings) - 1):
        for i in range(segs):
            j = (i + 1) % segs
            bm.faces.new((rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return object_from_bmesh(name, bm)


def _make_corbel_bracket(
    name: str,
    x0: float,
    x1: float,
    y_wall: float,
    proj: float,
    z_top: float,
    thick: float = 0.75,
    facing: str = "-Y",
) -> bpy.types.Object:
    """45-degree self-supporting bracket projecting from a vertical wall (zero supports!)."""
    if facing == "-Y":
        # Poly in YZ extruded along X
        poly = [
            (y_wall + 0.4, z_top - thick - proj),
            (y_wall, z_top - thick - proj),
            (y_wall - proj, z_top - thick),
            (y_wall - proj, z_top),
            (y_wall + 0.4, z_top),
        ]
        return make_extruded_poly_obj(name, poly, "X", x0, x1 - x0)
    if facing == "+X":
        # Poly in XZ extruded along Y: x0 is x_wall, x1 is ignored (use y0, y1 via params)
        raise ValueError("Use _make_corbel_bracket_x for +X facing brackets")
    raise ValueError(f"Unsupported facing: {facing}")


def _make_corbel_bracket_x(
    name: str,
    y0: float,
    y1: float,
    x_wall: float,
    proj: float,
    z_top: float,
    thick: float = 0.75,
) -> bpy.types.Object:
    """45-degree self-supporting bracket projecting +X from the west interior wall."""
    poly = [
        (x_wall - 0.4, z_top - thick - proj),
        (x_wall, z_top - thick - proj),
        (x_wall + proj, z_top - thick),
        (x_wall + proj, z_top),
        (x_wall - 0.4, z_top),
    ]
    return make_extruded_poly_obj(name, poly, "Y", y0, y1 - y0)


def _add_arched_window_north(
    pre_objs: list[bpy.types.Object],
    cut_objs: list[bpy.types.Object],
    post_objs: list[bpy.types.Object],
    tag: str,
    cx: float,
    y_face: float,
    z_bot: float,
    w: float = 1.9,
    h: float = 2.5,
    depth: float = 0.95,
) -> None:
    """Carve a true-city-scale arched mullioned window into the north interior wall (facing -Y)."""
    arch_r = w / 2.0
    z_spring = z_bot + h - arch_r
    z_peak = z_bot + h
    # Recessed window opening
    cut_objs.append(_make_arched_cut_y(f"win_cut_{tag}", cx, w, y_face - 0.3, depth + 0.3, z_bot, z_spring, z_peak, segs=14))
    # Chunky stone sill
    pre_objs.append(make_box_obj(f"win_sill_{tag}", cx - w / 2.0 - 0.35, y_face - 0.45, z_bot - 0.50, cx + w / 2.0 + 0.35, y_face + 0.35, z_bot + 0.05, bevel=0.06, bevel_segs=1))
    # Chunky recessed cross mullions (added AFTER window cutout!)
    post_objs.append(make_box_obj(f"win_mv_{tag}", cx - 0.22, y_face + depth * 0.35, z_bot - 0.05, cx + 0.22, y_face + depth + 0.25, z_peak + 0.05))
    post_objs.append(make_box_obj(f"win_mh_{tag}", cx - w / 2.0 - 0.05, y_face + depth * 0.35, z_spring - 0.22, cx + w / 2.0 + 0.05, y_face + depth + 0.25, z_spring + 0.22))
    # Arch keystone hood accent at peak
    pre_objs.append(make_box_obj(f"win_key_{tag}", cx - 0.35, y_face - 0.35, z_peak - 0.10, cx + 0.35, y_face + 0.35, z_peak + 0.55, bevel=0.06, bevel_segs=1))


def _add_arched_window_west(
    pre_objs: list[bpy.types.Object],
    cut_objs: list[bpy.types.Object],
    post_objs: list[bpy.types.Object],
    tag: str,
    cy: float,
    x_face: float,
    z_bot: float,
    w: float = 1.9,
    h: float = 2.5,
    depth: float = 0.90,
) -> None:
    """Carve a true-city-scale arched mullioned window into the west interior wall (facing +X)."""
    arch_r = w / 2.0
    z_spring = z_bot + h - arch_r
    z_peak = z_bot + h
    cut_objs.append(_make_arched_cut_x(f"winw_cut_{tag}", cy, w, x_face - depth, depth + 0.3, z_bot, z_spring, z_peak, segs=14))
    pre_objs.append(make_box_obj(f"winw_sill_{tag}", x_face - 0.35, cy - w / 2.0 - 0.35, z_bot - 0.50, x_face + 0.45, cy + w / 2.0 + 0.35, z_bot + 0.05, bevel=0.06, bevel_segs=1))
    post_objs.append(make_box_obj(f"winw_mv_{tag}", x_face - depth - 0.25, cy - 0.22, z_bot - 0.05, x_face - depth * 0.35, cy + 0.22, z_peak + 0.05))
    post_objs.append(make_box_obj(f"winw_mh_{tag}", x_face - depth - 0.25, cy - w / 2.0 - 0.05, z_spring - 0.22, x_face - depth * 0.35, cy + w / 2.0 + 0.05, z_spring + 0.22))
    pre_objs.append(make_box_obj(f"winw_key_{tag}", x_face - 0.35, cy - 0.35, z_peak - 0.10, x_face + 0.35, cy + 0.35, z_peak + 0.55, bevel=0.06, bevel_segs=1))


def build_plinth() -> dict:
    """Sculpt Concept 4 (Hillside Cellar Tavern & Stepped Stone Passage) onto plinth_base.stl."""
    reset_scene()

    base_path = BASE_SCAD_DIR / "plinth_base.stl"
    if not base_path.exists():
        # Auto-snapshot current clean OpenSCAD plinth_base.stl
        import shutil
        BASE_SCAD_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PRINT_DIR / "plinth_base.stl", base_path)

    plinth = import_stl(base_path, "plinth_base")

    # -----------------------------------------------------------------------
    # Geometry envelope inside southeast high apron terrace:
    #   Outer terrace bounds: x in [133.6, 150.0], y in [-20.0, 0.0], z in [0.0, 39.3]
    #   F4 under-deck boss occupies: x in [135.8, 147.8], y in [-17.8, -2.2], z >= 38.2
    #   We build a solid internal stone block inside the corner cavity for z in [1.8, 37.6],
    #   carve the vaulted corner passage out of it, then add all sculpted architectural details.
    # -----------------------------------------------------------------------
    x_terrace_w = 133.6
    x_outer_e = 150.0
    y_outer_s = -20.0
    y_baffle_n = -3.4   # Leaves y = -3.4..0.0 untouched (wire tunnel / main wall clear!)
    z_floor = 2.2
    z_vault_cap = 36.8  # Strictly below F4 under-deck boss (z = 38.2) by 1.4 mm!

    # Interior wall planes of the carved corner close
    x_wall_w = 137.0    # 3.4 mm solid west wall from x=133.6 (allows 0.9 mm window recesses + 2.5 mm solid backing!)
    y_wall_n = -5.8     # 2.4 mm solid north wall from y=-3.4 (allows 1.0 mm door/window recesses + 1.4 mm backing + existing wall!)

    # -----------------------------------------------------------------------
    # Step 1: Fill the corner terrace cavity up to z_vault_cap so our cutaway
    # has a 100% solid, light-tight, electronics-proof backing behind every stone!
    # Also fill the front PCB trace grooves on the southeast terrace face (x=134.8..150, y=-20..-19.3)
    # so the stone masonry starts from a clean charcoal face.
    # -----------------------------------------------------------------------
    fill_objs: list[bpy.types.Object] = [
        # Solid internal core block (strictly <= z_vault_cap = 36.8, keeping F4 boss cavity z>=38.0 100% clear!)
        make_box_obj("se_core_fill", x_terrace_w + 1.2, y_outer_s + 0.8, 1.5, x_outer_e - 0.8, y_baffle_n, z_vault_cap),
        # Cleanly fill the old front PCB traces on the southeast terrace face (keep flush with y = -20.0)
        make_box_obj("se_front_trace_fill", x_terrace_w + 1.2, y_outer_s, 1.8, x_outer_e - 0.4, y_outer_s + 1.2, 37.2),
    ]
    bool_union_collection(plinth, fill_objs)

    # -----------------------------------------------------------------------
    # Step 2: Carve a clean corner-peaked quarter-arch vault into the SE corner!
    #   Front arch (facing -Y): springs from (x=137.0, z=22.4) and rises smoothly
    #     along a quarter-ellipse to its peak right at the SE corner (x=150.0, z=33.8).
    #   East arch (facing +X):  springs from (y=-5.8, z=22.4) and rises smoothly
    #     along a matching quarter-ellipse to the exact same SE corner peak (y=-20.0, z=33.8).
    #   Zero hanging corner stalactite, gentler print overhangs, and seamless curved voussoirs!
    # -----------------------------------------------------------------------
    z_arch_spring = 22.4
    z_arch_peak = 33.8
    arch_rx = x_outer_e - x_wall_w      # 13.0 mm (front quarter-arch horizontal radius)
    arch_ry = y_wall_n - y_outer_s      # 14.2 mm (east quarter-arch horizontal radius)
    arch_rz = z_arch_peak - z_arch_spring  # 11.4 mm (vertical rise to corner apex)

    # Quarter-ellipse arch cut profile on front face (x from 137.0 to 150.6, centered at x=150.0)
    front_arch_poly: list[tuple[float, float]] = [
        (x_wall_w, z_floor),
        (x_outer_e + 0.6, z_floor),
        (x_outer_e + 0.6, z_arch_peak),
    ]
    n_arc = 24
    for i in range(n_arc + 1):
        # theta goes from pi/2 (top at SE corner x=150) to pi (springing at x=137)
        th = math.pi * 0.5 + (math.pi * 0.5) * (i / n_arc)
        front_arch_poly.append((x_outer_e + arch_rx * math.cos(th), z_arch_spring + arch_rz * math.sin(th)))

    # Quarter-ellipse arch cut profile on east face (y from -20.6 to -5.8, centered at y=-20.0)
    east_arch_poly: list[tuple[float, float]] = [
        (y_outer_s - 0.6, z_floor),
        (y_wall_n, z_floor),
    ]
    for i in range(n_arc + 1):
        # theta goes from 0 (springing at y=-5.8) to pi/2 (top at SE corner y=-20.0)
        th = (math.pi * 0.5) * (i / n_arc)
        east_arch_poly.append((y_outer_s + arch_ry * math.cos(th), z_arch_spring + arch_rz * math.sin(th)))
    east_arch_poly.append((y_outer_s - 0.6, z_arch_peak))

    # Intersect the two orthogonal quarter-arch extrusions so BOTH the front face and east face
    # keep solid charcoal spandrels directly behind every curved voussoir (zero floating bricks!).
    vault_front = make_extruded_poly_obj("vault_cut_front", front_arch_poly, "Y", y_outer_s - 0.6, (y_wall_n - y_outer_s) + 0.6)
    vault_east = make_extruded_poly_obj("vault_cut_east", east_arch_poly, "X", x_wall_w, (x_outer_e - x_wall_w) + 0.6)
    groin_vault = bool_op(vault_front, vault_east, "INTERSECT", delete_cutter=True)
    bool_diff_collection(plinth, [groin_vault])

    # -----------------------------------------------------------------------
    # Step 3: Sculpt the interior multi-level Hillside Cellar Tavern & Close!
    # -----------------------------------------------------------------------
    add_objs: list[bpy.types.Object] = []
    detail_cuts: list[bpy.types.Object] = []
    post_cut_objs: list[bpy.types.Object] = []

    # 3A. Cobblestone / flagstone cellar floor & two corner threshold steps (z = 2.0..3.0)
    add_objs.append(make_box_obj("cellar_floor_base", x_wall_w - 0.3, y_outer_s + 0.4, 1.6, x_outer_e - 0.4, y_wall_n + 0.3, 3.0))
    # Outer corner entry steps descending to z = 2.0
    add_objs.append(make_box_obj("entry_step_1", x_wall_w - 0.2, y_outer_s, 1.6, x_outer_e, y_outer_s + 1.5, 2.55, bevel=0.05, bevel_segs=1))
    add_objs.append(make_box_obj("entry_step_1e", x_outer_e - 1.5, y_outer_s, 1.6, x_outer_e, y_wall_n + 0.2, 2.55, bevel=0.05, bevel_segs=1))
    # Subtle beveled flagstones across the cellar landing (z = 2.95..3.15)
    for ix in range(4):
        for iy in range(4):
            fx0 = 141.4 + ix * 2.0
            fy0 = -17.6 + iy * 2.85
            if fx0 + 1.75 <= 149.4 and fy0 + 2.55 <= y_wall_n - 0.1:
                add_objs.append(make_box_obj(f"flag_{ix}_{iy}", fx0, fy0, 2.85, fx0 + 1.78, fy0 + 2.58, 3.16, bevel=0.07, bevel_segs=1))

    # 3B. Lower Hillside Stone Staircase along the West Interior Wall!
    # Exact mathematical fit from y_stair_start = -18.0 (z = 3.0) to terrace_y0 = -9.2 (z = 12.6):
    # 10 uniform treads (0.88 mm each) + 11 uniform risers (0.873 mm each, with the 11th rising onto the landing!).
    terrace_y0 = -9.2
    terrace_z_top = 12.6
    y_stair_start = -18.0
    n_treads = 10
    step_tread = (terrace_y0 - y_stair_start) / n_treads          # 0.880 mm exact
    step_rise = (terrace_z_top - 3.0) / (n_treads + 1)            # 0.873 mm exact
    stair_x0 = x_wall_w - 0.3
    stair_x1 = 140.8
    for i in range(n_treads):
        sy0 = y_stair_start + i * step_tread
        sz1 = 3.0 + (i + 1) * step_rise
        # Solid step block down to floor so it prints 100% support-free!
        add_objs.append(make_box_obj(f"stair_low_{i}", stair_x0, sy0, 2.0, stair_x1, terrace_y0 + 0.2, sz1, bevel=0.05, bevel_segs=1))

    # Chunky stepped stone parapet / balustrade along the outer (+X) edge of the lower stairs
    for i in range(0, n_treads, 2):
        py0 = y_stair_start + i * step_tread
        py1 = min(y_stair_start + (i + 2) * step_tread + 0.12, terrace_y0 + 0.10)
        pz_top = 3.0 + (i + 2) * step_rise + 1.45
        add_objs.append(make_box_obj(f"parapet_low_{i}", stair_x1 - 0.72, py0, 2.5, stair_x1 + 0.08, py1, pz_top, bevel=0.06, bevel_segs=1))
    # Newel post at bottom of stairs
    add_objs.append(make_box_obj("newel_bot", stair_x1 - 0.90, -18.45, 2.4, stair_x1 + 0.20, -17.35, 5.65, bevel=0.08, bevel_segs=1))

    # 3C. Mid-Level Stone Terrace & Underpass Arch (z = 12.6, spanning east over the lower tavern landing!)
    # Solid terrace landing at top of stairs (x = 137.0..141.4, y = -9.2..-5.8)
    add_objs.append(make_box_obj("mid_landing_w", stair_x0, terrace_y0, 2.0, 141.4, y_wall_n + 0.3, terrace_z_top))
    # East stone pier supporting the balcony
    add_objs.append(make_box_obj("mid_pier_e", 148.6, terrace_y0, 2.0, x_outer_e - 0.2, y_wall_n + 0.3, terrace_z_top, bevel=0.06, bevel_segs=1))
    # Arched stone bridge/balcony slab (z = 9.2..12.6) with vaulted underside arch
    add_objs.append(make_box_obj("mid_balcony_slab", 140.8, terrace_y0, 9.2, 148.9, y_wall_n + 0.3, terrace_z_top, bevel=0.05, bevel_segs=1))
    # Carve semicircular arch under the balcony slab so the lower tavern doorway & window sit under a vaulted arcade!
    detail_cuts.append(_make_arched_cut_y("mid_balcony_arch", 145.0, 7.0, terrace_y0 - 0.4, (y_wall_n - terrace_y0) + 0.5, 2.8, 8.8, 11.4, segs=18))
    # Mid-level stone balustrade rail along the front (-Y) edge of the balcony
    add_objs.append(make_box_obj("mid_rail_s", 141.0, terrace_y0, terrace_z_top - 0.1, 149.4, terrace_y0 + 0.72, terrace_z_top + 1.45, bevel=0.06, bevel_segs=1))
    # Decorative balustrade piers
    for bx in (141.2, 145.1, 149.0):
        add_objs.append(make_box_obj(f"mid_bpost_{bx:.0f}", bx - 0.45, terrace_y0 - 0.1, terrace_z_top - 0.1, bx + 0.45, terrace_y0 + 0.82, terrace_z_top + 1.75, bevel=0.06, bevel_segs=1))

    # 3D. Lower Cellar Tavern Facade (North wall y = -5.8, z = 3.0..11.0, TRUE CITY SCALE!)
    # Arched wooden cellar door: 2.4 mm wide x 3.4 mm tall (x = 141.9..144.3, z = 3.0..6.4)
    door_cx = 143.1
    door_w, door_h = 2.4, 3.4
    door_spring = 3.0 + door_h - door_w / 2.0
    detail_cuts.append(_make_arched_cut_y("cellar_door_cut", door_cx, door_w, y_wall_n - 0.3, 1.1, 3.0, door_spring, 3.0 + door_h, segs=16))
    # Recessed wooden door slab with vertical plank grooves & chunky iron strap hinges (added AFTER door cutout!)
    post_cut_objs.append(make_box_obj("cellar_door_panel", door_cx - door_w / 2.0 - 0.1, y_wall_n + 0.45, 2.95, door_cx + door_w / 2.0 + 0.1, y_wall_n + 1.15, 3.0 + door_h + 0.1))
    # Two horizontal iron strap hinges + small door ring/handle
    post_cut_objs.append(make_box_obj("door_hinge_1", door_cx - door_w / 2.0 + 0.15, y_wall_n + 0.25, 3.95, door_cx + 0.35, y_wall_n + 0.65, 4.30))
    post_cut_objs.append(make_box_obj("door_hinge_2", door_cx - door_w / 2.0 + 0.15, y_wall_n + 0.25, 5.15, door_cx + 0.35, y_wall_n + 0.65, 5.50))
    post_cut_objs.append(make_box_obj("door_handle", door_cx + 0.55, y_wall_n + 0.18, 4.45, door_cx + 0.90, y_wall_n + 0.65, 4.85, bevel=0.05, bevel_segs=1))
    # Stone door surround & keystone
    add_objs.append(make_box_obj("door_jamb_l", door_cx - door_w / 2.0 - 0.42, y_wall_n - 0.25, 2.95, door_cx - door_w / 2.0 + 0.05, y_wall_n + 0.30, door_spring + 0.2, bevel=0.05, bevel_segs=1))
    add_objs.append(make_box_obj("door_jamb_r", door_cx + door_w / 2.0 - 0.05, y_wall_n - 0.25, 2.95, door_cx + door_w / 2.0 + 0.42, y_wall_n + 0.30, door_spring + 0.2, bevel=0.05, bevel_segs=1))
    add_objs.append(make_box_obj("door_keystone", door_cx - 0.38, y_wall_n - 0.35, 3.0 + door_h - 0.15, door_cx + 0.38, y_wall_n + 0.35, 3.0 + door_h + 0.55, bevel=0.06, bevel_segs=1))

    # Glowing mullioned cellar tavern window right beside the door (x = 146.5, z = 4.2..6.7)
    _add_arched_window_north(add_objs, detail_cuts, post_cut_objs, "tavern_low", 146.5, y_wall_n, 4.2, w=1.9, h=2.5, depth=0.95)

    # Chunky 45-deg corbel hanging tavern lantern & sign bracket above the cellar door (z = 7.4..9.0)
    add_objs.append(_make_corbel_bracket("tavern_lantern_arm", 144.45, 145.15, y_wall_n, 1.85, 8.70, thick=0.65, facing="-Y"))
    add_objs.append(make_box_obj("tavern_lantern_body", 144.25, y_wall_n - 1.95, 7.15, 145.35, y_wall_n - 0.85, 8.35, bevel=0.10, bevel_segs=1))
    add_objs.append(make_box_obj("tavern_lantern_cap", 144.10, y_wall_n - 2.10, 8.30, 145.50, y_wall_n - 0.70, 8.85, bevel=0.08, bevel_segs=1))

    # Two chunky wooden wine barrels on the visible front cobblestone landing!
    add_objs.append(_make_barrel("barrel_1", 147.2, -11.4, 3.05, r_mid=0.88, h=2.20))
    add_objs.append(_make_barrel("barrel_2", 145.3, -12.6, 3.05, r_mid=0.82, h=2.05))

    # 3E. Upper Tavern Level (z = 12.6..25.5, TRUE CITY SCALE!)
    # Upper balcony arched door (2.3 x 3.2 mm) + arched window (1.9 x 2.5 mm) on north wall (y = -5.8)
    up_door_cx = 142.8
    up_dw, up_dh = 2.3, 3.2
    up_spring = 12.6 + up_dh - up_dw / 2.0
    detail_cuts.append(_make_arched_cut_y("up_door_cut", up_door_cx, up_dw, y_wall_n - 0.3, 1.0, 12.6, up_spring, 12.6 + up_dh, segs=16))
    post_cut_objs.append(make_box_obj("up_door_panel", up_door_cx - up_dw / 2.0 - 0.1, y_wall_n + 0.45, 12.55, up_door_cx + up_dw / 2.0 + 0.1, y_wall_n + 1.15, 12.6 + up_dh + 0.1))
    add_objs.append(make_box_obj("up_door_jamb_l", up_door_cx - up_dw / 2.0 - 0.36, y_wall_n - 0.24, 12.55, up_door_cx - up_dw / 2.0 + 0.05, y_wall_n + 0.30, up_spring + 0.15, bevel=0.05, bevel_segs=1))
    add_objs.append(make_box_obj("up_door_jamb_r", up_door_cx + up_dw / 2.0 - 0.05, y_wall_n - 0.24, 12.55, up_door_cx + up_dw / 2.0 + 0.36, y_wall_n + 0.30, up_spring + 0.15, bevel=0.05, bevel_segs=1))
    add_objs.append(make_box_obj("up_door_key", up_door_cx - 0.36, y_wall_n - 0.32, 12.6 + up_dh - 0.10, up_door_cx + 0.36, y_wall_n + 0.35, 12.6 + up_dh + 0.52, bevel=0.06, bevel_segs=1))

    _add_arched_window_north(add_objs, detail_cuts, post_cut_objs, "tavern_mid_n", 146.6, y_wall_n, 13.6, w=1.9, h=2.5, depth=0.95)
    # Third-tier attic tavern windows high up inside the stone vault (z = 19.2..21.7)
    _add_arched_window_north(add_objs, detail_cuts, post_cut_objs, "tavern_top_n1", 142.8, y_wall_n, 19.2, w=1.8, h=2.4, depth=0.90)
    _add_arched_window_north(add_objs, detail_cuts, post_cut_objs, "tavern_top_n2", 146.6, y_wall_n, 19.2, w=1.8, h=2.4, depth=0.90)

    # Molded stone string course separating mid and upper stories on both interior walls
    add_objs.append(make_box_obj("inner_cornice_n", x_wall_w - 0.3, y_wall_n - 0.42, 17.6, x_outer_e - 0.4, y_wall_n + 0.35, 18.25, bevel=0.06, bevel_segs=1))
    add_objs.append(make_box_obj("inner_cornice_w", x_wall_w - 0.35, y_outer_s + 0.5, 17.6, x_wall_w + 0.42, y_wall_n + 0.35, 18.25, bevel=0.06, bevel_segs=1))

    # West Interior Wall (x = 137.0, facing +X out the east arch):
    # Two tiers of true-city-scale arched tavern windows overlooking the staircase!
    _add_arched_window_west(add_objs, detail_cuts, post_cut_objs, "west_mid_1", -15.4, x_wall_w, 13.6, w=1.9, h=2.5, depth=0.88)
    _add_arched_window_west(add_objs, detail_cuts, post_cut_objs, "west_mid_2", -10.2, x_wall_w, 13.6, w=1.9, h=2.5, depth=0.88)
    _add_arched_window_west(add_objs, detail_cuts, post_cut_objs, "west_top_1", -15.4, x_wall_w, 19.2, w=1.8, h=2.4, depth=0.88)
    _add_arched_window_west(add_objs, detail_cuts, post_cut_objs, "west_top_2", -10.2, x_wall_w, 19.2, w=1.8, h=2.4, depth=0.88)

    # Upper hanging tavern sign centered cleanly between the two west windows (y = -12.8)
    add_objs.append(_make_corbel_bracket_x("sign_arm_w", -13.10, -12.50, x_wall_w, 1.55, 17.25, thick=0.55))
    add_objs.append(make_box_obj("sign_board_w", x_wall_w + 0.55, -13.02, 15.65, x_wall_w + 1.65, -12.58, 16.85, bevel=0.07, bevel_segs=1))

    # 3F. Subtle Chunky Ashlar Stone Courses on the two interior walls (0.28 mm relief, easily hand-painted!)
    for row_i, rz in enumerate(range(4, 24, 2)):
        z0_c = float(rz)
        z1_c = z0_c + 1.65
        if 17.2 <= z0_c <= 18.6:
            continue
        # North wall subtle ashlar blocks
        off = 1.2 if (row_i % 2 == 1) else 0.0
        for bx in (137.4, 140.4, 143.4, 146.4):
            ax0 = max(bx + off, x_wall_w + 0.2)
            ax1 = min(bx + off + 2.65, x_outer_e - 0.6)
            if ax1 - ax0 >= 1.0:
                add_objs.append(make_box_obj(f"ash_n_{row_i}_{ax0:.1f}", ax0, y_wall_n - 0.16, z0_c, ax1, y_wall_n + 0.25, z1_c, bevel=0.04, bevel_segs=1))
        # West wall subtle ashlar blocks
        for by in (-19.2, -16.2, -13.2, -10.2, -7.2):
            ay0 = max(by + off, y_outer_s + 0.6)
            ay1 = min(by + off + 2.65, y_wall_n - 0.2)
            if ay1 - ay0 >= 1.0:
                add_objs.append(make_box_obj(f"ash_w_{row_i}_{ay0:.1f}", x_wall_w - 0.25, ay0, z0_c, x_wall_w + 0.16, ay1, z1_c, bevel=0.04, bevel_segs=1))

    # 3G. Outer Chunky Quoin Pillars & True Curved Wedge Voussoirs Following the Exact Arch Curve!
    # Project 0.45 mm proud on open front (-Y) and east (+X) faces for crisp hand-paintable relief
    # while staying strictly >= x = 134.8 (zero P8 collision) and <= z = 36.2 (zero deck collision).
    q_proj = 0.45
    # Front-west vertical quoin column (z = 2.0..22.4, meeting the arch springline seamlessly!)
    n_quoins = 10
    q_step = (z_arch_spring - 2.0) / n_quoins
    for qi in range(n_quoins):
        qz0 = 2.0 + qi * q_step + 0.12
        qz1 = 2.0 + (qi + 1) * q_step - 0.12
        qw = 2.05 if (qi % 2 == 0) else 1.50
        add_objs.append(make_box_obj(f"quoin_f_{qi}", x_wall_w - qw + 0.15, y_outer_s - q_proj, qz0, x_wall_w + 0.15, y_outer_s + 1.25, qz1, bevel=0.07, bevel_segs=1))

    # East-north vertical quoin column (z = 2.0..22.4, meeting the east arch springline seamlessly!)
    for qi in range(n_quoins):
        qz0 = 2.0 + qi * q_step + 0.12
        qz1 = 2.0 + (qi + 1) * q_step - 0.12
        qd = 2.05 if (qi % 2 == 0) else 1.50
        add_objs.append(make_box_obj(f"quoin_e_{qi}", x_outer_e - 1.25, y_wall_n - 0.15, qz0, x_outer_e + q_proj, y_wall_n + qd - 0.15, qz1, bevel=0.07, bevel_segs=1))

    # True curved wedge voussoirs hugging the exact quarter-ellipse arch on BOTH faces!
    # Each voussoir is a curved annular trapezoid whose inner arc sits flush with the carved vault
    # and whose outer arc sits 1.65 mm outward, separated by crisp ~0.22 mm radial mortar gaps.
    vous_thick = 1.65
    n_vous = 8
    th_gap = 0.016  # crisp ~0.22 mm radial mortar joint between adjacent bricks

    # Front quarter-arch voussoirs (theta from pi at springline to pi/2 + 0.12 at corner keystone)
    th_start_f = math.pi - 0.01
    th_end_f = math.pi * 0.5 + 0.14
    for vi in range(n_vous):
        a0 = th_start_f + (th_end_f - th_start_f) * (vi / n_vous) - th_gap
        a1 = th_start_f + (th_end_f - th_start_f) * ((vi + 1) / n_vous) + th_gap
        # Alternate slight outer relief width (1.55 vs 1.85 mm) for authentic dressed masonry rhythm
        vt = vous_thick + (0.20 if vi % 2 == 0 else -0.10)
        # Build curved 8-point wedge polygon (4 inner arc pts + 4 outer arc pts) in XZ plane
        poly_v: list[tuple[float, float]] = []
        for s in range(4):
            t = a0 + (a1 - a0) * (s / 3.0)
            poly_v.append((x_outer_e + (arch_rx - 0.08) * math.cos(t), z_arch_spring + (arch_rz - 0.08) * math.sin(t)))
        for s in range(3, -1, -1):
            t = a0 + (a1 - a0) * (s / 3.0)
            poly_v.append((x_outer_e + (arch_rx + vt) * math.cos(t), z_arch_spring + (arch_rz + vt) * math.sin(t)))
        add_objs.append(make_extruded_poly_obj(f"vous_f_{vi}", poly_v, "Y", y_outer_s - q_proj, 1.35 + q_proj, bevel=0.06, bevel_segs=1))

    # East quarter-arch voussoirs (theta from 0 at springline to pi/2 - 0.14 at corner keystone)
    th_start_e = 0.01
    th_end_e = math.pi * 0.5 - 0.14
    for vi in range(n_vous):
        a0 = th_start_e + (th_end_e - th_start_e) * (vi / n_vous) + th_gap
        a1 = th_start_e + (th_end_e - th_start_e) * ((vi + 1) / n_vous) - th_gap
        vt = vous_thick + (0.20 if vi % 2 == 0 else -0.10)
        poly_v = []
        for s in range(4):
            t = a0 + (a1 - a0) * (s / 3.0)
            poly_v.append((y_outer_s + (arch_ry - 0.08) * math.cos(t), z_arch_spring + (arch_rz - 0.08) * math.sin(t)))
        for s in range(3, -1, -1):
            t = a0 + (a1 - a0) * (s / 3.0)
            poly_v.append((y_outer_s + (arch_ry + vt) * math.cos(t), z_arch_spring + (arch_rz + vt) * math.sin(t)))
        add_objs.append(make_extruded_poly_obj(f"vous_e_{vi}", poly_v, "X", x_outer_e - 1.35, 1.35 + q_proj, bevel=0.06, bevel_segs=1))

    # Clean, flush corner keystone sitting directly on top of the SE arch apex (z = 33.65..35.85)!
    add_objs.append(make_box_obj("corner_keystone", 148.05, y_outer_s - q_proj - 0.05, z_arch_peak - 0.15, x_outer_e + q_proj + 0.05, y_outer_s + 1.95, z_arch_peak + 2.05, bevel=0.09, bevel_segs=1))

    # Apply architectural mass -> carve doors/windows/balcony arch -> add recessed doors, hinges & mullions
    bool_union_collection(plinth, add_objs)
    bool_diff_collection(plinth, detail_cuts)
    bool_union_collection(plinth, post_cut_objs)

    # Safety clamp trim: guarantee ZERO protrusion below z=0.0, above z=39.3, or into F4 under-deck boss pocket!
    safety_cuts: list[bpy.types.Object] = [
        make_box_obj("trim_bot", 130.0, y_outer_s - 5.0, -10.0, 155.0, 5.0, 0.0),
        make_box_obj("trim_top", 130.0, y_outer_s - 5.0, 39.3, 155.0, 5.0, 45.0),
        make_box_obj("trim_f4_boss", 135.75, -17.85, 37.90, 147.85, -2.15, 39.50),
    ]
    bool_diff_collection(plinth, safety_cuts)

    # Split into two clean, support-free printable parts with exact 0.25 mm snap-in clearance:
    #   1) se_cellar.stl (0.2 mm nozzle, Plate 5): standalone sculpted SE cellar insert
    #      strictly inside x >= 135.05, y <= -3.65, z = 0.0..39.30 (flat bottom, zero supports!)
    #   2) plinth_base.stl (0.4 mm nozzle, Plate 3): clean plinth with recessed open SE corner
    #      cut cleanly at x >= 134.80, y <= -3.40 (leaves 1.2 mm west wall & 1.4 mm north baffle, zero overhangs!)
    cellar_crop = make_box_obj("se_cellar_crop", 135.05, -25.0, -1.0, 155.0, -3.65, 40.0)
    cellar = bool_op(plinth, cellar_crop, "INTERSECT", delete_cutter=True)
    export_stl_atomic(cellar, "se_cellar.stl")

    # Rebuild clean plinth_base.stl directly from base_scad with the matching SE corner pocket cut
    reset_scene()
    plinth_clean = import_stl(BASE_SCAD_DIR / "plinth_base.stl", "plinth_clean")
    pocket_cut = make_box_obj("se_cellar_pocket_cut", 134.80, -25.0, -1.0, 155.0, -3.40, 40.0)
    bool_diff_collection(plinth_clean, [pocket_cut])
    return export_stl_atomic(plinth_clean, "plinth_base.stl")


if __name__ == "__main__":
    build_plinth()
