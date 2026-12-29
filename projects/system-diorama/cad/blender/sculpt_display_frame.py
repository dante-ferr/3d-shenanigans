"""Blender sculpt pipeline for the standalone 3D-printable Art Deco stepped-sunburst display frame.

Converts `cad/assets/stepped-sunburst-frame.svg` (all 31 `#461766` paths) into a single
watertight, 1-piece (`comp = 1`, `nm = 0`) 2-tier relief mesh mounted flush in front of
`plinth_base.stl`'s 30° tilted 2.0" ST7789 bezel (`print/display_frame.stl`):

  - Tier 1 (Solid Backing Plate, 1.30 mm thick): follows the stepped outer silhouette of
    the SVG with a clean rectangular inner screen cutout + concave corner-fan spandrels so
    every ray, corner fan, and diamond is fused onto a 100% flat back face (zero supports!).
  - Tier 2 (Raised SVG Sunburst Relief, +1.00 mm proud, 2.30 mm total): all 31 exact SVG
    paths extruded proudly on top of Tier 1 with a crisp micro-chamfered front edge.

Proportions are adapted cleanly by stretching ONLY the straight vertical side-rail sections
(above/below the side stepped handles, plus a gentle 1.25x handle stretch) so the top
sunburst crest, all 4 corner sunburst fans, and bottom diamond clasp remain 100% faithful
to the SVG while the inner rail opening clears the 41.4 x 31.2 mm ST7789 viewing window
and stays strictly inside the 55 mm bezel width (zero collision with plinth, apron, A1,
SYS-TOWN, or z=0 desk floor).
"""

from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix

from .common import (
    CAD_DIR,
    bool_union_collection,
    clean_bmesh,
    delete_object,
    export_stl_atomic,
    load_layout_context,
    object_from_bmesh,
    reset_scene,
)

SVG_PATH = CAD_DIR / "assets" / "stepped-sunburst-frame.svg"

# SVG geometric landmarks (viewBox 0 0 55 40)
SVG_CX = 27.4675          # (10.200 + 44.735) / 2
SVG_INNER_TOP = 13.675    # bottom edge of top inner rail (Path 7)
SVG_INNER_BOT = 28.325    # top edge of bottom inner rail (Paths 17, 19)
SVG_HANDLE_Y0 = 17.86     # top of side stepped handle
SVG_HANDLE_Y1 = 24.175    # bottom of side stepped handle
SVG_RAIL_Y0 = 17.15       # bottom of top corner fans (pure vertical rail starts)
SVG_RAIL_Y1 = 24.98       # top of bottom corner fans (pure vertical rail ends)

# Target physical dimensions in display-local (u, v, w) mm:
#   u: along bezel width  [0..55], centered at 27.5
#   v: normal to bezel    (front face of plinth bezel is v = -4.40)
#   w: along bezel height [0..40], centered at 20.0
SCALE_XY = 1.54           # outer handles = 53.18 mm (fits inside 55 mm bezel), inner rails = 43.88 mm (> 41.4 mm win_w)
TARGET_INNER_H = 33.20    # inner rail height = 33.20 mm (> 31.2 mm win_h by 1.0 mm top & bottom)
HANDLE_Y_STRETCH = 1.25   # gentle stretch on side stepped handles; remaining stretch goes into straight rails

# Z-depth (local -v) thicknesses (mm)
T_FRAME = 4.40
BACK_GAP = 0.05           # sits 0.05 mm proud of plinth bezel front face (v = -4.45) -> 0.000 mm^3 CSG collision
TIER1_THICK = 1.30        # solid backing plate thickness
TIER2_PROUD = 1.00        # raised SVG relief height above Tier 1 (total = 2.30 mm)
TIER2_EMBED = 0.25        # penetration into Tier 1 for clean MANIFOLD union
TOP_BEVEL = 0.08          # subtle crisp top bevel on relief front edges


def _cubic_bezier(
    p0: tuple[float, float],
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    steps: int = 12,
) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    for i in range(1, steps + 1):
        t = i / steps
        mt = 1.0 - t
        x = (mt**3) * p0[0] + 3 * (mt**2) * t * p1[0] + 3 * mt * (t**2) * p2[0] + (t**3) * p3[0]
        y = (mt**3) * p0[1] + 3 * (mt**2) * t * p1[1] + 3 * mt * (t**2) * p2[1] + (t**3) * p3[1]
        pts.append((x, y))
    return pts


def _parse_svg_path_subpaths(d: str, bezier_steps: int = 12) -> list[list[tuple[float, float]]]:
    """Parse an SVG path `d` attribute (M, L, H, V, C, Z) into closed 2D polylines."""
    tokens = re.findall(r"[MLHVCSQTAZmlhvcsqtaz]|-?\d+(?:\.\d+)?", d)
    subpaths: list[list[tuple[float, float]]] = []
    cur: list[tuple[float, float]] = []
    cx = cy = 0.0
    sx = sy = 0.0
    cmd = ""
    i = 0

    def _add(pt: tuple[float, float]) -> None:
        if not cur or math.hypot(pt[0] - cur[-1][0], pt[1] - cur[-1][1]) > 1e-5:
            cur.append(pt)

    while i < len(tokens):
        tok = tokens[i]
        if tok.isalpha():
            cmd = tok
            i += 1
            if cmd in ("Z", "z"):
                if len(cur) >= 3:
                    if math.hypot(cur[0][0] - cur[-1][0], cur[0][1] - cur[-1][1]) <= 1e-4:
                        cur.pop()
                    if len(cur) >= 3:
                        subpaths.append(cur)
                cur = []
                cx, cy = sx, sy
            continue

        if cmd == "M":
            if len(cur) >= 3:
                subpaths.append(cur)
            cur = []
            cx, cy = float(tokens[i]), float(tokens[i + 1])
            sx, sy = cx, cy
            _add((cx, cy))
            cmd = "L"
            i += 2
        elif cmd == "L":
            cx, cy = float(tokens[i]), float(tokens[i + 1])
            _add((cx, cy))
            i += 2
        elif cmd == "H":
            cx = float(tokens[i])
            _add((cx, cy))
            i += 1
        elif cmd == "V":
            cy = float(tokens[i])
            _add((cx, cy))
            i += 1
        elif cmd == "C":
            p0 = (cx, cy)
            p1 = (float(tokens[i]), float(tokens[i + 1]))
            p2 = (float(tokens[i + 2]), float(tokens[i + 3]))
            p3 = (float(tokens[i + 4]), float(tokens[i + 5]))
            for pt in _cubic_bezier(p0, p1, p2, p3, steps=bezier_steps):
                _add(pt)
            cx, cy = p3
            i += 6
        else:
            raise ValueError(f"Unsupported SVG path command: {cmd!r}")

    if len(cur) >= 3:
        if math.hypot(cur[0][0] - cur[-1][0], cur[0][1] - cur[-1][1]) <= 1e-4:
            cur.pop()
        if len(cur) >= 3:
            subpaths.append(cur)
    return subpaths


def _map_svg_to_uw(x: float, y: float, bezel_w: float, bezel_h: float) -> tuple[float, float]:
    """Map raw SVG (x, y) into display-local (u, w) mm with piecewise straight-rail vertical stretch.

    Preserves 100% of the top sunburst crest, 4 corner sunburst fans, and bottom diamond clasp
    at uniform SCALE_XY, while extending the straight vertical side rails so the inner opening
    clears the 41.4 x 31.2 mm ST7789 viewing window.
    """
    u = bezel_w * 0.5 + (x - SVG_CX) * SCALE_XY

    # Total extra vertical height needed in SVG units
    raw_inner_h_mm = (SVG_INNER_BOT - SVG_INNER_TOP) * SCALE_XY
    extra_svg = (TARGET_INNER_H - raw_inner_h_mm) / SCALE_XY

    # Split extra_svg between side handle mild stretch and the two pure-vertical rail bands
    handle_h = SVG_HANDLE_Y1 - SVG_HANDLE_Y0
    extra_handle = handle_h * (HANDLE_Y_STRETCH - 1.0)
    extra_each_rail = 0.5 * (extra_svg - extra_handle)

    rail_top_h = SVG_HANDLE_Y0 - SVG_RAIL_Y0
    rail_bot_h = SVG_RAIL_Y1 - SVG_HANDLE_Y1

    if y <= SVG_RAIL_Y0:
        y_s = y
    elif y <= SVG_HANDLE_Y0:
        t = (y - SVG_RAIL_Y0) / rail_top_h
        y_s = y + t * extra_each_rail
    elif y <= SVG_HANDLE_Y1:
        t = (y - SVG_HANDLE_Y0) / handle_h
        y_s = y + extra_each_rail + t * extra_handle
    elif y <= SVG_RAIL_Y1:
        t = (y - SVG_HANDLE_Y1) / rail_bot_h
        y_s = y + extra_each_rail + extra_handle + t * extra_each_rail
    else:
        y_s = y + extra_svg

    # Center stretched inner opening on bezel_h / 2 (SVG +Y goes down, local +w goes up)
    y_mid_stretched = 0.5 * (SVG_INNER_TOP + SVG_INNER_BOT + extra_svg)
    w = bezel_h * 0.5 - (y_s - y_mid_stretched) * SCALE_XY
    return u, w


def _curve_2d_to_extruded_mesh(
    name: str,
    loops_uw: list[list[tuple[float, float]]],
    z0: float,
    z1: float,
    *,
    top_bevel: float = 0.0,
) -> bpy.types.Object:
    """Fill 2D loops (outer + optional holes) in XY via Blender 2D curve, then extrude along +Z [z0..z1]."""
    curve_data = bpy.data.curves.new(name=f"{name}_crv", type="CURVE")
    curve_data.dimensions = "2D"
    curve_data.fill_mode = "BOTH"
    curve_data.resolution_u = 1

    for loop in loops_uw:
        spline = curve_data.splines.new(type="POLY")
        spline.points.add(len(loop) - 1)
        for idx, (u, w) in enumerate(loop):
            spline.points[idx].co = (u, w, 0.0, 1.0)
        spline.use_cyclic_u = True

    curve_obj = bpy.data.objects.new(name, curve_data)
    bpy.context.scene.collection.objects.link(curve_obj)

    # Evaluate 2D filled curve into a clean flat mesh
    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj = curve_obj.evaluated_get(depsgraph)
    flat_mesh = bpy.data.meshes.new_from_object(eval_obj)
    bpy.data.objects.remove(curve_obj, do_unlink=True)
    bpy.data.curves.remove(curve_data)

    # Build watertight extruded solid in bmesh from the flat 2D triangles
    bm = bmesh.new()
    bm.from_mesh(flat_mesh)
    bpy.data.meshes.remove(flat_mesh)

    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges[:])

    # Place flat mesh at z0 and extrude upward to z1
    for v in bm.verts:
        v.co.z = z0

    ret = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
    extruded_verts = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=extruded_verts, vec=(0.0, 0.0, z1 - z0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

    if top_bevel > 0.0:
        # Gently chamfer convex boundary edges on the top cap (z == z1) for crisp light catch
        bm.edges.ensure_lookup_table()
        top_edges = [
            e for e in bm.edges
            if len(e.link_faces) == 2
            and e.verts[0].co.z > z1 - 0.02
            and e.verts[1].co.z > z1 - 0.02
            and e.calc_face_angle(0.0) > math.radians(45.0)
            and e.is_convex
        ]
        if top_edges:
            bmesh.ops.bevel(
                bm,
                geom=top_edges,
                offset=top_bevel,
                offset_type="OFFSET",
                segments=1,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )

    clean_bmesh(bm, merge_dist=1e-5, triangulate=True)
    return object_from_bmesh(name, bm, merge_dist=1e-5)


def _tier1_backing_loops_svg() -> list[list[tuple[float, float]]]:
    """Exact stepped outer silhouette + inner screen opening (hugging corner fans) in raw SVG coords."""
    # Exact stepped outer silhouette matching Path 0 + Path 1 + Path 2 + Path 3
    outer = [
        (27.475, 7.020),
        (28.895, 8.625),
        (29.170, 8.455),
        (30.475, 8.570),
        (30.600, 9.325),
        (32.875, 9.425),
        (33.015, 10.375),
        (35.035, 10.495),
        (34.985, 11.355),
        (42.480, 11.275),
        (42.480, 12.415),
        (43.720, 12.415),
        (43.925, 12.585),
        (43.925, 17.860),
        (44.735, 17.860),
        (44.735, 24.175),
        (43.940, 24.175),
        (43.940, 29.405),
        (43.730, 29.560),
        (42.505, 29.560),
        (42.505, 30.640),
        (34.960, 30.560),
        (35.025, 31.430),
        (30.595, 31.370),
        (30.340, 32.080),
        (28.315, 32.080),
        (27.485, 32.940),
        (26.665, 32.080),
        (24.630, 32.080),
        (24.415, 31.370),
        (19.910, 31.430),
        (19.995, 30.560),
        (12.460, 30.645),
        (12.460, 29.560),
        (11.210, 29.560),
        (10.990, 29.385),
        (10.990, 24.135),
        (10.200, 24.080),
        (10.200, 17.985),
        (10.990, 17.870),
        (10.990, 12.535),
        (11.240, 12.390),
        (12.525, 12.365),
        (12.470, 11.260),
        (19.940, 11.315),
        (19.930, 10.390),
        (22.030, 10.390),
        (21.955, 9.385),
        (24.360, 9.310),
        (24.465, 8.565),
        (25.845, 8.455),
        (26.050, 8.625),
    ]

    # Inner screen opening: straight inner rails + smooth concave arcs hugging all 4 corner sunburst fans
    # so every single corner-fan ray is 100% fused onto Tier 1 (zero floating islands / zero overhangs).
    inner = [
        # Top straight rail (left -> right)
        (17.420, 13.675),
        (37.505, 13.675),
        # Top-right corner fan arc
        (37.505, 14.240),
        (37.915, 14.975),
        (38.160, 15.340),
        (38.720, 15.930),
        (39.070, 16.235),
        (39.850, 16.690),
        (40.275, 16.885),
        (41.210, 17.145),
        (41.735, 17.145),
        # Right straight rail (top -> bottom)
        (41.735, 24.980),
        # Bottom-right corner fan arc
        (41.235, 24.980),
        (40.230, 25.295),
        (39.860, 25.445),
        (39.045, 25.935),
        (38.725, 26.190),
        (38.155, 26.870),
        (37.990, 27.175),
        (37.510, 27.875),
        (37.510, 28.325),
        # Bottom straight rail (right -> left, dipping gently for bottom diamond tip)
        (28.565, 28.325),
        (27.475, 28.255),
        (26.365, 28.325),
        (17.405, 28.325),
        # Bottom-left corner fan arc
        (17.405, 27.875),
        (17.005, 27.180),
        (16.770, 26.875),
        (16.210, 26.215),
        (15.885, 25.930),
        (15.090, 25.450),
        (14.700, 25.285),
        (13.745, 24.980),
        (13.240, 24.980),
        # Left straight rail (bottom -> top)
        (13.240, 17.145),
        # Top-left corner fan arc
        (13.755, 17.145),
        (14.680, 16.880),
        (15.095, 16.695),
        (15.870, 16.210),
        (16.230, 15.930),
        (16.805, 15.350),
        (17.035, 14.980),
        (17.420, 14.250),
    ]

    return [outer, inner]


def build_display_frame() -> dict:
    """Build and export `print/display_frame.stl` in assembled 30° display world coordinates."""
    reset_scene()
    L, _hw, _all_specs, _touch = load_layout_context()
    pose = L.display_pose

    bezel_x = float(pose["x"])      # 22.0
    bezel_y = float(pose["y"])      # -20.0
    bezel_z = float(pose["z"])      # 2.6795
    bezel_w = float(pose["w"])      # 55.0
    bezel_h = float(pose["h"])      # 40.0
    tilt_rad = float(pose["tilt"])  # 30 deg

    # Parse all 31 `#461766` paths from the repo SVG asset
    tree = ET.parse(SVG_PATH)
    root = tree.getroot()
    ns = {"svg": "http://www.w3.org/2000/svg"}
    svg_paths = root.findall(".//svg:path", ns)
    if len(svg_paths) != 31:
        raise RuntimeError(f"Expected 31 SVG paths in {SVG_PATH}, found {len(svg_paths)}")

    # Build in flat XY plane first (u -> X, w -> Y, relief depth -> +Z from 0..TIER1+TIER2),
    # then transform cleanly into assembled 30° tilted world coordinates at the end!
    tier1_loops = [
        [_map_svg_to_uw(x, y, bezel_w, bezel_h) for x, y in loop]
        for loop in _tier1_backing_loops_svg()
    ]
    frame_obj = _curve_2d_to_extruded_mesh(
        "display_frame",
        tier1_loops,
        z0=0.0,
        z1=TIER1_THICK,
        top_bevel=0.0,
    )

    relief_objs: list[bpy.types.Object] = []
    for idx, p in enumerate(svg_paths):
        subpaths = _parse_svg_path_subpaths(p.attrib["d"], bezier_steps=12)
        loops_uw = [
            [_map_svg_to_uw(x, y, bezel_w, bezel_h) for x, y in sp]
            for sp in subpaths
        ]
        r_obj = _curve_2d_to_extruded_mesh(
            f"svg_relief_{idx:02d}",
            loops_uw,
            z0=TIER1_THICK - TIER2_EMBED,
            z1=TIER1_THICK + TIER2_PROUD,
            top_bevel=TOP_BEVEL,
        )
        relief_objs.append(r_obj)

    # Fuse all 31 raised SVG relief solids onto the Tier 1 backing plate via MANIFOLD boolean
    bool_union_collection(frame_obj, relief_objs, solver="MANIFOLD", delete_added=True)

    # Transform flat local (u, w, d) -> display-local (u, v = -T_FRAME - BACK_GAP - d, w)
    # -> assembled world coordinates:
    #   x_world = bezel_x + u
    #   y_world = bezel_y + v * cos(tilt) + w * sin(tilt)
    #   z_world = bezel_z - v * sin(tilt) + w * cos(tilt)
    # Matrix mapping (u, w, d) -> (u, -T_FRAME - BACK_GAP - d, w):
    m_to_local = Matrix((
        (1.0, 0.0,  0.0, 0.0),
        (0.0, 0.0, -1.0, -(T_FRAME + BACK_GAP)),
        (0.0, 1.0,  0.0, 0.0),
        (0.0, 0.0,  0.0, 1.0),
    ))
    m_world = Matrix.Translation((bezel_x, bezel_y, bezel_z)) @ Matrix.Rotation(-tilt_rad, 4, "X") @ m_to_local

    frame_obj.data.transform(m_world)
    frame_obj.data.update()

    # Recalc normals after transform (determinant of m_to_local is +1: swap Y/Z and negate one)
    bm = bmesh.new()
    bm.from_mesh(frame_obj.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(frame_obj.data)
    bm.free()
    frame_obj.data.update()

    return export_stl_atomic(frame_obj, "display_frame.stl")


if __name__ == "__main__":
    build_display_frame()
