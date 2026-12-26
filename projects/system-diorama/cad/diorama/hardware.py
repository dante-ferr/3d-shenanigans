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

        def add(part: dict, part_id: str, name: str, category: str, detail: str) -> None:
            part["meta"] = {"id": part_id, "name": name, "category": category, "detail": detail}
            parts.append(part)

        # Hollow plinth shell
        shell_info = ("plinth", "Hollow Plinth Shell", "Structure", "150 × 80 × 40 mm outer, 2 mm walls (146 × 76 × 36 mm cavity).")
        add(box(px, py, 0, pw, pd, self.FLOOR_H, P.HW_SHELL), *shell_info)
        front_h = 8.0 if cutaway else ph - 1.0
        add(box(px, py, self.FLOOR_H, pw, self.WALL, front_h - self.FLOOR_H, P.HW_SHELL), *shell_info)
        add(box(px, py + pd - self.WALL, self.FLOOR_H, pw, self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)
        add(box(px, py + self.WALL, self.FLOOR_H, self.WALL, pd - 2 * self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)
        add(box(px + pw - self.WALL, py + self.WALL, self.FLOOR_H, self.WALL, pd - 2 * self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)

        # 36 mm pancake stepper + isolation pad + shaft + 20T drive pulley
        motor_z0 = self.FLOOR_H + self.PAD_H
        motor_info = ("motor", "36 mm NEMA 14 Pancake Stepper", "Drive", "36 mm Ø × 20 mm body on 2.5 mm rubber isolation pad. Driven at 12 V via TMC2209 (disabled when parked).")
        add(cyl(g["motor_x"], g["motor_y"], self.FLOOR_H, self.MOTOR_R + 1.0, self.PAD_H, P.HW_MOUNT), *motor_info)
        add(cyl(g["motor_x"], g["motor_y"], motor_z0, self.MOTOR_R, self.MOTOR_H, P.HW_MOTOR), *motor_info)
        pulley_info = ("pulley", "20T GT2 Drive Pulley", "Drive", "12.7 mm pitch diameter on motor shaft, engaging the inside of the back straight belt.")
        add(cyl(g["motor_x"], g["motor_y"], motor_z0 + self.MOTOR_H, 2.5, self.BELT_Z0 + self.BELT_H - (motor_z0 + self.MOTOR_H) + 1.0, P.HW_PULLEY), *pulley_info)
        add(cyl(g["motor_x"], g["motor_y"], self.BELT_Z0 - 1.0, self.DRIVE_PULLEY_R, self.BELT_H + 2.0, P.HW_PULLEY), *pulley_info)

        # Corner flanged idler bearings & belt arcs
        idler_info = ("idlers", "Corner Idler Bearings (8× MR63ZZ)", "Drive", "6 mm OD flanged bearings (2 per corner) guiding the belt cleanly along R = 11.5 mm curves.")
        for ix, iy in g["idlers"]:
            add(cyl(ix, iy, self.BELT_Z0 - 1.0, self.IDLER_R, self.BELT_H + 2.0, P.HW_PULLEY), *idler_info)
        belt_info = ("belt", "208 mm GT2 Closed-Loop Belt", "Drive", "104-tooth 6 mm wide GT2 belt tracking the 208.3 mm road centerline.")
        for ccx, ccy, a0, a1 in g["corners"]:
            add(tube(ccx, ccy, self.BELT_Z0, g["r_c"] + self.BELT_THICK / 2, g["r_c"] - self.BELT_THICK / 2, self.BELT_H, P.HW_BELT, a0, a1), *belt_info)
        add(box(g["cx_l"], g["belt_y_b"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["cx_l"], g["belt_y_f"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["belt_x_l"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["belt_x_r"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT), *belt_info)

        # Bogie, magnets, car, and Hall sensor
        bogie_z0 = self.BELT_Z0 + self.BELT_H + 1.0
        bx, by = car["cx"], car["cy"]
        bogie_info = ("bogie", "2-Magnet Bogie & Vintage Car", "Drive", "Single-point pivoted bogie with two 3 mm magnets coupling through the 1.0 mm road deck to the passive 12 × 6 mm car.")
        add(box(bx - 5.0, by - 2.5, bogie_z0, 10.0, 5.0, self.BOGIE_H, P.HW_BOGIE), *bogie_info)
        add(cyl(bx - 3.0, by, bogie_z0 + 1.5, 1.5, 2.0, P.HW_MAGNET), *bogie_info)
        add(cyl(bx + 3.0, by, bogie_z0 + 1.5, 1.5, 2.0, P.HW_MAGNET), *bogie_info)
        add(box(bx - car["w"] / 2, by - car["d"] / 2, ph - 0.7, car["w"], car["d"], car["h"], P.CAR), *bogie_info)

        stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
        add(
            box(stop1["cx"] - 2.0, stop1["cy"] - 1.5, bogie_z0 + 1.0, 4.0, 3.0, 2.0, P.HW_HALL),
            "hall",
            "Hall Home Sensor (Stop 1)",
            "Sensor",
            "Pre-soldered 3-pin Hall module wired to GPIO 14 (INPUT_PULLUP). Reads the bogie's own magnet to home the loop.",
        )

        # WS2812B 5V Addressable LED chain under all 10 workspace stop buildings
        led_col = (0.98, 0.74, 0.22)
        led_wire = (0.85, 0.32, 0.56)
        led_z = ph - 4.0  # Mounted just beneath each hollow building light shaft
        led_info = ("leds", "WS2812B City LED Chain (10 Stops)", "Lighting", "Pre-wired 5 V addressable LEDs on GPIO 21 under each workspace building's hollow shaft. Subtle ambient glow + active workspace highlight.")
        led_pts: list[tuple[float, float]] = []
        for st in L.data["stop"]:
            lx = st["x"] + st["w"] / 2.0
            ly = st["y"] + st["d"] / 2.0
            led_pts.append((lx, ly))
            add(box(lx - 2.0, ly - 2.0, led_z, 4.0, 4.0, 1.8, led_col), *led_info)
        for i in range(len(led_pts) - 1):
            x0, y0 = led_pts[i]
            x1, y1 = led_pts[i + 1]
            # Thin daisy-chain bus segment between consecutive workspace LEDs
            steps = 6
            for k in range(steps):
                t = (k + 0.5) / steps
                mx = x0 + (x1 - x0) * t
                my = y0 + (y1 - y0) * t
                add(box(mx - 0.6, my - 0.6, led_z + 0.4, 1.2, 1.2, 0.8, led_wire), *led_info)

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

        add(
            box(self.TRAY_X, self.TRAY_Y, tray_z, self.TRAY_W, self.TRAY_D, self.TRAY_H, TRAY),
            "tray",
            "3D-Printed Snap-In Module Tray",
            "Structure",
            "60 × 68 × 1.6 mm PLA tray holding all pre-soldered modules neatly in place (zero custom PCB).",
        )

        # 1) ESP32-S3 DevKitC-1
        esp_info = ("esp32", "ESP32-S3 DevKitC-1", "MCU", "25.4 × 62.7 mm pre-soldered dev board. Native USB-C faces back plinth wall. Drives displays, stepper, Hall sensor, and LEDs.")
        add(box(self.ESP_X, self.ESP_Y, mod_z, self.ESP_W, self.ESP_D, 1.6, PCB_DARK), *esp_info)
        add(box(self.ESP_X + 0.8, self.ESP_Y + 3.0, mod_z + 1.6, 2.5, 56.0, 2.5, P.HW_IC), *esp_info)
        add(box(self.ESP_X + self.ESP_W - 3.3, self.ESP_Y + 3.0, mod_z + 1.6, 2.5, 56.0, 2.5, P.HW_IC), *esp_info)
        for i in range(18):
            py_pin = self.ESP_Y + 4.5 + i * 3.0
            add(box(self.ESP_X + 1.7, py_pin, mod_z + 4.1, 0.6, 0.6, 5.5, GOLD), *esp_info)
            add(box(self.ESP_X + self.ESP_W - 2.3, py_pin, mod_z + 4.1, 0.6, 0.6, 5.5, GOLD), *esp_info)
        add(box(self.ESP_X + 3.7, self.ESP_Y + 2.0, mod_z + 1.6, 18.0, 6.5, 2.0, P.HW_IC), *esp_info)
        add(box(self.ESP_X + 3.7, self.ESP_Y + 8.5, mod_z + 1.6, 18.0, 18.5, 3.2, SHIELD), *esp_info)
        add(box(self.ESP_X + 4.0, self.ESP_Y + self.ESP_D - 5.5, mod_z + 1.6, 7.5, 8.5, 3.2, SHIELD), *esp_info)
        add(box(self.ESP_X + 14.0, self.ESP_Y + self.ESP_D - 5.5, mod_z + 1.6, 7.5, 8.5, 3.2, SHIELD), *esp_info)

        # 2) TMC2209 StepStick + expansion carrier
        tmc_info = ("tmc2209", "TMC2209 Carrier + Heatsink", "Motor Driver", "25 × 30 mm silent StealthChop driver. Screw terminals for 12 V VM & 4-wire stepper; jumpers for STEP/DIR/EN/VIO.")
        add(box(self.TMC_X, self.TMC_Y, mod_z, self.TMC_W, self.TMC_D, 1.6, P.HW_IC), *tmc_info)
        add(box(self.TMC_X + 2.0, self.TMC_Y + 4.0, mod_z + 1.6, 15.0, 20.0, 2.0, PCB_BLUE), *tmc_info)
        add(box(self.TMC_X + 5.0, self.TMC_Y + 9.0, mod_z + 3.6, 9.0, 9.0, 2.0, HEATSINK), *tmc_info)
        for fin in range(4):
            add(box(self.TMC_X + 5.2 + fin * 2.3, self.TMC_Y + 9.2, mod_z + 5.6, 1.1, 8.6, 6.5, HEATSINK), *tmc_info)
        add(box(self.TMC_X + self.TMC_W - 6.5, self.TMC_Y + 3.0, mod_z + 1.6, 6.0, 16.0, 8.0, TERM_GREEN), *tmc_info)
        add(box(self.TMC_X + self.TMC_W - 6.5, self.TMC_Y + 21.0, mod_z + 1.6, 6.0, 7.5, 8.0, TERM_GREEN), *tmc_info)

        # 3) 12V -> 5V buck converter module
        buck_info = ("buck", "12 V → 5 V Buck Converter", "Power", "22 × 17 mm step-down module with screw terminals. Supplies 5 V to the WS2812B LED chain & logic (~88% efficient).")
        add(box(self.BUCK_X, self.BUCK_Y, mod_z, self.BUCK_W, self.BUCK_D, 1.6, PCB_BLUE), *buck_info)
        add(box(self.BUCK_X + 7.5, self.BUCK_Y + 5.0, mod_z + 1.6, 7.0, 7.0, 4.5, P.HW_IC), *buck_info)
        add(cyl(self.BUCK_X + 4.5, self.BUCK_Y + 4.5, mod_z + 1.6, 2.5, 7.0, SHIELD), *buck_info)
        add(cyl(self.BUCK_X + 17.5, self.BUCK_Y + 12.5, mod_z + 1.6, 2.5, 7.0, SHIELD), *buck_info)
        add(box(self.BUCK_X + 0.5, self.BUCK_Y + 9.0, mod_z + 1.6, 5.5, 7.5, 7.5, TERM_GREEN), *buck_info)
        add(box(self.BUCK_X + self.BUCK_W - 6.0, self.BUCK_Y + 1.0, mod_z + 1.6, 5.5, 7.5, 7.5, TERM_GREEN), *buck_info)

        # 4) Back-wall screw-terminal DC barrel jack
        dc_info = ("dc_jack", "Back-Wall 12 V DC Barrel Jack", "Power", "Screw-terminal barrel jack entering from the back wall next to USB-C. Feeds 12 V ONLY to Buck IN+ and TMC2209 VM.")
        add(box(38.0, 68.0, mod_z, 10.0, 10.0, 11.0, P.HW_IC), *dc_info)
        add(box(38.5, 63.0, mod_z, 9.0, 5.0, 8.5, TERM_GREEN), *dc_info)

        # 5) Mini solderless power distribution bus (Wago / mini bus block on right floor pocket)
        add(
            box(114.0, 10.0, tray_z, 26.0, 14.0, 8.0, (0.86, 0.84, 0.78)),
            "bus",
            "Mini Power Bus / 470 µF + 330 Ω",
            "Power",
            "Solderless Wago / mini-breadboard bus splitting common GND, 5 V, and 3.3 V, plus the 470 µF cap & 330 Ω resistor for the LEDs.",
        )

        # Front 2.0" tilted display
        dpose = L.display_pose
        front_disp_info = ("lcd_front", 'Front 2.0" ST7789 Display', "Display", "Landscape 320 × 240 IPS bare glass (2.5 mm thick) in 4.0 mm tilted frame. FPC routes into a pre-soldered breakout on the tray.")
        add(panel_mesh(dpose["x"], dpose["y"], dpose["z"], dpose["w"], dpose["h"], dpose["tilt"], dpose["thickness"], P.FRAME), *front_disp_info)
        add(panel_mesh(dpose["screen_x"], dpose["screen_y"], dpose["screen_z"], dpose["screen_w"], dpose["screen_h"], dpose["tilt"], dpose["screen_thickness"], P.SCREEN), *front_disp_info)

        # LW shell + flush portrait 0.96" SPI IPS display
        lw_z0 = ph + terrace["rise"]
        lw_info = ("lcd_lw", 'LW Portrait 0.96" SPI IPS Display', "Display", "13.5 × 24.0 mm bare glass flush in LW's front face. FPC drops straight down through LW into the plinth.")
        add(box(lw["x"], lw["y"] + lw["d"] - 1.6, lw_z0, lw["w"], 1.6, lw["h"], P.LOAD), *lw_info)
        add(box(lw["x"], lw["y"], lw_z0, 1.6, lw["d"], lw["h"], P.LOAD), *lw_info)
        add(box(lw["x"] + lw["w"] - 1.6, lw["y"], lw_z0, 1.6, lw["d"], lw["h"], P.LOAD), *lw_info)
        add(
            box(
                lw["x"] + (lw["w"] - self.DISP096_W) / 2.0,
                lw["y"] + 0.4,
                lw_z0 + (lw["h"] - self.DISP096_H) / 2.0,
                self.DISP096_W,
                self.DISP096_T,
                self.DISP096_H,
                P.SCREEN,
            ),
            *lw_info,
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
