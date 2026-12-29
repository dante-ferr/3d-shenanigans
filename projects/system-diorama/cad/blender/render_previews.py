#!/usr/bin/env python3
"""Headless Blender Cycles studio verification renderer for System Diorama (SYS-Town).

Loads the live assembled STL files from print/*.stl, paints every face using
print/preview_colors.json (exact same file-scoped rules + 0.15 mm inward normal
nudge as the live Next.js studio!), and renders 5 high-clarity close-up & assembly PNGs:
  - print/previews/blender_car.png
  - print/previews/blender_monument.png
  - print/previews/blender_center_city.png
  - print/previews/blender_lw_apron.png
  - print/previews/blender_assembly_front.png
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

CAD_DIR = Path(__file__).resolve().parents[1]
if str(CAD_DIR) not in sys.path:
    sys.path.insert(0, str(CAD_DIR))

from blender.common import PREVIEW_DIR, PRINT_DIR, import_stl, reset_scene  # noqa: E402
from printable.city import BUILDING_GROUPS  # noqa: E402


def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _make_painted_material(name: str = "DioramaMattePaint") -> bpy.types.Material:
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.62
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.35

    vcol = nt.nodes.new("ShaderNodeVertexColor")
    vcol.layer_name = "PaintedCol"

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 3.2

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 0.28

    nt.links.new(vcol.outputs["Color"], mix.inputs[6])
    nt.links.new(ao.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def _paint_object_from_rules(obj: bpy.types.Object, stl_name: str, rules_by_file: dict[str, list[dict]], mat: bpy.types.Material) -> None:
    mesh = obj.data
    rules = rules_by_file.get(stl_name, [])
    default_col = (0.55, 0.58, 0.62)

    col_attr = mesh.color_attributes.new(name="PaintedCol", type="BYTE_COLOR", domain="CORNER")
    # Pre-convert rules to tuples for speed
    parsed_rules = [
        (
            r["min"][0], r["min"][1], r["min"][2],
            r["max"][0], r["max"][1], r["max"][2],
            (_srgb_to_linear(r["color"][0]), _srgb_to_linear(r["color"][1]), _srgb_to_linear(r["color"][2]), 1.0),
        )
        for r in rules
    ]
    def_rgba = (_srgb_to_linear(default_col[0]), _srgb_to_linear(default_col[1]), _srgb_to_linear(default_col[2]), 1.0)

    verts = mesh.vertices
    data = col_attr.data
    for poly in mesh.polygons:
        c = poly.center
        n = poly.normal
        # Nudge 0.15 mm inward along normal (exact same convention as Next.js PrintablePanel!)
        px = c.x - 0.15 * n.x
        py = c.y - 0.15 * n.y
        pz = c.z - 0.15 * n.z
        chosen = def_rgba
        for x0, y0, z0, x1, y1, z1, rgba in parsed_rules:
            if x0 <= px <= x1 and y0 <= py <= y1 and z0 <= pz <= z1:
                chosen = rgba
        for li in poly.loop_indices:
            data[li].color = chosen

    mesh.materials.clear()
    mesh.materials.append(mat)


def _setup_studio_lights_and_world() -> None:
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 28
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"

    # Soft studio cyclorama world
    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.88, 0.90, 0.92, 1.0)
        bg.inputs["Strength"].default_value = 0.55

    # Key, Fill, and Rim studio area lights
    def add_area(name: str, loc: tuple[float, float, float], target: tuple[float, float, float], energy: float, size: float, color: tuple[float, float, float]) -> None:
        ldata = bpy.data.lights.new(name=name, type="AREA")
        ldata.energy = energy
        ldata.size = size
        ldata.color = color
        lobj = bpy.data.objects.new(name, ldata)
        scene.collection.objects.link(lobj)
        lobj.location = loc
        direction = Vector(target) - Vector(loc)
        lobj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

    add_area("KeyLight", (195.0, -175.0, 220.0), (75.0, 35.0, 42.0), energy=140000.0, size=110.0, color=(1.0, 0.97, 0.93))
    add_area("FillLight", (-130.0, -140.0, 145.0), (75.0, 35.0, 42.0), energy=48000.0, size=140.0, color=(0.88, 0.94, 1.0))
    add_area("RimLight", (65.0, 210.0, 175.0), (75.0, 35.0, 42.0), energy=65000.0, size=120.0, color=(0.95, 0.97, 1.0))

    # Subtle matte studio floor below plinth (z = -0.05)
    bpy.ops.mesh.primitive_plane_add(size=1200.0, location=(75.0, 30.0, -0.05))
    floor = bpy.context.active_object
    fmat = bpy.data.materials.new("StudioFloor")
    fmat.use_nodes = True
    bsdf = fmat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.86, 0.87, 0.89, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.85
    floor.data.materials.append(fmat)


def _render_view(cam_obj: bpy.types.Object, out_path: Path, loc: tuple[float, float, float], target: tuple[float, float, float], lens: float, res_x: int = 1280, res_y: int = 860) -> None:
    scene = bpy.context.scene
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    cam_obj.location = loc
    cam_obj.data.lens = lens
    cam_obj.data.clip_start = 0.5
    cam_obj.data.clip_end = 2000.0
    direction = Vector(target) - Vector(loc)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)
    print(f"[RENDER] {out_path.relative_to(PRINT_DIR.parent)}")


def main() -> int:
    reset_scene()
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

    # Load preview_colors.json rules grouped by file
    colors_json = json.loads((PRINT_DIR / "preview_colors.json").read_text(encoding="utf-8"))
    rules_by_file: dict[str, list[dict]] = {}
    for r in colors_json.get("rules", []):
        rules_by_file.setdefault(r["file"], []).append(r)

    mat = _make_painted_material()
    asm_files = [
        "plinth_base.stl",
        "se_cellar.stl",
        "display_frame.stl",
        "city_deck_main.stl",
        "city_deck_apron.stl",
        "car.stl",
        "arches.stl",
    ] + [f"{g}.stl" for g in BUILDING_GROUPS]

    for fname in asm_files:
        p = PRINT_DIR / fname
        if not p.exists():
            continue
        obj = import_stl(p, name=fname[:-4])
        _paint_object_from_rules(obj, fname, rules_by_file, mat)

    _setup_studio_lights_and_world()

    cam_data = bpy.data.cameras.new("StudioCam")
    cam_obj = bpy.data.objects.new("StudioCam", cam_data)
    bpy.context.scene.collection.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    only = set(argv) if argv else None

    views = [
        ("blender_car.png", (79.5, 50.0, 48.2), (90.5, 58.5, 42.5), 50.0, 1100, 820),
        ("blender_monument.png", (70.0, -4.0, 68.0), (88.0, 34.0, 50.5), 62.0, 1280, 860),
        ("blender_center_city.png", (92.0, -58.0, 118.0), (92.0, 40.0, 52.0), 55.0, 1280, 860),
        ("blender_lw_apron.png", (-15.0, -78.0, 110.0), (30.0, 32.0, 48.0), 52.0, 1280, 860),
        ("blender_lw_front.png", (-18.0, -8.0, 69.0), (16.5, 56.0, 63.0), 54.0, 1280, 960),
        ("blender_assembly_front.png", (75.0, -195.0, 165.0), (75.0, 32.0, 40.0), 52.0, 1400, 920),
        ("blender_se_cellar.png", (178.0, -64.0, 29.0), (141.5, -11.5, 22.0), 58.0, 1080, 1280),
        ("blender_display_frame.png", (49.5, -112.0, 74.0), (49.5, -14.0, 24.5), 48.0, 1280, 960),
    ]
    for fname, loc, target, lens, rx, ry in views:
        if only is not None and fname not in only:
            continue
        _render_view(cam_obj, PREVIEW_DIR / fname, loc=loc, target=target, lens=lens, res_x=rx, res_y=ry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
