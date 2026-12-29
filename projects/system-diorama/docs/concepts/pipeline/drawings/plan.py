"""Top-down to-scale SVG plan renderer."""

from __future__ import annotations

from diorama import DioramaLayout

from .canvas import SvgCanvas

SCALE = 8
MARGIN = 56
LEFT_MARGIN = 100


# Unified convenient assembly codes shared with 3D carved sockets (cad/printable/city.py)
PLAN_CONVENIENT_LABELS: dict[str, str] = {
    "T": "T",
    "N9": "C",
    "E9": "C",
    "B": "W1",
    "W8": "W2",
    "BM": "E1",
    "BR": "E2",
    "RF": "E3",
    "W2": "2",
    "W4": "4",
    "S5": "5",
    "E7": "7",
    "P1": "A1",
    "P2": "A1",
    "P3": "A1",
    "P4": "A2",
    "P5": "A5",
    "P7": "A3",
    "P8": "A3",
    "F4": "A4",
}


class PlanDrawing:
    """Renders plan.svg from a DioramaLayout."""

    def __init__(self, layout: DioramaLayout) -> None:
        self.layout = layout
        self.canvas = SvgCanvas(
            scale=SCALE,
            left_margin=LEFT_MARGIN,
            top_margin=MARGIN,
            height_mm=layout.plinth["d"],
        )

    def render(self) -> str:
        L = self.layout
        plinth, apron, display = L.plinth, L.apron, L.display_pose
        w = LEFT_MARGIN + MARGIN + plinth["w"] * SCALE
        extra_front = max(12.0, -display["y"] + 8.0, -apron["y"] + 8.0)
        h = MARGIN * 2 + (plinth["d"] + extra_front) * SCALE + 28

        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
            '<rect width="100%" height="100%" fill="#f4f0e6"/>',
        ]
        parts += self._draw_plinth_and_apron()
        parts += self._draw_sidewalks_and_roads()
        parts += self._draw_street_markings()
        parts += self._draw_masses()
        parts += self._draw_labels_and_dims(w, h)
        parts.append("</svg>")
        return "\n".join(parts)

    def _draw_plinth_and_apron(self) -> list[str]:
        L, c = self.layout, self.canvas
        plinth, apron, display = L.plinth, L.apron, L.display_pose
        terrace = L.left_terrace
        terrace_x = L.apron_terrace_x
        return [
            c.rect(apron["x"], apron["y"], display["x"] - apron["x"], apron["d"], "#2c3138", "#111", 2),
            c.rect(display["x"] + display["w"], apron["y"], terrace_x - (display["x"] + display["w"]), apron["d"], "#2c3138", "#111", 2),
            c.rect(terrace_x, apron["y"], apron["x"] + apron["w"] - terrace_x, apron["d"], "#343a42", "#111", 2),
            c.rect(display["x"], apron["y"], display["w"], max(display["y"] - apron["y"], 0), "#2c3138", "#111", 2),
            c.rect(plinth["x"], plinth["y"], plinth["w"], plinth["d"], "#2c3138", "#111", 2),
            c.rect(terrace["x"], terrace["y"], terrace["w"], terrace["d"], "#343a42", "#8a8175", 1),
        ]

    def _draw_exits(self) -> list[str]:
        L, c = self.layout, self.canvas
        parts: list[str] = []
        for exit_ in L.data["exit"]:
            if exit_["name"] == "front-right":
                curve_y = L.apron_curve_start_y
                parts.append(c.rect(exit_["x"], curve_y, exit_["w"], exit_["y"] + exit_["d"] - curve_y, "#3a414c", "#c9a227", 1))
            else:
                parts.append(c.rect(exit_["x"], exit_["y"], exit_["w"], exit_["d"], "#3a414c", "#c9a227", 1))
            if exit_["name"] == "left":
                t = L.left_terrace
                ramp_x = t["x"] + t["w"] - t["ramp_run"]
                parts.append(c.rect(ramp_x, exit_["y"], t["ramp_run"], exit_["d"], "#4a4338", "#c9a227", 1))
        return parts

    def _draw_sidewalks_and_roads(self) -> list[str]:
        L, c = self.layout, self.canvas
        road, sidewalk = L.road, L.sidewalk
        inner_l, inner_r = road["left"] + road["width"], road["right"] - road["width"]
        inner_f, inner_b = road["front"] + road["width"], road["back"] - road["width"]
        left_exit, right_exit = L.left_exit, L.right_exit
        fillet_cx, fillet_cy, fillet_r = L.front_right_fillet
        fillet_sw_r = max(fillet_r - sidewalk, 0.4)
        left_sq_x, left_sq_y, left_sq_w, left_sq_d = L.left_junction_straight_rect

        fillet_sw_fill_d = (
            f"M {c.sx(fillet_cx):.1f} {c.sy(fillet_cy):.1f} "
            f"V {c.sy(fillet_cy + fillet_sw_r):.1f} "
            f"A {fillet_sw_r * SCALE:.1f} {fillet_sw_r * SCALE:.1f} 0 0 1 "
            f"{c.sx(fillet_cx + fillet_sw_r):.1f} {c.sy(fillet_cy):.1f} Z"
        )
        fillet_sw_arc_d = (
            f"M {c.sx(fillet_cx):.1f} {c.sy(fillet_cy + fillet_sw_r):.1f} "
            f"A {fillet_sw_r * SCALE:.1f} {fillet_sw_r * SCALE:.1f} 0 0 1 "
            f"{c.sx(fillet_cx + fillet_sw_r):.1f} {c.sy(fillet_cy):.1f}"
        )
        curve_y = L.apron_curve_start_y

        parts = [
            c.rounded_rect_path(road["left"] - sidewalk, road["front"] - sidewalk, road["right"] + sidewalk, road["back"] + sidewalk, road["radius"] + sidewalk)
            + ' fill="#6d6558" stroke="#8a8175" stroke-width="1"/>',
            c.rect(left_exit["x"], left_exit["y"] - sidewalk, left_exit["w"], left_exit["d"] + 2 * sidewalk, "#6d6558", "none", 0),
            c.rect(right_exit["x"] - sidewalk, curve_y, right_exit["w"] + 2 * sidewalk, right_exit["y"] + right_exit["d"] - curve_y, "#6d6558", "none", 0),
            c.rect(fillet_cx, fillet_cy, fillet_r, fillet_r, "#6d6558", "none", 0),
            c.rect(left_sq_x - sidewalk, left_sq_y, sidewalk, left_sq_d, "#6d6558", "none", 0),
            c.line(left_sq_x - sidewalk, left_sq_y + sidewalk, left_sq_x - sidewalk, left_sq_y + left_sq_d, "#8a8175", 1),
            f'<path d="{fillet_sw_fill_d}" fill="#2c3138" stroke="none"/>',
            f'<path d="{fillet_sw_arc_d}" fill="none" stroke="#8a8175" stroke-width="1"/>',
            c.rounded_rect_path(road["left"], road["front"], road["right"], road["back"], road["radius"])
            + ' fill="#3a414c" stroke="#c9a227" stroke-width="1.4"/>',
            c.rounded_rect_path(inner_l, inner_f, inner_r, inner_b, max(road["radius"] - road["width"], 4))
            + ' fill="#6d6558" stroke="#8a8175" stroke-width="1"/>',
        ]
        parts += self._draw_exits()
        parts += [
            c.rounded_rect_path(inner_l + sidewalk, inner_f + sidewalk, inner_r - sidewalk, inner_b - sidewalk, max(road["radius"] - road["width"] - sidewalk, 2))
            + ' fill="#2c3138" stroke="#c9a227" stroke-width="1"/>',
            c.rounded_rect_ring(road["left"], road["front"], road["right"], road["back"], road["radius"], inner_l, inner_f, inner_r, inner_b, max(road["radius"] - road["width"], 4))
            + ' fill="#3a414c" stroke="#c9a227" stroke-width="1.4"/>',
        ]
        parts += self._draw_exits()
        return parts

    def _draw_street_markings(self) -> list[str]:
        L, c = self.layout, self.canvas
        road, monument = L.road, L.monument
        left_exit, right_exit = L.left_exit, L.right_exit
        fillet_cx, fillet_cy, fillet_r = L.front_right_fillet
        left_sq_x, left_sq_y, left_sq_w, left_sq_d = L.left_junction_straight_rect

        fillet_road_fill_d = (
            f"M {c.sx(fillet_cx):.1f} {c.sy(fillet_cy + fillet_r):.1f} "
            f"A {fillet_r * SCALE:.1f} {fillet_r * SCALE:.1f} 0 0 1 "
            f"{c.sx(fillet_cx + fillet_r):.1f} {c.sy(fillet_cy):.1f} "
            f"H {c.sx(fillet_cx + fillet_r + 0.25):.1f} "
            f"V {c.sy(road['front'] + road['width']):.1f} "
            f"H {c.sx(fillet_cx):.1f} Z"
        )
        fillet_road_arc_d = (
            f"M {c.sx(fillet_cx):.1f} {c.sy(fillet_cy + fillet_r):.1f} "
            f"A {fillet_r * SCALE:.1f} {fillet_r * SCALE:.1f} 0 0 1 "
            f"{c.sx(fillet_cx + fillet_r):.1f} {c.sy(fillet_cy):.1f}"
        )
        top_fillet_r = max(road["radius"] - road["width"], 4)
        top_fillet_arc_d = (
            f"M {c.sx(fillet_cx):.1f} {c.sy(road['front'] + road['width']):.1f} "
            f"A {top_fillet_r * SCALE:.1f} {top_fillet_r * SCALE:.1f} 0 0 0 "
            f"{c.sx(right_exit['x']):.1f} {c.sy(road['front'] + road['radius']):.1f}"
        )
        cl_l, cl_f, cl_r, cl_b, cl_rad = L.cycle_centerline
        centerline_svg = (
            f'<path d="{c.rounded_rect_d(cl_l, cl_f, cl_r, cl_b, cl_rad)}" '
            f'fill="none" stroke="#e6dfd0" stroke-width="1.2" stroke-dasharray="14 10" opacity="0.75"/>'
        )
        cw_bars, cw_bar_w, cw_gap, cw_len = 5, 0.60, 0.50, 6.4
        cw_span = cw_bars * cw_bar_w + (cw_bars - 1) * cw_gap
        cw_x0 = monument["cx"] - cw_len / 2
        cw_y0 = road["front"] + (road["width"] - cw_span) / 2

        return [
            c.rect(left_sq_x, left_sq_y - 0.2, left_sq_w, left_sq_d + 0.2, "#3a414c", "none", 0),
            c.line(left_sq_x, left_sq_y, left_sq_x, left_sq_y + left_sq_d, "#c9a227", 1.4),
            f'<path d="{fillet_road_fill_d}" fill="#3a414c" stroke="none"/>',
            c.rect(right_exit["x"] - 0.125, road["front"] + road["width"], 0.25, road["radius"] - road["width"], "#3a414c", "none", 0),
            f'<path d="{top_fillet_arc_d}" fill="none" stroke="#c9a227" stroke-width="1.4"/>',
            f'<path d="{fillet_road_arc_d}" fill="none" stroke="#c9a227" stroke-width="1.4"/>',
            centerline_svg,
            *[c.rect(cw_x0, cw_y0 + i * (cw_bar_w + cw_gap), cw_len, cw_bar_w, "#ede7d8", "none", 0) for i in range(cw_bars)],
            c.line(road["left"] - 1.0, left_exit["y"] + 0.9, road["left"] - 1.0, left_exit["y"] + left_exit["d"] - 0.9, "#ede7d8", 2.6),
            c.line(right_exit["x"] + 0.9, fillet_cy, right_exit["x"] + right_exit["w"] - 0.9, fillet_cy, "#ede7d8", 2.6),
            *[mark for lot in L.data.get("parking", []) for mark in c.parking_marks(lot)],
        ]

    def _draw_masses(self) -> list[str]:
        L, c = self.layout, self.canvas
        monument, display = L.monument, L.display_pose
        terrace, loads, sidewalk = L.data["terrace"], L.data["load"], L.sidewalk

        parts = [
            c.rect(terrace["x"], terrace["y"], terrace["w"], terrace["d"], "#4a4338", "#c9a227", 1),
            c.rect(monument["cx"] - monument["platform_w"] / 2, monument["cy"] - monument["platform_d"] / 2, monument["platform_w"], monument["platform_d"], "#3a3428", "#c9a227", 1.2),
            *[
                c.circle(monument["cx"] + dx, monument["cy"] + dy, monument["column_r"], "#cfc3a8", "#6d5610", 1)
                for dx in (-monument["span_x"] / 2, monument["span_x"] / 2)
                for dy in (-monument["span_y"] / 2, monument["span_y"] / 2)
            ],
            c.rect(
                monument["cx"] - (monument["span_x"] + 2 * monument["column_r"] + 3.2) / 2,
                monument["cy"] - (monument["span_y"] + 2 * monument["column_r"] + 3.2) / 2,
                monument["span_x"] + 2 * monument["column_r"] + 3.2,
                monument["span_y"] + 2 * monument["column_r"] + 3.2,
                "none",
                "#c9a227",
                1.2,
            ),
            *[c.rect(load["x"], load["y"], load["w"], load["d"], "#d8c7a2", "#3a2f22", 1.4) for load in loads],
            *[
                c.rect(load["x"] + load["display_inset_x"], load["y"], load["display_w"], 2.2, "#1a4f8a", "#7ec8ff", 1)
                for load in loads
                if "display_w" in load
            ],
            c.poly_path(L.apron_road_outline(sidewalk)) + ' fill="#6d6558" stroke="none" stroke-width="0"/>',
            c.poly_path(L.apron_road_outline()) + ' fill="#3a414c" stroke="#c9a227" stroke-width="1"/>',
            c.rect(display["x"] - 2.0, display["y"], 2.0, display["depth"], "#2c3138", "#111", 1.2),
            c.rect(display["x"], display["y"], display["w"], display["depth"], "#3a3834", "#c8c2b4", 1.2),
            c.rect(display["screen_x"], display["y"] + display["border"] * 0.5, display["screen_w"], display["screen_depth"], "#1a4f8a", "#7ec8ff", 1),
        ]
        for filler in list(L.data["filler"]) + list(L.data.get("apron_filler", [])):
            fill = "#b7c4b8" if filler.get("kind") == "tower" else "#c5b89a"
            raw_lbl = filler.get("label", filler["name"])
            disp_lbl = PLAN_CONVENIENT_LABELS.get(raw_lbl, raw_lbl)
            parts.append(
                c.rotated_rect(
                    filler["x"], filler["y"], filler["w"], filler["d"],
                    float(filler.get("rot_deg", 0.0) or 0.0),
                    fill, "#5c5346", 1,
                )
            )
            parts.append(c.label(filler["x"] + filler["w"] / 2, filler["y"] + filler["d"] / 2 - 0.6, disp_lbl, 7, fill="#243028"))
        for stop in L.data["stop"]:
            parts.append(
                c.rotated_rect(
                    stop["x"], stop["y"], stop["w"], stop["d"],
                    float(stop.get("rot_deg", 0.0) or 0.0),
                    "#e2d3b0", "#3a2f22", 1.2,
                )
            )
            parts.append(c.label(stop["x"] + stop["w"] / 2, stop["y"] + stop["d"] / 2 - 1.2, str(stop["id"]), 10, fill="#3a2f22"))
            parts.append(c.circle(stop["cx"], stop["cy"], 0.9, "none", "#f0d27a", 1.4))
            parts.append(c.label(stop["cx"], stop["cy"] - 1.5, str(stop["id"]), 7, fill="#f0d27a"))
        for arch in L.data["arch"]:
            parts.append(c.rect(arch["x"], arch["y"], arch["w"], arch["d"], "#c9a227", "#6d5610", 1.2))
            parts.append(c.label(arch["x"] + arch["w"] / 2, arch["y"] + arch["d"] / 2 - 0.8, "arch", 8, fill="#3a2f22"))
        for lamp in L.data.get("lamp", []):
            parts.append(c.circle(lamp["x"], lamp["y"], 0.7, "#e6c15a", "#6d5610", 0.8))
        car = L.car
        parts.append(c.rect(car["cx"] - car["w"] / 2, car["cy"] - car["d"] / 2, car["w"], car["d"], "#efe6d2", "#333", 1))
        return parts

    def _draw_labels_and_dims(self, w: float, h: float) -> list[str]:
        L, c = self.layout, self.canvas
        plinth, apron, display, monument, car = L.plinth, L.apron, L.display_pose, L.monument, L.car
        loads = L.data["load"]
        return [
            *[c.label(load["x"] + load["w"] / 2, load["y"] + load["d"] / 2, load.get("label", "LOAD"), 10, fill="#3a2f22") for load in loads],
            *[
                c.label(load["x"] + load["display_inset_x"] + load["display_w"] / 2, load["y"] + 1.4, "0.96\"", 8, fill="#dcecff")
                for load in loads
                if "display_w" in load
            ],
            c.label(display["x"] + display["w"] / 2, display["y"] + display["depth"] / 2, "screen", 8, fill="#dcecff"),
            c.label(monument["cx"], monument["cy"] - 0.6, "M", 10, fill="#d7dde4"),
            c.label(car["cx"], car["cy"] - 0.4, "car", 9, fill="#222"),
            c.dim_h(0, plinth["w"], display["y"] - 4.0, "150 mm"),
            c.dim_v(-4.5, apron["y"], plinth["d"], f"{plinth['d'] - apron['y']:.0f} mm"),
            f'<text x="{w / 2:.1f}" y="{h - 16}" font-size="13" text-anchor="middle" '
            f'fill="#222" font-family="sans-serif">Plan r16, 8 px = 1 mm. Front is at the bottom. '
            f'Top-left is the back-left corner. Rings mark car stops.</text>',
        ]
