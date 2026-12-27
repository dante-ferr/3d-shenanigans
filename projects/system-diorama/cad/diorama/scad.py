"""OpenSCAD serialization and headless rendering helper."""

from __future__ import annotations

import math
import subprocess
from pathlib import Path

from .palette import Color


class ScadExporter:
    """Converts scene part dicts to OpenSCAD code and renders PNG views."""

    @staticmethod
    def color_str(color: Color) -> str:
        r, g, b = color
        return f"[{r:.3f}, {g:.3f}, {b:.3f}]"

    @classmethod
    def to_scad(cls, parts: list[dict]) -> str:
        lines = ["$fn = 36;"]
        for part in parts:
            color = cls.color_str(part["color"])
            kind = part["kind"]
            if kind == "box":
                rot = float(part.get("rot_deg", 0.0) or 0.0)
                if abs(rot) > 1e-12:
                    cx = float(part.get("cx", part["x"] + part["w"] / 2.0))
                    cy = float(part.get("cy", part["y"] + part["d"] / 2.0))
                    lines.append(
                        f"color({color}) translate([{cx:.3f}, {cy:.3f}, {part['z']:.3f}]) "
                        f"rotate([0, 0, {rot:.3f}]) "
                        f"translate([{-part['w'] / 2.0:.3f}, {-part['d'] / 2.0:.3f}, 0]) "
                        f"cube([{part['w']:.3f}, {part['d']:.3f}, {part['h']:.3f}]);"
                    )
                else:
                    lines.append(
                        f"color({color}) translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
                        f"cube([{part['w']:.3f}, {part['d']:.3f}, {part['h']:.3f}]);"
                    )
            elif kind == "tube":
                lines.append(cls._tube_scad(part, color))
            elif kind == "disk":
                lines.append(cls._disk_scad(part, color))
            elif kind == "pocket":
                lines.append(cls._pocket_scad(part, color))
            elif kind == "mesh":
                pts = ", ".join(f"[{v[0]:.3f},{v[1]:.3f},{v[2]:.3f}]" for v in part["vertices"])
                faces = ", ".join("[" + ", ".join(str(i) for i in face) + "]" for face in part["faces"])
                lines.append(f"color({color}) polyhedron(points=[{pts}], faces=[{faces}]);")
            elif kind == "ramp":
                lines.append(cls._ramp_scad(part, color))
            else:
                lines.append(
                    f"color({color}) translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
                    f"cylinder(h={part['h']:.3f}, r={part['r']:.3f});"
                )
        return "\n".join(lines) + "\n"

    @staticmethod
    def _tube_scad(part: dict, color: str) -> str:
        tube_scad = (
            f"difference() {{ translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
            f"cylinder(h={part['h']:.3f}, r={part['r']:.3f}); "
            f"translate([{part['x']:.3f}, {part['y']:.3f}, {part['z'] - 0.05:.3f}]) "
            f"cylinder(h={part['h'] + 0.1:.3f}, r={part['r_inner']:.3f}); }}"
        )
        a0 = part.get("a0", 0.0)
        a1 = part.get("a1", 2 * math.pi)
        if a1 - a0 < 2 * math.pi - 1e-6:
            pad = 0.02
            angles = [a0, a1]
            step = math.pi / 2
            mark = math.ceil(a0 / step) * step
            while mark < a1 - 1e-9:
                angles.append(mark)
                mark += step
            xs = [0.0] + [part["r"] * math.cos(a) for a in angles]
            ys = [0.0] + [part["r"] * math.sin(a) for a in angles]
            clip_x = part["x"] + min(xs) - pad
            clip_y = part["y"] + min(ys) - pad
            clip_w = max(xs) - min(xs) + 2 * pad
            clip_d = max(ys) - min(ys) + 2 * pad
            tube_scad = (
                f"intersection() {{ {tube_scad} "
                f"translate([{clip_x:.3f}, {clip_y:.3f}, {part['z'] - 0.05:.3f}]) "
                f"cube([{clip_w:.3f}, {clip_d:.3f}, {part['h'] + 0.1:.3f}]); }}"
            )
        return f"color({color}) {tube_scad}"

    @staticmethod
    def _disk_scad(part: dict, color: str) -> str:
        disk_scad = (
            f"translate([{part['x']:.3f}, {part['y']:.3f}, {part['z']:.3f}]) "
            f"cylinder(h={part['h']:.3f}, r={part['r']:.3f});"
        )
        pad = 0.02
        angles = [part["a0"], part["a1"]]
        xs = [0.0] + [part["r"] * math.cos(a) for a in angles]
        ys = [0.0] + [part["r"] * math.sin(a) for a in angles]
        clip_x = part["x"] + min(xs) - pad
        clip_y = part["y"] + min(ys) - pad
        return (
            f"color({color}) intersection() {{ {disk_scad} "
            f"translate([{clip_x:.3f}, {clip_y:.3f}, {part['z'] - 0.05:.3f}]) "
            f"cube([{max(xs) - min(xs) + 2 * pad:.3f}, {max(ys) - min(ys) + 2 * pad:.3f}, {part['h'] + 0.1:.3f}]); }}"
        )

    @staticmethod
    def _pocket_scad(part: dict, color: str) -> str:
        sx = -1 if math.cos(part["a0"]) + math.cos(part["a1"]) < 0 else 1
        sy = -1 if math.sin(part["a0"]) + math.sin(part["a1"]) < 0 else 1
        x0 = part["x"] if sx > 0 else part["x"] - part["r"]
        y0 = part["y"] if sy > 0 else part["y"] - part["r"]
        cut = "".join(
            f" translate([{c['x']:.3f}, {c['y']:.3f}, {part['z'] - 0.05:.3f}]) "
            f"cube([{c['w']:.3f}, {c['d']:.3f}, {part['h'] + 0.1:.3f}]);"
            for c in part.get("cutouts", [])
        )
        return (
            f"color({color}) difference() {{ translate([{x0:.3f}, {y0:.3f}, {part['z']:.3f}]) "
            f"cube([{part['r']:.3f}, {part['r']:.3f}, {part['h']:.3f}]); "
            f"translate([{part['x']:.3f}, {part['y']:.3f}, {part['z'] - 0.05:.3f}]) "
            f"cylinder(h={part['h'] + 0.1:.3f}, r={part['r']:.3f});{cut} }}"
        )

    @staticmethod
    def _ramp_scad(part: dict, color: str) -> str:
        x, y, z = part["x"], part["y"], part["z"]
        run, d, rise, h = part["run"], part["d"], part["rise"], part["h"]
        high = part.get("high", "left")
        left_top = z + rise + h if high == "left" else z + h
        right_top = z + h if high == "left" else z + rise + h
        return (
            f"color({color}) polyhedron(points=["
            f"[{x:.3f},{y:.3f},{z:.3f}],[{x + run:.3f},{y:.3f},{z:.3f}],"
            f"[{x + run:.3f},{y + d:.3f},{z:.3f}],[{x:.3f},{y + d:.3f},{z:.3f}],"
            f"[{x:.3f},{y:.3f},{left_top:.3f}],[{x + run:.3f},{y:.3f},{right_top:.3f}],"
            f"[{x + run:.3f},{y + d:.3f},{right_top:.3f}],[{x:.3f},{y + d:.3f},{left_top:.3f}]"
            "], faces=[[0,1,2,3],[4,7,6,5],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]]);"
        )

    @classmethod
    def write_scad(cls, path: Path, parts: list[dict]) -> Path:
        path.write_text(cls.to_scad(parts))
        return path

    @staticmethod
    def render_png(
        scad: Path,
        out_png: Path,
        projection: str,
        camera: str,
        imgsize: str = "1600,1000",
    ) -> Path:
        out_png.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "openscad",
            "--preview",
            f"--projection={projection}",
            f"--camera={camera}",
            f"--imgsize={imgsize}",
            "--colorscheme=Tomorrow",
            "-o",
            str(out_png),
            str(scad),
        ]
        subprocess.run(cmd, check=True)
        return out_png
