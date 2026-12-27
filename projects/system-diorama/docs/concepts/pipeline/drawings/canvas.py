"""Reusable SVG coordinate canvas and drawing primitives."""

from __future__ import annotations

import math
from pathlib import Path


def write_atomic(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


class SvgCanvas:
    """Maps millimetre coordinates (x right, y/z up) onto SVG pixel coordinates."""

    def __init__(
        self,
        *,
        scale: float = 8.0,
        left_margin: float = 100.0,
        top_margin: float = 56.0,
        height_mm: float = 80.0,
    ) -> None:
        self.scale = scale
        self.left_margin = left_margin
        self.top_margin = top_margin
        self.height_mm = height_mm

    def sx(self, x: float) -> float:
        return self.left_margin + x * self.scale

    def sy(self, y: float) -> float:
        return self.top_margin + (self.height_mm - y) * self.scale

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str,
        stroke: str = "#1b1b1b",
        sw: float = 1.2,
    ) -> str:
        return (
            f'<rect x="{self.sx(x):.1f}" y="{self.sy(y + h):.1f}" width="{w * self.scale:.1f}" '
            f'height="{h * self.scale:.1f}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"/>'
        )

    def rotated_rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        rot_deg: float,
        fill: str,
        stroke: str = "#1b1b1b",
        sw: float = 1.2,
    ) -> str:
        if abs(rot_deg) < 1e-12:
            return self.rect(x, y, w, h, fill, stroke, sw)
        cx, cy = x + w / 2.0, y + h / 2.0
        ang = math.radians(rot_deg)
        c, s = math.cos(ang), math.sin(ang)
        corners = ((x, y), (x + w, y), (x + w, y + h), (x, y + h))
        pts = []
        for px, py in corners:
            dx, dy = px - cx, py - cy
            rx, ry = cx + dx * c - dy * s, cy + dx * s + dy * c
            pts.append(f"{self.sx(rx):.1f},{self.sy(ry):.1f}")
        return (
            f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"/>'
        )

    def line(self, x1: float, y1: float, x2: float, y2: float, stroke: str, sw: float = 1.0) -> str:
        return (
            f'<line x1="{self.sx(x1):.1f}" y1="{self.sy(y1):.1f}" '
            f'x2="{self.sx(x2):.1f}" y2="{self.sy(y2):.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>'
        )

    def circle(self, cx: float, cy: float, r: float, fill: str, stroke: str, sw: float = 1.0) -> str:
        return (
            f'<circle cx="{self.sx(cx):.1f}" cy="{self.sy(cy):.1f}" '
            f'r="{r * self.scale:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        )

    def label(
        self,
        x: float,
        y: float,
        text: str,
        size: int = 11,
        anchor: str = "middle",
        fill: str = "#1b1b1b",
    ) -> str:
        return (
            f'<text x="{self.sx(x):.1f}" y="{self.sy(y):.1f}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" font-family="sans-serif">{text}</text>'
        )

    def dim_h(self, x1: float, x2: float, y: float, text: str) -> str:
        ypx = self.sy(y)
        return "\n".join(
            [
                f'<line x1="{self.sx(x1):.1f}" y1="{ypx:.1f}" x2="{self.sx(x2):.1f}" y2="{ypx:.1f}" '
                f'stroke="#444" stroke-width="1"/>',
                f'<text x="{(self.sx(x1) + self.sx(x2)) / 2:.1f}" y="{ypx - 6:.1f}" font-size="11" '
                f'text-anchor="middle" fill="#222" font-family="sans-serif">{text}</text>',
            ]
        )

    def dim_v(self, x: float, y1: float, y2: float, text: str) -> str:
        xpx = self.sx(x)
        return "\n".join(
            [
                f'<line x1="{xpx:.1f}" y1="{self.sy(y1):.1f}" x2="{xpx:.1f}" '
                f'y2="{self.sy(y2):.1f}" stroke="#444" stroke-width="1"/>',
                f'<text x="{xpx - 8:.1f}" y="{(self.sy(y1) + self.sy(y2)) / 2:.1f}" '
                f'font-size="11" text-anchor="end" fill="#222" font-family="sans-serif">{text}</text>',
            ]
        )

    def rounded_rect_d(self, l: float, b: float, r: float, t: float, rad: float) -> str:
        x, y = self.sx(l), self.sy(t)
        w, h = (r - l) * self.scale, (t - b) * self.scale
        rr = rad * self.scale
        return (
            f"M {x + rr:.1f} {y:.1f} H {x + w - rr:.1f} "
            f"A {rr:.1f} {rr:.1f} 0 0 1 {x + w:.1f} {y + rr:.1f} "
            f"V {y + h - rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {x + w - rr:.1f} {y + h:.1f} "
            f"H {x + rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {x:.1f} {y + h - rr:.1f} "
            f"V {y + rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {x + rr:.1f} {y:.1f} Z"
        )

    def rounded_rect_path(self, l: float, b: float, r: float, t: float, rad: float) -> str:
        return f'<path d="{self.rounded_rect_d(l, b, r, t, rad)}"'

    def rounded_rect_ring(
        self,
        l: float,
        b: float,
        r: float,
        t: float,
        rad: float,
        inner_l: float,
        inner_b: float,
        inner_r: float,
        inner_t: float,
        inner_rad: float,
    ) -> str:
        return (
            f'<path fill-rule="evenodd" d="{self.rounded_rect_d(l, b, r, t, rad)} '
            f'{self.rounded_rect_d(inner_l, inner_b, inner_r, inner_t, inner_rad)}"'
        )

    def poly_path(self, points: list[tuple[float, float]]) -> str:
        cmds = [f"M {self.sx(points[0][0]):.1f} {self.sy(points[0][1]):.1f}"]
        for x, y in points[1:]:
            cmds.append(f"L {self.sx(x):.1f} {self.sy(y):.1f}")
        cmds.append("Z")
        return f'<path d="{" ".join(cmds)}"'

    def parking_marks(self, lot: dict) -> list[str]:
        x, y, w, d = lot["x"], lot["y"], lot["w"], lot["d"]
        stalls = int(lot.get("stalls", 4))
        aisle = lot.get("aisle", "south")
        inset = 0.55
        stroke = "#ece7da"
        parts = [self.rect(x, y, w, d, "#2a3036", "#8a8175", 1)]
        if w >= d:
            for i in range(1, stalls):
                xx = x + w * i / stalls
                parts.append(self.line(xx, y + inset, xx, y + d - inset, stroke, 1.3))
            yy = y + d - inset if aisle == "south" else y + inset
            parts.append(self.line(x + inset, yy, x + w - inset, yy, stroke, 1.3))
        else:
            for i in range(1, stalls):
                yy = y + d * i / stalls
                parts.append(self.line(x + inset, yy, x + w - inset, yy, stroke, 1.3))
            xx = x + w - inset if aisle == "west" else x + inset
            parts.append(self.line(xx, y + inset, xx, y + d - inset, stroke, 1.3))
        return parts
