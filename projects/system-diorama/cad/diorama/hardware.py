"""Hollow-plinth hardware-fit 3D builder and clearance validator.

Models the budget 5 V single-USB off-the-shelf build:
  - Standard ESP32 DevKit (pre-soldered, USB at back wall)
  - 28BYJ-48 5 V geared stepper (28 mm OD x 19 mm tall) + ULN2003 driver board
  - 3D-printed GT2 pulley + 8x 3D-printed PTFE-wrapped corner belt guides + 200 mm GT2 belt
  - Front 2.0" ST7789 SPI IPS + LW portrait 0.96" I2C OLED
  - WS2812B 5 V city LED chain + Hall 3144 home sensor + mini 170-pt breadboard
"""

from __future__ import annotations

import math

from . import palette as P
from .geometry import box, cyl, panel_mesh, tube
from .layout import DioramaLayout


class HardwareBuilder:
    """Builds the hollow plinth + budget 5 V hardware mockup and validates clearances."""

    WALL = 2.0
    FLOOR_H = 2.0
    PAD_H = 2.0
    MOTOR_R = 14.0         # 28BYJ-48 (28 mm diameter)
    MOTOR_H = 19.0
    DRIVE_PULLEY_R = 6.37  # 3D-printed 20T GT2 pulley
    GUIDE_R = 2.5          # 5 mm OD 3D-printed corner belt guide post
    BELT_TARGET_MM = 200.0 # Closed-loop 200-2GT-6 belt (100 teeth)
    BELT_Z0 = 26.5
    BELT_H = 6.0
    BELT_THICK = 1.4
    BOGIE_H = 3.5

    # 3D-printed snap-in tray in the left plinth pocket
    TRAY_X = 4.0
    TRAY_Y = 6.0
    TRAY_W = 68.0
    TRAY_D = 68.0
    TRAY_H = 1.6

    # Off-the-shelf 5 V pre-soldered modules (mm)
    ESP_X, ESP_Y, ESP_W, ESP_D, ESP_H = 6.0, 21.0, 28.0, 52.0, 11.0      # ESP32 DevKit V1
    ULN_X, ULN_Y, ULN_W, ULN_D, ULN_H = 36.0, 38.0, 32.0, 35.0, 10.0     # ULN2003 driver board
    BB_X, BB_Y, BB_W, BB_D, BB_H = 100.0, 8.0, 45.0, 34.5, 8.5           # Mini 170-pt breadboard

    DISP096_W = 14.0       # Portrait 0.96" OLED active + slim bezel
    DISP096_H = 27.0
    DISP096_T = 2.0

    def __init__(self, layout: DioramaLayout) -> None:
        self.layout = layout

    def _drive_geometry(self) -> dict:
        road = self.layout.road
        rw = road["width"]
        r_out = road["radius"]
        r_c = r_out - rw / 2.0
        cx_l, cx_r = road["left"] + r_out, road["right"] - r_out
        cy_f, cy_b = road["front"] + r_out, road["back"] - r_out
        # Inset the belt slightly inward from the 208.3 mm road centerline so a
        # standard 200 mm closed-loop GT2 belt fits natively without cutting.
        straight_len = 2.0 * (cx_r - cx_l) + 2.0 * (cy_b - cy_f)
        r_belt = (self.BELT_TARGET_MM - straight_len) / (2.0 * math.pi)
        belt_inset = r_c - r_belt  # ~1.314 mm inward from road centerline
        belt_y_b = (road["back"] - rw / 2.0) - belt_inset
        belt_y_f = (road["front"] + rw / 2.0) + belt_inset
        belt_x_l = (road["left"] + rw / 2.0) + belt_inset
        belt_x_r = (road["right"] - rw / 2.0) - belt_inset
        belt_perimeter = straight_len + 2.0 * math.pi * r_belt
        guide_orbit = r_belt - self.GUIDE_R - self.BELT_THICK / 2.0
        corners = (
            (cx_l, cy_f, math.pi, 1.5 * math.pi),
            (cx_r, cy_f, 1.5 * math.pi, 2.0 * math.pi),
            (cx_r, cy_b, 0.0, 0.5 * math.pi),
            (cx_l, cy_b, 0.5 * math.pi, math.pi),
        )
        guides = [
            (ccx + guide_orbit * math.cos(a0 + (a1 - a0) * frac), ccy + guide_orbit * math.sin(a0 + (a1 - a0) * frac))
            for ccx, ccy, a0, a1 in corners
            for frac in (1 / 6, 5 / 6)
        ]
        return {
            "r_c": r_c,
            "r_belt": r_belt,
            "belt_inset": belt_inset,
            "belt_perimeter": belt_perimeter,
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
            "guides": guides,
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

        # 28BYJ-48 5V geared stepper + 3D-printed 20T GT2 pulley
        motor_z0 = self.FLOOR_H + self.PAD_H
        motor_info = ("motor", "28BYJ-48 5V Geared Stepper", "Drive", "28 mm Ø × 19 mm whisper-quiet 5 V stepper on 2 mm pad. Runs directly off USB 5 V (~200 mA while moving, 0 mA when parked).")
        add(cyl(g["motor_x"], g["motor_y"], self.FLOOR_H, self.MOTOR_R + 1.0, self.PAD_H, P.HW_MOUNT), *motor_info)
        add(cyl(g["motor_x"], g["motor_y"], motor_z0, self.MOTOR_R, self.MOTOR_H, (0.72, 0.75, 0.80)), *motor_info)
        pulley_info = ("pulley", "3D-Printed 20T GT2 Pulley", "Drive", "Printed on your A1 mini (0.12 mm layer height). Slides straight onto the 28BYJ-48 5 mm double-flat shaft—zero set screw needed.")
        add(cyl(g["motor_x"], g["motor_y"], motor_z0 + self.MOTOR_H, 2.5, self.BELT_Z0 + self.BELT_H - (motor_z0 + self.MOTOR_H) + 1.0, P.HW_PULLEY), *pulley_info)
        add(cyl(g["motor_x"], g["motor_y"], self.BELT_Z0 - 1.0, self.DRIVE_PULLEY_R, self.BELT_H + 2.0, (0.90, 0.55, 0.20)), *pulley_info)

        # 3D-printed smooth corner belt guides + 200 mm GT2 belt (inset 1.31 mm from road centerline)
        guide_info = ("guides", "3D-Printed Corner Belt Guides (8×)", "Drive", "5 mm OD smooth printed posts (wrapped in PTFE tape) inset 1.31 mm inward so the 200 mm GT2 belt fits natively without cutting.")
        for ix, iy in g["guides"]:
            add(cyl(ix, iy, self.BELT_Z0 - 1.0, self.GUIDE_R, self.BELT_H + 2.0, (0.85, 0.85, 0.88)), *guide_info)
        belt_info = ("belt", "200 mm GT2 Closed-Loop Belt", "Drive", f"100-tooth 6 mm wide GT2 belt (exact {g['belt_perimeter']:.1f} mm loop, inset {g['belt_inset']:.2f} mm from road centerline).")
        for ccx, ccy, a0, a1 in g["corners"]:
            add(tube(ccx, ccy, self.BELT_Z0, g["r_belt"] + self.BELT_THICK / 2, g["r_belt"] - self.BELT_THICK / 2, self.BELT_H, P.HW_BELT, a0, a1), *belt_info)
        add(box(g["cx_l"], g["belt_y_b"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["cx_l"], g["belt_y_f"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["belt_x_l"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["belt_x_r"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT), *belt_info)

        # Bogie, magnets, car, and Hall sensor
        bogie_z0 = self.BELT_Z0 + self.BELT_H + 1.0
        bx, by = car["cx"], car["cy"]
        bogie_info = ("bogie", "2-Magnet Bogie & Vintage Car", "Drive", "3D-printed sled with two opposing 3×2 mm magnets (N/S) locking the 12×6 mm car's position and forward heading through the 1 mm road deck.")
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
            "Pre-soldered 3-pin Hall 3144 module on GPIO 14 (INPUT_PULLUP). Reads the bogie's own magnet to home Stop 1.",
        )

        # WS2812B 5V Addressable LED chain under all 10 workspace stop buildings
        led_col = (0.98, 0.74, 0.22)
        led_wire = (0.85, 0.32, 0.56)
        led_z = ph - 4.0
        led_info = ("leds", "WS2812B City LED Chain (10 Stops)", "Lighting", "5 V addressable LEDs on GPIO 21 under each workspace building's hollow shaft. Subtle ambient glow + active workspace highlight.")
        led_pts: list[tuple[float, float]] = []
        for st in L.data["stop"]:
            lx, ly = st["x"] + st["w"] / 2.0, st["y"] + st["d"] / 2.0
            led_pts.append((lx, ly))
            add(box(lx - 2.0, ly - 2.0, led_z, 4.0, 4.0, 1.8, led_col), *led_info)
        for i in range(len(led_pts) - 1):
            x0, y0 = led_pts[i]
            x1, y1 = led_pts[i + 1]
            for k in range(6):
                t = (k + 0.5) / 6
                add(box(x0 + (x1 - x0) * t - 0.6, y0 + (y1 - y0) * t - 0.6, led_z + 0.4, 1.2, 1.2, 0.8, led_wire), *led_info)

        # 3D-printed snap-in tray + ESP32 DevKit + ULN2003 + Mini 170-pt breadboard
        tray_z = self.FLOOR_H
        mod_z = tray_z + self.TRAY_H
        TRAY = (0.42, 0.44, 0.48)
        PCB_DARK = (0.10, 0.36, 0.20)
        PCB_BLUE = (0.12, 0.28, 0.58)
        SHIELD = (0.76, 0.78, 0.82)
        GOLD = (0.88, 0.74, 0.24)
        WHITE_CONN = (0.90, 0.90, 0.92)

        add(
            box(self.TRAY_X, self.TRAY_Y, tray_z, self.TRAY_W, self.TRAY_D, self.TRAY_H, TRAY),
            "tray",
            "3D-Printed Snap-In Module Tray",
            "Structure",
            "PLA tray holding ESP32 DevKit + ULN2003 neatly in the left plinth pocket.",
        )

        # 1) Standard ESP32 DevKit (single USB cable at back wall!)
        esp_info = ("esp32", "ESP32 DevKit (Single USB 5V + Data)", "MCU", "52 × 28 mm pre-soldered ESP32 board (~R$ 32). Single USB cable at the back wall powers the whole 5 V diorama and sends workspace/load telemetry.")
        add(box(self.ESP_X, self.ESP_Y, mod_z, self.ESP_W, self.ESP_D, 1.6, PCB_DARK), *esp_info)
        add(box(self.ESP_X + 0.8, self.ESP_Y + 3.0, mod_z + 1.6, 2.5, 45.0, 2.5, P.HW_IC), *esp_info)
        add(box(self.ESP_X + self.ESP_W - 3.3, self.ESP_Y + 3.0, mod_z + 1.6, 2.5, 45.0, 2.5, P.HW_IC), *esp_info)
        for i in range(15):
            py_pin = self.ESP_Y + 4.5 + i * 3.0
            add(box(self.ESP_X + 1.7, py_pin, mod_z + 4.1, 0.6, 0.6, 5.0, GOLD), *esp_info)
            add(box(self.ESP_X + self.ESP_W - 2.3, py_pin, mod_z + 4.1, 0.6, 0.6, 5.0, GOLD), *esp_info)
        add(box(self.ESP_X + 5.0, self.ESP_Y + 4.0, mod_z + 1.6, 18.0, 18.0, 3.2, SHIELD), *esp_info)
        add(box(self.ESP_X + 10.0, self.ESP_Y + self.ESP_D - 4.0, mod_z + 1.6, 8.0, 7.5, 3.2, SHIELD), *esp_info)

        # 2) ULN2003 5V stepper driver board (included with 28BYJ-48!)
        uln_info = ("uln2003", "ULN2003 5V Driver Board", "Motor Driver", "32 × 35 mm pre-soldered driver included with 28BYJ-48 (~R$ 18 total). 4 jumpers (IN1–IN4) from ESP32 + plug-in white JST socket for the motor.")
        add(box(self.ULN_X, self.ULN_Y, mod_z, self.ULN_W, self.ULN_D, 1.6, PCB_BLUE), *uln_info)
        add(box(self.ULN_X + 10.0, self.ULN_Y + 10.0, mod_z + 1.6, 8.0, 16.0, 3.5, P.HW_IC), *uln_info)
        add(box(self.ULN_X + 20.0, self.ULN_Y + 10.0, mod_z + 1.6, 8.0, 14.0, 7.5, WHITE_CONN), *uln_info)

        # 3) Mini 170-pt breadboard (5V / 3.3V / GND splitter + 330 Ω resistor)
        add(
            box(self.BB_X, self.BB_Y, tray_z, self.BB_W, self.BB_D, self.BB_H, (0.88, 0.86, 0.80)),
            "breadboard",
            "Mini 170-pt Breadboard",
            "Power",
            "45 × 34.5 × 8.5 mm solderless power splitter for common GND, 5 V, and 3.3 V (zero soldering).",
        )

        # Front 2.0" tilted display
        dpose = L.display_pose
        front_disp_info = ("lcd_front", 'Front 2.0" ST7789 SPI Display', "Display", "Landscape 320 × 240 IPS module (51 × 35 mm) in 4.0 mm tilted frame. Pre-soldered 8-pin SPI header enters the plinth cavity.")
        add(panel_mesh(dpose["x"], dpose["y"], dpose["z"], dpose["w"], dpose["h"], dpose["tilt"], dpose["thickness"], P.FRAME), *front_disp_info)
        add(panel_mesh(dpose["screen_x"], dpose["screen_y"], dpose["screen_z"], dpose["screen_w"], dpose["screen_h"], dpose["tilt"], dpose["screen_thickness"], P.SCREEN), *front_disp_info)

        # LW shell + flush portrait 0.96" OLED (128x64 I2C)
        lw_z0 = ph + terrace["rise"]
        lw_info = ("lcd_lw", 'LW Portrait 0.96" OLED (128×64 I2C)', "Display", "0.96\" I2C OLED (~R$ 22) mounted vertically on LW's front face. Only 4 wires (VCC, GND, SDA, SCL) dropping through LW into the plinth.")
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
        min_guide_gap = min(
            math.hypot(x1 - x2, y1 - y2) - 2 * self.GUIDE_R
            for i, (x1, y1) in enumerate(g["guides"])
            for x2, y2 in g["guides"][i + 1 :]
        )
        checks = [
            ("200 mm GT2 belt fit accuracy (error <= 0.5 mm)", 0.5 - abs(g["belt_perimeter"] - self.BELT_TARGET_MM), 0.0),
            ("Vertical stack (bogie top vs road deck bottom)", road_deck_bottom - bogie_top, 0.5),
            ("28BYJ-48 motor top vs belt bottom", self.BELT_Z0 - (self.FLOOR_H + self.PAD_H + self.MOTOR_H), 1.0),
            ("28BYJ-48 motor vs back plinth wall", (L.plinth["d"] - self.WALL) - (g["motor_y"] + self.MOTOR_R), 2.0),
            ("28BYJ-48 motor vs ULN2003 driver", (g["motor_x"] - self.MOTOR_R) - (self.ULN_X + self.ULN_W), 2.0),
            ("ULN2003 top vs belt bottom", self.BELT_Z0 - (mod_z + self.ULN_H), 5.0),
            ("ESP32 DevKit top vs plinth roof", road_deck_bottom - (mod_z + self.ESP_H), 10.0),
            ("Corner guide post-to-post gap", min_guide_gap, 0.2),
            ('LW width margin around 0.96" OLED (14 mm)', (lw["w"] - self.DISP096_W) / 2.0, 1.5),
            ('LW height margin around 0.96" OLED (27 mm)', (lw["h"] - self.DISP096_H) / 2.0, 1.0),
        ]
        report: list[str] = []
        for label, margin, req in checks:
            status = "OK" if margin >= req else "FAIL"
            report.append(f"[{status}] {label}: {margin:.2f} mm (min {req:.2f} mm)")
            if margin < req:
                raise ValueError(f"Hardware clearance failed: {label} = {margin:.2f} mm < {req:.2f} mm")
        return report
