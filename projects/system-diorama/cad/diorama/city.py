"""City massing 3D builder."""

from __future__ import annotations

import math

from . import palette as P
from .geometry import (
    add_cell_prism,
    add_extruded,
    add_polygon,
    box,
    clip_poly_x,
    clip_poly_y,
    cyl,
    disk,
    fill_grid_boxes,
    mesh,
    panel_mesh,
    pocket_tris,
    point_in_poly,
    ramp,
    ring_quads,
    rounded_rect_tris,
    tri_prism,
)
from .layout import DioramaLayout


class CityBuilder:
    """Builds the 3D massing sketch parts for the system diorama."""

    def __init__(self, layout: DioramaLayout) -> None:
        self.layout = layout
        self.parts: list[dict] = []

    def build(self) -> list[dict]:
        self.parts = []
        self._add_plinth_and_display()
        self._add_ground_and_roads()
        self._add_apron_roads_and_ground()
        self._add_parking()
        self._add_monument()
        self._add_buildings_and_street_furniture()
        return self.parts

    # ------------------------------------------------------------------
    # Plinth & tilted display
    # ------------------------------------------------------------------

    def _add_plinth_and_display(self) -> None:
        L = self.layout
        plinth, apron, pose = L.plinth, L.apron, L.display_pose
        self.parts.append(box(plinth["x"], plinth["y"], 0, plinth["w"], plinth["d"], plinth["h"], P.PLINTH))

        left_w = pose["x"] - apron["x"]
        if left_w > 0:
            self.parts.append(box(apron["x"], apron["y"], 0, left_w, apron["d"], apron["h"], P.PLINTH))

        right_x = pose["x"] + pose["w"]
        terrace_x = L.apron_terrace_x
        if terrace_x - right_x > 0:
            self.parts.append(box(right_x, apron["y"], 0, terrace_x - right_x, apron["d"], apron["h"], P.PLINTH))

        terrace_w = apron["x"] + apron["w"] - terrace_x
        if terrace_w > 0:
            self.parts.append(box(terrace_x, apron["y"], 0, terrace_w, apron["d"], plinth["h"], P.PLINTH))

        if apron["y"] < pose["y"] - 1e-9:
            self.parts.append(box(pose["x"], apron["y"], 0, pose["w"], pose["y"] - apron["y"], apron["h"], P.PLINTH))

        cheek = 2.0
        screen_yz = [(pose["y"], pose["z"]), (0.0, pose["z"] + pose["rise"]), (0.0, pose["z"])]
        self.parts.append(tri_prism(pose["x"] - cheek, cheek, screen_yz, P.PLINTH))
        self.parts.append(tri_prism(pose["x"] + pose["w"] - cheek, cheek, screen_yz, P.PLINTH))
        self.parts.append(
            panel_mesh(pose["x"], pose["y"], pose["z"], pose["w"], pose["h"], pose["tilt"], pose["thickness"], P.FRAME)
        )
        self.parts.append(
            panel_mesh(
                pose["screen_x"],
                pose["screen_y"],
                pose["screen_z"],
                pose["screen_w"],
                pose["screen_h"],
                pose["tilt"],
                pose["screen_thickness"],
                P.SCREEN,
            )
        )

    # ------------------------------------------------------------------
    # City ground, cycle road, sidewalks, and exit junctions
    # ------------------------------------------------------------------

    def _add_walk_box(
        self,
        x: float,
        y: float,
        z: float,
        w: float,
        d: float,
        h: float,
        color: P.Color,
        cutouts: list[dict] | None = None,
    ) -> None:
        if w <= 1e-6 or d <= 1e-6:
            return
        add_extruded(self.parts, [[(x, y), (x + w, y), (x + w, y + d), (x, y + d)]], z, h, color, cutouts)

    def _add_ground_and_roads(self) -> None:
        L = self.layout
        plinth, road, terrace = L.plinth, L.road, L.left_terrace
        z0, rise = plinth["h"], terrace["rise"]
        terrace_end = terrace["x"] + terrace["w"]
        ramp_run = terrace["ramp_run"]
        ramp_start = terrace_end - ramp_run
        sidewalk, curb, road_h = L.sidewalk, L.curb, L.road_h
        terrace_walk = z0 + rise + curb
        left_exit, right_exit = L.left_exit, L.right_exit

        exit_cuts = [
            {"x": left_exit["x"], "y": left_exit["y"], "w": left_exit["w"], "d": left_exit["d"]},
            {"x": right_exit["x"], "y": right_exit["y"], "w": right_exit["w"], "d": right_exit["d"]},
        ]
        fillet_cx, fillet_cy, fillet_r = L.front_right_fillet
        fillet_sw_r = max(fillet_r - sidewalk, 0.4)
        left_sq_x, left_sq_y, left_sq_w, left_sq_d = L.left_junction_straight_rect
        outer_cuts = exit_cuts + [
            {"x": fillet_cx, "y": fillet_cy, "w": fillet_r, "d": road["front"] + road["radius"] - fillet_cy},
            {"x": left_sq_x - sidewalk, "y": left_sq_y, "w": left_sq_w + sidewalk, "d": left_sq_d},
        ]

        # Base ground slabs
        self.parts.extend(
            [
                box(0, 0, z0, ramp_start, left_exit["y"] - sidewalk, rise + curb, P.GROUND),
                box(0, left_exit["y"] + left_exit["d"] + sidewalk, z0, ramp_start, plinth["d"] - (left_exit["y"] + left_exit["d"] + sidewalk), rise + curb, P.GROUND),
                box(ramp_start, 0, z0, ramp_run, left_exit["y"] - sidewalk, rise + curb, P.GROUND),
                box(ramp_start, left_exit["y"] + left_exit["d"] + sidewalk, z0, ramp_run, plinth["d"] - (left_exit["y"] + left_exit["d"] + sidewalk), rise + curb, P.GROUND),
                box(terrace_end, 0, z0, fillet_cx - terrace_end, road["front"] - sidewalk, curb, P.GROUND),
                box(fillet_cx, 0, z0, right_exit["x"] - sidewalk - fillet_cx, fillet_cy, curb, P.GROUND),
                box(right_exit["x"] + right_exit["w"] + sidewalk, 0, z0, plinth["w"] - (right_exit["x"] + right_exit["w"] + sidewalk), road["front"] - sidewalk, curb, P.GROUND),
                box(terrace_end, road["back"] + sidewalk, z0, plinth["w"] - terrace_end, plinth["d"] - (road["back"] + sidewalk), curb, P.GROUND),
                box(road["right"] + sidewalk, road["front"] - sidewalk, z0, plinth["w"] - (road["right"] + sidewalk), road["back"] - road["front"] + 2 * sidewalk, curb, P.GROUND),
                box(L.data["terrace"]["x"], L.data["terrace"]["y"], terrace_walk, L.data["terrace"]["w"], L.data["terrace"]["d"], 0.4, P.GROUND),
            ]
        )

        # Court, corner pockets, sidewalks, and cycle road
        inner_l = road["left"] + road["width"]
        inner_r = road["right"] - road["width"]
        inner_f = road["front"] + road["width"]
        inner_b = road["back"] - road["width"]
        court_rad = max(road["radius"] - road["width"] - sidewalk, 0.4)
        add_extruded(
            self.parts,
            rounded_rect_tris(inner_l + sidewalk, inner_f + sidewalk, inner_r - sidewalk, inner_b - sidewalk, court_rad),
            z0,
            curb,
            P.GROUND,
        )
        for cx, cy, a0, a1 in L.corner_arcs:
            add_extruded(self.parts, pocket_tris(cx, cy, road["radius"] + sidewalk, a0, a1), z0, curb, P.GROUND, outer_cuts)

        rad = road["radius"]
        self._add_walk_box(road["left"] + rad, road["front"] - sidewalk, z0, road["right"] - road["left"] - 2 * rad, sidewalk, curb, P.WALK, outer_cuts)
        self._add_walk_box(road["left"] + rad, road["back"], z0, road["right"] - road["left"] - 2 * rad, sidewalk, curb, P.WALK, outer_cuts)
        self._add_walk_box(road["left"] - sidewalk, road["front"] + rad, z0, sidewalk, road["back"] - road["front"] - 2 * rad, curb, P.WALK, outer_cuts)
        self._add_walk_box(road["right"], road["front"] + rad, z0, sidewalk, road["back"] - road["front"] - 2 * rad, curb, P.WALK, outer_cuts)
        for cx, cy, a0, a1 in L.corner_arcs:
            add_extruded(self.parts, ring_quads(cx, cy, rad + sidewalk, rad, a0, a1), z0, curb, P.WALK, outer_cuts)

        inner_rad = max(rad - road["width"], sidewalk + 0.4)
        self._add_walk_box(road["left"] + rad, inner_f, z0, road["right"] - road["left"] - 2 * rad, sidewalk, curb, P.WALK, exit_cuts)
        self._add_walk_box(road["left"] + rad, inner_b - sidewalk, z0, road["right"] - road["left"] - 2 * rad, sidewalk, curb, P.WALK, exit_cuts)
        self._add_walk_box(inner_l, road["front"] + rad, z0, sidewalk, road["back"] - road["front"] - 2 * rad, curb, P.WALK, exit_cuts)
        self._add_walk_box(inner_r - sidewalk, road["front"] + rad, z0, sidewalk, road["back"] - road["front"] - 2 * rad, curb, P.WALK, exit_cuts)
        for cx, cy, a0, a1 in L.corner_arcs:
            add_extruded(self.parts, ring_quads(cx, cy, inner_rad, max(inner_rad - sidewalk, 0.4), a0, a1), z0, curb, P.WALK, exit_cuts)

        # Cycle road
        self.parts.append(box(road["left"] + rad, road["front"], z0, road["right"] - road["left"] - 2 * rad, road["width"], road_h, P.ROAD))
        self.parts.append(box(road["left"] + rad, road["back"] - road["width"], z0, road["right"] - road["left"] - 2 * rad, road["width"], road_h, P.ROAD))
        self.parts.append(box(road["left"], road["front"] + rad, z0, road["width"], road["back"] - road["front"] - 2 * rad, road_h, P.ROAD))
        self.parts.append(box(road["right"] - road["width"], road["front"] + rad, z0, road["width"], road["back"] - road["front"] - 2 * rad, road_h, P.ROAD))
        for cx, cy, a0, a1 in L.corner_arcs:
            add_extruded(self.parts, ring_quads(cx, cy, rad, max(rad - road["width"], 0.4), a0, a1), z0, road_h, P.ROAD)

        # Left junction square-off & front-right fillet
        if left_sq_d > 0:
            self.parts.append(box(left_sq_x - sidewalk, left_sq_y, z0, sidewalk, left_sq_d, curb, P.WALK))
            self.parts.append(box(left_sq_x, left_sq_y, z0, left_sq_w, left_sq_d, road_h, P.ROAD))
        self.parts.append(disk(fillet_cx, fillet_cy, z0, fillet_sw_r, curb, P.GROUND, 0.0, 0.5 * math.pi))
        add_extruded(self.parts, ring_quads(fillet_cx, fillet_cy, fillet_r, fillet_sw_r, 0.0, 0.5 * math.pi), z0, curb, P.WALK)
        add_extruded(self.parts, pocket_tris(fillet_cx, fillet_cy, fillet_r, 0.0, 0.5 * math.pi), z0, road_h, P.ROAD)
        self.parts.append(box(fillet_cx, road["front"], z0, fillet_r, road["width"], road_h, P.ROAD))

        # Left exit road + ramp + sidewalks
        self.parts.append(box(left_exit["x"], left_exit["y"], z0 + rise, ramp_start - left_exit["x"], left_exit["d"], road_h, P.ROAD))
        self.parts.append(ramp(ramp_start, left_exit["y"], z0, ramp_run, left_exit["d"], rise, road_h, P.ROAD))
        if left_exit["x"] + left_exit["w"] > terrace_end:
            self.parts.append(box(terrace_end, left_exit["y"], z0, left_exit["x"] + left_exit["w"] - terrace_end, left_exit["d"], road_h, P.ROAD))
        left_walk_end = min(left_exit["x"] + left_exit["w"], road["left"] - sidewalk)
        left_ramp_end = min(ramp_start, left_walk_end)
        for side_y in (left_exit["y"] - sidewalk, left_exit["y"] + left_exit["d"]):
            if left_ramp_end > left_exit["x"]:
                self._add_walk_box(left_exit["x"], side_y, z0 + rise, left_ramp_end - left_exit["x"], sidewalk, curb, P.WALK, exit_cuts)
            if left_walk_end > ramp_start:
                self.parts.append(ramp(ramp_start, side_y, z0, min(ramp_run, left_walk_end - ramp_start), sidewalk, rise, curb, P.WALK))

        # Front-right exit road + sidewalks
        curve_y = L.apron_curve_start_y
        self.parts.append(box(right_exit["x"], curve_y, z0, right_exit["w"], right_exit["y"] + right_exit["d"] - curve_y, road_h, P.ROAD))
        right_walk_end = min(right_exit["y"] + right_exit["d"], road["front"] - sidewalk)
        self._add_walk_box(right_exit["x"] - sidewalk, curve_y, z0, sidewalk, max(fillet_cy - curve_y, 0), curb, P.WALK, exit_cuts)
        self._add_walk_box(right_exit["x"] + right_exit["w"], curve_y, z0, sidewalk, max(right_walk_end - curve_y, 0), curb, P.WALK, exit_cuts)

        # Junction sidewalk fills (shared greedy grid packer)
        regions = (
            (terrace_end, left_exit["y"] - sidewalk - 2.0, left_exit["x"] + left_exit["w"] + 2.0, left_exit["y"] + left_exit["d"] + sidewalk + 2.0),
            (right_exit["x"] - sidewalk - 2.0, right_exit["y"], right_exit["x"] + right_exit["w"] + sidewalk + 2.0, road["front"] + rad + sidewalk),
        )
        for x0, y0, x1, y1 in regions:
            fill_grid_boxes(
                self.parts,
                x0,
                y0,
                x1,
                y1,
                0.25,
                lambda x, y: (
                    0.0 <= x <= plinth["w"]
                    and 0.0 <= y <= plinth["d"]
                    and not (fillet_cx <= x <= fillet_cx + fillet_r and fillet_cy <= y <= fillet_cy + fillet_r)
                    and not L.on_road(x, y)
                    and L.dist_to_road(x, y) <= sidewalk + 1e-6
                ),
                z0,
                curb,
                P.WALK,
            )

    # ------------------------------------------------------------------
    # Apron ramp, roads, sidewalks, and ground
    # ------------------------------------------------------------------

    def _add_ramp_grid(self, inside, z_fn, h: float, color: P.Color, step: float = 0.4) -> None:
        L = self.layout
        apron = L.apron
        x = L.apron_ramp_low_x
        high = L.apron_ramp_high_x
        while x < high - 1e-9:
            w = min(step, high - x)
            y = apron["y"]
            while y < -1e-9:
                d = min(step, -y)
                if inside(x + w / 2, y + d / 2):
                    add_cell_prism(
                        self.parts,
                        x,
                        y,
                        w,
                        d,
                        z_fn(x, y),
                        z_fn(x + w, y),
                        z_fn(x + w, y + d),
                        z_fn(x, y + d),
                        h,
                        color,
                    )
                y += step
            x += step

    def _add_apron_roads_and_ground(self) -> None:
        L = self.layout
        apron, plinth = L.apron, L.plinth
        sidewalk, curb, road_h = L.sidewalk, L.curb, L.road_h
        low, high = L.apron_ramp_low_x, L.apron_ramp_high_x

        # Ramp body under the apron road + sidewalks
        ramp_outline = clip_poly_y(L.apron_road_outline(sidewalk), y_min=apron["y"], y_max=0.0)
        step = 0.4
        x = low
        while x < high - 1e-9:
            w = min(step, high - x)
            y = apron["y"]
            while y < -1e-9:
                d = min(step, -y)
                cx, cy = x + w / 2, y + d / 2
                if point_in_poly(cx, cy, ramp_outline):
                    z00 = L.apron_road_z(x, y)
                    z10 = L.apron_road_z(x + w, y)
                    z11 = L.apron_road_z(x + w, y + d)
                    z01 = L.apron_road_z(x, y + d)
                    base = L.apron_land_z(cx, cy)
                    if max(z00, z10, z11, z01) > base + 1e-6:
                        self.parts.append(
                            mesh(
                                [
                                    [x, y, base], [x + w, y, base], [x + w, y + d, base], [x, y + d, base],
                                    [x, y, z00], [x + w, y, z10], [x + w, y + d, z11], [x, y + d, z01],
                                ],
                                [[4, 5, 6, 7], [0, 3, 2, 1], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]],
                                P.PLINTH,
                            )
                        )
                y += step
            x += step
        high_piece = clip_poly_x(clip_poly_x(ramp_outline, x_min=high), x_max=L.apron_terrace_x)
        if len(high_piece) >= 3 and plinth["h"] > apron["h"] + 1e-6:
            add_polygon(self.parts, high_piece, apron["h"], plinth["h"] - apron["h"], P.PLINTH)

        # Apron road surface
        outline = L.apron_road_outline()
        apron_road = clip_poly_y(outline, y_max=0.0)
        add_polygon(self.parts, clip_poly_x(apron_road, x_max=low), apron["h"], road_h, P.ROAD)
        self._add_ramp_grid(lambda px, py: point_in_poly(px, py, apron_road), L.apron_road_z, road_h, P.ROAD)
        add_polygon(self.parts, clip_poly_x(apron_road, x_min=high), plinth["h"], road_h, P.ROAD)
        add_polygon(self.parts, clip_poly_y(outline, y_min=0.0), plinth["h"], road_h, P.ROAD)

        # Apron sidewalk ring
        outer = L.apron_road_outline(sidewalk)
        if len(outline) != len(outer) or len(outline) < 3:
            for y0, y1, z in ((apron["y"], apron["y"] + apron["d"], apron["h"]), (0.0, L.apron_curve_start_y + sidewalk, plinth["h"])):
                fill_grid_boxes(
                    self.parts,
                    apron["x"],
                    y0,
                    apron["x"] + apron["w"],
                    y1,
                    0.25,
                    lambda px, py: not L.in_screen_bay(px, py) and not L.on_road(px, py) and L.dist_to_road(px, py) <= sidewalk + 1e-6,
                    z,
                    curb,
                    P.WALK,
                )
        else:
            n = len(outline)
            for i in range(n):
                quad = [outer[i], outer[(i + 1) % n], outline[(i + 1) % n], outline[i]]
                apron_piece = clip_poly_y(quad, y_min=apron["y"], y_max=0.0)
                if len(apron_piece) >= 3:
                    cx = sum(p[0] for p in apron_piece) / len(apron_piece)
                    cy = sum(p[1] for p in apron_piece) / len(apron_piece)
                    if not L.in_screen_bay(cx, cy):
                        add_polygon(self.parts, clip_poly_x(apron_piece, x_max=low), apron["h"], curb, P.WALK)
                        self._add_ramp_grid(lambda px, py, piece=apron_piece: point_in_poly(px, py, piece), L.apron_road_z, curb, P.WALK)
                        add_polygon(self.parts, clip_poly_x(apron_piece, x_min=high), plinth["h"], curb, P.WALK)
                plinth_piece = clip_poly_y(quad, y_min=0.0)
                if len(plinth_piece) >= 3:
                    add_polygon(self.parts, plinth_piece, plinth["h"], curb, P.WALK)

        # Apron building pads & ground fills
        for item in L.data.get("apron_filler", []):
            z = L.apron_item_z(item)
            land = L.apron_item_land_z(item)
            if z > land + 1e-6:
                self.parts.append(box(item["x"], item["y"], land, item["w"], item["d"], z - land, P.GROUND))
            self.parts.append(box(item["x"], item["y"], z, item["w"], item["d"], curb, P.GROUND))

        for x0, x1, z in (
            (apron["x"], L.apron_terrace_x, apron["h"]),
            (L.apron_terrace_x, apron["x"] + apron["w"], plinth["h"]),
        ):
            fill_grid_boxes(
                self.parts,
                x0,
                apron["y"],
                x1,
                0.0,
                0.25,
                lambda px, py: not L.in_screen_bay(px, py) and not L.on_road(px, py) and L.dist_to_road(px, py) > sidewalk + 1e-6,
                z,
                curb,
                P.GROUND,
            )

    # ------------------------------------------------------------------
    # Parking, monument, buildings, arches, lamps, car
    # ------------------------------------------------------------------

    def _add_parking(self) -> None:
        L = self.layout
        for lot in L.data.get("parking", []):
            self.parts.append(box(lot["x"], lot["y"], L.walk_z(lot["x"] + lot["w"] / 2), lot["w"], lot["d"], 0.2, P.PARK))

    def _add_monument(self) -> None:
        L = self.layout
        m, pose = L.monument, L.monument_pose
        court_z = pose["court_z"]
        self.parts.append(box(m["cx"] - m["platform_w"] / 2, m["cy"] - m["platform_d"] / 2, court_z, m["platform_w"], m["platform_d"], 1.2, P.MONUMENT))
        for dx in (-m["span_x"] / 2, m["span_x"] / 2):
            for dy in (-m["span_y"] / 2, m["span_y"] / 2):
                self.parts.append(cyl(m["cx"] + dx, m["cy"] + dy, court_z + 1.2, m["column_r"], m["column_h"], P.MONUMENT))
        self.parts.append(box(pose["roof_x"], pose["roof_y"], pose["roof_z"], pose["roof_w"], pose["roof_d"], m["roof_h"], P.MONUMENT))

    def _add_buildings_and_street_furniture(self) -> None:
        L = self.layout
        for load in L.data["load"]:
            load_z = L.walk_z(load["x"] + load["w"] / 2)
            self.parts.append(box(load["x"], load["y"], load_z, load["w"], load["d"], load["h"], P.LOAD))
            if "display_w" in load:
                dx = load["x"] + load["display_inset_x"]
                dz = load_z + load["display_inset_z"]
                self.parts.append(box(dx, load["y"] - 0.2, dz, load["display_w"], 0.25, load["display_h"], P.FRAME))
                sw = load.get("screen_w", load["display_w"] - 2.0)
                sh = load.get("screen_h", load["display_h"] - 2.0)
                self.parts.append(
                    box(
                        dx + (load["display_w"] - sw) / 2,
                        load["y"] - 0.35,
                        dz + (load["display_h"] - sh) / 2,
                        sw,
                        0.2,
                        sh,
                        P.SCREEN,
                    )
                )
        for filler in L.data["filler"]:
            color = P.TOWER if filler.get("kind") == "tower" else P.FILLER
            z = L.walk_z(filler["x"] + filler["w"] / 2, filler["y"] + filler["d"] / 2)
            self.parts.append(
                box(
                    filler["x"], filler["y"], z, filler["w"], filler["d"], filler["h"], color,
                    rot_deg=float(filler.get("rot_deg", 0.0) or 0.0),
                )
            )
        for filler in L.data.get("apron_filler", []):
            z = L.apron_item_z(filler) + L.curb
            self.parts.append(
                box(
                    filler["x"], filler["y"], z, filler["w"], filler["d"], filler["h"], P.FILLER,
                    rot_deg=float(filler.get("rot_deg", 0.0) or 0.0),
                )
            )
        for stop in L.data["stop"]:
            z = L.walk_z(stop["x"] + stop["w"] / 2)
            self.parts.append(
                box(
                    stop["x"], stop["y"], z, stop["w"], stop["d"], stop["h"], P.MASS,
                    rot_deg=float(stop.get("rot_deg", 0.0) or 0.0),
                )
            )
        for arch in L.data["arch"]:
            z = L.walk_z(arch["x"] + arch["w"] / 2)
            self.parts.append(box(arch["x"], arch["y"], z + arch["clear_h"], arch["w"], arch["d"], arch["h"] - arch["clear_h"], P.ARCH))
        for lamp in L.data.get("lamp", []):
            z = L.walk_z(lamp["x"], lamp["y"])
            self.parts.append(cyl(lamp["x"], lamp["y"], z, 0.35, 3.2, P.LAMP))
            self.parts.append(box(lamp["x"] - 0.45, lamp["y"] - 0.45, z + 3.2, 0.9, 0.9, 0.7, P.LAMP))
        car = L.car
        self.parts.append(box(car["cx"] - car["w"] / 2, car["cy"] - car["d"] / 2, L.plinth["h"] + L.road_h, car["w"], car["d"], car["h"], P.CAR))
