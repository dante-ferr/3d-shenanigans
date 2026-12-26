#!/usr/bin/env python3
"""Render a to-scale plan and front elevation from layout.toml."""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path

SCALE = 8  # px per mm
MARGIN = 56
CONCEPTS = Path(__file__).resolve().parents[1]
ROOT = CONCEPTS.parents[1]
LAYOUT = ROOT / "layout.toml"
MODEL = ROOT / "cad" / "model.py"
OUT = CONCEPTS / "current" / "drawings"
sys.path.insert(0, str(ROOT / "cad"))
import model  # noqa: E402


def load_layout() -> dict:
    with LAYOUT.open("rb") as fh:
        return tomllib.load(fh)


def write_atomic(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


def sx(x: float) -> float:
    return MARGIN + x * SCALE


def sy(y: float, depth: float) -> float:
    return MARGIN + (depth - y) * SCALE


def rect(x, y, w, h, depth, fill, stroke="#1b1b1b", sw=1.2):
    return (
        f'<rect x="{sx(x):.1f}" y="{sy(y + h, depth):.1f}" width="{w * SCALE:.1f}" '
        f'height="{h * SCALE:.1f}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}"/>'
    )


def label(x, y, depth, text, size=11, anchor="middle", fill="#1b1b1b"):
    return (
        f'<text x="{sx(x):.1f}" y="{sy(y, depth):.1f}" font-size="{size}" '
        f'text-anchor="{anchor}" fill="{fill}" font-family="sans-serif">{text}</text>'
    )


def dim_h(x1, x2, y, depth, text):
    ypx = sy(y, depth)
    return "\n".join(
        [
            f'<line x1="{sx(x1):.1f}" y1="{ypx:.1f}" x2="{sx(x2):.1f}" y2="{ypx:.1f}" '
            f'stroke="#444" stroke-width="1"/>',
            f'<text x="{(sx(x1) + sx(x2)) / 2:.1f}" y="{ypx - 6:.1f}" font-size="11" '
            f'text-anchor="middle" fill="#222" font-family="sans-serif">{text}</text>',
        ]
    )


def dim_v(x, y1, y2, depth, text):
    xpx = sx(x)
    return "\n".join(
        [
            f'<line x1="{xpx:.1f}" y1="{sy(y1, depth):.1f}" x2="{xpx:.1f}" '
            f'y2="{sy(y2, depth):.1f}" stroke="#444" stroke-width="1"/>',
            f'<text x="{xpx - 8:.1f}" y="{(sy(y1, depth) + sy(y2, depth)) / 2:.1f}" '
            f'font-size="11" text-anchor="end" fill="#222" font-family="sans-serif">{text}</text>',
        ]
    )


def parking_marks(lot, depth):
    x, y, w, d = lot["x"], lot["y"], lot["w"], lot["d"]
    stalls = int(lot.get("stalls", 4))
    aisle = lot.get("aisle", "south")
    inset = 0.55
    stroke = "#ece7da"
    parts = [rect(x, y, w, d, depth, "#2a3036", "#8a8175", 1)]
    if w >= d:
        for i in range(1, stalls):
            xx = x + w * i / stalls
            parts.append(
                f'<line x1="{sx(xx):.1f}" y1="{sy(y + inset, depth):.1f}" '
                f'x2="{sx(xx):.1f}" y2="{sy(y + d - inset, depth):.1f}" '
                f'stroke="{stroke}" stroke-width="1.3"/>'
            )
        yy = y + d - inset if aisle == "south" else y + inset
        parts.append(
            f'<line x1="{sx(x + inset):.1f}" y1="{sy(yy, depth):.1f}" '
            f'x2="{sx(x + w - inset):.1f}" y2="{sy(yy, depth):.1f}" '
            f'stroke="{stroke}" stroke-width="1.3"/>'
        )
    else:
        for i in range(1, stalls):
            yy = y + d * i / stalls
            parts.append(
                f'<line x1="{sx(x + inset):.1f}" y1="{sy(yy, depth):.1f}" '
                f'x2="{sx(x + w - inset):.1f}" y2="{sy(yy, depth):.1f}" '
                f'stroke="{stroke}" stroke-width="1.3"/>'
            )
        xx = x + w - inset if aisle == "west" else x + inset
        parts.append(
            f'<line x1="{sx(xx):.1f}" y1="{sy(y + inset, depth):.1f}" '
            f'x2="{sx(xx):.1f}" y2="{sy(y + d - inset, depth):.1f}" '
            f'stroke="{stroke}" stroke-width="1.3"/>'
        )
    return parts


def rounded_rect_d(l, b, r, t, rad, depth):
    x, y = sx(l), sy(t, depth)
    w, h = (r - l) * SCALE, (t - b) * SCALE
    rr = rad * SCALE
    return (
        f"M {x + rr:.1f} {y:.1f} H {x + w - rr:.1f} "
        f"A {rr:.1f} {rr:.1f} 0 0 1 {x + w:.1f} {y + rr:.1f} "
        f"V {y + h - rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {x + w - rr:.1f} {y + h:.1f} "
        f"H {x + rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {x:.1f} {y + h - rr:.1f} "
        f"V {y + rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {x + rr:.1f} {y:.1f} Z"
    )


def rounded_rect_path(l, b, r, t, rad, depth):
    return f'<path d="{rounded_rect_d(l, b, r, t, rad, depth)}"'


def poly_path(points, depth):
    cmds = [f"M {sx(points[0][0]):.1f} {sy(points[0][1], depth):.1f}"]
    for x, y in points[1:]:
        cmds.append(f"L {sx(x):.1f} {sy(y, depth):.1f}")
    cmds.append("Z")
    return f'<path d="{" ".join(cmds)}"'


def rounded_rect_ring(l, b, r, t, rad, inner_l, inner_b, inner_r, inner_t, inner_rad, depth):
    return (
        f'<path fill-rule="evenodd" d="{rounded_rect_d(l, b, r, t, rad, depth)} '
        f'{rounded_rect_d(inner_l, inner_b, inner_r, inner_t, inner_rad, depth)}"'
    )


def plan_svg(layout: dict) -> str:
    plinth = layout["plinth"]
    apron = layout["apron"]
    depth = plinth["d"]
    road = layout["road"]
    display = model.display_pose(layout)
    loads = layout["load"]
    terrace = layout["terrace"]
    monument = layout["monument"]
    clock = model.monument_pose(layout)
    car = layout["car"]
    inner_l = road["left"] + road["width"]
    inner_r = road["right"] - road["width"]
    inner_f = road["front"] + road["width"]
    inner_b = road["back"] - road["width"]
    w = MARGIN * 2 + plinth["w"] * SCALE
    extra_front = max(12.0, -model.display_pose(layout)["y"] + 8.0, -apron["y"] + 8.0)
    h = MARGIN * 2 + (depth + extra_front) * SCALE + 28
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#f4f0e6"/>',
        rect(apron["x"], apron["y"], display["x"] - apron["x"], apron["d"], depth, "#2c3138", "#111", 2),
        rect(
            display["x"] + display["w"],
            apron["y"],
            model.apron_terrace_x(layout) - (display["x"] + display["w"]),
            apron["d"],
            depth,
            "#2c3138",
            "#111",
            2,
        ),
        rect(
            model.apron_terrace_x(layout),
            apron["y"],
            apron["x"] + apron["w"] - model.apron_terrace_x(layout),
            apron["d"],
            depth,
            "#343a42",
            "#111",
            2,
        ),
        rect(
            display["x"],
            apron["y"],
            display["w"],
            max(display["y"] - apron["y"], 0),
            depth,
            "#2c3138",
            "#111",
            2,
        ),
        rect(plinth["x"], plinth["y"], plinth["w"], plinth["d"], depth, "#2c3138", "#111", 2),
        rect(
            layout["left_terrace"]["x"],
            layout["left_terrace"]["y"],
            layout["left_terrace"]["w"],
            layout["left_terrace"]["d"],
            depth,
            "#343a42",
            "#8a8175",
            1,
        ),
    ]
    sidewalk = layout["meta"]["sidewalk_mm"]
    left_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "left")
    right_exit = next(exit_ for exit_ in layout["exit"] if exit_["name"] == "front-right")
    # Draw every sidewalk first, then every road. The roads carve the openings,
    # and the leftover sidewalk wraps each exit junction.
    parts += [
        rounded_rect_path(
            road["left"] - sidewalk,
            road["front"] - sidewalk,
            road["right"] + sidewalk,
            road["back"] + sidewalk,
            road["radius"] + sidewalk,
            depth,
        )
        + ' fill="#6d6558" stroke="#8a8175" stroke-width="1"/>',
        rect(
            left_exit["x"],
            left_exit["y"] - sidewalk,
            left_exit["w"],
            left_exit["d"] + 2 * sidewalk,
            depth,
            "#6d6558",
            "none",
            0,
        ),
        rect(
            right_exit["x"] - sidewalk,
            model.apron_curve_start_y(layout),
            right_exit["w"] + 2 * sidewalk,
            right_exit["y"] + right_exit["d"] - model.apron_curve_start_y(layout),
            depth,
            "#6d6558",
            "none",
            0,
        ),
        rounded_rect_path(road["left"], road["front"], road["right"], road["back"], road["radius"], depth)
        + ' fill="#3a414c" stroke="#c9a227" stroke-width="1.4"/>',
        rounded_rect_path(inner_l, inner_f, inner_r, inner_b, max(road["radius"] - road["width"], 4), depth)
        + ' fill="#6d6558" stroke="#8a8175" stroke-width="1"/>',
    ]
    for exit_ in layout["exit"]:
        if exit_["name"] == "front-right":
            curve_y = model.apron_curve_start_y(layout)
            parts.append(
                rect(
                    exit_["x"],
                    curve_y,
                    exit_["w"],
                    exit_["y"] + exit_["d"] - curve_y,
                    depth,
                    "#3a414c",
                    "#c9a227",
                    1,
                )
            )
        else:
            parts.append(rect(exit_["x"], exit_["y"], exit_["w"], exit_["d"], depth, "#3a414c", "#c9a227", 1))
        if exit_["name"] == "left":
            ramp_x = (
                layout["left_terrace"]["x"]
                + layout["left_terrace"]["w"]
                - layout["left_terrace"]["ramp_run"]
            )
            parts.append(
                rect(
                    ramp_x,
                    exit_["y"],
                    layout["left_terrace"]["ramp_run"],
                    exit_["d"],
                    depth,
                    "#4a4338",
                    "#c9a227",
                    1,
                )
            )
    parts += [
        rounded_rect_path(
            inner_l + sidewalk,
            inner_f + sidewalk,
            inner_r - sidewalk,
            inner_b - sidewalk,
            max(road["radius"] - road["width"] - sidewalk, 2),
            depth,
        )
        + ' fill="#2c3138" stroke="#c9a227" stroke-width="1"/>',
        rounded_rect_ring(
            road["left"],
            road["front"],
            road["right"],
            road["back"],
            road["radius"],
            inner_l,
            inner_f,
            inner_r,
            inner_b,
            max(road["radius"] - road["width"], 4),
            depth,
        )
        + ' fill="#3a414c" stroke="#c9a227" stroke-width="1.4"/>',
    ]
    for exit_ in layout["exit"]:
        if exit_["name"] == "front-right":
            curve_y = model.apron_curve_start_y(layout)
            parts.append(
                rect(
                    exit_["x"],
                    curve_y,
                    exit_["w"],
                    exit_["y"] + exit_["d"] - curve_y,
                    depth,
                    "#3a414c",
                    "#c9a227",
                    1,
                )
            )
        else:
            parts.append(rect(exit_["x"], exit_["y"], exit_["w"], exit_["d"], depth, "#3a414c", "#c9a227", 1))
        if exit_["name"] == "left":
            ramp_x = (
                layout["left_terrace"]["x"]
                + layout["left_terrace"]["w"]
                - layout["left_terrace"]["ramp_run"]
            )
            parts.append(
                rect(
                    ramp_x,
                    exit_["y"],
                    layout["left_terrace"]["ramp_run"],
                    exit_["d"],
                    depth,
                    "#4a4338",
                    "#c9a227",
                    1,
                )
            )
    parts += [
        *[
            mark
            for lot in layout.get("parking", [])
            for mark in parking_marks(lot, depth)
        ],
        rect(terrace["x"], terrace["y"], terrace["w"], terrace["d"], depth, "#4a4338", "#c9a227", 1),
        rect(
            monument["cx"] - monument["platform_w"] / 2,
            monument["cy"] - monument["platform_d"] / 2,
            monument["platform_w"],
            monument["platform_d"],
            depth,
            "#3a3428",
            "#c9a227",
            1.2,
        ),
        *[
            (
                f'<circle cx="{sx(monument["cx"] + dx):.1f}" cy="{sy(monument["cy"] + dy, depth):.1f}" '
                f'r="{monument["column_r"] * SCALE:.1f}" fill="#cfc3a8" stroke="#6d5610" stroke-width="1"/>'
            )
            for dx in (-monument["span_x"] / 2, monument["span_x"] / 2)
            for dy in (-monument["span_y"] / 2, monument["span_y"] / 2)
        ],
        rect(
            monument["cx"] - (monument["span_x"] + 2 * monument["column_r"] + 3.2) / 2,
            monument["cy"] - (monument["span_y"] + 2 * monument["column_r"] + 3.2) / 2,
            monument["span_x"] + 2 * monument["column_r"] + 3.2,
            monument["span_y"] + 2 * monument["column_r"] + 3.2,
            depth,
            "none",
            "#c9a227",
            1.2,
        ),
        *[
            rect(load["x"], load["y"], load["w"], load["d"], depth, "#d8c7a2", "#3a2f22", 1.4)
            for load in loads
        ],
        *[
            rect(
                load["x"] + load["lantern_inset_x"],
                load["y"],
                load["lantern_w"],
                2.2,
                depth,
                "#2aa8b0",
                "#9eefe8",
                1,
            )
            for load in loads
            if "lantern_w" in load
        ],
        poly_path(model.apron_road_outline(layout, sidewalk), depth)
        + ' fill="#6d6558" stroke="none" stroke-width="0"/>',
        poly_path(model.apron_road_outline(layout), depth)
        + ' fill="#3a414c" stroke="#c9a227" stroke-width="1"/>',
        rect(display["x"] - 2.0, display["y"], 2.0, display["depth"], depth, "#2c3138", "#111", 1.2),
        rect(display["x"], display["y"], display["w"], display["depth"], depth, "#3a3834", "#c8c2b4", 1.2),
        rect(
            display["screen_x"],
            display["y"] + display["border"] * 0.5,
            display["screen_w"],
            display["screen_depth"],
            depth,
            "#1a4f8a",
            "#7ec8ff",
            1,
        ),
        rect(clock["clock_x"], clock["clock_y"], clock["clock_w"], clock["clock_d"], depth, "#ead9a0", "#6d5610", 1),
    ]
    for filler in list(layout["filler"]) + list(layout.get("apron_filler", [])):
        fill = "#b7c4b8" if filler.get("kind") == "tower" else "#c5b89a"
        parts.append(rect(filler["x"], filler["y"], filler["w"], filler["d"], depth, fill, "#5c5346", 1))
        parts.append(
            label(
                filler["x"] + filler["w"] / 2,
                filler["y"] + filler["d"] / 2 - 0.6,
                depth,
                filler.get("label", filler["name"]),
                7,
                fill="#243028",
            )
        )
    feature = layout.get("apron_feature")
    if feature:
        parts.append(rect(feature["x"], feature["y"], feature["w"], feature["d"], depth, "#c46a48", "#6d5610", 1.2))
        parts.append(
            label(
                feature["x"] + feature["w"] / 2,
                feature["y"] + feature["d"] / 2 - 0.6,
                depth,
                feature.get("label", "F4"),
                7,
                fill="#f4e6dc",
            )
        )
    for stop in layout["stop"]:
        parts.append(rect(stop["x"], stop["y"], stop["w"], stop["d"], depth, "#e2d3b0", "#3a2f22", 1.2))
        parts.append(
            label(stop["x"] + stop["w"] / 2, stop["y"] + stop["d"] / 2 - 1.2, depth, str(stop["id"]), 10, fill="#3a2f22")
        )
        parts.append(
            f'<circle cx="{sx(stop["cx"]):.1f}" cy="{sy(stop["cy"], depth):.1f}" '
            f'r="{0.9 * SCALE:.1f}" fill="none" stroke="#f0d27a" stroke-width="1.4"/>'
        )
        parts.append(label(stop["cx"], stop["cy"] - 1.5, depth, str(stop["id"]), 7, fill="#f0d27a"))
    for arch in layout["arch"]:
        parts.append(rect(arch["x"], arch["y"], arch["w"], arch["d"], depth, "#c9a227", "#6d5610", 1.2))
        parts.append(
            label(arch["x"] + arch["w"] / 2, arch["y"] + arch["d"] / 2 - 0.8, depth, "arch", 8, fill="#3a2f22")
        )
    for lamp in layout.get("lamp", []):
        parts.append(
            f'<circle cx="{sx(lamp["x"]):.1f}" cy="{sy(lamp["y"], depth):.1f}" '
            f'r="{0.7 * SCALE:.1f}" fill="#e6c15a" stroke="#6d5610" stroke-width="0.8"/>'
        )
    car_x = car["cx"] - car["w"] / 2
    car_y = car["cy"] - car["d"] / 2
    parts += [
        rect(car_x, car_y, car["w"], car["d"], depth, "#efe6d2", "#333", 1),
        *[
            label(
                load["x"] + load["w"] / 2,
                load["y"] + load["d"] / 2,
                depth,
                load.get("label", "LOAD"),
                10,
                fill="#3a2f22",
            )
            for load in loads
        ],
        *[
            label(
                load["x"] + load["lantern_inset_x"] + load["lantern_w"] / 2,
                load["y"] + 1.4,
                depth,
                "meter",
                8,
                fill="#d7fffb",
            )
            for load in loads
            if "lantern_w" in load
        ],
        label(display["x"] + display["w"] / 2, display["y"] + display["depth"] / 2, depth, "screen", 8, fill="#dcecff"),
        label(monument["cx"], monument["cy"] - 0.6, depth, "clock", 8, fill="#d7dde4"),
        label(car["cx"], car["cy"] - 0.4, depth, "car", 9, fill="#222"),
        dim_h(0, plinth["w"], display["y"] - 4.0, depth, "150 mm"),
        dim_v(-4.5, apron["y"], depth, depth, f"{plinth['d'] - apron['y']:.0f} mm"),
        f'<text x="{w / 2:.1f}" y="{h - 16}" font-size="13" text-anchor="middle" '
        f'fill="#222" font-family="sans-serif">Plan r16, 8 px = 1 mm. Front is at the bottom. '
        f'Top-left is the back-left corner. Rings mark car stops.</text>',
        "</svg>",
    ]
    return "\n".join(parts)


def front_svg(layout: dict) -> str:
    scale = 8
    margin = 56
    plinth = layout["plinth"]
    apron = layout["apron"]
    display = model.display_pose(layout)
    loads = layout["load"]
    rise = layout["left_terrace"]["rise"]
    terrace_end = layout["left_terrace"]["x"] + layout["left_terrace"]["w"]
    height_mm = plinth["h"] + rise + max(load["h"] for load in loads)
    w = margin * 2 + plinth["w"] * scale
    h = margin * 2 + height_mm * scale + 24

    def fx(x):
        return margin + x * scale

    def fz(z):
        return margin + (height_mm - z) * scale

    def frect(x, z, ww, hh, fill, stroke="#1b1b1b"):
        return (
            f'<rect x="{fx(x):.1f}" y="{fz(z + hh):.1f}" width="{ww * scale:.1f}" '
            f'height="{hh * scale:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
        )

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#f4f0e6"/>',
        frect(0, 0, plinth["w"], plinth["h"], "#2c3138", "#111"),
        frect(0, 0, model.apron_terrace_x(layout), apron["h"], "#2c3138", "#111"),
        frect(
            model.apron_terrace_x(layout),
            0,
            apron["w"] - model.apron_terrace_x(layout),
            plinth["h"],
            "#343a42",
            "#111",
        ),
        frect(0, plinth["h"], terrace_end, rise, "#343a42", "#8a8175"),
        *[
            frect(load["x"], plinth["h"] + rise, load["w"], load["h"], "#d8c7a2", "#3a2f22")
            for load in loads
        ],
        *[
            frect(
                load["x"] + load["lantern_inset_x"],
                plinth["h"] + rise + load["lantern_inset_z"],
                load["lantern_w"],
                load["lantern_h"],
                "#2aa8b0",
                "#9eefe8",
            )
            for load in loads
            if "lantern_w" in load
        ],
    ]
    # The screen reaches the front face when the apron ends at the screen.
    if display["y"] <= apron["y"] + 0.1:
        parts += [
            frect(display["x"] - 2.0, display["z"], 2.0, display["rise"], "#2c3138", "#111"),
            frect(display["x"], display["z"], display["w"], display["rise"], "#3a3834", "#c8c2b4"),
            frect(
                display["screen_x"],
                display["screen_z"],
                display["screen_w"],
                display["screen_rise"],
                "#1a4f8a",
                "#7ec8ff",
            ),
        ]
    for stop in layout["stop"]:
        if stop["y"] <= 16:
            z = plinth["h"] + (rise if stop["x"] + stop["w"] / 2 <= terrace_end else 0)
            parts.append(frect(stop["x"], z, stop["w"], stop["h"], "#e2d3b0"))
    for filler in layout["filler"]:
        if filler["y"] <= 16:
            fill = "#b7c4b8" if filler.get("kind") == "tower" else "#c5b89a"
            z = plinth["h"] + (rise if filler["x"] + filler["w"] / 2 <= terrace_end else 0)
            parts.append(frect(filler["x"], z, filler["w"], filler["h"], fill))
    for filler in layout.get("apron_filler", []):
        z = model.apron_item_z(layout, filler) + layout["meta"]["curb_mm"]
        parts.append(frect(filler["x"], z, filler["w"], filler["h"], "#c5b89a"))
    feature = layout.get("apron_feature")
    if feature:
        z = model.apron_item_z(layout, feature) + layout["meta"]["curb_mm"]
        parts.append(frect(feature["x"], z, feature["w"], feature["h"], "#c46a48", "#6d5610"))
    parts += [
        *(
            [
                f'<text x="{fx(display["x"] + display["w"] / 2):.1f}" y="{fz(display["z"] + display["rise"] / 2):.1f}" '
                f'font-size="11" text-anchor="middle" fill="#dcecff" font-family="sans-serif">40.8 x 30.6, 30 deg</text>'
            ]
            if display["y"] <= apron["y"] + 0.1
            else []
        ),
        f'<text x="{w / 2:.1f}" y="{h - 14}" font-size="13" text-anchor="middle" '
        f'fill="#222" font-family="sans-serif">Front elevation. The apron ends at the screen. '
        f'The load pair reads behind the front stops.</text>',
        "</svg>",
    ]
    return "\n".join(parts)


def write_drawings(layout: dict | None = None) -> tuple[Path, Path]:
    layout = layout or load_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    plan = OUT / "plan.svg"
    front = OUT / "front.svg"
    write_atomic(plan, plan_svg(layout))
    write_atomic(front, front_svg(layout))
    return plan, front


def drawings_stale() -> bool:
    sources = (LAYOUT, MODEL, Path(__file__).resolve())
    newest = max(path.stat().st_mtime_ns for path in sources)
    for name in ("plan.svg", "front.svg"):
        path = OUT / name
        if not path.exists() or path.stat().st_mtime_ns < newest:
            return True
    return False


def ensure_drawings() -> None:
    if drawings_stale():
        write_drawings()


def main() -> None:
    write_drawings()


if __name__ == "__main__":
    main()
