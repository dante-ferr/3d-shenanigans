#!/usr/bin/env python3
"""Single 3D source for the diorama. Reads layout.toml."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = ROOT / "layout.toml"

STONE = (0.34, 0.31, 0.28)
STONE_DARK = (0.24, 0.22, 0.20)
STONE_LIGHT = (0.42, 0.38, 0.33)
PLINTH = (0.11, 0.12, 0.14)
ROAD = (0.16, 0.17, 0.19)
COURT = (0.13, 0.14, 0.16)
GOLD = (0.62, 0.48, 0.22)
SCREEN = (0.08, 0.22, 0.38)
LAMP = (0.78, 0.62, 0.28)
CAR = (0.72, 0.68, 0.60)
PARK = (0.14, 0.15, 0.17)
MARK = (0.82, 0.80, 0.74)
TOWER = (0.30, 0.34, 0.33)


def load_layout() -> dict:
    with LAYOUT.open("rb") as fh:
        return tomllib.load(fh)


def box(x, y, z, w, d, h, color) -> dict:
    return {"kind": "box", "x": x, "y": y, "z": z, "w": w, "d": d, "h": h, "color": color}


def cyl(x, y, z, r, h, color) -> dict:
    return {"kind": "cyl", "x": x, "y": y, "z": z, "r": r, "h": h, "color": color}


def gable(x, y, z, w, d, h, color, axis: str = "x") -> dict:
    return {
        "kind": "gable",
        "x": x,
        "y": y,
        "z": z,
        "w": w,
        "d": d,
        "h": h,
        "axis": axis,
        "color": color,
    }


def ramp(x, y, z, run, d, rise, h, color) -> dict:
    return {
        "kind": "ramp",
        "x": x,
        "y": y,
        "z": z,
        "run": run,
        "d": d,
        "rise": rise,
        "h": h,
        "color": color,
    }


def ground_z(layout: dict, x: float) -> float:
    z0 = layout["plinth"]["h"]
    terrace = layout["left_terrace"]
    end = terrace["x"] + terrace["w"]
    if x <= end:
        return z0 + terrace["rise"]
    return z0


def add_building(parts: list[dict], item: dict, z0: float, color: tuple[float, float, float]) -> None:
    x, y, w, d, h = item["x"], item["y"], item["w"], item["d"], item["h"]
    civic = item.get("name") == "display"
    tower = item.get("kind") == "tower"
    parts.append(box(x - 0.25, y - 0.25, z0, w + 0.5, d + 0.5, 0.7, STONE_DARK))
    wall_h = max(h - 1.4, 1.0)
    parts.append(box(x, y, z0 + 0.7, w, d, wall_h, color))
    parts.append(box(x - 0.4, y - 0.4, z0 + 0.7 + wall_h - 0.5, w + 0.8, d + 0.8, 0.55, STONE_LIGHT))
    roof_z = z0 + 0.7 + wall_h
    roof_h = min(3.4, max(1.8, min(w, d) * 0.28))
    axis = "y" if d >= w else "x"
    if civic:
        parts.append(box(x - 0.25, y - 0.25, roof_z, w + 0.5, d + 0.5, 0.8, STONE_DARK))
        parts.append(gable(x + 1.2, y + 1.2, roof_z + 0.8, w - 2.4, d - 2.4, 2.4, STONE, "x"))
        parts.append(box(x + 0.5, y - 0.2, z0 + 0.7, 1.1, 0.28, wall_h - 0.3, STONE_LIGHT))
        parts.append(box(x + w - 1.6, y - 0.2, z0 + 0.7, 1.1, 0.28, wall_h - 0.3, STONE_LIGHT))
    elif tower:
        parts.append(box(x - 0.2, y - 0.2, roof_z, w + 0.4, d + 0.4, 0.7, STONE_DARK))
        parts.append(gable(x - 0.15, y - 0.15, roof_z + 0.7, w + 0.3, d + 0.3, 2.6, STONE_DARK, "y"))
    else:
        parts.append(gable(x - 0.35, y - 0.35, roof_z, w + 0.7, d + 0.7, roof_h, STONE_DARK, axis))
        if w >= 8 and d >= 6:
            chim_x = x + w * 0.72
            chim_y = y + d * 0.58
            parts.append(box(chim_x, chim_y, roof_z + roof_h * 0.35, 1.15, 1.15, roof_h * 0.85 + 0.8, STONE_LIGHT))
    if not civic:
        door_w = min(1.6, max(1.1, w * 0.16))
        parts.append(box(x + (w - door_w) / 2, y - 0.14, z0 + 0.7, door_w, 0.2, min(2.6, wall_h * 0.45), STONE_DARK))
        parts.append(box(x + (w - door_w) / 2 - 0.15, y - 0.18, z0 + 0.7 + min(2.6, wall_h * 0.45), door_w + 0.3, 0.22, 0.35, STONE_LIGHT))
    if h >= 9 and w >= 6 and not civic:
        ww, wh = 1.15, 1.55
        zx = z0 + 3.5
        left = x + max(0.7, w * 0.16)
        right = x + w - max(0.7, w * 0.16) - ww
        parts.append(box(left, y - 0.16, zx, ww, 0.22, wh, SCREEN))
        if w >= 10:
            parts.append(box(right, y - 0.16, zx, ww, 0.22, wh, SCREEN))
        if h >= 18:
            parts.append(box(left, y - 0.16, zx + 4.1, ww, 0.22, wh, SCREEN))
            if w >= 10:
                parts.append(box(right, y - 0.16, zx + 4.1, ww, 0.22, wh, SCREEN))
        if h >= 28:
            parts.append(box(left, y - 0.16, zx + 8.2, ww, 0.22, wh, SCREEN))
            if w >= 10:
                parts.append(box(right, y - 0.16, zx + 8.2, ww, 0.22, wh, SCREEN))
    if h >= 16 and not civic:
        parts.append(box(x + 0.35, y - 0.18, z0 + 0.7, 0.65, 0.22, wall_h - 0.4, STONE_LIGHT))
        parts.append(box(x + w - 1.0, y - 0.18, z0 + 0.7, 0.65, 0.22, wall_h - 0.4, STONE_LIGHT))
    if h >= 18 and not civic:
        parts.append(box(x - 0.15, y - 0.15, z0 + 0.7 + wall_h * 0.48, w + 0.3, d + 0.3, 0.35, STONE_LIGHT))


def add_column(parts: list[dict], x: float, y: float, z0: float, r: float, h: float) -> None:
    parts.append(cyl(x, y, z0, r + 0.55, 1.1, STONE_LIGHT))
    parts.append(cyl(x, y, z0 + 1.1, r, h - 2.6, STONE))
    parts.append(box(x - r - 0.7, y - r - 0.7, z0 + h - 1.5, 2 * r + 1.4, 2 * r + 1.4, 1.1, STONE_LIGHT))
    parts.append(cyl(x - r - 0.15, y, z0 + h - 1.7, 0.55, 0.7, GOLD))
    parts.append(cyl(x + r + 0.15, y, z0 + h - 1.7, 0.55, 0.7, GOLD))


def add_arch(parts: list[dict], arch: dict, road_w: float, z0: float) -> None:
    x, y, w, d, h = arch["x"], arch["y"], arch["w"], arch["d"], arch["h"]
    clear_h = arch["clear_h"]
    if d >= w:
        pier = max((d - road_w) / 2, 0.8)
        parts.append(box(x, y, z0, w, pier, h, GOLD))
        parts.append(box(x, y + d - pier, z0, w, pier, h, GOLD))
        parts.append(box(x - 0.3, y, z0 + clear_h, w + 0.6, d, h - clear_h, GOLD))
    else:
        pier = max((w - road_w) / 2, 0.8)
        parts.append(box(x, y, z0, pier, d, h, GOLD))
        parts.append(box(x + w - pier, y, z0, pier, d, h, GOLD))
        parts.append(box(x, y - 0.3, z0 + clear_h, w, d + 0.6, h - clear_h, GOLD))


def add_parking(parts: list[dict], lot: dict, z0: float) -> None:
    parts.append(box(lot["x"], lot["y"], z0, lot["w"], lot["d"], 0.35, PARK))
    stalls = int(lot.get("stalls", 4))
    aisle = lot.get("aisle", "south")
    inset = 0.55
    if lot["w"] >= lot["d"]:
        for i in range(1, stalls):
            xx = lot["x"] + lot["w"] * i / stalls
            parts.append(box(xx - 0.12, lot["y"] + inset, z0 + 0.35, 0.24, lot["d"] - 2 * inset, 0.1, MARK))
        yy = lot["y"] + lot["d"] - inset - 0.12 if aisle == "south" else lot["y"] + inset
        parts.append(box(lot["x"] + inset, yy, z0 + 0.35, lot["w"] - 2 * inset, 0.24, 0.1, MARK))
    else:
        for i in range(1, stalls):
            yy = lot["y"] + lot["d"] * i / stalls
            parts.append(box(lot["x"] + inset, yy - 0.12, z0 + 0.35, lot["w"] - 2 * inset, 0.24, 0.1, MARK))
        xx = lot["x"] + lot["w"] - inset - 0.12 if aisle == "west" else lot["x"] + inset
        parts.append(box(xx, lot["y"] + inset, z0 + 0.35, 0.24, lot["d"] - 2 * inset, 0.1, MARK))


def build_parts(layout: dict) -> list[dict]:
    plinth = layout["plinth"]
    road = layout["road"]
    display = layout["display"]
    terrace = layout["terrace"]
    monument = layout["monument"]
    car = layout["car"]
    z0 = plinth["h"]
    terrace = layout["left_terrace"]
    rise = terrace["rise"]
    terrace_end = terrace["x"] + terrace["w"]
    ramp_run = terrace["ramp_run"]
    rad = road["radius"]
    parts: list[dict] = [
        box(plinth["x"], plinth["y"], 0, plinth["w"], plinth["d"], plinth["h"], PLINTH),
        box(terrace["x"], terrace["y"], z0, terrace["w"] - ramp_run, terrace["d"], rise, STONE_DARK),
        box(road["left"] + rad, road["front"], z0, road["right"] - road["left"] - 2 * rad, road["width"], 0.55, ROAD),
        box(road["left"] + rad, road["back"] - road["width"], z0, road["right"] - road["left"] - 2 * rad, road["width"], 0.55, ROAD),
        box(road["left"], road["front"] + rad, z0, road["width"], road["back"] - road["front"] - 2 * rad, 0.55, ROAD),
        box(road["right"] - road["width"], road["front"] + rad, z0, road["width"], road["back"] - road["front"] - 2 * rad, 0.55, ROAD),
        cyl(road["left"] + rad, road["front"] + rad, z0, rad, 0.55, ROAD),
        cyl(road["right"] - rad, road["front"] + rad, z0, rad, 0.55, ROAD),
        cyl(road["left"] + rad, road["back"] - rad, z0, rad, 0.55, ROAD),
        cyl(road["right"] - rad, road["back"] - rad, z0, rad, 0.55, ROAD),
        box(
            road["left"] + road["width"],
            road["front"] + road["width"],
            z0,
            road["right"] - road["left"] - 2 * road["width"],
            road["back"] - road["front"] - 2 * road["width"],
            0.4,
            COURT,
        ),
        box(
            layout["terrace"]["x"],
            layout["terrace"]["y"],
            z0 + rise,
            layout["terrace"]["w"],
            layout["terrace"]["d"],
            0.7,
            STONE_DARK,
        ),
    ]
    sidewalk = layout["meta"]["sidewalk_mm"]
    left_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "left")
    road_south = left_exit["y"] - sidewalk
    road_north = left_exit["y"] + left_exit["d"] + sidewalk
    ramp_start = terrace_end - ramp_run
    parts.append(box(ramp_start, terrace["y"], z0, ramp_run, road_south - terrace["y"], rise, STONE_DARK))
    parts.append(
        box(ramp_start, road_north, z0, ramp_run, terrace["y"] + terrace["d"] - road_north, rise, STONE_DARK)
    )
    parts.append(ramp(ramp_start, road_south, z0, ramp_run, road_north - road_south, rise, rise, STONE_DARK))
    for exit_ in layout["exit"]:
        if exit_["name"] == "left":
            parts.append(box(exit_["x"], exit_["y"], z0 + rise, ramp_start - exit_["x"], exit_["d"], 0.55, ROAD))
            parts.append(ramp(ramp_start, exit_["y"], z0, ramp_run, exit_["d"], rise, 0.55, ROAD))
            if exit_["x"] + exit_["w"] > terrace_end:
                parts.append(
                    box(terrace_end, exit_["y"], z0, exit_["x"] + exit_["w"] - terrace_end, exit_["d"], 0.55, ROAD)
                )
            for side_y in (exit_["y"] - sidewalk, exit_["y"] + exit_["d"]):
                parts.append(box(exit_["x"], side_y, z0 + rise, ramp_start - exit_["x"], sidewalk, 0.4, STONE))
                parts.append(ramp(ramp_start, side_y, z0, ramp_run, sidewalk, rise, 0.4, STONE))
                if exit_["x"] + exit_["w"] > terrace_end:
                    parts.append(
                        box(
                            terrace_end,
                            side_y,
                            z0,
                            exit_["x"] + exit_["w"] - terrace_end,
                            sidewalk,
                            0.4,
                            STONE,
                        )
                    )
        else:
            parts.append(box(exit_["x"], exit_["y"], z0, exit_["w"], exit_["d"], 0.55, ROAD))
    for lot in layout.get("parking", []):
        add_parking(parts, lot, ground_z(layout, lot["x"] + lot["w"] / 2))
    mx = monument["cx"] - monument["platform_w"] / 2
    my = monument["cy"] - monument["platform_d"] / 2
    parts.append(box(mx, my, z0, monument["platform_w"], monument["platform_d"], 1.2, STONE_DARK))
    parts.append(box(mx + 1.2, my + 1.2, z0 + 1.2, monument["platform_w"] - 2.4, monument["platform_d"] - 2.4, 0.6, STONE))
    for dx in (-monument["span_x"] / 2, monument["span_x"] / 2):
        for dy in (-monument["span_y"] / 2, monument["span_y"] / 2):
            add_column(parts, monument["cx"] + dx, monument["cy"] + dy, z0 + 1.8, monument["column_r"], monument["column_h"])
    roof_z = z0 + 1.8 + monument["column_h"]
    roof_w = monument["span_x"] + 2 * monument["column_r"] + 3.2
    roof_d = monument["span_y"] + 2 * monument["column_r"] + 3.2
    roof_x = monument["cx"] - roof_w / 2
    roof_y = monument["cy"] - roof_d / 2
    parts.append(box(roof_x, roof_y, roof_z, roof_w, roof_d, 1.1, STONE_LIGHT))
    parts.append(box(roof_x + 0.5, roof_y + 0.5, roof_z + 1.1, roof_w - 1.0, roof_d - 1.0, 0.8, STONE))
    parts.append(box(roof_x - 0.4, roof_y - 0.4, roof_z + 1.9, roof_w + 0.8, roof_d + 0.8, 0.7, STONE_LIGHT))
    parts.append(box(roof_x + 1.6, roof_y + 1.6, roof_z + 2.6, roof_w - 3.2, roof_d - 3.2, monument["roof_h"] - 2.6, STONE))
    parts.append(cyl(monument["cx"], monument["cy"], roof_z + monument["roof_h"], 1.3, 1.2, GOLD))
    parts.append(cyl(monument["cx"], monument["cy"], z0 + 1.8, 2.2, 1.4, STONE_LIGHT))
    display_z = ground_z(layout, display["x"] + display["w"] / 2)
    add_building(parts, display, display_z, STONE)
    parts.append(
        box(
            display["x"] + display["screen_inset_x"],
            display["y"] - 0.35,
            display_z + display["screen_inset_z"],
            display["screen_w"],
            0.4,
            display["screen_h"],
            SCREEN,
        )
    )
    for filler in layout["filler"]:
        color = TOWER if filler.get("kind") == "tower" else STONE
        add_building(parts, filler, ground_z(layout, filler["x"] + filler["w"] / 2), color)
    for stop in layout["stop"]:
        add_building(parts, stop, ground_z(layout, stop["x"] + stop["w"] / 2), STONE_LIGHT)
    for arch in layout["arch"]:
        add_arch(parts, arch, road["width"], z0)
    for lamp in layout.get("lamp", []):
        lamp_z = ground_z(layout, lamp["x"])
        parts.append(cyl(lamp["x"], lamp["y"], lamp_z, 0.4, 6.6, LAMP))
        parts.append(cyl(lamp["x"], lamp["y"], lamp_z + 6.6, 0.75, 1.1, GOLD))
    parts.append(
        box(car["cx"] - car["w"] / 2, car["cy"] - car["d"] / 2, z0 + 0.55, car["w"], car["d"], car["h"], CAR)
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
        elif part["kind"] == "gable":
            x, y, z = part["x"], part["y"], part["z"]
            w, d, h = part["w"], part["d"], part["h"]
            if part.get("axis", "x") == "y":
                mid = x + w / 2
                lines.append(
                    "color({color}) polyhedron(points=["
                    f"[{x:.3f},{y:.3f},{z:.3f}],[{x + w:.3f},{y:.3f},{z:.3f}],"
                    f"[{x + w:.3f},{y + d:.3f},{z:.3f}],[{x:.3f},{y + d:.3f},{z:.3f}],"
                    f"[{mid:.3f},{y:.3f},{z + h:.3f}],[{mid:.3f},{y + d:.3f},{z + h:.3f}]"
                    "], faces=[[0,1,2,3],[0,4,5,3],[1,2,5,4],[0,1,4],[3,5,2]]);".format(
                        color=color
                    )
                )
            else:
                mid = y + d / 2
                lines.append(
                    "color({color}) polyhedron(points=["
                    f"[{x:.3f},{y:.3f},{z:.3f}],[{x + w:.3f},{y:.3f},{z:.3f}],"
                    f"[{x + w:.3f},{y + d:.3f},{z:.3f}],[{x:.3f},{y + d:.3f},{z:.3f}],"
                    f"[{x:.3f},{mid:.3f},{z + h:.3f}],[{x + w:.3f},{mid:.3f},{z + h:.3f}]"
                    "], faces=[[0,1,2,3],[0,1,5,4],[3,4,5,2],[0,4,3],[1,2,5]]);".format(
                        color=color
                    )
                )
        elif part["kind"] == "ramp":
            x, y, z = part["x"], part["y"], part["z"]
            run, d, rise, h = part["run"], part["d"], part["rise"], part["h"]
            lines.append(
                "color({color}) polyhedron(points=["
                f"[{x:.3f},{y:.3f},{z:.3f}],[{x + run:.3f},{y:.3f},{z:.3f}],"
                f"[{x + run:.3f},{y + d:.3f},{z:.3f}],[{x:.3f},{y + d:.3f},{z:.3f}],"
                f"[{x:.3f},{y:.3f},{z + rise + h:.3f}],[{x + run:.3f},{y:.3f},{z + h:.3f}],"
                f"[{x + run:.3f},{y + d:.3f},{z + h:.3f}],[{x:.3f},{y + d:.3f},{z + rise + h:.3f}]"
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
    return {"units": "mm", "parts": build_parts(layout)}


def write_scad(path: Path, layout: dict | None = None) -> Path:
    layout = layout or load_layout()
    path.write_text(to_scad(build_parts(layout)))
    return path


def main() -> None:
    print(json.dumps(scene(), indent=2))


if __name__ == "__main__":
    main()
