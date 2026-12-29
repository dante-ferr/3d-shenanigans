"""Non-printable 3D system interconnect wires for all non-LED electronics.

Derives every endpoint and clearance coordinate directly from:
  - cad/diorama/hardware.py (HardwareBuilder & drive geometry)
  - cad/printable/plinth.py (pins-up ESP32, ULN2003, Hall KY-003, display bezel, USB alcove)
  - cad/printable/overlay.py (exact gold header pin coordinates on ESP32, ST7789, ULN2003, Hall, OLED)
  - electronics/README.md, web/src/lib/hardware.ts, firmware/diorama/diorama.ino

Covers all 7 non-LED interconnect groups (40 wires total):
  1. ESP32 DevKit V1 (pins-up) <-> Mini 170-pt Breadboard (5V/VIN, 3V3, GND)
  2. ESP32 / Breadboard <-> Front 2.0" ST7789 SPI Display (8-wire ribbon to real 8-pin gold header)
  3. ESP32 / Breadboard <-> LW 0.96" Portrait I2C OLED (4 wires, split at deck rim for boxOnly)
  4. ESP32 / Breadboard <-> ULN2003 Driver Board (IN1..IN4 + 5V + GND)
  5. ULN2003 <-> 28BYJ-48 Stepper Motor (5-wire colored JST ribbon, strictly z < 24 mm)
  6. Hall KY-003 Sensor <-> Breadboard (10k/15k divider) <-> ESP32 GPIO 14 (3+1 wires + bridges + divider)
  7. Back-Wall Micro-USB Cable Stub exiting ESP32 through the sunken rear alcove

Strictly non-printable visual reference overlay; never included in STL exports or BOM totals.
"""

from __future__ import annotations

import math
from pathlib import Path

from .common import load_context

# Signal colors [r, g, b] in 0..1
COL_5V = [0.92, 0.20, 0.20]       # Red (5V / VIN)
COL_3V3 = [0.98, 0.56, 0.14]      # Orange (3.3V)
COL_GND = [0.18, 0.20, 0.24]      # Black / Charcoal (GND)

COL_SPI_CS = [0.22, 0.56, 0.96]   # Blue (CS / GPIO 5)
COL_SPI_DC = [0.64, 0.34, 0.94]   # Purple (DC / GPIO 16)
COL_SPI_RES = [0.94, 0.80, 0.18]  # Yellow (RES / GPIO 17)
COL_SPI_SCK = [0.10, 0.78, 0.92]  # Cyan (SCK / GPIO 18)
COL_SPI_MOSI = [0.18, 0.82, 0.52] # Green (MOSI / GPIO 23)

COL_I2C_SDA = [0.20, 0.84, 0.48]  # Green (SDA / GPIO 21)
COL_I2C_SCL = [0.24, 0.62, 0.98]  # Sky Blue (SCL / GPIO 22)

COL_MTR_IN1 = [0.22, 0.48, 0.96]  # Blue (IN1 / GPIO 25)
COL_MTR_IN2 = [0.66, 0.34, 0.94]  # Purple (IN2 / GPIO 26)
COL_MTR_IN3 = [0.14, 0.80, 0.92]  # Cyan (IN3 / GPIO 27)
COL_MTR_IN4 = [0.20, 0.82, 0.44]  # Green (IN4 / GPIO 32)

# Standard 28BYJ-48 5-wire JST ribbon colors
COL_STEP_BLUE = [0.18, 0.44, 0.92]
COL_STEP_PINK = [0.95, 0.48, 0.68]
COL_STEP_YELLOW = [0.96, 0.82, 0.18]
COL_STEP_ORANGE = [0.96, 0.52, 0.14]
COL_STEP_RED = [0.92, 0.20, 0.20]

COL_HALL_SIG = [0.88, 0.94, 0.98] # White/Ice (KY-003 5V S out)
COL_HALL_DIV = [0.96, 0.70, 0.16] # Amber (3.0V divided signal -> GPIO 14)
COL_RES_10K = [0.76, 0.62, 0.38]  # Tan axial resistor body (10k)
COL_RES_15K = [0.58, 0.46, 0.30]  # Darker tan axial resistor body (15k)

COL_USB_PLUG = [0.22, 0.24, 0.28]
COL_USB_CABLE = [0.16, 0.18, 0.22]

DUPONT_R = 0.38
RIBBON_R = 0.34


def _wire(
    wid: str,
    label: str,
    color: list[float],
    points: list[tuple[float, float, float]],
    *,
    radius: float = DUPONT_R,
    group: str = "plinth",
) -> dict:
    """Format a single 3D wire polyline with deduplicated rounded coordinates."""
    cleaned: list[list[float]] = []
    for px, py, pz in points:
        pt = [round(float(px), 2), round(float(py), 2), round(float(pz), 2)]
        if not cleaned or math.dist(cleaned[-1], pt) > 0.05:
            cleaned.append(pt)
    return {
        "id": wid,
        "label": label,
        "color": [round(c, 3) for c in color],
        "radius": round(float(radius), 3),
        "group": group,
        "points": cleaned,
    }


def build_system_wires() -> list[dict]:
    """Build 3D polylines for every non-LED interconnect with zero wire-vs-wire or STL clipping."""
    L, hw, g = load_context()
    wires: list[dict] = []

    floor_h = float(hw.FLOOR_H)  # 2.0

    # --- ESP32 DevKit V1 (pins-up, exact gold pin centers from overlay.py) ---
    usb_bay_y0 = 71.0
    esp_x = float(hw.ESP_X)          # 5.0
    esp_w = float(hw.ESP_W)          # 28.0
    esp_d = float(hw.ESP_D)          # 55.0
    esp_y1 = usb_bay_y0 - 2.0        # 69.0
    esp_y0 = esp_y1 - esp_d          # 14.0
    esp_pcb_z = floor_h + 3.6        # 5.6
    esp_pin_tip_z = esp_pcb_z + 10.1 # 15.7 (exact top tip of 6 mm gold pins z=9.7..15.7)
    esp_w_x = esp_x + 2.025          # 7.025 (west 15-pin header center)
    esp_e_x = esp_x + esp_w - 2.025  # 30.975 (east 15-pin header center)

    def esp_pin(side: str, idx: int) -> tuple[float, float, float]:
        return (esp_w_x if side == "W" else esp_e_x, esp_y0 + 5.825 + idx * 3.0, esp_pin_tip_z)

    # --- ULN2003 driver board (exact gold pin tips from overlay.py) ---
    ux, uy, uw, ud = float(hw.ULN_X), float(hw.ULN_Y), float(hw.ULN_W), float(hw.ULN_D)
    uln_z = floor_h + 1.6            # 3.6
    uln_pin_tip_z = uln_z + 7.6      # 11.2 (exact top tip of gold pins z=7.4..11.2)
    uln_in_y = uy + 3.25             # 41.25
    uln_jst_x = ux + 24.0            # 60.0
    uln_jst_z = uln_z + 9.1          # 12.7 (top of white 5-pin JST socket)

    # --- 28BYJ-48 stepper motor ---
    motor_z0 = floor_h + float(hw.PAD_H)  # 4.0
    mx, my = float(g["motor_x"]), float(g["motor_y"])  # 91.0, 50.82
    wire_box_x = mx + float(hw.WIRE_BOX_EXT)           # 108.5

    # --- Mini 170-pt breadboard (x=112..146.5, y=8..53, z=2.0..10.5) ---
    bx, by, bw, bd, bh = float(hw.BB_X), float(hw.BB_Y), float(hw.BB_W), float(hw.BB_D), float(hw.BB_H)
    bb_z = floor_h + bh              # 10.5 (top tie-point surface)
    # Power bus rows kept south of y=21 so all west-side approaches clear front-right pillar (106.5, 27.0)
    bb_3v3_y = by + 3.5              # 11.5
    bb_5v_y = by + 8.0               # 16.0
    bb_gnd_y = by + 12.5             # 20.5

    # =========================================================================
    # 1. ESP32 DevKit V1 (pins-up) <-> Mini 170-pt Breadboard (5V, 3V3, GND)
    #    Each wire has a unique (y_corr, z_floor, x_turn, z_entry) lane!
    # =========================================================================
    p_3v3 = esp_pin("E", 14)   # (30.98, 61.83, 15.7)
    wires.append(_wire(
        "pwr_esp_3v3_bb",
        "ESP32 3V3 -> Breadboard 3V3",
        COL_3V3,
        [
            p_3v3,
            (p_3v3[0], p_3v3[1], 17.0),
            (34.2, p_3v3[1], 17.0),
            (34.2, 12.8, 17.0),
            (34.2, 12.8, 4.8),
            (103.8, 12.8, 4.8),
            (103.8, 12.8, 16.2),
            (103.8, bb_3v3_y, 16.2),
            (bx + 10.2, bb_3v3_y, 16.2),
            (bx + 10.2, bb_3v3_y, bb_z),
        ],
    ))

    p_vin = esp_pin("W", 14)   # (7.03, 61.83, 15.7)
    wires.append(_wire(
        "pwr_esp_5v_bb",
        "ESP32 VIN (5V) -> Breadboard 5V",
        COL_5V,
        [
            p_vin,
            (p_vin[0], p_vin[1], 17.5),
            (10.0, p_vin[1], 17.5),
            (10.0, 9.8, 17.5),       # strictly south of ESP32 front cradle wall (y=12.1..13.7)
            (10.0, 9.8, 5.8),
            (33.0, 9.8, 5.8),
            (33.0, 14.0, 5.8),
            (105.0, 14.0, 5.8),
            (105.0, 14.0, 17.2),
            (105.0, bb_5v_y, 17.2),
            (bx + 2.6, bb_5v_y, 17.2),
            (bx + 2.6, bb_5v_y, bb_z),
        ],
    ))

    p_gnd = esp_pin("E", 13)   # (30.98, 58.83, 15.7)
    wires.append(_wire(
        "pwr_esp_gnd_bb",
        "ESP32 GND -> Breadboard GND",
        COL_GND,
        [
            p_gnd,
            (p_gnd[0], p_gnd[1], 18.0),
            (35.4, p_gnd[1], 18.0),
            (35.4, 15.2, 18.0),
            (35.4, 15.2, 6.8),
            (106.2, 15.2, 6.8),
            (106.2, 15.2, 18.2),
            (106.2, bb_gnd_y, 18.2),
            (bx + 7.6, bb_gnd_y, 18.2),
            (bx + 7.6, bb_gnd_y, bb_z),
        ],
    ))

    # =========================================================================
    # 2. ESP32 / Breadboard <-> Front 2.0" ST7789 SPI Display (8-wire ribbon)
    #    Terminates directly on the 8 exact 2.54 mm gold pin tips added to overlay.py
    #    (u=29.0 mm along rear of 35 mm PCB, extending 8.5 mm perpendicular -> y=1.55, z=26.61).
    # =========================================================================
    dpose = L.display_pose
    tilt = float(dpose["tilt"])
    cos_t, sin_t = math.cos(tilt), math.sin(tilt)
    pcb_h = 35.0
    dz_off = (float(dpose["h"]) - pcb_h) / 2.0
    bezel_recess = 1.8
    pcb_y0 = float(dpose["y"]) + dz_off * sin_t - bezel_recess * cos_t
    pcb_z0 = float(dpose["z"]) + dz_off * cos_t + bezel_recess * sin_t
    st_hdr_cx = float(dpose["x"]) + float(dpose["w"]) / 2.0  # 49.5 mm
    st_hdr_u = 29.0
    pin_ext = 8.5  # 2.5 mm shroud + 6.0 mm gold pin
    hdr_tip_y = pcb_y0 + st_hdr_u * sin_t + pin_ext * cos_t  # ~ 1.55 mm
    hdr_tip_z = pcb_z0 + st_hdr_u * cos_t - pin_ext * sin_t  # ~ 26.61 mm

    # 8-pin ST7789 header order (left-to-right): GND, VCC, SCK, MOSI, RES, DC, CS, BLK
    # Monotonic z_entry vs breadboard X hole guarantees zero crossings at breadboard entry!
    st7789_specs = [
        ("tft_gnd",  "ST7789 GND -> Breadboard GND",       COL_GND,      "bb",  (bx + 5.1, bb_gnd_y, bb_z)),
        ("tft_vcc",  "ST7789 VCC (3V3) -> Breadboard 3V3", COL_3V3,      "bb",  (bx + 2.6, bb_3v3_y, bb_z)),
        ("tft_sck",  "ST7789 SCK -> ESP32 GPIO 18",        COL_SPI_SCK,  "esp", esp_pin("E", 6)),
        ("tft_mosi", "ST7789 MOSI -> ESP32 GPIO 23",       COL_SPI_MOSI, "esp", esp_pin("E", 0)),
        ("tft_res",  "ST7789 RES -> ESP32 GPIO 17",        COL_SPI_RES,  "esp", esp_pin("E", 8)),
        ("tft_dc",   "ST7789 DC -> ESP32 GPIO 16",         COL_SPI_DC,   "esp", esp_pin("E", 9)),
        ("tft_cs",   "ST7789 CS -> ESP32 GPIO 5",          COL_SPI_CS,   "esp", esp_pin("E", 7)),
        ("tft_blk",  "ST7789 BLK (3V3) -> Breadboard 3V3", COL_3V3,      "bb",  (bx + 5.1, bb_3v3_y, bb_z)),
    ]

    esp_lane = 0
    bb_lane = 0
    for k, (wid, label, col, dst_kind, dst_pt) in enumerate(st7789_specs):
        px_hdr = st_hdr_cx + (k - 3.5) * 2.54  # 40.61 .. 58.39 (strictly inside x=23.5..75.5 open slot)
        if dst_kind == "esp":
            # 5 SPI signals drop cleanly in front cavity to distinct Z layers 19.2..23.2 (above ESP32 power <=18.0)
            y_drop = 2.8 + esp_lane * 0.85     # 2.8 .. 6.2 (runs west only, well clear of APRON_E x=99..103)
            z_run = 19.2 + esp_lane * 1.00     # 19.2 .. 23.2
            x_turn = 34.0 + esp_lane * 1.00    # 34.0 .. 38.0 (strictly west of ULN2003 IN1 x=40.40)
            esp_lane += 1
            pts = [
                (px_hdr, hdr_tip_y, hdr_tip_z),
                (px_hdr, y_drop, hdr_tip_z),
                (px_hdr, y_drop, z_run),
                (x_turn, y_drop, z_run),
                (x_turn, dst_pt[1], z_run),
                (dst_pt[0], dst_pt[1], z_run),
                dst_pt,
            ]
        else:
            # 3 display power/GND lines run east along distinct (y_run, z_run, x_turn) lanes to breadboard
            y_run = 7.2 + bb_lane * 1.00       # 7.2, 8.2, 9.2 (north of SPI drops <=6.2 & APRON_E risers y=3.2)
            z_run = 12.6 + bb_lane * 0.95      # 12.6, 13.55, 14.5 (above breadboard 10.5, below ESP32 power entry 16.2)
            x_turn = 107.4 + bb_lane * 1.00    # 107.4, 108.4, 109.4
            bb_lane += 1
            pts = [
                (px_hdr, hdr_tip_y, hdr_tip_z),
                (px_hdr, y_run, hdr_tip_z),
                (px_hdr, y_run, z_run),
                (x_turn, y_run, z_run),
                (x_turn, dst_pt[1], z_run),
                (dst_pt[0], dst_pt[1], z_run),
                dst_pt,
            ]
        wires.append(_wire(wid, label, col, pts, radius=RIBBON_R))

    # =========================================================================
    # 3. ESP32 / Breadboard <-> LW 0.96" Portrait I2C OLED (4 wires)
    #    Terminates on the 4 exact rear gold pin tips (y=60.7, z=49.5), split at z=37.0.
    # =========================================================================
    lw = L.load_west
    lw_z0 = float(L.walk_z(float(lw["x"]) + float(lw["w"]) / 2.0))  # 46.7
    lw_h = float(lw["h"])
    lw_body_h = lw_h - 5.5
    win_h = float(lw["display_h"]) + 0.4
    win_z = min(max(lw_z0 + (lw_h - win_h) / 2.0 - 0.8, lw_z0 + 2.0), lw_z0 + lw_body_h - win_h - 1.0)
    oled_glass_z = win_z + (win_h - float(hw.OLED_GLASS_H)) / 2.0   # 49.0
    oled_z = oled_glass_z - (float(hw.OLED_PCB_H) - float(hw.OLED_GLASS_H)) / 2.0  # 46.5
    oled_hdr_cx = float(lw["x"]) + float(lw["w"]) / 2.0             # 16.5
    oled_pin_y = float(lw["y"]) + 1.6 + float(hw.OLED_PCB_T) + 5.5  # 60.7 (exact gold pin tips)
    oled_pin_z = oled_z + 3.0                                       # 49.5
    oled_drop_y = 62.5
    z_split = 37.0

    oled_specs = [
        ("oled_gnd", "LW OLED GND -> Breadboard GND",       COL_GND,     "bb",  (bx + 2.6, bb_gnd_y, bb_z)),
        ("oled_vcc", "LW OLED VCC (3V3) -> Breadboard 3V3", COL_3V3,     "bb",  (bx + 7.6, bb_3v3_y, bb_z)),
        ("oled_scl", "LW OLED SCL -> ESP32 GPIO 22",        COL_I2C_SCL, "esp", esp_pin("E", 1)),
        ("oled_sda", "LW OLED SDA -> ESP32 GPIO 21",        COL_I2C_SDA, "esp", esp_pin("E", 4)),
    ]

    for k, (wid, label, col, dst_kind, dst_pt) in enumerate(oled_specs):
        px_ol = oled_hdr_cx + (k - 1.5) * 2.54  # 12.69, 15.23, 17.77, 20.31
        wires.append(_wire(
            f"{wid}_upper",
            f"{label} (LW drop)",
            col,
            [
                (px_ol, oled_pin_y, oled_pin_z),
                (px_ol, oled_drop_y, oled_pin_z),
                (px_ol, oled_drop_y, z_split),
            ],
            radius=RIBBON_R,
            group="buildings",
        ))
        if dst_kind == "esp":
            z_hi = 28.9 if k == 2 else 29.8     # strictly above hall_div_gpio14 (28.0) & ULN2003 IN1..IN4 (<=27.25)
            pts_low = [
                (px_ol, oled_drop_y, z_split),
                (px_ol, oled_drop_y, z_hi),
                (px_ol, dst_pt[1], z_hi),
                (dst_pt[0], dst_pt[1], z_hi),
                dst_pt,
            ]
        else:
            # Travel south above ESP32 at z=30.7/31.6 (strictly below South rail z>=32.5) to y=10.3/11.4,
            # then drop to dedicated east-west lanes z=11.5 / 15.4 -> breadboard!
            z_over = 30.7 if k == 0 else 31.6
            y_corr = 10.3 if k == 0 else 11.4
            z_corr = 11.5 if k == 0 else 15.4
            x_turn = 103.0 if k == 0 else 110.4
            pts_low = [
                (px_ol, oled_drop_y, z_split),
                (px_ol, oled_drop_y, z_over),
                (px_ol, y_corr, z_over),
                (px_ol, y_corr, z_corr),
                (x_turn, y_corr, z_corr),
                (x_turn, dst_pt[1], z_corr),
                (dst_pt[0], dst_pt[1], z_corr),
                dst_pt,
            ]
        wires.append(_wire(f"{wid}_plinth", label, col, pts_low, radius=RIBBON_R, group="plinth"))

    # =========================================================================
    # 4. ESP32 / Breadboard <-> ULN2003 Driver Board (6 wires: IN1..IN4 + 5V + GND)
    #    Terminates on the 4 exact gold input pins (x=40.40..48.02) and 2 exact gold
    #    power pins (x=52.00, 54.54) at y=41.25, z=11.2!
    # =========================================================================
    uln_in_specs = [
        ("uln_in1", "ULN2003 IN1 <- ESP32 GPIO 25", COL_MTR_IN1, esp_pin("W", 7), ux + 4.40),
        ("uln_in2", "ULN2003 IN2 <- ESP32 GPIO 26", COL_MTR_IN2, esp_pin("W", 8), ux + 6.94),
        ("uln_in3", "ULN2003 IN3 <- ESP32 GPIO 27", COL_MTR_IN3, esp_pin("W", 9), ux + 9.48),
        ("uln_in4", "ULN2003 IN4 <- ESP32 GPIO 32", COL_MTR_IN4, esp_pin("W", 5), ux + 12.02),
    ]
    for k, (wid, label, col, src_pt, dst_x) in enumerate(uln_in_specs):
        # Strictly above SPI wires (<=23.2) and strictly west of GT2 belt (x<=48.0 < 54.8)!
        z_hop = 24.4 + k * 0.95        # 24.4, 25.35, 26.3, 27.25
        y_fan = uln_in_y - 3.6 + k * 0.95
        x_jog = 22.8 + k * 1.10        # strictly east of OLED drops (<=20.31)
        wires.append(_wire(
            wid,
            label,
            col,
            [
                src_pt,
                (src_pt[0], src_pt[1], z_hop),
                (x_jog, src_pt[1], z_hop),
                (x_jog, y_fan, z_hop),
                (dst_x, y_fan, z_hop),
                (dst_x, uln_in_y, z_hop),
                (dst_x, uln_in_y, uln_pin_tip_z),
            ],
        ))

    # ULN2003 GND & 5V from breadboard along dedicated floor lanes (y=16.4/17.6, z=7.8/8.8)
    uln_pwr_specs = [
        ("uln_gnd", "ULN2003 GND <- Breadboard GND", COL_GND, (bx + 10.2, bb_gnd_y, bb_z), ux + 16.00, 50.8, 16.4, 7.8, 19.2, 101.8),
        ("uln_5v",  "ULN2003 5V <- Breadboard 5V",   COL_5V,  (bx + 5.1,  bb_5v_y,  bb_z), ux + 18.54, 52.8, 17.6, 8.8, 20.2, 100.6),
    ]
    for wid, label, col, src_bb, dst_x, x_up, y_corr, z_fl, z_bb_hop, x_drop in uln_pwr_specs:
        wires.append(_wire(
            wid,
            label,
            col,
            [
                src_bb,
                (src_bb[0], src_bb[1], z_bb_hop),
                (x_drop, src_bb[1], z_bb_hop),
                (x_drop, y_corr, z_bb_hop),
                (x_drop, y_corr, z_fl),
                (x_up, y_corr, z_fl),
                (x_up, 34.0, z_fl),
                (x_up, 34.0, 12.6 + (0.9 if wid == "uln_5v" else 0.0)),
                (dst_x, 34.0, 12.6 + (0.9 if wid == "uln_5v" else 0.0)),
                (dst_x, uln_in_y, 12.6 + (0.9 if wid == "uln_5v" else 0.0)),
                (dst_x, uln_in_y, uln_pin_tip_z),
            ],
        ))

    # =========================================================================
    # 5. ULN2003 <-> 28BYJ-48 Stepper Motor (5-wire colored JST ribbon)
    #    Each conductor gets its own separated Z layer (8.0..11.6) & X lane (109.5..110.3),
    #    strictly below Hall gusset (z>=14.4) and GT2 belt (z>=26.5)!
    # =========================================================================
    stepper_colors = [
        ("mtr_blue",   "28BYJ-48 Coil 1 (Blue)",   COL_STEP_BLUE),
        ("mtr_pink",   "28BYJ-48 Coil 2 (Pink)",   COL_STEP_PINK),
        ("mtr_yellow", "28BYJ-48 Coil 3 (Yellow)", COL_STEP_YELLOW),
        ("mtr_orange", "28BYJ-48 Coil 4 (Orange)", COL_STEP_ORANGE),
        ("mtr_red",    "28BYJ-48 Common 5V (Red)", COL_STEP_RED),
    ]
    for k, (wid, label, col) in enumerate(stepper_colors):
        y_jst = uy + 13.0 + k * 2.0        # 51.0 .. 59.0 on ULN2003 white 5-pin JST socket
        y_box = my - 3.0 + k * 1.5         # 47.82 .. 53.82 on motor blue wire box (+X face)
        z_box = motor_z0 + 8.0             # 12.0
        z_jst_hop = uln_jst_z + 0.8 + k * 0.85  # 13.5 .. 16.9 (strictly separated over ULN2003)
        x_jst_out = uln_jst_x + 4.2 + k * 0.85  # 64.2 .. 67.6
        z_rib = 8.0 + k * 1.00             # 8.0, 9.0, 10.0, 11.0, 12.0 (k=4 matches z_box=12.0 directly!)
        y_north = 74.6 + k * 0.45          # 74.6 .. 76.4
        x_east = 109.7 + (k % 2) * 0.45    # 109.7 / 110.15 (distinct Z layers guarantee >=1.0 mm gap)
        wires.append(_wire(
            wid,
            label,
            col,
            [
                (uln_jst_x, y_jst, uln_jst_z),
                (uln_jst_x, y_jst, z_jst_hop),
                (x_jst_out, y_jst, z_jst_hop),
                (x_jst_out, 73.2, z_jst_hop),
                (x_jst_out, 73.2, z_rib),
                (x_jst_out, y_north, z_rib),
                (x_east, y_north, z_rib),
                (x_east, y_box, z_rib),
                (x_east, y_box, z_box),
                (wire_box_x, y_box, z_box),
            ],
            radius=RIBBON_R,
        ))

    # =========================================================================
    # 6. Hall KY-003 Sensor <-> Breadboard (10k / 15k Voltage Divider) <-> ESP32 GPIO 14
    #    Exits the 3 exact Hall gold pin tips (y=76.25, z=29.5), loops cleanly over the
    #    Hall clip rail at z=33.8..35.6 (strictly north of North harness rail y<=75.4 and
    #    inside back wall y=78.0 -> 0 STL hits!), drops east of the Hall gusset (x=78.0..80.0)
    #    to z=20.0..22.0, and runs to the mini breadboard 10k/15k divider!
    # =========================================================================
    stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
    hx0 = float(stop1["cx"]) - float(hw.HALL_W) / 2.0  # 55.5
    hy0 = float(stop1["cy"]) + 4.0                     # 62.5
    hall_pin_y = hy0 + float(hw.HALL_D) - 1.25         # 76.25
    hall_pin_z = 29.5                                  # exact bottom of Hall KY-003 gold pins

    bb_hall_y = by + 40.0        # 48.0 (north-east area of breadboard)
    bb_div_mid_y = by + 34.0     # 42.0 (divider midpoint row)
    bb_hall_5v_x = bx + 22.0     # 134.0
    bb_hall_gnd_x = bx + 24.5    # 136.5
    bb_hall_sig_x = bx + 27.0    # 139.0

    # Order z_over & z_run highest-westmost -> lowest-eastmost so wires sail cleanly over each other (0 crossings!)
    hall_specs = [
        ("hall_5v",  "Hall KY-003 5V -> Breadboard",          COL_5V,       hx0 + 7.0,  bb_hall_5v_x,  35.6, 80.2, 22.0, bb_hall_5v_x),
        ("hall_gnd", "Hall KY-003 GND -> Breadboard",         COL_GND,      hx0 + 9.5,  bb_hall_gnd_x, 34.7, 79.2, 21.0, bb_hall_gnd_x),
        ("hall_sig", "Hall KY-003 S (5V) -> 10k/15k Divider", COL_HALL_SIG, hx0 + 12.0, bb_hall_sig_x, 33.8, 78.2, 20.0, bb_hall_sig_x),
    ]
    for wid, label, col, src_x, dst_x, z_over, x_down, z_run, x_drop in hall_specs:
        wires.append(_wire(
            wid,
            label,
            col,
            [
                (src_x, hall_pin_y, hall_pin_z),
                (src_x, 77.2, hall_pin_z),
                (src_x, 77.2, z_over),
                (x_down, 77.2, z_over),
                (x_down, 77.2, z_run),
                (x_drop, 77.2, z_run),
                (x_drop, bb_hall_y, z_run),
                (dst_x, bb_hall_y, z_run),
                (dst_x, bb_hall_y, bb_z),
            ],
            radius=RIBBON_R,
        ))

    # Breadboard power bridges feeding the Hall divider area (distinct Z heights above breadboard)
    wires.append(_wire(
        "bb_bridge_5v_hall",
        "Breadboard 5V Bus -> Hall 5V",
        COL_5V,
        [
            (bx + 7.6, bb_5v_y, bb_z),
            (bx + 7.6, bb_5v_y, 11.7),
            (bb_hall_5v_x, bb_5v_y, 11.7),
            (bb_hall_5v_x, bb_hall_y - 2.5, 11.7),
            (bb_hall_5v_x, bb_hall_y - 2.5, bb_z),
        ],
        radius=RIBBON_R,
    ))
    wires.append(_wire(
        "bb_bridge_gnd_hall",
        "Breadboard GND Bus -> Hall GND",
        COL_GND,
        [
            (bx + 12.7, bb_gnd_y, bb_z),
            (bx + 12.7, bb_gnd_y, 12.6),
            (bb_hall_gnd_x, bb_gnd_y, 12.6),
            (bb_hall_gnd_x, bb_hall_y - 2.5, 12.6),
            (bb_hall_gnd_x, bb_hall_y - 2.5, bb_z),
        ],
        radius=RIBBON_R,
    ))

    # 10 kOhm (S -> midpoint) & 15 kOhm (midpoint -> GND) voltage divider resistors on breadboard
    wires.append(_wire(
        "hall_r_10k",
        "10 kOhm Voltage Divider Resistor (Hall S -> Mid)",
        COL_RES_10K,
        [
            (bb_hall_sig_x, bb_hall_y - 2.5, bb_z),
            (bb_hall_sig_x, bb_hall_y - 2.5, 11.7),
            (bb_hall_sig_x, bb_div_mid_y, 11.7),
            (bb_hall_sig_x, bb_div_mid_y, bb_z),
        ],
        radius=0.58,
    ))
    wires.append(_wire(
        "hall_r_15k",
        "15 kOhm Voltage Divider Resistor (Mid -> GND)",
        COL_RES_15K,
        [
            (bb_hall_gnd_x, bb_div_mid_y, bb_z),
            (bb_hall_gnd_x, bb_div_mid_y, 11.7),
            (bb_hall_gnd_x, bb_hall_y - 3.5, 11.7),
            (bb_hall_gnd_x, bb_hall_y - 3.5, bb_z),
        ],
        radius=0.58,
    ))

    # +1 wire: Divider midpoint (3.0 V safe) -> ESP32 GPIO 14
    p_gpio14 = esp_pin("W", 10)  # (7.03, 49.83, 15.7)
    wires.append(_wire(
        "hall_div_gpio14",
        "Hall Divider (3.0V) -> ESP32 GPIO 14",
        COL_HALL_DIV,
        [
            (bb_hall_sig_x, bb_div_mid_y - 2.5, bb_z),
            (bb_hall_sig_x, bb_div_mid_y - 2.5, 21.4),
            (bb_hall_sig_x, 18.8, 21.4),
            (99.4, 18.8, 21.4),
            (99.4, 18.8, 9.8),
            (42.2, 18.8, 9.8),
            (42.2, 18.8, 28.0),
            (42.2, p_gpio14[1], 28.0),
            (p_gpio14[0], p_gpio14[1], 28.0),
            p_gpio14,
        ],
    ))

    # =========================================================================
    # 7. Back-Wall Micro-USB Cable Stub
    #    Exits ESP32 Micro-USB port (y=69) cleanly through the sunken rear alcove
    #    (x=15.5..22.5, y=71..84, z=5..8) and out the desk-level exit slot.
    # =========================================================================
    usb_x = esp_x + 14.0           # 19.0 (center of 8 mm Micro-USB port x=15..23)
    usb_z = esp_pcb_z + 1.6 + 1.5  # 8.7  (center of Micro-USB shell z=7.2..10.2)
    wires.append(_wire(
        "usb_plug_body",
        "Micro-USB Plug Boot",
        COL_USB_PLUG,
        [
            (usb_x, esp_y1, usb_z),
            (usb_x, 75.5, usb_z),
        ],
        radius=2.0,
    ))
    wires.append(_wire(
        "usb_cable_stub",
        "Back-Wall 5V USB Cable Stub",
        COL_USB_CABLE,
        [
            (usb_x, 75.5, usb_z),
            (usb_x, 77.6, 6.4),
            (usb_x, 79.8, 3.8),
            (usb_x, 84.0, 2.4),
            (usb_x, 95.0, 2.4),
        ],
        radius=1.45,
    ))

    return wires


def validate_system_wires() -> list[str]:
    """Validate bounds, hardware clearance, wire-vs-wire distance, and real-STL point-in-mesh."""
    from .mechanical import HARNESS_RAILS
    from .validate_overlay import _points_inside_stl, _seg_dist_3d
    from .validate_printability import load_stl_tris

    L, hw, g = load_context()
    wires = build_system_wires()
    errors: list[str] = []

    road = L.road
    rw = float(road["width"])
    r_out = float(road["radius"])
    cx_l, cx_r = float(road["left"]) + r_out, float(road["right"]) - r_out
    cy_f, cy_b = float(road["front"]) + r_out, float(road["back"]) - r_out
    r_c = r_out - rw / 2.0
    r_belt = float(g["r_belt"])

    def dist_to_rounded_rect(x: float, y: float, r_loop: float) -> float:
        qx = max(cx_l, min(cx_r, x))
        qy = max(cy_f, min(cy_b, y))
        if cx_l <= x <= cx_r and cy_f <= y <= cy_b:
            d_edge = min(x - cx_l, cx_r - x, y - cy_f, cy_b - y)
            return r_loop + d_edge
        return abs(math.hypot(x - qx, y - qy) - r_loop)

    mx, my = float(g["motor_x"]), float(g["motor_y"])
    sx, sy = float(g["shaft_x"]), float(g["shaft_y"])
    motor_z0 = float(hw.FLOOR_H) + float(hw.PAD_H)

    pillars = [
        ("roller_fl1", g["guides"][0][0], g["guides"][0][1], 3.0),
        ("roller_fl2", g["guides"][1][0], g["guides"][1][1], 3.0),
        ("pillar_fr", 106.5, 27.0, 2.8),
        ("pillar_br", 121.0, 58.2, 2.8),
        ("pillar_bl", 72.0, 51.5, 2.8),
        ("ear_boss_s", mx, my - 17.5, 3.4),
        ("ear_boss_n", mx, my + 17.5, 3.4),
    ]

    # 1-8. Analytical bounds & hardware clearances
    for w in wires:
        wid = w["id"]
        pts = w["points"]
        r = float(w["radius"])
        if len(pts) < 2:
            errors.append(f"{wid}: fewer than 2 points")
            continue

        hit_tags: set[str] = set()
        for seg_i in range(len(pts) - 1):
            a, b = pts[seg_i], pts[seg_i + 1]
            seg_len = math.dist(a, b)
            steps = max(2, int(math.ceil(seg_len / 0.5)))
            is_last_seg = seg_i == len(pts) - 2
            for k in range(steps + 1):
                t = k / steps
                px = a[0] + (b[0] - a[0]) * t
                py = a[1] + (b[1] - a[1]) * t
                pz = a[2] + (b[2] - a[2]) * t

                if wid.startswith("usb_"):
                    if not (15.5 <= px - r and px + r <= 22.5 and 0.5 <= pz <= 12.0):
                        hit_tags.add(f"usb_bounds({px:.1f},{py:.1f},{pz:.1f})")
                elif w["group"] == "buildings":
                    if not (3.95 <= px <= 29.05 and 55.4 <= py <= 76.0 and 36.5 <= pz <= 53.0):
                        hit_tags.add(f"lw_bounds({px:.1f},{py:.1f},{pz:.1f})")
                elif wid.startswith("tft_") and py < 2.2:
                    if not (23.5 <= px <= 75.5 and 3.0 <= pz <= 37.5):
                        hit_tags.add(f"tft_slot({px:.1f},{py:.1f},{pz:.1f})")
                else:
                    if not (2.0 <= px <= 148.0 and 2.0 <= py <= 78.0 and 2.0 <= pz <= 38.5):
                        hit_tags.add(f"plinth_bounds({px:.1f},{py:.1f},{pz:.1f})")

                if math.hypot(px - mx, py - my) < float(hw.MOTOR_R) + r and motor_z0 - r < pz < motor_z0 + float(hw.MOTOR_H) + r:
                    hit_tags.add(f"28byj48_can({px:.1f},{py:.1f},{pz:.1f})")
                if math.hypot(px - sx, py - sy) < 2.5 + r and motor_z0 + float(hw.MOTOR_H) < pz < motor_z0 + float(hw.MOTOR_H) + float(hw.SHAFT_H) + r:
                    hit_tags.add(f"28byj48_shaft({px:.1f},{py:.1f},{pz:.1f})")
                if not (wid.startswith("mtr_") and is_last_seg and t > 0.7):
                    if 103.0 - r < px < 108.5 + r and my - 7.3 - r < py < my + 7.3 + r and 7.0 - r < pz < 21.0 + r:
                        hit_tags.add(f"28byj48_wirebox({px:.1f},{py:.1f},{pz:.1f})")

                if math.hypot(px - sx, py - sy) < 7.5 + r and 25.5 - r < pz < 33.5 + r:
                    hit_tags.add(f"pulley_20t({px:.1f},{py:.1f},{pz:.1f})")

                for idx_g, (gx, gy) in enumerate(g["guides"]):
                    if math.hypot(px - gx, py - gy) < float(hw.GUIDE_R) + r and 24.5 - r < pz < 35.0 + r:
                        hit_tags.add(f"corner_roller_{idx_g}({px:.1f},{py:.1f},{pz:.1f})")
                for pname, cx_p, cy_p, rp in pillars:
                    z_max_p = 22.1 if pname.startswith("ear_boss") else 24.5
                    if math.hypot(px - cx_p, py - cy_p) < rp + r and 2.0 < pz < z_max_p + r:
                        hit_tags.add(f"{pname}({px:.1f},{py:.1f},{pz:.1f})")

                if dist_to_rounded_rect(px, py, r_belt) < float(hw.BELT_THICK) / 2.0 + r and float(hw.BELT_Z0) - r < pz < float(hw.BELT_Z0) + float(hw.BELT_H) + r:
                    hit_tags.add(f"gt2_belt({px:.1f},{py:.1f},{pz:.1f})")

                if dist_to_rounded_rect(px, py, r_c) < 2.9 + r and 34.9 - r < pz < 38.5 + r:
                    hit_tags.add(f"bogie_sled({px:.1f},{py:.1f},{pz:.1f})")

                if float(hw.BB_X) - r < px < float(hw.BB_X) + float(hw.BB_W) + r and float(hw.BB_Y) - r < py < float(hw.BB_Y) + float(hw.BB_D) + r and 2.0 < pz < 10.1:
                    hit_tags.add(f"breadboard_body({px:.1f},{py:.1f},{pz:.1f})")

                if 32.5 - r < pz < 35.7 + r:
                    for hr in HARNESS_RAILS:
                        if hr["x"] - r < px < hr["x"] + hr["w"] + r and hr["y"] - r < py < hr["y"] + hr["d"] + r:
                            hit_tags.add(f"harness_rail_{hr['id']}({px:.1f},{py:.1f},{pz:.1f})")

        for tag in sorted(hit_tags):
            errors.append(f"{wid}: clips {tag}")

    # 9. Wire-vs-wire minimum distance across all 40 system wires (min_dist >= r_a + r_b - 0.05)
    all_segs: list[tuple[int, str, int, float, tuple[float, float, float], tuple[float, float, float]]] = []
    for wi, w in enumerate(wires):
        r = float(w["radius"])
        for si, (pa, pb) in enumerate(zip(w["points"], w["points"][1:])):
            a = (float(pa[0]), float(pa[1]), float(pa[2]))
            b = (float(pb[0]), float(pb[1]), float(pb[2]))
            if math.dist(a, b) > 0.05:
                all_segs.append((wi, w["id"], si, r, a, b))

    for i in range(len(all_segs)):
        wi1, id1, si1, r1, a1, b1 = all_segs[i]
        for j in range(i + 1, len(all_segs)):
            wi2, id2, si2, r2, a2, b2 = all_segs[j]
            if wi1 == wi2 and abs(si1 - si2) <= 1:
                continue
            # Allow intentional split-wire junction (oled_*_upper <-> oled_*_plinth) & molded USB boot/cable
            if id1.startswith("usb_") and id2.startswith("usb_"):
                continue
            if id1.startswith("oled_") and id2.startswith("oled_") and id1.rsplit("_", 1)[0] == id2.rsplit("_", 1)[0]:
                if min(math.dist(a1, a2), math.dist(a1, b2), math.dist(b1, a2), math.dist(b1, b2)) < 0.1:
                    continue
            thr = r1 + r2 - 0.05
            if (
                max(a1[0], b1[0]) + thr < min(a2[0], b2[0])
                or min(a1[0], b1[0]) - thr > max(a2[0], b2[0])
                or max(a1[1], b1[1]) + thr < min(a2[1], b2[1])
                or min(a1[1], b1[1]) - thr > max(a2[1], b2[1])
                or max(a1[2], b1[2]) + thr < min(a2[2], b2[2])
                or min(a1[2], b1[2]) - thr > max(a2[2], b2[2])
            ):
                continue
            dist = _seg_dist_3d(a1, b1, a2, b2)
            if dist < thr:
                errors.append(f"wire_vs_wire: {id1}[{si1}] vs {id2}[{si2}] dist={dist:.2f} mm (< {thr:.2f})")

    # 10. Real-STL point-in-mesh check against plinth_base.stl, led_harness.stl, city_deck_main.stl
    import numpy as np
    print_dir = Path(__file__).resolve().parents[2] / "print"
    stl_names = ("plinth_base.stl", "led_harness.stl", "city_deck_main.stl")
    meshes = {name: load_stl_tris(print_dir / name) for name in stl_names if (print_dir / name).exists()}
    for w in wires:
        wid = w["id"]
        pts_list: list[np.ndarray] = []
        for pa, pb in zip(w["points"], w["points"][1:]):
            a_arr, b_arr = np.array(pa, dtype=np.float64), np.array(pb, dtype=np.float64)
            n_st = max(3, int(math.ceil(float(np.linalg.norm(b_arr - a_arr)) / 0.35)))
            for k_st in range(1, n_st):
                pts_list.append(a_arr + (b_arr - a_arr) * (k_st / n_st))
        if not pts_list:
            continue
        pts_arr = np.array(pts_list, dtype=np.float64)
        for mname, tris in meshes.items():
            mask = _points_inside_stl(tris, pts_arr)
            n_in = int(np.sum(mask))
            if n_in > 0:
                p0 = pts_arr[np.where(mask)[0][0]]
                errors.append(f"real_stl_clip: {wid} inside {mname} ({n_in} pts, first at {p0[0]:.1f},{p0[1]:.1f},{p0[2]:.1f})")

    return errors


if __name__ == "__main__":
    import sys

    ROOT = Path(__file__).resolve().parents[2]
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    if str(ROOT / "cad") not in sys.path:
        sys.path.insert(0, str(ROOT / "cad"))

    wires_list = build_system_wires()
    errs = validate_system_wires()
    print(f"System wires validator checked {len(wires_list)} wires:")
    if errs:
        for e in errs[:40]:
            print(f"  [FAIL] {e}")
        if len(errs) > 40:
            print(f"  ... and {len(errs) - 40} more issue(s)")
        raise SystemExit(1)
    print(f"  [PASS] {len(wires_list)}/{len(wires_list)} system wires: 0 bounds/hardware clips, 0 wire-vs-wire clips, 0 real-STL clips!")
    raise SystemExit(0)
