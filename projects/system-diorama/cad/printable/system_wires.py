"""Non-printable 3D system interconnect wires for all non-LED electronics.

Derives every endpoint and clearance coordinate directly from:
  - cad/diorama/hardware.py (HardwareBuilder & drive geometry)
  - cad/printable/plinth.py (pins-up ESP32, ULN2003, Hall KY-003, display bezel, USB alcove)
  - electronics/README.md, web/src/lib/hardware.ts, firmware/diorama/diorama.ino

Covers all 7 non-LED interconnect groups:
  1. ESP32 DevKit V1 (pins-up) <-> Mini 170-pt Breadboard (5V/VIN, 3V3, GND)
  2. ESP32 / Breadboard <-> Front 2.0" ST7789 SPI Display (8-wire ribbon)
  3. ESP32 / Breadboard <-> LW 0.96" Portrait I2C OLED (4 wires, split at deck rim for boxOnly)
  4. ESP32 / Breadboard <-> ULN2003 Driver Board (IN1..IN4 + 5V + GND)
  5. ULN2003 <-> 28BYJ-48 Stepper Motor (5-wire colored JST ribbon, strictly z < 24 mm)
  6. Hall KY-003 Sensor <-> Breadboard (10k/15k divider) <-> ESP32 GPIO 14 (3+1 wires + divider)
  7. Back-Wall Micro-USB Cable Stub exiting ESP32 through the sunken rear alcove

Strictly non-printable visual reference overlay; never included in STL exports or BOM totals.
"""

from __future__ import annotations

import math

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

DUPONT_R = 0.42
RIBBON_R = 0.36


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
    """Build 3D polylines for every non-LED interconnect in the plinth & LW housing."""
    L, hw, g = load_context()
    wires: list[dict] = []

    floor_h = float(hw.FLOOR_H)  # 2.0

    # --- ESP32 DevKit V1 (pins-up, matches plinth.py & overlay.py) ---
    usb_bay_y0 = 71.0
    esp_x = float(hw.ESP_X)      # 5.0
    esp_w = float(hw.ESP_W)      # 28.0
    esp_d = float(hw.ESP_D)      # 55.0
    esp_y1 = usb_bay_y0 - 2.0    # 69.0
    esp_y0 = esp_y1 - esp_d      # 14.0
    esp_pcb_z = floor_h + 3.6    # 5.6
    esp_pin_z = esp_pcb_z + 8.6  # 14.2 (on top half of 6 mm gold header pins z=9.7..15.7)
    esp_w_x = esp_x + 2.025      # 7.025 (west 15-pin header)
    esp_e_x = esp_x + esp_w - 2.025  # 30.975 (east 15-pin header)

    def esp_pin(side: str, idx: int) -> tuple[float, float, float]:
        return (esp_w_x if side == "W" else esp_e_x, esp_y0 + 5.5 + idx * 3.0, esp_pin_z)

    # --- ULN2003 driver board ---
    ux, uy, uw, ud = float(hw.ULN_X), float(hw.ULN_Y), float(hw.ULN_W), float(hw.ULN_D)
    uln_z = floor_h + 1.6        # 3.6
    uln_pin_z = uln_z + 6.8      # 10.4 (on 6 mm gold input pins z=5.2..11.2)
    uln_in_y = uy + 3.25         # 41.25
    uln_jst_x = ux + 24.0        # 60.0
    uln_jst_z = uln_z + 8.8      # 12.4 (top of white 5-pin JST housing z=5.2..12.7)

    # --- 28BYJ-48 stepper motor ---
    motor_z0 = floor_h + float(hw.PAD_H)  # 4.0
    mx, my = float(g["motor_x"]), float(g["motor_y"])  # 91.0, 50.82
    wire_box_x = mx + float(hw.WIRE_BOX_EXT)           # 108.5

    # --- Mini 170-pt breadboard (x=112..146.5, y=8..53, z=2.0..10.5) ---
    bx, by, bw, bd, bh = float(hw.BB_X), float(hw.BB_Y), float(hw.BB_W), float(hw.BB_D), float(hw.BB_H)
    bb_z = floor_h + bh          # 10.5
    bb_3v3_y = by + 6.0          # 14.0
    bb_5v_y = by + 11.0          # 19.0
    bb_gnd_y = by + 16.0         # 24.0

    # =========================================================================
    # 1. ESP32 DevKit V1 (pins-up) <-> Mini 170-pt Breadboard (5V, 3V3, GND)
    #    Routed cleanly along the open southern plinth floor corridor (y=13..17, z=4.6..6.8),
    #    strictly clearing 28BYJ-48, ULN2003, roller pillars (y>=24.2), and GT2 belt (z>=26.5).
    # =========================================================================
    p_vin = esp_pin("W", 14)   # (7.03, 61.5, 14.2)
    wires.append(_wire(
        "pwr_esp_5v_bb",
        "ESP32 VIN (5V) -> Breadboard 5V",
        COL_5V,
        [
            p_vin,
            (p_vin[0], p_vin[1], 15.6),
            (10.5, p_vin[1], 15.6),
            (10.5, 11.5, 15.6),
            (10.5, 11.5, 4.8),
            (35.0, 11.5, 4.8),
            (35.0, 15.0, 4.8),
            (109.5, 15.0, 4.8),
            (109.5, bb_5v_y, 4.8),
            (109.5, bb_5v_y, 12.2),
            (bx + 4.5, bb_5v_y, 12.2),
            (bx + 4.5, bb_5v_y, bb_z),
        ],
    ))

    p_3v3 = esp_pin("E", 14)   # (30.98, 61.5, 14.2)
    wires.append(_wire(
        "pwr_esp_3v3_bb",
        "ESP32 3V3 -> Breadboard 3V3",
        COL_3V3,
        [
            p_3v3,
            (p_3v3[0], p_3v3[1], 15.4),
            (34.2, p_3v3[1], 15.4),
            (34.2, 13.5, 15.4),
            (34.2, 13.5, 4.8),
            (109.5, 13.5, 4.8),
            (109.5, bb_3v3_y, 4.8),
            (109.5, bb_3v3_y, 12.2),
            (bx + 4.5, bb_3v3_y, 12.2),
            (bx + 4.5, bb_3v3_y, bb_z),
        ],
    ))

    p_gnd = esp_pin("E", 13)   # (30.98, 58.5, 14.2)
    wires.append(_wire(
        "pwr_esp_gnd_bb",
        "ESP32 GND -> Breadboard GND",
        COL_GND,
        [
            p_gnd,
            (p_gnd[0], p_gnd[1], 15.4),
            (35.4, p_gnd[1], 15.4),
            (35.4, 16.5, 15.4),
            (35.4, 16.5, 4.8),
            (109.5, 16.5, 4.8),
            (109.5, bb_gnd_y, 4.8),
            (109.5, bb_gnd_y, 12.2),
            (bx + 4.5, bb_gnd_y, 12.2),
            (bx + 4.5, bb_gnd_y, bb_z),
        ],
    ))

    # =========================================================================
    # 2. ESP32 / Breadboard <-> Front 2.0" ST7789 SPI Display (8-wire ribbon)
    #    Passes cleanly through the front plinth display slot (x=24..75, z=3..37.5)
    #    to the tilted 30 deg ST7789 rear 8-pin header.
    # =========================================================================
    dpose = L.display_pose
    tilt = float(dpose["tilt"])
    cos_t, sin_t = math.cos(tilt), math.sin(tilt)
    pcb_h = 35.0
    dz_off = (float(dpose["h"]) - pcb_h) / 2.0
    bezel_recess = 1.8
    pcb_y0 = float(dpose["y"]) + dz_off * sin_t - bezel_recess * cos_t
    pcb_z0 = float(dpose["z"]) + dz_off * cos_t + bezel_recess * sin_t
    # Rear 8-pin header sits near the upper edge of the 35 mm PCB (u = 27.5 mm)
    u_hdr = 27.5
    hdr_y = pcb_y0 + u_hdr * sin_t + 1.6 * cos_t   # ~ -5.17 mm (rear surface of tilted PCB)
    hdr_z = pcb_z0 + u_hdr * cos_t - 1.6 * sin_t   # ~ 28.76 mm
    hdr_cx = float(dpose["x"]) + float(dpose["w"]) / 2.0  # 49.5 mm

    # 8-pin ST7789 header order (left-to-right): GND, VCC, SCK, MOSI, RES, DC, CS, BLK
    st7789_specs = [
        ("tft_gnd",  "ST7789 GND -> Breadboard GND",       COL_GND,      "bb",  (bx + 7.1, bb_gnd_y, bb_z)),
        ("tft_vcc",  "ST7789 VCC (3V3) -> Breadboard 3V3", COL_3V3,      "bb",  (bx + 7.1, bb_3v3_y, bb_z)),
        ("tft_sck",  "ST7789 SCK -> ESP32 GPIO 18",        COL_SPI_SCK,  "esp", esp_pin("E", 6)),
        ("tft_mosi", "ST7789 MOSI -> ESP32 GPIO 23",       COL_SPI_MOSI, "esp", esp_pin("E", 0)),
        ("tft_res",  "ST7789 RES -> ESP32 GPIO 17",        COL_SPI_RES,  "esp", esp_pin("E", 8)),
        ("tft_dc",   "ST7789 DC -> ESP32 GPIO 16",         COL_SPI_DC,   "esp", esp_pin("E", 9)),
        ("tft_cs",   "ST7789 CS -> ESP32 GPIO 5",          COL_SPI_CS,   "esp", esp_pin("E", 7)),
        ("tft_blk",  "ST7789 BLK (3V3) -> Breadboard 3V3", COL_3V3,      "bb",  (bx + 9.6, bb_3v3_y, bb_z)),
    ]

    esp_lane = 0
    bb_lane = 0
    for k, (wid, label, col, dst_kind, dst_pt) in enumerate(st7789_specs):
        px_hdr = hdr_cx + (k - 3.5) * 2.54  # 40.61 .. 58.39 (well inside x=24..75 slot)
        # Straight entry through front display slot (y=-5.17 -> y=6.2) into plinth cavity
        slot_in = (px_hdr, 6.2, 26.2)
        if dst_kind == "esp":
            y_run = 7.2 + esp_lane * 1.15   # 7.2 .. 11.8 (strictly south of roller pillars & north of front wall)
            z_run = 16.5 + esp_lane * 0.75  # 16.5 .. 19.5 (clears divider wall z<=10.5 & stays below belt z>=26.5)
            x_turn = 33.6 + esp_lane * 0.75 # 33.6 .. 36.6
            esp_lane += 1
            pts = [
                (px_hdr, hdr_y, hdr_z),
                slot_in,
                (px_hdr, y_run, 26.2),
                (px_hdr, y_run, z_run),
                (x_turn, y_run, z_run),
                (x_turn, dst_pt[1], z_run),
                (dst_pt[0], dst_pt[1], z_run),
                dst_pt,
            ]
        else:
            # Power/GND run east along y=8.2..10.4 (north of APRON_E risers at y=3.2, south of rollers y>=24.2)
            y_run = 8.2 + bb_lane * 1.15    # 8.2, 9.35, 10.5
            z_run = 10.0 + bb_lane * 1.15   # 10.0, 11.15, 12.3
            bb_lane += 1
            pts = [
                (px_hdr, hdr_y, hdr_z),
                slot_in,
                (px_hdr, y_run, 26.2),
                (px_hdr, y_run, z_run),
                (108.5, y_run, z_run),
                (108.5, dst_pt[1], z_run),
                (108.5, dst_pt[1], 12.6),
                (dst_pt[0], dst_pt[1], 12.6),
                dst_pt,
            ]
        wires.append(_wire(wid, label, col, pts, radius=RIBBON_R))

    # =========================================================================
    # 3. ESP32 / Breadboard <-> LW 0.96" Portrait I2C OLED (4 wires)
    #    Drops cleanly from LW's rear 4-pin OLED header (y=60.5, z=51.0) through
    #    LW's deck opening (x=3.95..29.05, y=55.4..76.0).
    #    Split at z=37.0 (just below plinth rim) so upper drops hide in boxOnly
    #    and lift with LW in exploded view, while plinth runs stay anchored!
    # =========================================================================
    lw = L.load_west
    lw_z0 = float(L.plinth["h"]) + float(L.left_terrace["rise"])  # 46.0
    oled_z = lw_z0 + (float(lw["h"]) - float(hw.OLED_PCB_H)) / 2.0  # 48.0
    oled_hdr_cx = float(lw["x"]) + float(lw["w"]) / 2.0  # 16.5
    oled_hdr_y = float(lw["y"]) + 1.6 + float(hw.OLED_PCB_T) + 5.3  # 60.5
    oled_hdr_z = oled_z + 3.0  # 51.0
    oled_drop_y = 62.5         # strictly inside LW opening (55.4..76.0), south of USB bay (69.0) & North rail (68.4)
    z_split = 37.0             # strictly below plinth rim (39.3)

    oled_specs = [
        ("oled_gnd", "LW OLED GND -> Breadboard GND",   COL_GND,     "bb",  (bx + 9.6, bb_gnd_y, bb_z)),
        ("oled_vcc", "LW OLED VCC (3V3) -> Breadboard 3V3", COL_3V3, "bb",  (bx + 12.2, bb_3v3_y, bb_z)),
        ("oled_scl", "LW OLED SCL -> ESP32 GPIO 22",    COL_I2C_SCL, "esp", esp_pin("E", 1)),
        ("oled_sda", "LW OLED SDA -> ESP32 GPIO 21",    COL_I2C_SDA, "esp", esp_pin("E", 4)),
    ]

    for k, (wid, label, col, dst_kind, dst_pt) in enumerate(oled_specs):
        px_ol = oled_hdr_cx + (k - 1.5) * 2.54  # 12.69, 15.23, 17.77, 20.31 (east of West rail x<=11.6)
        # Upper drop in buildings group (hides in boxOnly, lifts with LW OLED in exploded view)
        wires.append(_wire(
            f"{wid}_upper",
            f"{label} (LW drop)",
            col,
            [
                (px_ol, oled_hdr_y, oled_hdr_z),
                (px_ol, oled_drop_y, oled_hdr_z),
                (px_ol, oled_drop_y, z_split),
            ],
            radius=RIBBON_R,
            group="buildings",
        ))
        # Lower plinth-anchored run
        if dst_kind == "esp":
            z_low = 21.5 if k == 2 else 22.8
            pts_low = [
                (px_ol, oled_drop_y, z_split),
                (px_ol, oled_drop_y, z_low),
                (px_ol, dst_pt[1], z_low),
                (dst_pt[0], dst_pt[1], z_low),
                dst_pt,
            ]
        else:
            # Route cleanly south over ESP32 mid-span at z=20.0, drop to south corridor y=12.0, z=6.6..7.8 -> breadboard
            z_drop = 6.6 if k == 0 else 7.8
            y_corr = 12.0 if k == 0 else 13.0
            pts_low = [
                (px_ol, oled_drop_y, z_split),
                (px_ol, oled_drop_y, 20.0),
                (px_ol, y_corr, 20.0),
                (px_ol, y_corr, z_drop),
                (108.5, y_corr, z_drop),
                (108.5, dst_pt[1], z_drop),
                (108.5, dst_pt[1], 13.0),
                (dst_pt[0], dst_pt[1], 13.0),
                dst_pt,
            ]
        wires.append(_wire(f"{wid}_plinth", label, col, pts_low, radius=RIBBON_R, group="plinth"))

    # =========================================================================
    # 4. ESP32 / Breadboard <-> ULN2003 Driver Board (6 wires: IN1..IN4 + 5V + GND)
    #    IN1..IN4 hop neatly over the short divider wall (x=33..36, z<=10.5) at z=16.0..18.5.
    #    5V & GND run from breadboard along the south floor corridor up to ULN2003 power pins.
    # =========================================================================
    uln_in_specs = [
        ("uln_in1", "ULN2003 IN1 <- ESP32 GPIO 25", COL_MTR_IN1, esp_pin("W", 7), ux + 4.00),
        ("uln_in2", "ULN2003 IN2 <- ESP32 GPIO 26", COL_MTR_IN2, esp_pin("W", 8), ux + 6.54),
        ("uln_in3", "ULN2003 IN3 <- ESP32 GPIO 27", COL_MTR_IN3, esp_pin("W", 9), ux + 9.08),
        ("uln_in4", "ULN2003 IN4 <- ESP32 GPIO 32", COL_MTR_IN4, esp_pin("W", 5), ux + 11.62),
    ]
    for k, (wid, label, col, src_pt, dst_x) in enumerate(uln_in_specs):
        z_hop = 16.4 + k * 0.75  # 16.4 .. 18.65 (cleanly above ESP32 pins z=15.7 & divider wall z=10.5)
        y_hop = uln_in_y - 4.0 + k * 1.1  # fanned just south of ULN2003 input row
        wires.append(_wire(
            wid,
            label,
            col,
            [
                src_pt,
                (src_pt[0], src_pt[1], z_hop),
                (23.5 + k * 1.2, src_pt[1], z_hop),
                (23.5 + k * 1.2, y_hop, z_hop),
                (dst_x, y_hop, z_hop),
                (dst_x, uln_in_y, z_hop),
                (dst_x, uln_in_y, uln_pin_z),
            ],
        ))

    # ULN2003 5V & GND from breadboard along open south corridor (y=18..19.5, z=5.0..6.2),
    # turning north at x=51.5..53.5 (strictly west of front-left roller pillar x>=55.25!)
    uln_pwr_specs = [
        ("uln_gnd", "ULN2003 GND <- Breadboard GND", COL_GND, (bx + 12.2, bb_gnd_y, bb_z), ux + 16.0, 51.5, 18.0, 5.2),
        ("uln_5v",  "ULN2003 5V <- Breadboard 5V",   COL_5V,  (bx + 7.1,  bb_5v_y,  bb_z), ux + 18.54, 53.2, 19.2, 6.2),
    ]
    for wid, label, col, src_bb, dst_x, x_up, y_corr, z_fl in uln_pwr_specs:
        wires.append(_wire(
            wid,
            label,
            col,
            [
                src_bb,
                (src_bb[0], src_bb[1], 12.4),
                (108.5, src_bb[1], 12.4),
                (108.5, y_corr, z_fl),
                (x_up, y_corr, z_fl),
                (x_up, 34.5, z_fl),
                (x_up, 34.5, 12.2),     # hop cleanly over ULN2003 front cradle wall (z<=8.0)
                (dst_x, 34.5, 12.2),
                (dst_x, uln_in_y, 12.2),
                (dst_x, uln_in_y, uln_pin_z),
            ],
        ))

    # =========================================================================
    # 5. ULN2003 <-> 28BYJ-48 Stepper Motor (5-wire colored JST ribbon)
    #    Routes from ULN2003 white 5-pin JST socket north around the motor north ear boss
    #    (y=74.0..76.4, strictly below Hall gusset z>=14.4 and GT2 belt z>=26.5) and
    #    down the gap between the motor wire box (x=108.5) and breadboard (x=112.0).
    # =========================================================================
    stepper_colors = [
        ("mtr_blue",   "28BYJ-48 Coil 1 (Blue)",   COL_STEP_BLUE),
        ("mtr_pink",   "28BYJ-48 Coil 2 (Pink)",   COL_STEP_PINK),
        ("mtr_yellow", "28BYJ-48 Coil 3 (Yellow)", COL_STEP_YELLOW),
        ("mtr_orange", "28BYJ-48 Coil 4 (Orange)", COL_STEP_ORANGE),
        ("mtr_red",    "28BYJ-48 Common 5V (Red)", COL_STEP_RED),
    ]
    for k, (wid, label, col) in enumerate(stepper_colors):
        y_jst = uy + 13.0 + k * 2.0        # 51.0 .. 59.0 on ULN2003 JST socket
        y_box = my - 3.0 + k * 1.5         # 47.82 .. 53.82 on motor blue wire box (+X face)
        z_box = motor_z0 + 8.0             # 12.0
        # Flat ribbon stacked cleanly in Z along north wall (z=8.4..12.0, strictly below Hall gusset z>=14.4 & belt z>=26.5)
        z_rib = 8.4 + k * 0.90             # 8.4 .. 12.0
        y_north = 74.8 + (k % 2) * 0.6     # 74.8 / 75.4 (behind motor north ear boss y<=71.72, inside back wall y=78)
        x_east = 109.8 + (k % 2) * 0.45    # 109.8 / 110.25 (clear of motor wire box x<=108.5 & breadboard x>=112.0)
        wires.append(_wire(
            wid,
            label,
            col,
            [
                (uln_jst_x, y_jst, uln_jst_z),
                (uln_jst_x + 4.5, y_jst, uln_jst_z + 1.0),
                (uln_jst_x + 4.5, y_north, uln_jst_z + 1.0),
                (uln_jst_x + 4.5, y_north, z_rib),
                (x_east, y_north, z_rib),
                (x_east, y_box, z_rib),
                (x_east, y_box, z_box),
                (wire_box_x, y_box, z_box),
            ],
            radius=RIBBON_R,
        ))

    # =========================================================================
    # 6. Hall KY-003 Sensor <-> Breadboard (10k / 15k Voltage Divider) <-> ESP32 GPIO 14
    #    Drops down through the Hall gusset cutout behind Stop 1, runs east along
    #    the back wall at z=20..22.4 (strictly below GT2 belt z>=26.5 & North rail z>=32.5),
    #    then south at x=131.5..134.5 (east of belt x_r=127.19 & back-right pillar x<=123.8)
    #    to the mini breadboard 10k/15k divider, returning 3.0V safe signal to ESP32 GPIO 14.
    # =========================================================================
    stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
    hx0 = float(stop1["cx"]) - float(hw.HALL_W) / 2.0  # 55.5
    hy0 = float(stop1["cy"]) + 4.0                     # 62.5
    hall_pin_y = hy0 + float(hw.HALL_D) - 1.25         # 76.25
    hall_pin_z = 29.7                                  # bottom of Hall KY-003 gold pins

    bb_hall_y = by + 40.0        # 48.0 (north-east area of breadboard)
    bb_div_mid_y = by + 34.0     # 42.0 (divider midpoint row)
    bb_hall_5v_x = bx + 22.0     # 134.0
    bb_hall_gnd_x = bx + 24.5    # 136.5
    bb_hall_sig_x = bx + 27.0    # 139.0

    hall_specs = [
        ("hall_5v",  "Hall KY-003 5V -> Breadboard",          COL_5V,       hx0 + 7.0,  bb_hall_5v_x,  20.0, 132.0),
        ("hall_gnd", "Hall KY-003 GND -> Breadboard",         COL_GND,      hx0 + 9.5,  bb_hall_gnd_x, 21.1, 133.2),
        ("hall_sig", "Hall KY-003 S (5V) -> 10k/15k Divider", COL_HALL_SIG, hx0 + 12.0, bb_hall_sig_x, 22.2, 134.4),
    ]
    for wid, label, col, src_x, dst_x, z_run, x_drop in hall_specs:
        wires.append(_wire(
            wid,
            label,
            col,
            [
                (src_x, hall_pin_y, hall_pin_z),
                (src_x, hall_pin_y, z_run),
                (x_drop, hall_pin_y, z_run),
                (x_drop, bb_hall_y, z_run),
                (dst_x, bb_hall_y, 13.5),
                (dst_x, bb_hall_y, bb_z),
            ],
            radius=RIBBON_R,
        ))

    # Breadboard power bridges feeding the Hall divider area (5V & GND across center trough)
    wires.append(_wire(
        "bb_bridge_5v_hall",
        "Breadboard 5V Bus -> Hall 5V",
        COL_5V,
        [
            (bx + 9.6, bb_5v_y, bb_z),
            (bx + 9.6, bb_5v_y, 11.6),
            (bb_hall_5v_x, bb_5v_y, 11.6),
            (bb_hall_5v_x, bb_hall_y - 2.5, 11.6),
            (bb_hall_5v_x, bb_hall_y - 2.5, bb_z),
        ],
        radius=RIBBON_R,
    ))
    wires.append(_wire(
        "bb_bridge_gnd_hall",
        "Breadboard GND Bus -> Hall GND",
        COL_GND,
        [
            (bx + 14.7, bb_gnd_y, bb_z),
            (bx + 14.7, bb_gnd_y, 12.4),
            (bb_hall_gnd_x, bb_gnd_y, 12.4),
            (bb_hall_gnd_x, bb_hall_y - 2.5, 12.4),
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
            (bb_hall_sig_x, bb_hall_y - 2.0, bb_z),
            (bb_hall_sig_x, bb_hall_y - 2.0, 11.6),
            (bb_hall_sig_x, bb_div_mid_y, 11.6),
            (bb_hall_sig_x, bb_div_mid_y, bb_z),
        ],
        radius=0.62,
    ))
    wires.append(_wire(
        "hall_r_15k",
        "15 kOhm Voltage Divider Resistor (Mid -> GND)",
        COL_RES_15K,
        [
            (bb_hall_sig_x - 2.5, bb_div_mid_y, bb_z),
            (bb_hall_sig_x - 2.5, bb_div_mid_y, 11.6),
            (bb_hall_gnd_x, bb_div_mid_y, 11.6),
            (bb_hall_gnd_x, bb_hall_y - 5.0, 11.6),
            (bb_hall_gnd_x, bb_hall_y - 5.0, bb_z),
        ],
        radius=0.62,
    ))

    # +1 wire: Divider midpoint (3.0 V safe) -> ESP32 GPIO 14
    p_gpio14 = esp_pin("W", 10)  # (7.03, 49.5, 14.2)
    wires.append(_wire(
        "hall_div_gpio14",
        "Hall Divider (3.0V) -> ESP32 GPIO 14",
        COL_HALL_DIV,
        [
            (bb_hall_sig_x, bb_div_mid_y - 2.0, bb_z),
            (bb_hall_sig_x, bb_div_mid_y - 2.0, 13.4),
            (110.5, bb_div_mid_y - 2.0, 13.4),
            (110.5, 17.5, 13.4),
            (110.5, 17.5, 7.6),
            (36.8, 17.5, 7.6),
            (36.8, 17.5, 19.6),
            (36.8, p_gpio14[1], 19.6),
            (p_gpio14[0], p_gpio14[1], 19.6),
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
    """Validate that every system wire stays in-bounds and clears all hardware & moving parts."""
    from .mechanical import HARNESS_RAILS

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

                # 1. Cavity / slot / alcove bounds
                if wid.startswith("usb_"):
                    if not (15.5 <= px - r and px + r <= 22.5 and 0.5 <= pz <= 12.0):
                        hit_tags.add(f"usb_bounds({px:.1f},{py:.1f},{pz:.1f})")
                elif w["group"] == "buildings":
                    if not (3.95 <= px <= 29.05 and 55.4 <= py <= 76.0 and 36.5 <= pz <= 53.0):
                        hit_tags.add(f"lw_bounds({px:.1f},{py:.1f},{pz:.1f})")
                elif wid.startswith("tft_") and py < 2.2:
                    if not (24.0 <= px <= 75.0 and 3.0 <= pz <= 37.5):
                        hit_tags.add(f"tft_slot({px:.1f},{py:.1f},{pz:.1f})")
                else:
                    if not (2.0 <= px <= 148.0 and 2.0 <= py <= 78.0 and 2.0 <= pz <= 38.5):
                        hit_tags.add(f"plinth_bounds({px:.1f},{py:.1f},{pz:.1f})")

                # 2. 28BYJ-48 stepper motor can (R=14, z=4..23) & shaft (R=2.5, z=23..33)
                if math.hypot(px - mx, py - my) < float(hw.MOTOR_R) + r and motor_z0 - r < pz < motor_z0 + float(hw.MOTOR_H) + r:
                    hit_tags.add(f"28byj48_can({px:.1f},{py:.1f},{pz:.1f})")
                if math.hypot(px - sx, py - sy) < 2.5 + r and motor_z0 + float(hw.MOTOR_H) < pz < motor_z0 + float(hw.MOTOR_H) + float(hw.SHAFT_H) + r:
                    hit_tags.add(f"28byj48_shaft({px:.1f},{py:.1f},{pz:.1f})")
                # Blue wire box (skip final touch on +X face for mtr_* wires)
                if not (wid.startswith("mtr_") and is_last_seg and t > 0.7):
                    if 103.0 - r < px < 108.5 + r and my - 7.3 - r < py < my + 7.3 + r and 7.0 - r < pz < 21.0 + r:
                        hit_tags.add(f"28byj48_wirebox({px:.1f},{py:.1f},{pz:.1f})")

                # 3. 20T GT2 pulley (R=7.5, z=25.5..33.5)
                if math.hypot(px - sx, py - sy) < 7.5 + r and 25.5 - r < pz < 33.5 + r:
                    hit_tags.add(f"pulley_20t({px:.1f},{py:.1f},{pz:.1f})")

                # 4. 8x corner rollers (z=24.5..35.0) & floor pillars / ear bosses (z=2..24.5)
                for idx_g, (gx, gy) in enumerate(g["guides"]):
                    if math.hypot(px - gx, py - gy) < float(hw.GUIDE_R) + r and 24.5 - r < pz < 35.0 + r:
                        hit_tags.add(f"corner_roller_{idx_g}({px:.1f},{py:.1f},{pz:.1f})")
                for pname, cx_p, cy_p, rp in pillars:
                    z_max_p = 22.1 if pname.startswith("ear_boss") else 24.5
                    if math.hypot(px - cx_p, py - cy_p) < rp + r and 2.0 < pz < z_max_p + r:
                        hit_tags.add(f"{pname}({px:.1f},{py:.1f},{pz:.1f})")

                # 5. 200 mm GT2 belt (z=26.5..32.5)
                if dist_to_rounded_rect(px, py, r_belt) < float(hw.BELT_THICK) / 2.0 + r and float(hw.BELT_Z0) - r < pz < float(hw.BELT_Z0) + float(hw.BELT_H) + r:
                    hit_tags.add(f"gt2_belt({px:.1f},{py:.1f},{pz:.1f})")

                # 6. Full-loop bogie sled (z=34.9..38.5)
                if dist_to_rounded_rect(px, py, r_c) < 2.9 + r and 34.9 - r < pz < 38.5 + r:
                    hit_tags.add(f"bogie_sled({px:.1f},{py:.1f},{pz:.1f})")

                # 7. Mini 170-pt breadboard solid body (z=2.0..10.1; pins plug into top z=10.5)
                if float(hw.BB_X) - r < px < float(hw.BB_X) + float(hw.BB_W) + r and float(hw.BB_Y) - r < py < float(hw.BB_Y) + float(hw.BB_D) + r and 2.0 < pz < 10.1:
                    hit_tags.add(f"breadboard_body({px:.1f},{py:.1f},{pz:.1f})")

                # 8. Harness rails (z=32.5..35.7)
                if 32.5 - r < pz < 35.7 + r:
                    for hr in HARNESS_RAILS:
                        if hr["x"] - r < px < hr["x"] + hr["w"] + r and hr["y"] - r < py < hr["y"] + hr["d"] + r:
                            hit_tags.add(f"harness_rail_{hr['id']}({px:.1f},{py:.1f},{pz:.1f})")

        for tag in sorted(hit_tags):
            errors.append(f"{wid}: clips {tag}")

    return errors


if __name__ == "__main__":
    import sys
    from pathlib import Path

    ROOT = Path(__file__).resolve().parents[2]
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    if str(ROOT / "cad") not in sys.path:
        sys.path.insert(0, str(ROOT / "cad"))

    wires_list = build_system_wires()
    errs = validate_system_wires()
    print(f"System wires validator checked {len(wires_list)} wires:")
    if errs:
        for e in errs:
            print(f"  [FAIL] {e}")
        raise SystemExit(1)
    print(f"  [PASS] {len(wires_list)}/{len(wires_list)} system wires: 0 bounds/motor/pulley/roller/belt/bogie/breadboard/rail clips!")
    raise SystemExit(0)
