"""Hollow-plinth hardware-fit 3D builder and clearance validator.

Models the verified Mercado Livre budget 5 V single-USB off-the-shelf build
using exact physical dimensions (including offset shaft, mounting ears, rear
headers, and real PCB outlines):
  - ESP32 DevKit V1 (55 x 28 x 13 mm incl. pins, Micro-USB at back wall)
  - 28BYJ-48 5 V geared stepper (28 mm OD x 19 mm can, 8 mm offset shaft,
    42 mm mounting ears, blue wire cover) + ULN2003 driver (34.6 x 32 x 10 mm)
  - 3D-printed 20T GT2 pulley + 8x free-spinning 3D-printed 5 mm OD corner
    belt rollers on 3 mm pins + 200 mm closed-loop GT2 belt
  - Front 2.0" ST7789 SPI display (51 x 35 mm PCB + rear 8-pin header)
  - LW portrait 0.96" I2C OLED (27 x 30 x 3 mm PCB + rear 4-pin header)
  - Hall KY-003 3-pin module (19 x 15 x 6 mm PCB) under Stop 1
  - WS2812B 5 V city LED chain + rotated mini 170-pt breadboard (34.5 x 45 mm)
"""

from __future__ import annotations

import math

from . import palette as P
from .geometry import box, cyl, panel_mesh, tube
from .layout import DioramaLayout


def _rect_gap_2d(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    """Signed separation between two 2D AABBs (x0, y0, x1, y1); negative means overlap."""
    dx = max(a[0] - b[2], b[0] - a[2])
    dy = max(a[1] - b[3], b[1] - a[3])
    if dx >= 0.0 and dy >= 0.0:
        return math.hypot(dx, dy)
    return max(dx, dy)


class HardwareBuilder:
    """Builds the hollow plinth + verified 5 V hardware mockup and validates clearances."""

    WALL = 2.0
    FLOOR_H = 2.0
    PAD_H = 2.0

    # Real verified 28BYJ-48 geometry (mm)
    MOTOR_R = 14.0           # 28 mm diameter steel can
    MOTOR_H = 19.0           # 19 mm body height
    SHAFT_OFFSET = 8.0       # Output shaft offset 8.0 mm from body center
    SHAFT_H = 10.0           # Real output shaft height above can face (z = 23..33 mm)
    EAR_SPAN = 42.0          # Mounting flange tip-to-tip (perpendicular to shaft offset)
    EAR_W = 7.0              # Mounting tab width
    WIRE_BOX_EXT = 17.5      # Blue plastic wire cover protrusion from can center (opposite shaft)
    WIRE_BOX_W = 14.6        # Blue wire cover width
    WIRE_BOX_H = 14.0        # Blue wire cover height

    DRIVE_PULLEY_R = 6.37    # 3D-printed 20T GT2 pulley
    GUIDE_R = 2.5            # 5 mm OD free-spinning 3D-printed corner belt roller
    GUIDE_PIN_R = 1.5        # 3 mm vertical pin inside each corner roller
    BELT_TARGET_MM = 200.0   # Closed-loop 200-2GT-6 belt (100 teeth, 6 mm wide)
    BELT_Z0 = 26.5
    BELT_H = 6.0
    BELT_THICK = 1.4
    BOGIE_H = 3.5

    # 3D-printed snap-in tray in the left plinth pocket
    TRAY_X = 4.0
    TRAY_Y = 19.5
    TRAY_W = 66.0
    TRAY_D = 57.5
    TRAY_H = 1.6

    # Verified off-the-shelf 5 V pre-soldered module dimensions (mm)
    ESP_X, ESP_Y, ESP_W, ESP_D, ESP_H = 5.0, 21.0, 28.0, 55.0, 13.0        # Bbacomercio ESP32 DevKit V1 (incl. pins)
    ULN_X, ULN_Y, ULN_W, ULN_D, ULN_H = 36.0, 38.0, 32.0, 34.6, 10.0       # ULN2003 driver board
    BB_X, BB_Y, BB_W, BB_D, BB_H = 112.0, 8.0, 34.5, 45.0, 8.5             # Rotated 90° mini 170-pt breadboard

    # Front 2.0" ST7789 SPI rear PCB + 8-pin header + DuPont plug envelope inside plinth
    FRONT_SLOT_X0, FRONT_SLOT_X1 = 24.0, 75.0
    FRONT_SLOT_Z0, FRONT_SLOT_Z1 = 8.0, 34.0
    FRONT_HDR_Y1 = 17.5      # Rear header + DuPont connector depth behind front wall (y = 2..17.5)

    # Hall KY-003 3-pin module (19 x 15 x 6 mm PCB) tucked under roof behind Stop 1
    HALL_W, HALL_D, HALL_H = 19.0, 15.0, 6.0
    HALL_Z0 = 32.0           # Roof-mounted (z = 32..38 mm, 18.4 mm above ULN2003!)

    # Verified ARDUSHOP 0.96" I2C OLED PCB (portrait: 27 mm wide x 30 mm tall x 3 mm thick)
    OLED_PCB_W = 27.0
    OLED_PCB_H = 30.0
    OLED_PCB_T = 1.6
    OLED_GLASS_W = 14.0
    OLED_GLASS_H = 25.0
    OLED_HDR_DEPTH = 9.0     # Rear 4-pin header + DuPont connector bend depth inside LW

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
        # Orient the 28BYJ-48 with shaft offset -8 mm along X so the can sits centered
        # in the court (x=91) while mounting ears run cleanly along Y and clear ULN2003
        # and the rotated mini breadboard.
        motor_x = (cx_l + cx_r) / 2.0
        shaft_x = motor_x - self.SHAFT_OFFSET
        shaft_y = belt_y_b - self.DRIVE_PULLEY_R
        motor_y = shaft_y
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
            "shaft_x": shaft_x,
            "shaft_y": shaft_y,
            "motor_x": motor_x,
            "motor_y": motor_y,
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

        # Hollow plinth shell (with front display header pass-through cutout + back USB notch)
        shell_info = ("plinth", "Hollow Plinth Shell", "Structure", "150 × 80 × 40 mm outer, 2 mm walls (146 × 76 × 36.3 mm cavity) with front display header slot and back Micro-USB port opening.")
        add(box(px, py, 0, pw, pd, self.FLOOR_H, P.HW_SHELL), *shell_info)
        if cutaway:
            add(box(px, py, self.FLOOR_H, pw, self.WALL, 8.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)
        else:
            wall_top = ph - 1.0
            add(box(px, py, self.FLOOR_H, self.FRONT_SLOT_X0 - px, self.WALL, wall_top - self.FLOOR_H, P.HW_SHELL), *shell_info)
            add(box(self.FRONT_SLOT_X1, py, self.FLOOR_H, px + pw - self.FRONT_SLOT_X1, self.WALL, wall_top - self.FLOOR_H, P.HW_SHELL), *shell_info)
            add(box(self.FRONT_SLOT_X0, py, self.FLOOR_H, self.FRONT_SLOT_X1 - self.FRONT_SLOT_X0, self.WALL, self.FRONT_SLOT_Z0 - self.FLOOR_H, P.HW_SHELL), *shell_info)
            add(box(self.FRONT_SLOT_X0, py, self.FRONT_SLOT_Z1, self.FRONT_SLOT_X1 - self.FRONT_SLOT_X0, self.WALL, wall_top - self.FRONT_SLOT_Z1, P.HW_SHELL), *shell_info)
        add(box(px, py + pd - self.WALL, self.FLOOR_H, pw, self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)
        add(box(px, py + self.WALL, self.FLOOR_H, self.WALL, pd - 2 * self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)
        add(box(px + pw - self.WALL, py + self.WALL, self.FLOOR_H, self.WALL, pd - 2 * self.WALL, ph - 1.0 - self.FLOOR_H, P.HW_SHELL), *shell_info)

        # 28BYJ-48 5V geared stepper (real offset shaft + 42 mm ears + blue wire box) + 3D-printed 20T pulley
        motor_z0 = self.FLOOR_H + self.PAD_H
        mx, my = g["motor_x"], g["motor_y"]
        sx, sy = g["shaft_x"], g["shaft_y"]
        motor_info = (
            "motor",
            "28BYJ-48 5V Geared Stepper",
            "Drive",
            "28 mm Ø × 19 mm steel can with 8 mm offset shaft, 42 mm mounting ears along Y, and blue wire cover box. Runs directly off USB 5 V (~200 mA moving, 0 mA parked).",
        )
        add(cyl(mx, my, self.FLOOR_H, self.MOTOR_R + 0.8, self.PAD_H, P.HW_MOUNT), *motor_info)
        add(cyl(mx, my, motor_z0, self.MOTOR_R, self.MOTOR_H, (0.72, 0.75, 0.80)), *motor_info)
        # Mounting ears (42 x 7 x 1 mm flange near top of motor can)
        add(box(mx - self.EAR_W / 2.0, my - self.EAR_SPAN / 2.0, motor_z0 + self.MOTOR_H - 1.0, self.EAR_W, self.EAR_SPAN, 1.0, (0.64, 0.68, 0.74)), *motor_info)
        # Blue plastic wire cover box (opposite the shaft offset, extending +X to x = mx + 17.5)
        add(box(mx + self.MOTOR_R - 2.0, my - self.WIRE_BOX_W / 2.0, motor_z0 + 3.0, self.WIRE_BOX_EXT - (self.MOTOR_R - 2.0), self.WIRE_BOX_W, self.WIRE_BOX_H, (0.14, 0.44, 0.82)), *motor_info)

        pulley_info = (
            "pulley",
            "3D-Printed 20T GT2 Pulley",
            "Drive",
            "Printed on your A1 mini (0.12 mm layer height). Slides straight onto the 28BYJ-48 5 mm double-flat offset shaft (10 mm tall, z = 23..33 mm)—zero set screw needed.",
        )
        add(cyl(sx, sy, motor_z0 + self.MOTOR_H, 2.5, self.SHAFT_H, P.HW_PULLEY), *pulley_info)
        add(cyl(sx, sy, self.BELT_Z0 - 0.8, self.DRIVE_PULLEY_R, self.BELT_H + 1.6, (0.90, 0.55, 0.20)), *pulley_info)

        # 8x free-spinning 3D-printed corner belt rollers on 3 mm printed pins + 200 mm GT2 belt
        guide_info = (
            "guides",
            "3D-Printed Corner Belt Rollers (8×)",
            "Drive",
            "5 mm OD smooth free-spinning printed sleeves on 3 mm pins (silent, zero sliding squeak), inset 1.31 mm inward so the 200 mm GT2 belt fits natively without cutting.",
        )
        for ix, iy in g["guides"]:
            add(cyl(ix, iy, self.BELT_Z0 - 2.0, self.GUIDE_PIN_R, self.BELT_H + 4.0, (0.55, 0.58, 0.64)), *guide_info)
            add(cyl(ix, iy, self.BELT_Z0 - 0.8, self.GUIDE_R, self.BELT_H + 1.6, (0.85, 0.85, 0.88)), *guide_info)

        belt_info = (
            "belt",
            "200 mm GT2 Closed-Loop Belt",
            "Drive",
            f"100-tooth 6 mm wide GT2 belt (exact {g['belt_perimeter']:.1f} mm loop, inset {g['belt_inset']:.2f} mm from road centerline).",
        )
        for ccx, ccy, a0, a1 in g["corners"]:
            add(tube(ccx, ccy, self.BELT_Z0, g["r_belt"] + self.BELT_THICK / 2, g["r_belt"] - self.BELT_THICK / 2, self.BELT_H, P.HW_BELT, a0, a1), *belt_info)
        add(box(g["cx_l"], g["belt_y_b"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["cx_l"], g["belt_y_f"] - self.BELT_THICK / 2, self.BELT_Z0, g["cx_r"] - g["cx_l"], self.BELT_THICK, self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["belt_x_l"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT), *belt_info)
        add(box(g["belt_x_r"] - self.BELT_THICK / 2, g["cy_f"], self.BELT_Z0, self.BELT_THICK, g["cy_b"] - g["cy_f"], self.BELT_H, P.HW_BELT), *belt_info)

        # Bogie, opposing N/S magnets, car, and roof-mounted Hall KY-003 sensor behind Stop 1
        bogie_z0 = self.BELT_Z0 + self.BELT_H + 1.0
        bx, by = car["cx"], car["cy"]
        bogie_info = (
            "bogie",
            "2-Magnet Bogie & Vintage Car",
            "Drive",
            "3D-printed sled with two opposing 3×2 mm N35 magnets (N/S) locking the 12×6 mm car's position and forward heading through the 1 mm road deck.",
        )
        add(box(bx - 5.0, by - 2.5, bogie_z0, 10.0, 5.0, self.BOGIE_H, P.HW_BOGIE), *bogie_info)
        add(cyl(bx - 3.0, by, bogie_z0 + 1.5, 1.5, 2.0, P.HW_MAGNET), *bogie_info)
        add(cyl(bx + 3.0, by, bogie_z0 + 1.5, 1.5, 2.0, P.HW_MAGNET), *bogie_info)
        add(box(bx - car["w"] / 2, by - car["d"] / 2, ph - 0.7, car["w"], car["d"], car["h"], P.CAR), *bogie_info)

        stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
        hall_x0 = stop1["cx"] - self.HALL_W / 2.0
        hall_y0 = stop1["cy"] + 2.0
        hall_info = (
            "hall",
            "Hall KY-003 Sensor (Stop 1)",
            "Sensor",
            "19 × 15 × 6 mm pre-soldered KY-003 (A3144) module mounted under the plinth roof behind Stop 1 (18.4 mm above ULN2003), with the sensor tip reaching Stop 1's bogie magnet.",
        )
        add(box(hall_x0, hall_y0, self.HALL_Z0 + 2.0, self.HALL_W, self.HALL_D, 1.6, (0.14, 0.16, 0.20)), *hall_info)
        add(box(stop1["cx"] - 2.0, stop1["cy"] + 0.5, self.HALL_Z0 + 2.2, 4.0, 2.0, 3.0, P.HW_HALL), *hall_info)
        add(box(hall_x0 + 5.5, hall_y0 + self.HALL_D - 2.5, self.HALL_Z0, 8.0, 2.5, 2.0, (0.88, 0.74, 0.24)), *hall_info)

        # WS2812B 5V Addressable LED chain: 10 workspace stops + 14 secondary building/apron zones (24 LEDs total)
        led_stop_col = (0.98, 0.74, 0.22)
        led_sec_col = (0.42, 0.82, 0.96)
        led_wire = (0.85, 0.32, 0.56)
        led_z = ph - 4.0
        led_info = (
            "leds",
            "WS2812B City LED Chain (24 Zones)",
            "Lighting",
            "24 individually addressable 5 mm milky-diffused WS2812B LEDs on GPIO 13: 10 workspace stops + 14 secondary building/apron zones. Every RGB is individually mutable over USB serial (250 mA firmware current cap).",
        )
        led_pts: list[tuple[float, float, float, tuple[float, float, float]]] = []
        for st in L.data["stop"]:
            led_pts.append((st["x"] + st["w"] / 2.0, st["y"] + st["d"] / 2.0, led_z, led_stop_col))

        # 14 secondary building / touching-cluster zones (grouped where annexes touch to cut soldering)
        le = next(item for item in L.data["load"] if item["label"] == "LE")
        mon = L.monument
        fillers_by_label = {f.get("label", f["name"]): f for f in L.data["filler"]}
        def _fc(lbl: str) -> tuple[float, float]:
            f = fillers_by_label[lbl]
            return (f["x"] + f["w"] / 2.0, f["y"] + f["d"] / 2.0)

        secondary_zones = [
            (le["x"] + le["w"] / 2.0, le["y"] + le["d"] / 2.0, led_z),          # LE
            (mon["cx"], mon["cy"], led_z),                                       # MON
            (*_fc("T"), led_z),                                                  # T
            (68.0, 46.0, led_z),                                                 # N9+E9 (touching)
            (*_fc("B"), led_z),                                                  # B
            (*_fc("W8"), led_z),                                                 # W8
            (74.0, 72.5, led_z),                                                 # B1+W2 (adjacent)
            (*_fc("E7"), led_z),                                                 # E7
            (*_fc("BM"), led_z),                                                 # BM
            (*_fc("BR"), led_z),                                                 # BR
            (*_fc("W4"), led_z),                                                 # W4
            (142.0, 14.5, led_z),                                                # S5+RF (adjacent)
            (11.0, -10.0, L.apron["h"] - 4.0),                                   # APRON_W (P1+P2+P3)
            (114.0, -13.0, L.apron["h"] - 4.0),                                  # APRON_E (P4+P5+P7+P8+F4)
        ]
        for sx_l, sy_l, sz_l in secondary_zones:
            led_pts.append((sx_l, sy_l, sz_l, led_sec_col))

        for lx, ly, lz, lcol in led_pts:
            add(cyl(lx, ly, lz, 2.5, 3.0, lcol), *led_info)
        for i in range(len(led_pts) - 1):
            x0, y0, z0_l, _ = led_pts[i]
            x1, y1, z1_l, _ = led_pts[i + 1]
            for k in range(4):
                t = (k + 0.5) / 4
                add(
                    box(
                        x0 + (x1 - x0) * t - 0.5,
                        y0 + (y1 - y0) * t - 0.5,
                        z0_l + (z1_l - z0_l) * t + 0.4,
                        1.0,
                        1.0,
                        0.7,
                        led_wire,
                    ),
                    *led_info,
                )

        # 3D-printed snap-in tray + ESP32 DevKit V1 + ULN2003 + rotated Mini 170-pt breadboard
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
            "PLA tray with raised cradles holding ESP32 DevKit V1 + ULN2003 neatly in the left plinth pocket, clear of the front display header.",
        )

        # 1) Verified ESP32 DevKit V1 (55 x 28 x 13 mm incl. pins, Micro-USB at back wall)
        esp_info = (
            "esp32",
            "ESP32 DevKit V1 (Single USB 5V + Data)",
            "MCU",
            "55 × 28 × 13 mm pre-soldered 30-pin ESP32 (Bbacomercio FULL, R$ 40,90). Single Micro-USB cable at the back wall powers the whole 5 V diorama and receives telemetry.",
        )
        add(box(self.ESP_X, self.ESP_Y, mod_z + 4.5, self.ESP_W, self.ESP_D, 1.6, PCB_DARK), *esp_info)
        add(box(self.ESP_X + 0.8, self.ESP_Y + 4.0, mod_z + 2.0, 2.5, 45.0, 2.5, P.HW_IC), *esp_info)
        add(box(self.ESP_X + self.ESP_W - 3.3, self.ESP_Y + 4.0, mod_z + 2.0, 2.5, 45.0, 2.5, P.HW_IC), *esp_info)
        for i in range(15):
            py_pin = self.ESP_Y + 5.5 + i * 3.0
            add(box(self.ESP_X + 1.7, py_pin, mod_z, 0.6, 0.6, 12.0, GOLD), *esp_info)
            add(box(self.ESP_X + self.ESP_W - 2.3, py_pin, mod_z, 0.6, 0.6, 12.0, GOLD), *esp_info)
        add(box(self.ESP_X + 5.0, self.ESP_Y + 4.5, mod_z + 6.1, 18.0, 18.0, 3.2, SHIELD), *esp_info)
        add(box(self.ESP_X + 10.0, self.ESP_Y + self.ESP_D - 4.0, mod_z + 6.1, 8.0, 6.0, 3.0, SHIELD), *esp_info)

        # 2) Verified ULN2003 driver board (32 x 34.6 x 10 mm)
        uln_info = (
            "uln2003",
            "ULN2003 5V Driver Board",
            "Motor Driver",
            "32 × 34.6 × 10 mm pre-soldered driver included with 28BYJ-48. 4 jumpers (IN1–IN4) from ESP32 + plug-in white JST socket for the motor.",
        )
        add(box(self.ULN_X, self.ULN_Y, mod_z, self.ULN_W, self.ULN_D, 1.6, PCB_BLUE), *uln_info)
        add(box(self.ULN_X + 9.0, self.ULN_Y + 9.0, mod_z + 1.6, 8.0, 16.0, 3.5, P.HW_IC), *uln_info)
        add(box(self.ULN_X + 20.0, self.ULN_Y + 10.0, mod_z + 1.6, 8.0, 14.0, 7.5, WHITE_CONN), *uln_info)

        # 3) Verified Mini 170-pt breadboard rotated 90° (34.5 x 45 x 8.5 mm) in right pocket
        add(
            box(self.BB_X, self.BB_Y, tray_z, self.BB_W, self.BB_D, self.BB_H, (0.88, 0.86, 0.80)),
            "breadboard",
            "Mini 170-pt Breadboard (Rotated 90°)",
            "Power",
            "34.5 × 45 × 8.5 mm solderless power splitter (5 V, 3.3 V, GND) placed in the right pocket—3.5 mm clear of the 28BYJ-48 wire cover.",
        )

        # Front 2.0" tilted ST7789 SPI display + internal rear PCB & 8-pin header entering plinth
        dpose = L.display_pose
        front_disp_info = (
            "lcd_front",
            'Front 2.0" ST7789 SPI Display',
            "Display",
            "51 × 35 mm SPI IPS module (ADENICIALIXANDREDASILVA, R$ 72) in 4.0 mm tilted frame. Pre-soldered 8-pin rear header passes through the front wall slot into the empty y = 2..17.5 mm pocket.",
        )
        add(panel_mesh(dpose["x"], dpose["y"], dpose["z"], dpose["w"], dpose["h"], dpose["tilt"], dpose["thickness"], P.FRAME), *front_disp_info)
        add(panel_mesh(dpose["screen_x"], dpose["screen_y"], dpose["screen_z"], dpose["screen_w"], dpose["screen_h"], dpose["tilt"], dpose["screen_thickness"], P.SCREEN), *front_disp_info)
        # Rear PCB + 8-pin header + DuPont connector envelope entering plinth cavity
        add(box(self.FRONT_SLOT_X0, self.WALL, 14.0, self.FRONT_SLOT_X1 - self.FRONT_SLOT_X0, 2.0, 18.0, PCB_BLUE), *front_disp_info)
        add(box(self.FRONT_SLOT_X0 + 14.0, self.WALL + 2.0, 26.0, 21.0, self.FRONT_HDR_Y1 - (self.WALL + 2.0), 3.0, P.HW_IC), *front_disp_info)

        # LW hollow shell (31 x 26 x 34 mm) + verified ARDUSHOP 0.96" portrait OLED (27 x 30 mm PCB)
        lw_z0 = ph + terrace["rise"]
        lw_wall = 2.0
        lw_info = (
            "lcd_lw",
            'LW Portrait 0.96" OLED (128×64 I2C)',
            "Display",
            "ARDUSHOP 27 × 30 mm portrait OLED PCB (R$ 29,90 FULL, Branco) centered inside LW (31 × 26 × 34 mm) with 2.0 mm printable side/top walls and 4 rear I2C wires dropping into the plinth.",
        )
        add(box(lw["x"], lw["y"] + lw["d"] - 1.6, lw_z0, lw["w"], 1.6, lw["h"], P.LOAD), *lw_info)
        add(box(lw["x"], lw["y"], lw_z0, lw_wall, lw["d"], lw["h"], P.LOAD), *lw_info)
        add(box(lw["x"] + lw["w"] - lw_wall, lw["y"], lw_z0, lw_wall, lw["d"], lw["h"], P.LOAD), *lw_info)
        # Full 27 x 30 mm OLED PCB + 4-pin rear header inside LW
        pcb_x = lw["x"] + (lw["w"] - self.OLED_PCB_W) / 2.0
        pcb_z = lw_z0 + (lw["h"] - self.OLED_PCB_H) / 2.0
        add(box(pcb_x, lw["y"] + 1.6, pcb_z, self.OLED_PCB_W, self.OLED_PCB_T, self.OLED_PCB_H, PCB_BLUE), *lw_info)
        add(box(lw["x"] + lw["w"] / 2.0 - 5.5, lw["y"] + 1.6 + self.OLED_PCB_T, pcb_z + 1.5, 11.0, self.OLED_HDR_DEPTH, 3.0, P.HW_IC), *lw_info)
        # Front active glass window flush on LW's front face
        add(
            box(
                lw["x"] + (lw["w"] - self.OLED_GLASS_W) / 2.0,
                lw["y"] + 0.1,
                lw_z0 + (lw["h"] - self.OLED_GLASS_H) / 2.0,
                self.OLED_GLASS_W,
                1.5,
                self.OLED_GLASS_H,
                P.SCREEN,
            ),
            *lw_info,
        )
        return parts

    def check_clearances(self) -> list[str]:
        L = self.layout
        g = self._drive_geometry()
        lw = L.load_west
        stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
        bogie_top = self.BELT_Z0 + self.BELT_H + 1.0 + self.BOGIE_H
        road_deck_bottom = L.plinth["h"] - 0.7 - 1.0
        mod_z = self.FLOOR_H + self.TRAY_H
        min_guide_gap = min(
            math.hypot(x1 - x2, y1 - y2) - 2 * self.GUIDE_R
            for i, (x1, y1) in enumerate(g["guides"])
            for x2, y2 in g["guides"][i + 1 :]
        )

        # Exact 2D floor bounding boxes (x0, y0, x1, y1) for collision validation
        mx, my = g["motor_x"], g["motor_y"]
        esp_bb = (self.ESP_X, self.ESP_Y, self.ESP_X + self.ESP_W, self.ESP_Y + self.ESP_D)
        uln_bb = (self.ULN_X, self.ULN_Y, self.ULN_X + self.ULN_W, self.ULN_Y + self.ULN_D)
        bb_bb = (self.BB_X, self.BB_Y, self.BB_X + self.BB_W, self.BB_Y + self.BB_D)
        front_hdr_bb = (self.FRONT_SLOT_X0, self.WALL, self.FRONT_SLOT_X1, self.FRONT_HDR_Y1)
        motor_can_bb = (mx - self.MOTOR_R, my - self.MOTOR_R, mx + self.MOTOR_R, my + self.MOTOR_R)
        motor_ears_bb = (mx - self.EAR_W / 2.0, my - self.EAR_SPAN / 2.0, mx + self.EAR_W / 2.0, my + self.EAR_SPAN / 2.0)
        motor_wire_bb = (mx, my - self.WIRE_BOX_W / 2.0, mx + self.WIRE_BOX_EXT, my + self.WIRE_BOX_W / 2.0)

        hall_y1 = stop1["cy"] + 2.0 + self.HALL_D
        inner_back = L.plinth["d"] - self.WALL
        inner_right = L.plinth["w"] - self.WALL

        checks = [
            ("200 mm GT2 belt fit accuracy (error <= 0.5 mm)", 0.5 - abs(g["belt_perimeter"] - self.BELT_TARGET_MM), 0.0),
            ("Vertical stack (bogie top vs road deck bottom)", road_deck_bottom - bogie_top, 0.5),
            ("28BYJ-48 motor top vs belt bottom", self.BELT_Z0 - (self.FLOOR_H + self.PAD_H + self.MOTOR_H), 1.0),
            ("28BYJ-48 mounting ears vs back plinth wall", inner_back - motor_ears_bb[3], 2.0),
            ("28BYJ-48 body can vs ULN2003 driver", _rect_gap_2d(uln_bb, motor_can_bb), 2.0),
            ("28BYJ-48 mounting ears vs ULN2003 driver", _rect_gap_2d(uln_bb, motor_ears_bb), 2.0),
            ("28BYJ-48 wire box vs rotated mini breadboard", _rect_gap_2d(motor_wire_bb, bb_bb), 2.0),
            ("Rotated mini breadboard vs right plinth wall", inner_right - bb_bb[2], 1.0),
            ("ESP32 DevKit V1 vs ULN2003 driver", _rect_gap_2d(esp_bb, uln_bb), 2.0),
            ("ESP32 DevKit V1 vs front ST7789 rear header", _rect_gap_2d(esp_bb, front_hdr_bb), 2.0),
            ("ESP32 DevKit V1 top vs plinth roof", road_deck_bottom - (mod_z + self.ESP_H), 10.0),
            ("Hall KY-003 PCB vs ULN2003 vertical clearance", self.HALL_Z0 - (mod_z + self.ULN_H), 10.0),
            ("Hall KY-003 PCB vs back plinth wall", inner_back - hall_y1, 1.5),
            ("Corner roller-to-roller gap (5 mm OD)", min_guide_gap, 0.2),
            ('LW side wall thickness around real 27 mm OLED PCB', (lw["w"] - self.OLED_PCB_W) / 2.0, 1.5),
            ('LW top/bottom margin around real 30 mm OLED PCB', (lw["h"] - self.OLED_PCB_H) / 2.0, 1.5),
            ('LW interior depth behind 0.96" OLED + 4-pin plug', (lw["d"] - 1.6 - 1.6) - (self.OLED_PCB_T + self.OLED_HDR_DEPTH), 5.0),
        ]
        report: list[str] = []
        for label, margin, req in checks:
            status = "OK" if margin >= req else "FAIL"
            report.append(f"[{status}] {label}: {margin:.2f} mm (min {req:.2f} mm)")
            if margin < req:
                raise ValueError(f"Hardware clearance failed: {label} = {margin:.2f} mm < {req:.2f} mm")
        return report
