"""Front elevation to-scale SVG renderer."""

from __future__ import annotations

from diorama import DioramaLayout

from .canvas import SvgCanvas

SCALE = 8
MARGIN = 56


class FrontDrawing:
    """Renders front.svg from a DioramaLayout."""

    def __init__(self, layout: DioramaLayout) -> None:
        self.layout = layout
        plinth = layout.plinth
        rise = layout.left_terrace["rise"]
        self.height_mm = plinth["h"] + rise + max(load["h"] for load in layout.data["load"])
        self.canvas = SvgCanvas(
            scale=SCALE,
            left_margin=MARGIN,
            top_margin=MARGIN,
            height_mm=self.height_mm,
        )

    def render(self) -> str:
        L, c = self.layout, self.canvas
        plinth, apron, display = L.plinth, L.apron, L.display_pose
        loads = L.data["load"]
        rise = L.left_terrace["rise"]
        terrace_end = L.left_terrace["x"] + L.left_terrace["w"]
        terrace_x = L.apron_terrace_x
        w = MARGIN * 2 + plinth["w"] * SCALE
        h = MARGIN * 2 + self.height_mm * SCALE + 24

        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
            '<rect width="100%" height="100%" fill="#f4f0e6"/>',
            c.rect(0, 0, plinth["w"], plinth["h"], "#2c3138", "#111"),
            c.rect(0, 0, terrace_x, apron["h"], "#2c3138", "#111"),
            c.rect(terrace_x, 0, apron["w"] - terrace_x, plinth["h"], "#343a42", "#111"),
            c.rect(0, plinth["h"], terrace_end, rise, "#343a42", "#8a8175"),
            *[c.rect(load["x"], plinth["h"] + rise, load["w"], load["h"], "#d8c7a2", "#3a2f22") for load in loads],
            *[
                c.rect(load["x"] + load["display_inset_x"], plinth["h"] + rise + load["display_inset_z"], load["display_w"], load["display_h"], "#3a3834", "#c8c2b4")
                for load in loads
                if "display_w" in load
            ],
            *[
                c.rect(
                    load["x"] + load["display_inset_x"] + (load["display_w"] - load["screen_w"]) / 2,
                    plinth["h"] + rise + load["display_inset_z"] + (load["display_h"] - load["screen_h"]) / 2,
                    load["screen_w"],
                    load["screen_h"],
                    "#1a4f8a",
                    "#7ec8ff",
                )
                for load in loads
                if "display_w" in load
            ],
        ]
        if display["y"] <= apron["y"] + 0.1:
            parts += [
                c.rect(display["x"] - 2.0, display["z"], 2.0, display["rise"], "#2c3138", "#111"),
                c.rect(display["x"], display["z"], display["w"], display["rise"], "#3a3834", "#c8c2b4"),
                c.rect(display["screen_x"], display["screen_z"], display["screen_w"], display["screen_rise"], "#1a4f8a", "#7ec8ff"),
            ]
        for stop in L.data["stop"]:
            if stop["y"] <= 16:
                z = plinth["h"] + (rise if stop["x"] + stop["w"] / 2 <= terrace_end else 0)
                parts.append(c.rect(stop["x"], z, stop["w"], stop["h"], "#e2d3b0"))
        for filler in L.data["filler"]:
            if filler["y"] <= 16:
                fill = "#b7c4b8" if filler.get("kind") == "tower" else "#c5b89a"
                z = plinth["h"] + (rise if filler["x"] + filler["w"] / 2 <= terrace_end else 0)
                parts.append(c.rect(filler["x"], z, filler["w"], filler["h"], fill))
        for filler in L.data.get("apron_filler", []):
            z = L.apron_item_z(filler) + L.curb
            parts.append(c.rect(filler["x"], z, filler["w"], filler["h"], "#c5b89a"))

        if display["y"] <= apron["y"] + 0.1:
            parts.append(
                c.label(
                    display["x"] + display["w"] / 2,
                    display["z"] + display["rise"] / 2,
                    "40.8 x 30.6, 30 deg",
                    11,
                    fill="#dcecff",
                )
            )
        parts += [
            f'<text x="{w / 2:.1f}" y="{h - 14}" font-size="13" text-anchor="middle" '
            f'fill="#222" font-family="sans-serif">Front elevation. The apron ends at the screen. '
            f'The load pair reads behind the front stops.</text>',
            "</svg>",
        ]
        return "\n".join(parts)
