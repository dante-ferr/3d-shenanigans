#!/usr/bin/env python3
"""Single 3D source facade for the diorama. Reads layout.toml via cad/diorama/."""

from __future__ import annotations

import json
from pathlib import Path

from diorama import (
    DEFAULT_LAYOUT as LAYOUT,
    ROOT,
    STOP_CENTER_TOL_MM,
    CityBuilder,
    DioramaLayout,
    HardwareBuilder,
    ScadExporter,
)


def load_layout() -> dict:
    return DioramaLayout.from_file(LAYOUT).data


def assert_stops_centered(layout: dict | DioramaLayout) -> None:
    DioramaLayout.ensure(layout).assert_stops_centered()


def display_pose(layout: dict | DioramaLayout) -> dict:
    return DioramaLayout.ensure(layout).display_pose


def monument_pose(layout: dict | DioramaLayout) -> dict:
    return DioramaLayout.ensure(layout).monument_pose


def apron_terrace_x(layout: dict | DioramaLayout) -> float:
    return DioramaLayout.ensure(layout).apron_terrace_x


def apron_curve_start_y(layout: dict | DioramaLayout) -> float:
    return DioramaLayout.ensure(layout).apron_curve_start_y


def apron_road_outline(layout: dict | DioramaLayout, grow: float = 0.0):
    return DioramaLayout.ensure(layout).apron_road_outline(grow)


def apron_item_z(layout: dict | DioramaLayout, item: dict) -> float:
    return DioramaLayout.ensure(layout).apron_item_z(item)


def front_right_fillet(layout: dict | DioramaLayout):
    return DioramaLayout.ensure(layout).front_right_fillet


def left_junction_straight_rect(layout: dict | DioramaLayout):
    return DioramaLayout.ensure(layout).left_junction_straight_rect


def cycle_centerline(layout: dict | DioramaLayout):
    return DioramaLayout.ensure(layout).cycle_centerline


def build_parts(layout: dict | DioramaLayout) -> list[dict]:
    return CityBuilder(DioramaLayout.ensure(layout)).build()


def build_hardware_parts(layout: dict | DioramaLayout, *, cutaway: bool = False) -> list[dict]:
    return HardwareBuilder(DioramaLayout.ensure(layout)).build(cutaway=cutaway)


def check_hardware_clearances(layout: dict | DioramaLayout) -> list[str]:
    return HardwareBuilder(DioramaLayout.ensure(layout)).check_clearances()


def to_scad(parts: list[dict]) -> str:
    return ScadExporter.to_scad(parts)


def scene(layout: dict | DioramaLayout | None = None) -> dict:
    inst = DioramaLayout.ensure(layout)
    inst.assert_stops_centered()
    return {"units": "mm", "parts": CityBuilder(inst).build()}


def write_scad(path: Path, layout: dict | DioramaLayout | None = None) -> Path:
    inst = DioramaLayout.ensure(layout)
    return ScadExporter.write_scad(path, CityBuilder(inst).build())


def write_hardware_scad(path: Path, layout: dict | DioramaLayout | None = None, *, cutaway: bool = False) -> Path:
    inst = DioramaLayout.ensure(layout)
    return ScadExporter.write_scad(path, HardwareBuilder(inst).build(cutaway=cutaway))


def render_png(scad: Path, out_png: Path, projection: str, camera: str, imgsize: str = "1600,1000") -> Path:
    return ScadExporter.render_png(scad, out_png, projection, camera, imgsize)


def main() -> None:
    print(json.dumps(scene(), indent=2))


if __name__ == "__main__":
    main()
