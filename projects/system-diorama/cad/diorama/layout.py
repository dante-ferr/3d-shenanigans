"""Layout loader, stop-centering validator, and spatial/elevation query model."""

from __future__ import annotations

import math
import tomllib
from functools import cached_property
from pathlib import Path

from .geometry import (
    Point2D,
    arc_points,
    clean_poly,
    dist_to_poly,
    dist_to_rect,
    in_rounded_rect,
    point_in_poly,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LAYOUT = ROOT / "layout.toml"
STOP_CENTER_TOL_MM = 0.05


class DioramaLayout:
    """Domain object wrapping layout.toml with poses, geometry queries, and validation."""

    def __init__(self, data: dict) -> None:
        self.data = data

    @classmethod
    def from_file(cls, path: Path = DEFAULT_LAYOUT, *, validate: bool = True) -> DioramaLayout:
        with path.open("rb") as fh:
            inst = cls(tomllib.load(fh))
        if validate:
            inst.assert_stops_centered()
        return inst

    @classmethod
    def ensure(cls, layout: DioramaLayout | dict | None) -> DioramaLayout:
        if layout is None:
            return cls.from_file()
        return layout if isinstance(layout, cls) else cls(layout)

    # ------------------------------------------------------------------
    # Direct section accessors
    # ------------------------------------------------------------------

    @property
    def meta(self) -> dict:
        return self.data["meta"]

    @property
    def plinth(self) -> dict:
        return self.data["plinth"]

    @property
    def apron(self) -> dict:
        return self.data["apron"]

    @property
    def left_terrace(self) -> dict:
        return self.data["left_terrace"]

    @property
    def road(self) -> dict:
        return self.data["road"]

    @property
    def monument(self) -> dict:
        return self.data["monument"]

    @property
    def car(self) -> dict:
        return self.data["car"]

    @property
    def sidewalk(self) -> float:
        return float(self.meta["sidewalk_mm"])

    @property
    def curb(self) -> float:
        return float(self.meta["curb_mm"])

    @property
    def road_h(self) -> float:
        return float(self.meta["road_mm"])

    @cached_property
    def left_exit(self) -> dict:
        return next(e for e in self.data["exit"] if e["name"] == "left")

    @cached_property
    def right_exit(self) -> dict:
        return next(e for e in self.data["exit"] if e["name"] == "front-right")

    @cached_property
    def load_west(self) -> dict:
        return next(item for item in self.data["load"] if item["label"] == "LW")

    # ------------------------------------------------------------------
    # Poses
    # ------------------------------------------------------------------

    @cached_property
    def display_pose(self) -> dict:
        """Landscape panel projecting from the front plinth wall, tilted back from vertical."""
        plinth = self.plinth
        display = self.data["display"]
        tilt = math.radians(display["tilt_deg"])
        border = display["frame_border"]
        module_w = display["module_w"]
        module_h = display["module_h"]
        frame_w = module_w + 2 * border
        frame_h = module_h + 2 * border
        frame_rise = frame_h * math.cos(tilt)
        frame_depth = frame_h * math.sin(tilt)
        x = display["x"]
        z = (plinth["h"] - frame_rise) / 2
        frame_y = -frame_depth
        module_y = frame_y + border * math.sin(tilt)
        module_z = z + border * math.cos(tilt)
        screen_dx = (module_w - display["screen_w"]) / 2
        screen_dh = (module_h - display["screen_h"]) / 2
        outer_y = -display["frame_thickness"] * math.cos(tilt)
        outer_z = display["frame_thickness"] * math.sin(tilt)
        return {
            "x": x,
            "y": frame_y,
            "z": z,
            "w": frame_w,
            "h": frame_h,
            "rise": frame_rise,
            "depth": frame_depth,
            "tilt": tilt,
            "thickness": display["frame_thickness"],
            "border": border,
            "module_x": x + border,
            "module_y": module_y,
            "module_z": module_z,
            "module_w": module_w,
            "module_h": module_h,
            "screen_x": x + border + screen_dx,
            "screen_y": module_y + screen_dh * math.sin(tilt) + outer_y,
            "screen_z": module_z + screen_dh * math.cos(tilt) + outer_z,
            "screen_w": display["screen_w"],
            "screen_h": display["screen_h"],
            "screen_rise": display["screen_h"] * math.cos(tilt),
            "screen_depth": display["screen_h"] * math.sin(tilt),
            "screen_thickness": display["thickness"],
        }

    @cached_property
    def monument_pose(self) -> dict:
        monument = self.monument
        court_z = self.plinth["h"] + self.curb
        roof_z = court_z + 1.2 + monument["column_h"]
        roof_w = monument["span_x"] + 2 * monument["column_r"] + 2.4
        roof_d = monument["span_y"] + 2 * monument["column_r"] + 2.4
        clock_w = monument["clock_w"]
        clock_h = monument["clock_h"]
        clock_d = monument["clock_d"]
        return {
            "court_z": court_z,
            "roof_z": roof_z,
            "roof_w": roof_w,
            "roof_d": roof_d,
            "roof_x": monument["cx"] - roof_w / 2,
            "roof_y": monument["cy"] - roof_d / 2,
            "clock_x": monument["cx"] - clock_w / 2,
            "clock_y": monument["cy"] - roof_d / 2 - clock_d,
            "clock_z": roof_z + (monument["roof_h"] - clock_h) / 2,
            "clock_w": clock_w,
            "clock_h": clock_h,
            "clock_d": clock_d,
            "top": roof_z + monument["roof_h"],
        }

    # ------------------------------------------------------------------
    # Road & junction geometry
    # ------------------------------------------------------------------

    @cached_property
    def corner_arcs(self) -> tuple[tuple[float, float, float, float], ...]:
        road = self.road
        rad = road["radius"]
        return (
            (road["left"] + rad, road["front"] + rad, math.pi, 1.5 * math.pi),
            (road["right"] - rad, road["front"] + rad, 1.5 * math.pi, 2 * math.pi),
            (road["right"] - rad, road["back"] - rad, 0.0, 0.5 * math.pi),
            (road["left"] + rad, road["back"] - rad, 0.5 * math.pi, math.pi),
        )

    @cached_property
    def cycle_centerline(self) -> tuple[float, float, float, float, float]:
        road = self.road
        half = road["width"] / 2.0
        return (
            road["left"] + half,
            road["front"] + half,
            road["right"] - half,
            road["back"] - half,
            road["radius"] - half,
        )

    @cached_property
    def front_right_fillet(self) -> tuple[float, float, float]:
        road = self.road
        r = road["radius"] - road["width"]
        return (self.right_exit["x"] - r, road["front"] - r, r)

    @cached_property
    def front_right_fillet_poly(self) -> list[Point2D]:
        cx, cy, r = self.front_right_fillet
        top = self.road["front"] + self.road["width"]
        pts = arc_points(cx, cy, r, 0.0, 0.5 * math.pi, 16)
        pts += [(cx, top), (cx + r, top)]
        return clean_poly(pts)

    @cached_property
    def left_junction_straight_rect(self) -> tuple[float, float, float, float]:
        road = self.road
        y0 = self.left_exit["y"] + self.left_exit["d"]
        y1 = road["front"] + road["radius"]
        return (road["left"], y0, road["width"], max(y1 - y0, 0.0))

    # ------------------------------------------------------------------
    # Apron geometry & elevations
    # ------------------------------------------------------------------

    @property
    def apron_radius(self) -> float:
        return float(self.apron.get("radius", self.road["radius"]))

    @property
    def apron_front_west(self) -> float:
        pose = self.display_pose
        return pose["x"] + pose["w"] + self.sidewalk

    @cached_property
    def apron_curve_start_y(self) -> float:
        cross = next(r for r in self.data["apron_road"] if r["name"] == "cross")
        half = self.road["width"] / 2
        return cross["y"] + cross["d"] / 2 + (self.apron_radius - half)

    @cached_property
    def apron_ramp_high_x(self) -> float:
        return float(self.right_exit["x"])

    @cached_property
    def apron_ramp_low_x(self) -> float:
        p4 = next(item for item in self.data["apron_filler"] if item.get("label") == "P4")
        return float(p4["x"])

    @cached_property
    def apron_terrace_x(self) -> float:
        f4 = next(item for item in self.data["apron_filler"] if item.get("label") == "F4")
        return float(f4["x"])

    def apron_road_outline(self, grow: float = 0.0) -> list[Point2D]:
        cross = next(r for r in self.data["apron_road"] if r["name"] == "cross")
        front = next(r for r in self.data["apron_road"] if r["name"] == "front")
        exit_ = self.right_exit
        width = self.road["width"]
        radius = self.apron_radius
        half = width / 2
        outer = radius + grow
        inner = max(radius - width - grow, 0.8)
        stem_cx = exit_["x"] + exit_["w"] / 2
        bar_cy = cross["y"] + cross["d"] / 2
        front_west = self.apron_front_west
        front_cx = front_west + front["w"] / 2
        right_c = (stem_cx - (radius - half), bar_cy + (radius - half))
        left_c = (front_cx + (radius - half), bar_cy - (radius - half))
        front_south = max(front["y"] - grow, self.apron["y"])
        stem_north = self.apron_curve_start_y
        west = front_west - grow
        east_front = front_west + front["w"] + grow
        south_bar = cross["y"] - grow
        north_bar = cross["y"] + cross["d"] + grow
        east_stem = exit_["x"] + exit_["w"] + grow
        west_stem = exit_["x"] - grow
        outline: list[Point2D] = [(west, front_south), (east_front, front_south)]
        outline += arc_points(left_c[0], left_c[1], inner, math.pi, 0.5 * math.pi, 16)[1:]
        outline.append((right_c[0], south_bar))
        outline += arc_points(right_c[0], right_c[1], outer, 1.5 * math.pi, 2 * math.pi, 16)[1:]
        outline.append((east_stem, stem_north))
        outline.append((west_stem, stem_north))
        outline += arc_points(right_c[0], right_c[1], inner, 0.0, -0.5 * math.pi, 16)[1:]
        outline.append((left_c[0], north_bar))
        outline += arc_points(left_c[0], left_c[1], outer, 0.5 * math.pi, math.pi, 16)[1:]
        outline.append((west, front_south))
        return clean_poly(outline)

    @cached_property
    def _apron_road_poly(self) -> list[Point2D]:
        return self.apron_road_outline(0.0)

    def in_screen_bay(self, x: float, y: float) -> bool:
        if "apron" not in self.data or y >= 0:
            return False
        pose = self.display_pose
        return pose["x"] <= x < pose["x"] + pose["w"] and pose["y"] <= y <= 0.0

    def apron_land_z(self, x: float, y: float) -> float:
        if y >= 0 or x >= self.apron_terrace_x - 1e-9:
            return self.plinth["h"]
        return self.apron["h"]

    def apron_road_z(self, x: float, y: float) -> float:
        if y >= 0:
            return self.plinth["h"]
        high, low = self.apron_ramp_high_x, self.apron_ramp_low_x
        if x >= high:
            return self.plinth["h"]
        if x <= low:
            return self.apron["h"]
        t = (high - x) / (high - low)
        return self.plinth["h"] + t * (self.apron["h"] - self.plinth["h"])

    def apron_ground_z(self, x: float, y: float) -> float:
        if y >= 0:
            return self.plinth["h"]
        if self.on_road(x, y) or self.dist_to_road(x, y) <= self.sidewalk + 1e-6:
            return max(self.apron_land_z(x, y), self.apron_road_z(x, y))
        return self.apron_land_z(x, y)

    def apron_item_land_z(self, item: dict) -> float:
        best = self.plinth["h"]
        for i in range(5):
            for j in range(5):
                x = item["x"] + item["w"] * i / 4
                raw_y = item["y"] + item["d"] * j / 4
                y = min(raw_y, -1e-6) if item["y"] < 0 else raw_y
                best = min(best, self.apron_land_z(x, y))
        return best

    def apron_item_z(self, item: dict) -> float:
        return self.apron_item_land_z(item)

    def walk_z(self, x: float, y: float | None = None) -> float:
        if y is not None and y < 0 and "apron" in self.data:
            return self.apron_ground_z(x, y) + self.curb
        z0 = self.plinth["h"]
        terrace = self.left_terrace
        if x <= terrace["x"] + terrace["w"]:
            return z0 + terrace["rise"] + self.curb
        return z0 + self.curb

    def road_z(self, x: float) -> float:
        z0 = self.plinth["h"]
        terrace = self.left_terrace
        end = terrace["x"] + terrace["w"]
        ramp_start = end - terrace["ramp_run"]
        if x <= ramp_start:
            return z0 + terrace["rise"] + self.road_h
        if x >= end:
            return z0 + self.road_h
        t = (x - ramp_start) / terrace["ramp_run"]
        high = z0 + terrace["rise"] + self.road_h
        low = z0 + self.road_h
        return high + (low - high) * t

    # ------------------------------------------------------------------
    # Road membership & distance queries
    # ------------------------------------------------------------------

    def on_apron_road(self, x: float, y: float) -> bool:
        if "apron_road" not in self.data:
            return False
        return point_in_poly(x, y, self._apron_road_poly)

    def on_road(self, x: float, y: float) -> bool:
        road = self.road
        if in_rounded_rect(x, y, road["left"], road["front"], road["right"], road["back"], road["radius"]):
            return True
        lx, ly, lw, ld = self.left_junction_straight_rect
        if lx <= x <= lx + lw and ly <= y <= ly + ld:
            return True
        if point_in_poly(x, y, self.front_right_fillet_poly):
            return True
        curve_y = self.apron_curve_start_y if "apron_road" in self.data else None
        for exit_ in self.data["exit"]:
            y0 = curve_y if exit_["name"] == "front-right" and curve_y is not None else exit_["y"]
            if exit_["x"] <= x <= exit_["x"] + exit_["w"] and y0 <= y <= exit_["y"] + exit_["d"]:
                return True
        return self.on_apron_road(x, y)

    def dist_to_cycle_road(self, x: float, y: float) -> float:
        road = self.road
        if in_rounded_rect(x, y, road["left"], road["front"], road["right"], road["back"], road["radius"]):
            return 0.0
        rad = road["radius"]
        cx = min(max(x, road["left"] + rad), road["right"] - rad)
        cy = min(max(y, road["front"] + rad), road["back"] - rad)
        return max(math.hypot(x - cx, y - cy) - rad, 0.0)

    def dist_to_road(self, x: float, y: float) -> float:
        dist = self.dist_to_cycle_road(x, y)
        lx, ly, lw, ld = self.left_junction_straight_rect
        if ld > 0:
            dist = min(dist, dist_to_rect(x, y, lx, ly, lx + lw, ly + ld))
        dist = min(dist, dist_to_poly(x, y, self.front_right_fillet_poly))
        curve_y = self.apron_curve_start_y if "apron_road" in self.data else None
        for exit_ in self.data["exit"]:
            y0 = curve_y if exit_["name"] == "front-right" and curve_y is not None else exit_["y"]
            dist = min(dist, dist_to_rect(x, y, exit_["x"], y0, exit_["x"] + exit_["w"], exit_["y"] + exit_["d"]))
        if "apron_road" in self.data:
            dist = min(dist, dist_to_poly(x, y, self._apron_road_poly))
        return dist

    # ------------------------------------------------------------------
    # Stop centering validation
    # ------------------------------------------------------------------

    def on_cycle_centerline(self, x: float, y: float, tol: float = STOP_CENTER_TOL_MM) -> bool:
        left, front, right, back, rad = self.cycle_centerline
        if abs(x - left) <= tol and front + rad - tol <= y <= back - rad + tol:
            return True
        if abs(x - right) <= tol and front + rad - tol <= y <= back - rad + tol:
            return True
        if abs(y - front) <= tol and left + rad - tol <= x <= right - rad + tol:
            return True
        if abs(y - back) <= tol and left + rad - tol <= x <= right - rad + tol:
            return True
        corners = (
            (left + rad, front + rad, math.pi, 1.5 * math.pi),
            (right - rad, front + rad, 1.5 * math.pi, 2.0 * math.pi),
            (right - rad, back - rad, 0.0, 0.5 * math.pi),
            (left + rad, back - rad, 0.5 * math.pi, math.pi),
        )
        for cx, cy, a0, a1 in corners:
            if abs(math.hypot(x - cx, y - cy) - rad) > tol:
                continue
            angle = math.atan2(y - cy, x - cx)
            if angle < 0:
                angle += 2.0 * math.pi
            if a0 - 1e-6 <= angle <= a1 + 1e-6:
                return True
        return False

    def on_exit_centerline(self, x: float, y: float, tol: float = STOP_CENTER_TOL_MM) -> bool:
        for exit_ in self.data.get("exit", []):
            if exit_["w"] >= exit_["d"]:
                cy = exit_["y"] + exit_["d"] / 2.0
                if abs(y - cy) <= tol and exit_["x"] - tol <= x <= exit_["x"] + exit_["w"] + tol:
                    return True
            else:
                cx = exit_["x"] + exit_["w"] / 2.0
                if abs(x - cx) <= tol and exit_["y"] - tol <= y <= exit_["y"] + exit_["d"] + tol:
                    return True
        return False

    def on_road_centerline(self, x: float, y: float, tol: float = STOP_CENTER_TOL_MM) -> bool:
        if self.on_cycle_centerline(x, y, tol) or self.on_exit_centerline(x, y, tol):
            return True
        if not self.on_road(x, y):
            return False
        left, front, right, back, _rad = self.cycle_centerline
        return (
            abs(x - left) <= tol
            or abs(x - right) <= tol
            or abs(y - front) <= tol
            or abs(y - back) <= tol
        )

    def stop_along_road_error(self, stop: dict) -> float:
        cx, cy = float(stop["cx"]), float(stop["cy"])
        bx = stop["x"] + stop["w"] / 2.0
        by = stop["y"] + stop["d"] / 2.0
        left, front, right, back, _rad = self.cycle_centerline
        if abs(cx - left) <= STOP_CENTER_TOL_MM or abs(cx - right) <= STOP_CENTER_TOL_MM:
            return abs(by - cy)
        if abs(cy - front) <= STOP_CENTER_TOL_MM or abs(cy - back) <= STOP_CENTER_TOL_MM:
            return abs(bx - cx)
        for exit_ in self.data.get("exit", []):
            if exit_["w"] >= exit_["d"] and abs(cy - (exit_["y"] + exit_["d"] / 2.0)) <= STOP_CENTER_TOL_MM:
                return abs(bx - cx)
            if exit_["d"] > exit_["w"] and abs(cx - (exit_["x"] + exit_["w"] / 2.0)) <= STOP_CENTER_TOL_MM:
                return abs(by - cy)
        return min(abs(bx - cx), abs(by - cy))

    def assert_stops_centered(self) -> None:
        errors = []
        for stop in self.data["stop"]:
            mark = (float(stop["cx"]), float(stop["cy"]))
            if not self.on_road_centerline(*mark):
                errors.append(f"stop {stop['id']} mark {mark} is off the road centerline")
            along = self.stop_along_road_error(stop)
            if along > STOP_CENTER_TOL_MM:
                errors.append(
                    f"stop {stop['id']} building center is {along:.2f} mm off its car-stop mark along the road"
                )
        if errors:
            raise ValueError("stops must stay centered on their roads: " + "; ".join(errors))
