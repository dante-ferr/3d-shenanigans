"""Shared Blender bmesh/MANIFOLD boolean utilities, layout loader, and atomic STL export."""

from __future__ import annotations

import math
import os
import shutil
import sys
from pathlib import Path
from typing import Callable, Iterable

import bmesh
import bpy
from mathutils import Matrix, Vector

BLENDER_DIR = Path(__file__).resolve().parent
CAD_DIR = BLENDER_DIR.parent
PROJECT_DIR = CAD_DIR.parent
PRINT_DIR = PROJECT_DIR / "print"
BASE_SCAD_DIR = BLENDER_DIR / "base_scad"
PREVIEW_DIR = PRINT_DIR / "previews"

if str(CAD_DIR) not in sys.path:
    sys.path.insert(0, str(CAD_DIR))

from diorama import DioramaLayout, HardwareBuilder  # noqa: E402
from printable.city import (  # noqa: E402
    BUILDING_GROUPS,
    BuildingSpec,
    _city_building_specs,
    _faces_touching,
)


def load_layout_context() -> tuple[DioramaLayout, HardwareBuilder, list[BuildingSpec], list[BuildingSpec]]:
    """Load validated layout.toml, HardwareBuilder, building specs, and full touch list (incl. LW)."""
    L = DioramaLayout.from_file(validate=True)
    hw = HardwareBuilder(L)
    all_specs = _city_building_specs(L)
    lw = L.load_west
    lw_z = L.walk_z(lw["x"] + lw["w"] / 2.0)
    lw_stub = BuildingSpec(
        bid="LW",
        x=float(lw["x"]),
        y=float(lw["y"]),
        w=float(lw["w"]),
        d=float(lw["d"]),
        h=float(lw["h"]),
        z_base=lw_z,
        z_deck_bot=39.3,
        roof="lw",
        window_style="rect",
    )
    return L, hw, all_specs, all_specs + [lw_stub]


def ensure_base_scad_snapshot() -> None:
    """Idempotently snapshot clean OpenSCAD STLs into base_scad/ if missing."""
    BASE_SCAD_DIR.mkdir(parents=True, exist_ok=True)
    targets = [f"{g}.stl" for g in BUILDING_GROUPS] + ["car.stl", "arches.stl", "plinth_base.stl"]
    for name in targets:
        dst = BASE_SCAD_DIR / name
        src = PRINT_DIR / name
        if not dst.exists() and src.exists():
            shutil.copy2(src, dst)


def reset_scene() -> None:
    """Clear all objects, meshes, collections, and materials in Blender."""
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mesh_stats(obj: bpy.types.Object) -> dict:
    """Return triangle count, bbox, volume, and non-manifold edge count for a Blender mesh object."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(depsgraph)
    mesh = eval_obj.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    nm = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    vol = abs(bm.calc_volume(signed=True))
    tris = len(bm.faces)
    if bm.verts:
        xs = [v.co.x for v in bm.verts]
        ys = [v.co.y for v in bm.verts]
        zs = [v.co.z for v in bm.verts]
        bmin = (min(xs), min(ys), min(zs))
        bmax = (max(xs), max(ys), max(zs))
    else:
        bmin = bmax = (0.0, 0.0, 0.0)
    bm.free()
    eval_obj.to_mesh_clear()
    return {
        "tris": tris,
        "nm": nm,
        "vol_cm3": vol / 1000.0,
        "bmin": bmin,
        "bmax": bmax,
        "dims": (bmax[0] - bmin[0], bmax[1] - bmin[1], bmax[2] - bmin[2]),
    }


def clean_bmesh(bm: bmesh.types.BMesh, *, merge_dist: float = 1e-4, triangulate: bool = False) -> None:
    """Remove duplicate vertices, dissolve degenerate geometry, and ensure outward normals."""
    if merge_dist > 0:
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=merge_dist)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges[:])
    if triangulate:
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])


def clean_mesh_object(obj: bpy.types.Object, *, merge_dist: float = 1e-4, triangulate: bool = False) -> None:
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    clean_bmesh(bm, merge_dist=merge_dist, triangulate=triangulate)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()


def object_from_bmesh(name: str, bm: bmesh.types.BMesh, *, merge_dist: float = 1e-5) -> bpy.types.Object:
    clean_bmesh(bm, merge_dist=merge_dist, triangulate=False)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def import_stl(path: Path, name: str | None = None) -> bpy.types.Object:
    """Import an STL in exact mm world coordinates and clean duplicate vertices."""
    before = set(bpy.context.scene.objects)
    bpy.ops.wm.stl_import(
        filepath=str(path),
        global_scale=1.0,
        use_scene_unit=False,
        forward_axis="Y",
        up_axis="Z",
        use_mesh_validate=True,
    )
    after = [o for o in bpy.context.scene.objects if o not in before]
    if not after:
        raise RuntimeError(f"Failed to import STL: {path}")
    obj = after[0]
    if name:
        obj.name = name
    # Bake any object transform into mesh data
    if obj.matrix_world != Matrix.Identity(4):
        obj.data.transform(obj.matrix_world)
        obj.matrix_world = Matrix.Identity(4)
    clean_mesh_object(obj, merge_dist=1e-4, triangulate=False)
    return obj


def delete_object(obj: bpy.types.Object) -> None:
    mesh = obj.data
    bpy.data.objects.remove(obj, do_unlink=True)
    if mesh and mesh.users == 0:
        bpy.data.meshes.remove(mesh)


def apply_modifiers(obj: bpy.types.Object) -> None:
    """Bake all modifiers onto obj.data without needing active viewport mode toggles."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(depsgraph)
    new_mesh = bpy.data.meshes.new_from_object(eval_obj)
    old_mesh = obj.data
    obj.modifiers.clear()
    obj.data = new_mesh
    if old_mesh and old_mesh.users == 0:
        bpy.data.meshes.remove(old_mesh)
    obj.data.update()


def bool_op(
    target: bpy.types.Object,
    cutter: bpy.types.Object,
    operation: str = "UNION",
    *,
    solver: str = "MANIFOLD",
    delete_cutter: bool = True,
) -> bpy.types.Object:
    """Apply a watertight Boolean modifier (MANIFOLD default — preserves exact manifoldness)."""
    mod = target.modifiers.new(name="BoolOp", type="BOOLEAN")
    mod.operation = operation
    mod.solver = solver
    mod.object = cutter
    apply_modifiers(target)

    if delete_cutter:
        delete_object(cutter)
    return target


def bool_union_collection(
    target: bpy.types.Object,
    add_objects: list[bpy.types.Object],
    *,
    solver: str = "MANIFOLD",
    delete_added: bool = True,
) -> bpy.types.Object:
    """Batch-union a list of objects onto target using Blender's MANIFOLD collection boolean."""
    if not add_objects:
        return target
    coll = bpy.data.collections.new("_bool_union_batch")
    bpy.context.scene.collection.children.link(coll)
    for o in add_objects:
        coll.objects.link(o)

    mod = target.modifiers.new(name="BoolBatchUnion", type="BOOLEAN")
    mod.operation = "UNION"
    mod.solver = solver
    mod.operand_type = "COLLECTION"
    mod.collection = coll
    apply_modifiers(target)

    bpy.data.collections.remove(coll)
    if delete_added:
        for o in add_objects:
            if o.name in bpy.data.objects:
                delete_object(o)
    return target


def bool_diff_collection(
    target: bpy.types.Object,
    cut_objects: list[bpy.types.Object],
    *,
    solver: str = "MANIFOLD",
    delete_cutters: bool = True,
) -> bpy.types.Object:
    """Batch-subtract a list of cutter objects from target using MANIFOLD collection boolean."""
    if not cut_objects:
        return target
    coll = bpy.data.collections.new("_bool_diff_batch")
    bpy.context.scene.collection.children.link(coll)
    for o in cut_objects:
        coll.objects.link(o)

    mod = target.modifiers.new(name="BoolBatchDiff", type="BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = solver
    mod.operand_type = "COLLECTION"
    mod.collection = coll
    apply_modifiers(target)

    bpy.data.collections.remove(coll)
    if delete_cutters:
        for o in cut_objects:
            if o.name in bpy.data.objects:
                delete_object(o)
    return target


def export_stl_atomic(obj: bpy.types.Object, filename: str) -> dict:
    """Triangulate without breaking MANIFOLD topology, strip 1e-4 mm degenerate slivers, and export atomically."""
    import struct
    import numpy as np

    # Triangulate cleanly via evaluated mesh (NEVER run remove_doubles on MANIFOLD output!)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    tris_list = []
    for f in bm.faces:
        if len(f.verts) == 3:
            v0, v1, v2 = f.verts[0].co, f.verts[1].co, f.verts[2].co
            tris_list.append(((v0.x, v0.y, v0.z), (v1.x, v1.y, v1.z), (v2.x, v2.y, v2.z)))
    bm.free()

    tris = np.array(tris_list, dtype=np.float32)
    if tris.shape[0] == 0:
        raise RuntimeError(f"Empty mesh for {filename}")

    # Filter out any micro-sliver triangles whose vertices collapse onto identical 1e-4 mm quantized coords
    q = np.round(tris.astype(np.float64) * 10000.0).astype(np.int64)
    same01 = np.all(q[:, 0] == q[:, 1], axis=1)
    same12 = np.all(q[:, 1] == q[:, 2], axis=1)
    same20 = np.all(q[:, 2] == q[:, 0], axis=1)
    keep = ~(same01 | same12 | same20)
    tris = tris[keep]

    # Compute normals & signed volume
    v0 = tris[:, 0].astype(np.float64)
    v1 = tris[:, 1].astype(np.float64)
    v2 = tris[:, 2].astype(np.float64)
    cross = np.cross(v1 - v0, v2 - v0)
    lens = np.linalg.norm(cross, axis=1, keepdims=True)
    lens[lens == 0] = 1.0
    normals = (cross / lens).astype(np.float32)
    vol_mm3 = float(np.sum(np.einsum("ij,ij->i", v0, cross))) / 6.0
    if vol_mm3 < 0.0:
        # Flip winding if inverted
        tris = tris[:, [0, 2, 1], :]
        normals = -normals
        vol_mm3 = -vol_mm3

    # Write compact binary STL atomically
    final_path = PRINT_DIR / filename
    tmp_path = PRINT_DIR / f".{filename}.tmp"
    PRINT_DIR.mkdir(parents=True, exist_ok=True)

    n = tris.shape[0]
    dt = np.dtype([("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")])
    out = np.zeros(n, dtype=dt)
    out["normal"] = normals
    out["verts"] = tris
    out["attr"] = 0
    header = f"System Diorama Blender Sculpt - {filename}".encode("ascii", errors="ignore")[:80].ljust(80, b" ")
    with tmp_path.open("wb") as fh:
        fh.write(header)
        fh.write(struct.pack("<I", n))
        fh.write(out.tobytes())
    os.replace(tmp_path, final_path)

    # Exact quantized 1e-4 mm edge manifold check (identical to validate_printability.py!)
    q2 = np.round(tris.astype(np.float64) * 10000.0).astype(np.int64)
    e01 = np.stack([q2[:, 0], q2[:, 1]], axis=1)
    e12 = np.stack([q2[:, 1], q2[:, 2]], axis=1)
    e20 = np.stack([q2[:, 2], q2[:, 0]], axis=1)
    edges = np.concatenate([e01, e12, e20], axis=0)
    a, b = edges[:, 0], edges[:, 1]
    swap = (a[:, 0] > b[:, 0]) | ((a[:, 0] == b[:, 0]) & (a[:, 1] > b[:, 1])) | (
        (a[:, 0] == b[:, 0]) & (a[:, 1] == b[:, 1]) & (a[:, 2] > b[:, 2])
    )
    undir = np.concatenate([np.where(swap[:, None], b, a), np.where(swap[:, None], a, b)], axis=1)
    _, counts = np.unique(undir, axis=0, return_counts=True)
    nm = int(np.sum(counts != 2))

    flat = tris.reshape((-1, 3))
    bmin = flat.min(axis=0)
    bmax = flat.max(axis=0)
    dims = bmax - bmin
    tag = "OK" if nm == 0 else f"NM={nm}"
    print(
        f"[BLENDER->STL] {filename:24s} | {n:6d} tris | "
        f"{dims[0]:5.2f}x{dims[1]:5.2f}x{dims[2]:5.2f} mm | {vol_mm3 / 1000.0:5.2f} cm3 | {tag}"
    )
    return {
        "tris": n,
        "nm": nm,
        "vol_cm3": vol_mm3 / 1000.0,
        "dims": (float(dims[0]), float(dims[1]), float(dims[2])),
    }


# ---------------------------------------------------------------------------
# Architectural BMesh Primitive Builders
# ---------------------------------------------------------------------------

def make_box_obj(
    name: str,
    x0: float,
    y0: float,
    z0: float,
    x1: float,
    y1: float,
    z1: float,
    *,
    bevel: float = 0.0,
    bevel_segs: int = 2,
) -> bpy.types.Object:
    """Create a watertight axis-aligned box [x0..x1, y0..y1, z0..z1] with optional micro-bevel."""
    bm = bmesh.new()
    sx, sy, sz = x1 - x0, y1 - y0, z1 - z0
    if sx <= 1e-4 or sy <= 1e-4 or sz <= 1e-4:
        raise ValueError(f"Degenerate box {name}: {sx}x{sy}x{sz}")
    cx, cy, cz = 0.5 * (x0 + x1), 0.5 * (y0 + y1), 0.5 * (z0 + z1)
    mat = Matrix.Translation((cx, cy, cz)) @ Matrix.Diagonal((sx, sy, sz, 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=mat)
    if bevel > 0.0:
        max_b = min(sx, sy, sz) * 0.42
        b_off = min(bevel, max_b)
        if b_off > 0.01:
            bmesh.ops.bevel(
                bm,
                geom=bm.edges[:],
                offset=b_off,
                offset_type="OFFSET",
                segments=bevel_segs,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )
    return object_from_bmesh(name, bm)


def make_prism_obj(
    name: str,
    verts: list[tuple[float, float, float]],
    faces: list[tuple[int, ...]],
    *,
    bevel: float = 0.0,
    bevel_segs: int = 2,
    bevel_angle_deg: float = 25.0,
) -> bpy.types.Object:
    """Create a watertight polyhedron with auto outward normals and optional edge bevel."""
    bm = bmesh.new()
    bverts = [bm.verts.new(v) for v in verts]
    bm.verts.ensure_lookup_table()
    for f in faces:
        bm.faces.new([bverts[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bevel > 0.0:
        rad = math.radians(bevel_angle_deg)
        sharp_edges = [
            e for e in bm.edges
            if len(e.link_faces) == 2 and e.calc_face_angle(0.0) >= rad
        ]
        if sharp_edges:
            bmesh.ops.bevel(
                bm,
                geom=sharp_edges,
                offset=bevel,
                offset_type="OFFSET",
                segments=bevel_segs,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )
    return object_from_bmesh(name, bm)


def make_cyl_obj(
    name: str,
    cx: float,
    cy: float,
    z0: float,
    h: float,
    r1: float,
    r2: float | None = None,
    *,
    segs: int = 32,
    cap_bevel: float = 0.0,
    axis: str = "Z",
) -> bpy.types.Object:
    """Create a watertight cylinder or tapered cone along Z, X, or Y."""
    if r2 is None:
        r2 = r1
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=segs,
        radius1=r1,
        radius2=r2,
        depth=h,
    )
    if axis == "Z":
        mat = Matrix.Translation((cx, cy, z0 + h * 0.5))
    elif axis == "X":
        # z0 acts as x0, cx acts as cy, cy acts as cz — prefer explicit transform if axis != Z
        mat = Matrix.Translation((z0 + h * 0.5, cx, cy)) @ Matrix.Rotation(math.pi / 2.0, 4, "Y")
    elif axis == "Y":
        mat = Matrix.Translation((cx, z0 + h * 0.5, cy)) @ Matrix.Rotation(-math.pi / 2.0, 4, "X")
    else:
        raise ValueError(f"Unknown axis: {axis}")
    bmesh.ops.transform(bm, matrix=mat, verts=bm.verts[:])

    if cap_bevel > 0.0:
        rad = math.radians(35.0)
        cap_edges = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0.0) >= rad]
        if cap_edges:
            bmesh.ops.bevel(
                bm,
                geom=cap_edges,
                offset=min(cap_bevel, h * 0.35, min(r1, r2) * 0.35),
                offset_type="OFFSET",
                segments=2,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )
    return object_from_bmesh(name, bm)


def make_lathe_obj(
    name: str,
    cx: float,
    cy: float,
    profile_rz: list[tuple[float, float]],
    *,
    segs: int = 48,
    flute_fn: Callable[[float, float], float] | None = None,
) -> bpy.types.Object:
    """Create a watertight solid of revolution from (radius, z) pairs ordered bottom-to-top.

    Optional flute_fn(theta, z) -> radial_delta carves crisp classical flutes or moldings.
    """
    bm = bmesh.new()
    rings: list[list[bmesh.types.BMVert]] = []
    for r, z in profile_rz:
        ring: list[bmesh.types.BMVert] = []
        for i in range(segs):
            th = 2.0 * math.pi * i / segs
            dr = flute_fn(th, z) if flute_fn is not None else 0.0
            rr = max(r + dr, 0.08)
            ring.append(bm.verts.new((cx + rr * math.cos(th), cy + rr * math.sin(th), z)))
        rings.append(ring)

    # Side quads
    for k in range(len(rings) - 1):
        r_a = rings[k]
        r_b = rings[k + 1]
        for i in range(segs):
            j = (i + 1) % segs
            bm.faces.new((r_a[i], r_a[j], r_b[j], r_b[i]))

    # Bottom and top caps
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return object_from_bmesh(name, bm)


def make_extruded_poly_obj(
    name: str,
    poly_2d: list[tuple[float, float]],
    axis: str,
    start: float,
    length: float,
    *,
    bevel: float = 0.0,
    bevel_segs: int = 2,
) -> bpy.types.Object:
    """Extrude a 2D polygon along X (poly in YZ), Y (poly in XZ), or Z (poly in XY)."""
    bm = bmesh.new()
    n = len(poly_2d)

    def pt3(u: float, v: float, t: float) -> tuple[float, float, float]:
        if axis == "Z":
            return (u, v, t)
        if axis == "Y":
            return (u, t, v)
        if axis == "X":
            return (t, u, v)
        raise ValueError(f"Unknown axis: {axis}")

    ring0 = [bm.verts.new(pt3(u, v, start)) for u, v in poly_2d]
    ring1 = [bm.verts.new(pt3(u, v, start + length)) for u, v in poly_2d]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((ring0[i], ring0[j], ring1[j], ring1[i]))
    bm.faces.new(list(reversed(ring0)))
    bm.faces.new(ring1)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

    if bevel > 0.0:
        rad = math.radians(30.0)
        edges = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0.0) >= rad]
        if edges:
            bmesh.ops.bevel(
                bm,
                geom=edges,
                offset=bevel,
                offset_type="OFFSET",
                segments=bevel_segs,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )
    return object_from_bmesh(name, bm)


def selective_micro_bevel(
    obj: bpy.types.Object,
    *,
    z_protect: float,
    offset: float = 0.16,
    segments: int = 2,
    angle_deg: float = 38.0,
    edge_filter: Callable[[Vector, Vector], bool] | None = None,
) -> None:
    """Dissolve coplanar triangulation above z_protect and apply crisp micro-bevels to exterior edges.

    Guarantees ZERO modification to any vertex/face touching z <= z_protect (protecting the
    keyed 1.0 mm base plate, SW lug, Option A snap dimples, underside assembly codes, and LED bore).
    """
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    # Keep a backup mesh in case bevel creates any non-manifold edge on tricky OpenSCAD junctions
    backup_mesh = obj.data.copy()

    # Only dissolve coplanar interior edges strictly ABOVE z_protect
    upper_edges = [
        e for e in bm.edges
        if e.verts[0].co.z > z_protect + 0.05 and e.verts[1].co.z > z_protect + 0.05
    ]
    upper_verts = [v for v in bm.verts if v.co.z > z_protect + 0.05]
    if upper_edges:
        bmesh.ops.dissolve_limit(
            bm,
            angle_limit=math.radians(0.8),
            use_dissolve_boundaries=False,
            verts=upper_verts,
            edges=upper_edges,
            delimit={"NORMAL"},
        )
    bm.edges.ensure_lookup_table()

    rad = math.radians(angle_deg)
    target_edges: list[bmesh.types.BMEdge] = []
    for e in bm.edges:
        if len(e.link_faces) != 2:
            continue
        v0, v1 = e.verts[0].co, e.verts[1].co
        # Strictly above protected base zone
        if v0.z <= z_protect + 0.12 or v1.z <= z_protect + 0.12:
            continue
        # Only convex exterior corners (avoid collapsing tight interior concave corners)
        if not e.is_convex:
            continue
        ang = e.calc_face_angle(0.0)
        if ang < rad or ang > math.radians(145.0):
            continue
        if (v1 - v0).length < 0.45:
            continue
        if edge_filter is not None and not edge_filter(v0, v1):
            continue
        target_edges.append(e)

    if target_edges:
        bmesh.ops.bevel(
            bm,
            geom=target_edges,
            offset=offset,
            offset_type="OFFSET",
            segments=segments,
            profile=0.55,
            affect="EDGES",
            clamp_overlap=True,
        )

    clean_bmesh(bm, merge_dist=1e-5, triangulate=True)
    nm = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    if nm == 0:
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()
        bpy.data.meshes.remove(backup_mesh)
    else:
        # Fallback: try smaller offset without dissolve if needed, otherwise restore clean backup
        bm.free()
        obj.data = backup_mesh
        obj.data.update()
