"""Hollow-plinth hardware-fit 3D builder and clearance validator.

Models off-the-shelf pre-soldered modules (ESP32-S3 DevKitC-1, TMC2209 carrier,
12 V -> 5 V buck converter, screw-terminal DC barrel jack) seated in a
3D-printed snap-in mounting tray alongside the 36 mm pancake stepper drive.
"""

from __future__ import annotations

import math

from . import palette as P
from .geometry import box, cyl, panel_mesh, tube
from .layout import DioramaLayout


class HardwareBuilder:
    """Builds the hollow plinth + off-the-shelf hardware mockup and validates clearances."""

    WALL = 2.0
    FLOOR_H = 2.0
    PAD_H = 2.5
    MOTOR_R = 18.0         # 36 mm NEMA 14 pancake stepper
    MOTOR_H = 20.0
    DRIVE_PULLEY_R = 6.37  # 20T GT2 pitch radius
    IDLER_R = 3.0          # 6 mm OD MR63ZZ flanged idler bearing
    BELT_Z0 = 27.0
    BELT_H = 6.0
    BELT_THICK = 1.4
    BOGIE_H = 3.5

    # 3D-printed snap-in tray in the left plinth pocket
    TRAY_X = 4.0
    TRAY_Y = 6.0
    TRAY_W = 60.0
    TRAY_D = 68.0
    TRAY_H = 1.6

    # Off-the-shelf pre-soldered modules (mm)
    ESP_X, ESP_Y, ESP_W, ESP_D, ESP_H = 6.0, 11.0, 25.4, 62.7, 12.0       # ESP32-S3 DevKitC-1
    TMC_X, TMC_Y, TMC_W, TMC_D, TMC_H = 35.0, 34.0, 25.0, 30.0, 14.0     # TMC2209 StepStick + carrier
    BUCK_X, BUCK_Y, BUCK_W, BUCK_D, BUCK_H = 35.0, 12.0, 22.0, 17.0, 10.0  # 12V->5V buck module

    DISP096_W = 13.5       # portrait bare 0.96" SPI IPS
    DISP096_H = 24.0
    DISP096_T = 1.6

    def __init__(self, layout: DioramaLayout) -> None:
        self.layout = layout

    def _drive_geometry(self) -> dict:
        road = self.layout.road
        rw = road["width"]
        r_out = road["radius"]
        r_c = r_out - rw / 2.0
        cx_l, cx_r = road["left"] + r_out, road["right"] - r_out
        cy_f, cy_b = road["front"] + r_out, road["back"] - r_out
        belt_y_b = road["back"] - rw / 2.0
        belt_y_f = road["front"] + rw / 2.0
        belt_x_l = road["left"] + rw / 2.0
        belt_x_r = road["right"] - rw / 2.0
        idler_orbit = r_c - self.IDLER_R - self.BELT_THICK / 2.0
        corners = (
            (cx_l, cy_f, math.pi, 1.5 * math.pi),
            (cx_r, cy_f, 1.5 * math.pi, 2.0 * math.pi),
            (cx_r, cy_b, 0.0, 0.5 * math.pi),
            (cx_l, cy_b, 0.5 * math.pi, math.pi),
        )
        idlers = [
            (ccx + idler_orbit * math.cos(a0 + (a1 - a0) * frac), ccy + idler_orbit * math.sin(a0 + (a1 - a0) * frac))
            for ccx, ccy, a0, a1 in corners
            for frac in (1 / 6, 5 / 6)
        ]
        return {
            "r_c": r_c,
            "cx_l": cx_l,
            "cx_r": cx_r,
            "cy_f": cy_f,
            "cy_b": cy_b,
            "belt_y_b": belt_y_b,
            "belt_y_f": belt_y_f,
            "belt_x_l": belt_x_l,
            "belt_x_r": belt_x_r,
            "motor_x": (cx_l + cx_r) / 2.0,
            "motor_y": belt_y_b - self.DRIVE_PULLEY_R,
            "corners": corners,
            "idlers": idlers,
        }

    def build(self, *, cutaway: bool = False) -> list[dict]:
        L = self.layout
        plinth, car, lw, terrace = L.plinth, L.car, L.load_west, L.left_terrace
        px, py, pw, pd, ph = plinth["x"], plinth["y"], plinth["w"], plinth["d"], plinth["h"]
        g = self._drive_geometry()
        parts: list[dict] = []

        # Hollow plinth shell
        parts.append(box(px, py, 0, pw, pd, self.FLOOR_H, P.HW_SHELL))
        front_h = 8.0 if cutaway else ph - 1.0
        parts.append(box(px, py, self.FLOOR_H, pw, self.WALL, front_h - self.FLOOR_H, P.HW_SHELL))
        parts.append(box(px, py + pd - self.WALL, self.FLOOR_H, pw, self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL))
        parts.append(box(px, py + self.WALL, self.FLOOR_H, self.WALL, pd - 2 * self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL))
        parts.append(box(px + pw - self.WALL, py + self.WALL, self.FLOOR_H, self.WALL, pd - 2 * self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL))

        # 36 mm pancake stepper + isolation pad + shaft + 20T drive pulley
        motor_z0 = self.FLOOR_H + self.PAD_H
        parts.append(cyl(g["motor_x"], g["motor_y"], self.FLOOR_H, self.MOTOR_R + 1.0, self.PAD_H, P.HW_MOUNT))
        parts.append(cyl(g["motor_x"], g["motor_y"], motor_z0, self.MOTOR_R, self.MOTOR_H, P.HW_MOTOR))
        parts.append(cyl(g["motor_x"], g["motor_y"], motor_z0 + self.MOTOR_H, 2.5, self.BELT_Z0 + self.BELT_H - (motor_z0 + self.MOTOR_H) + 1.0, P.HW_PULLEY))
        parts.append(cyl(g["motor_x"], g["motor_y"], self.BELT_Z0 - 1.0, self.DRIVE_PULLEY_R, self.BELT_H + 2.0, P.HW_PULLEY))

        # Corner flanged idler bearings & belt arcs
        for ix, iy in g["idlers"]:
            parts.append(cyl(ix, iy, self.BELT_Z0 - 1.0, self.IDLER_R, self.BELT_H + 2.0, P.HW_PULLEY))
        for ccx, ccy, a0, a1 in g["corners"]:
            parts.append(tube(ccx, ccy, self.BELT_Z0, g["r_c"] + self.BELT_THICK / 2, g["r_c"] - self.BELT_THICK / 2, self.BELT_H, P.HW_BELT, a0, a1))

        # Straight belt runs
        parts.append(box(g["cx_l"], g["belt_y_b"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT))
        parts.append(box(g["cx_l"], g["belt_y_f"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT))
        parts.append(box(g["belt_x_l"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT))
        parts.append(box(g["belt_x_r"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT))

        # Bogie, magnets, car, and Hall sensor
        bogie_z0 = self.BELT_Z0 + self.BELT_H + 1.0
        bx, by = car["cx"], car["cy"]
        parts.append(box(bx - 5.0, by - 2.5, bogie_z0, 10.0, 5.0, self.BOGIE_H, P.HW_BOGIE))
        parts.append(cyl(bx - 3.0, by, bogie_z0 + 1.5, 1.5, 2.0, P.HW_MAGNET))
        parts.append(cyl(bx + 3.0, by, bogie_z0 + 1.5, 1.5, 2.0, P.HW_MAGNET))
        parts.append(box(bx - car["w"] / 2, by - car["d"] / 2, ph - 0.7, car["w"], car["d"], car["h"], P.CAR))

        stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
        parts.append(box(stop1["cx"] - 2.0, stop1["cy"] - 1.5, bogie_z0 + 1.0, 4.0, 3.0, 2.0, P.HW_HALL))

        # 3D-printed snap-in mounting tray + detailed off-the-shelf pre-soldered modules
        tray_z = self.FLOOR_H
        mod_z = tray_z + self.TRAY_H
        TRAY = (0.42, 0.44, 0.48)
        PCB_DARK = (0.10, 0.36, 0.20)
        PCB_BLUE = (0.12, 0.28, 0.58)
        SHIELD = (0.76, 0.78, 0.82)
        GOLD = (0.88, 0.74, 0.24)
        TERM_GREEN = (0.14, 0.56, 0.28)
        HEATSINK = (0.20, 0.45, 0.78)

        parts.append(box(self.TRAY_X, self.TRAY_Y, tray_z, self.TRAY_W, self.TRAY_D, self.TRAY_H, TRAY))

        # 1) ESP32-S3 DevKitC-1: PCB + dual pin headers + metallic WROOM-1 shield + dual USB-C ports at back wall
        parts.append(box(self.ESP_X, self.ESP_Y, mod_z, self.ESP_W, self.ESP_D, 1.6, PCB_DARK))
        # Left & right black header rails + gold pins
        parts.append(box(self.ESP_X + 0.8, self.ESP_Y + 3.0, mod_z + 1.6, 2.5, 56.0, 2.5, P.HW_IC))
        parts.append(box(self.ESP_X + self.ESP_W - 3.3, self.ESP_Y + 3.0, mod_z + 1.6, 2.5, 56.0, 2.5, P.HW_IC))
        for i in range(18):
            py_pin = self.ESP_Y + 4.5 + i * 3.0
            parts.append(box(self.ESP_X + 1.7, py_pin, mod_z + 4.1, 0.6, 0.6, 5.5, GOLD))
            parts.append(box(self.ESP_X + self.ESP_W - 2.3, py_pin, mod_z + 4.1, 0.6, 0.6, 5.5, GOLD))
        # WROOM-1 RF shield + antenna
        parts.append(box(self.ESP_X + 3.7, self.ESP_Y + 2.0, mod_z + 1.6, 18.0, 6.5, 2.0, P.HW_IC))
        parts.append(box(self.ESP_X + 3.7, self.ESP_Y + 8.5, mod_z + 1.6, 18.0, 18.5, 3.2, SHIELD))
        # Dual USB-C ports facing the back plinth wall
        parts.append(box(self.ESP_X + 4.0, self.ESP_Y + self.ESP_D - 5.5, mod_z + 1.6, 7.5, 8.5, 3.2, SHIELD))
        parts.append(box(self.ESP_X + 14.0, self.ESP_Y + self.ESP_D - 5.5, mod_z + 1.6, 7.5, 8.5, 3.2, SHIELD))

        # 2) TMC2209 StepStick + expansion carrier: dark carrier PCB + screw terminals + blue StepStick + finned heatsink
        parts.append(box(self.TMC_X, self.TMC_Y, mod_z, self.TMC_W, self.TMC_D, 1.6, P.HW_IC))
        parts.append(box(self.TMC_X + 2.0, self.TMC_Y + 4.0, mod_z + 1.6, 15.0, 20.0, 2.0, PCB_BLUE))
        # Finned heatsink on TMC2209
        parts.append(box(self.TMC_X + 5.0, self.TMC_Y + 9.0, mod_z + 3.6, 9.0, 9.0, 2.0, HEATSINK))
        for fin in range(4):
            parts.append(box(self.TMC_X + 5.2 + fin * 2.3, self.TMC_Y + 9.2, mod_z + 5.6, 1.1, 8.6, 6.5, HEATSINK))
        # Motor & 12V green screw terminal blocks on carrier edge
        parts.append(box(self.TMC_X + self.TMC_W - 6.5, self.TMC_Y + 3.0, mod_z + 1.6, 6.0, 16.0, 8.0, TERM_GREEN))
        parts.append(box(self.TMC_X + self.TMC_W - 6.5, self.TMC_Y + 21.0, mod_z + 1.6, 6.0, 7.5, 8.0, TERM_GREEN))

        # 3) 12V -> 5V buck converter module: blue PCB + inductor + 2 caps + IN/OUT screw terminals
        parts.append(box(self.BUCK_X, self.BUCK_Y, mod_z, self.BUCK_W, self.BUCK_D, 1.6, PCB_BLUE))
        parts.append(box(self.BUCK_X + 7.5, self.BUCK_Y + 5.0, mod_z + 1.6, 7.0, 7.0, 4.5, P.HW_IC))
        parts.append(cyl(self.BUCK_X + 4.5, self.BUCK_Y + 4.5, mod_z + 1.6, 2.5, 7.0, SHIELD))
        parts.append(cyl(self.BUCK_X + 17.5, self.BUCK_Y + 12.5, mod_z + 1.6, 2.5, 7.0, SHIELD))
        parts.append(box(self.BUCK_X + 0.5, self.BUCK_Y + 9.0, mod_z + 1.6, 5.5, 7.5, 7.5, TERM_GREEN))
        parts.append(box(self.BUCK_X + self.BUCK_W - 6.0, self.BUCK_Y + 1.0, mod_z + 1.6, 5.5, 7.5, 7.5, TERM_GREEN))

        # 4) Back-wall screw-terminal DC barrel jack
        parts.append(box(38.0, 68.0, mod_z, 10.0, 10.0, 11.0, P.HW_IC))
        parts.append(box(38.5, 63.0, mod_z, 9.0, 5.0, 8.5, TERM_GREEN))

        # Front 2.0" tilted display
        dpose = L.display_pose
        parts.append(panel_mesh(dpose["x"], dpose["y"], dpose["z"], dpose["w"], dpose["h"], dpose["tilt"], dpose["thickness"], P.FRAME))
        parts.append(panel_mesh(dpose["screen_x"], dpose["screen_y"], dpose["screen_z"], dpose["screen_w"], dpose["screen_h"], dpose["tilt"], dpose["screen_thickness"], P.SCREEN))

        # LW shell + flush portrait 0.96" SPI IPS display
        lw_z0 = ph + terrace["rise"]
        parts.append(box(lw["x"], lw["y"] + lw["d"] - 1.6, lw_z0, lw["w"], 1.6, lw["h"], P.LOAD))
        parts.append(box(lw["x"], lw["y"], lw_z0, 1.6, lw["d"], lw["h"], P.LOAD))
        parts.append(box(lw["x"] + lw["w"] - 1.6, lw["y"], lw_z0, 1.6, lw["d"], lw["h"], P.LOAD))
        parts.append(
            box(
                lw["x"] + (lw["w"] - self.DISP096_W) / 2.0,
                lw["y"] + 0.4,
                lw_z0 + (lw["h"] - self.DISP096_H) / 2.0,
                self.DISP096_W,
                self.DISP096_T,
                self.DISP096_H,
                P.SCREEN,
            )
        )
        return parts

    def check_clearances(self) -> list[str]:
        L = self.layout
        g = self._drive_geometry()
        lw = L.load_west
        bogie_top = self.BELT_Z0 + self.BELT_H + 1.0 + self.BOGIE_H
        road_deck_bottom = L.plinth["h"] - 0.7 - 1.0
        mod_z = self.FLOOR_H + self.TRAY_H
        min_idler_gap = min(
            math.hypot(x1 - x2, y1 - y2) - 2 * self.IDLER_R
            for i, (x1, y1) in enumerate(g["idlers"])
            for x2, y2 in g["idlers"][i + 1 :]
        )
        checks = [
            ("Vertical stack (bogie top vs road deck bottom)", road_deck_bottom - bogie_top, 0.5),
            ("Motor top vs belt bottom", self.BELT_Z0 - (self.FLOOR_H + self.PAD_H + self.MOTOR_H), 1.0),
            ("Motor vs back plinth wall", (L.plinth["d"] - self.WALL) - (g["motor_y"] + self.MOTOR_R), 2.0),
            ("Motor vs mounting tray right edge", (g["motor_x"] - self.MOTOR_R) - (self.TRAY_X + self.TRAY_W), 2.0),
            ("TMC2209 carrier top vs belt bottom", self.BELT_Z0 - (mod_z + self.TMC_H), 5.0),
            ("ESP32-S3 DevKitC top vs plinth roof", road_deck_bottom - (mod_z + self.ESP_H), 10.0),
            ("Corner idler bearing-to-bearing gap", min_idler_gap, 0.2),
            ('LW width margin around 0.96" portrait display (13.5 mm)', (lw["w"] - self.DISP096_W) / 2.0, 1.5),
            ('LW height margin around 0.96" portrait display (24.0 mm)', (lw["h"] - self.DISP096_H) / 2.0, 2.0),
        ]
        report: list[str] = []
        for label, margin, req in checks:
            status = "OK" if margin >= req else "FAIL"
            report.append(f"[{status}] {label}: {margin:.2f} mm (min {req:.2f} mm)")
            if margin < req:
                raise ValueError(f"Hardware clearance failed: {label} = {margin:.2f} mm < {req:.2f} mm")
        return report
