"""Non-printable 3D electronics, 21x WS2812B LED strip segments & 3D routed wire overlay data.

Derives 100% of dimensions and coordinates directly from:
  - cad/diorama/hardware.py (HardwareBuilder & drive geometry)
  - cad/printable/plinth.py (actual pins-up ESP32, ULN2003, Hall KY-003, bezel placement)
  - cad/printable/city.py (DECK_STRIP_PLACEMENTS, LED_CHAIN_BY_BID, ASSEMBLY_CODES)
  - cad/printable/mechanical.py (HARNESS_SUPPORTS, HARNESS_RAILS, HARNESS_RAIL_NOTCHES, led_wiring_topology)
  - cad/printable/system_wires.py (40 non-LED interconnect wires)

Consumed by /api/printable-overlay for the Printable 3D Viewer's "Electronics & Wires"
visual reference overlay. Never included in STL exports or filament/print-time totals.
"""

from __future__ import annotations

import math

from diorama import palette as P
from diorama.geometry import box, cyl, panel_mesh, tube

from .city import (
    ASSEMBLY_CODES,
    DECK_STRIP_PLACEMENTS,
    LED_CHAIN_BY_BID,
    _city_building_specs,
)
from .common import load_context
from .mechanical import (
    HARNESS_RAIL_NOTCHES,
    HARNESS_RAIL_W,
    HARNESS_RAILS,
    HARNESS_SUPPORTS,
    led_wiring_topology,
)
from .system_wires import build_system_wires

# Real 60-LED/m 5050 WS2812B cut flex-strip dimensions (mm)
# Total stack height = 0.60 (flex PCB + adhesive) + 1.60 (5050 package) + 0.15 (emitter) = 2.35 mm
STRIP_L = 16.7
STRIP_W = 10.0
STRIP_PCB_H = 0.60
STRIP_CHIP_H = 1.60
STRIP_EMITTER_H = 0.15
STRIP_TOTAL_H = STRIP_PCB_H + STRIP_CHIP_H + STRIP_EMITTER_H  # 2.35 mm
STRIP_PAD_PITCH = 3.0
STRIP_PAD_END = STRIP_L / 2.0 - 1.1  # 7.25 mm from center

# Realistic 28 AWG silicone hookup wire gauge & ribbon spacing (mm)
WIRE_RADIUS = 0.32
WIRE_LANE_PITCH = 1.05  # 3 lanes at -1.05, 0.0, +1.05 -> 2.74 mm span inside 5.0 mm channel
RAIL_Z_BOT = 32.5
RAIL_FLOOR_TOP = 33.5
RAIL_WALL_TOP = 35.7
RAIL_CLEAR_Z = 36.60    # Strictly above 35.7 mm rail walls AND 35.80..36.40 deck PCBs, below 38.20 deck ceiling!


def _add(parts: list[dict], part: dict, group: str, label: str) -> None:
    part["group"] = group
    part["label"] = label
    parts.append(part)


def _build_purchased_electronics() -> list[dict]:
    """Build ScenePart-compatible 3D primitives for all purchased electronics & magnets."""
    L, hw, g = load_context()
    parts: list[dict] = []

    floor_h = hw.FLOOR_H  # 2.0
    pcb_green = (0.10, 0.38, 0.22)
    pcb_blue = (0.12, 0.28, 0.60)
    pcb_dark = (0.14, 0.16, 0.20)
    shield_col = (0.78, 0.80, 0.84)
    gold_col = (0.90, 0.76, 0.26)
    white_conn = (0.92, 0.92, 0.94)
    magnet_col = (0.82, 0.84, 0.88)

    # 1) ESP32 DevKit V1 — PINS-UP mount (matches plinth.py: x=5..33, y=14..69, PCB on 3.7 mm rails -> z=5.6..7.2)
    usb_bay_y0 = 71.0
    esp_x = float(hw.ESP_X)
    esp_w = float(hw.ESP_W)
    esp_d = float(hw.ESP_D)
    esp_y1 = usb_bay_y0 - 2.0
    esp_y0 = esp_y1 - esp_d
    esp_pcb_z = floor_h + 3.6
    _add(parts, box(esp_x, esp_y0, esp_pcb_z, esp_w, esp_d, 1.6, pcb_green), "plinth", "ESP32 DevKit V1")
    _add(parts, box(esp_x + 5.0, esp_y0 + 4.5, esp_pcb_z - 3.2, 18.0, 18.0, 3.2, shield_col), "plinth", "ESP32 RF Shield")
    _add(parts, box(esp_x + 10.0, esp_y1 - 4.0, esp_pcb_z + 1.6, 8.0, 6.0, 3.0, shield_col), "plinth", "ESP32 Micro-USB")
    _add(parts, box(esp_x + 0.8, esp_y0 + 4.0, esp_pcb_z + 1.6, 2.5, 45.0, 2.5, P.HW_IC), "plinth", "ESP32 Headers")
    _add(parts, box(esp_x + esp_w - 3.3, esp_y0 + 4.0, esp_pcb_z + 1.6, 2.5, 45.0, 2.5, P.HW_IC), "plinth", "ESP32 Headers")
    for i in range(15):
        py_pin = esp_y0 + 5.5 + i * 3.0
        _add(parts, box(esp_x + 1.7, py_pin, esp_pcb_z + 4.1, 0.65, 0.65, 6.0, gold_col), "plinth", "ESP32 Pins")
        _add(parts, box(esp_x + esp_w - 2.35, py_pin, esp_pcb_z + 4.1, 0.65, 0.65, 6.0, gold_col), "plinth", "ESP32 Pins")

    # 2) ULN2003 driver board (x=36..68, y=38..72.6, resting on 1.6 mm standoffs -> z=3.6)
    ux, uy, uw, ud = float(hw.ULN_X), float(hw.ULN_Y), float(hw.ULN_W), float(hw.ULN_D)
    uln_z = floor_h + 1.6
    _add(parts, box(ux, uy, uln_z, uw, ud, 1.6, pcb_blue), "plinth", "ULN2003 Driver")
    _add(parts, box(ux + 9.0, uy + 9.0, uln_z + 1.6, 8.0, 16.0, 3.5, P.HW_IC), "plinth", "ULN2003 IC")
    _add(parts, box(ux + 20.0, uy + 10.0, uln_z + 1.6, 8.0, 14.0, 7.5, white_conn), "plinth", "ULN2003 JST")
    # 4-pin IN1..IN4 input header + 2-pin 5V/GND power header along south edge (y=40.0..42.5)
    _add(parts, box(ux + 3.0, uy + 2.0, uln_z + 1.6, 10.5, 2.5, 2.2, P.HW_IC), "plinth", "ULN2003 Header")
    for k_in in range(4):
        _add(parts, box(ux + 4.075 + k_in * 2.54, uy + 2.925, uln_z + 3.8, 0.65, 0.65, 3.8, gold_col), "plinth", "ULN2003 Pins")
    _add(parts, box(ux + 14.8, uy + 2.0, uln_z + 1.6, 5.5, 2.5, 2.2, P.HW_IC), "plinth", "ULN2003 Power Header")
    for k_pw in range(2):
        _add(parts, box(ux + 15.675 + k_pw * 2.54, uy + 2.925, uln_z + 3.8, 0.65, 0.65, 3.8, gold_col), "plinth", "ULN2003 Power Pins")

    # 3) 28BYJ-48 5V Stepper Motor can + 42 mm mounting ears + blue wire cover box + offset shaft
    motor_z0 = floor_h + hw.PAD_H
    mx, my = float(g["motor_x"]), float(g["motor_y"])
    sx, sy = float(g["shaft_x"]), float(g["shaft_y"])
    _add(parts, cyl(mx, my, motor_z0, hw.MOTOR_R, hw.MOTOR_H, (0.72, 0.75, 0.80)), "plinth", "28BYJ-48 Stepper")
    _add(
        parts,
        box(mx - hw.EAR_W / 2.0, my - hw.EAR_SPAN / 2.0, motor_z0 + hw.MOTOR_H - 1.0, hw.EAR_W, hw.EAR_SPAN, 1.0, (0.64, 0.68, 0.74)),
        "plinth",
        "28BYJ-48 Ears",
    )
    _add(
        parts,
        box(
            mx + hw.MOTOR_R - 2.0,
            my - hw.WIRE_BOX_W / 2.0,
            motor_z0 + 3.0,
            hw.WIRE_BOX_EXT - (hw.MOTOR_R - 2.0),
            hw.WIRE_BOX_W,
            hw.WIRE_BOX_H,
            (0.14, 0.44, 0.82),
        ),
        "plinth",
        "28BYJ-48 Wire Box",
    )
    _add(parts, cyl(sx, sy, motor_z0 + hw.MOTOR_H, 2.5, hw.SHAFT_H, P.HW_PULLEY), "plinth", "28BYJ-48 Shaft")

    # 4) 200 mm GT2 closed-loop belt
    for ccx, ccy, a0, a1 in g["corners"]:
        _add(
            parts,
            tube(ccx, ccy, hw.BELT_Z0, g["r_belt"] + hw.BELT_THICK / 2.0, g["r_belt"] - hw.BELT_THICK / 2.0, hw.BELT_H, P.HW_BELT, a0, a1),
            "plinth",
            "GT2 Belt",
        )
    _add(parts, box(g["cx_l"], g["belt_y_b"] - hw.BELT_THICK / 2.0, hw.BELT_Z0, g["cx_r"] - g["cx_l"], hw.BELT_THICK, hw.BELT_H, P.HW_BELT), "plinth", "GT2 Belt")
    _add(parts, box(g["cx_l"], g["belt_y_f"] - hw.BELT_THICK / 2.0, hw.BELT_Z0, g["cx_r"] - g["cx_l"], hw.BELT_THICK, hw.BELT_H, P.HW_BELT), "plinth", "GT2 Belt")
    _add(parts, box(g["belt_x_l"] - hw.BELT_THICK / 2.0, g["cy_f"], hw.BELT_Z0, hw.BELT_THICK, g["cy_b"] - g["cy_f"], hw.BELT_H, P.HW_BELT), "plinth", "GT2 Belt")
    _add(parts, box(g["belt_x_r"] - hw.BELT_THICK / 2.0, g["cy_f"], hw.BELT_Z0, hw.BELT_THICK, g["cy_b"] - g["cy_f"], hw.BELT_H, P.HW_BELT), "plinth", "GT2 Belt")

    # 5) Mini 170-pt breadboard (x=112..146.5, y=8..53, z=2.0..10.5)
    bx, by, bw, bd, bh = float(hw.BB_X), float(hw.BB_Y), float(hw.BB_W), float(hw.BB_D), float(hw.BB_H)
    _add(parts, box(bx, by, floor_h, bw, bd, bh, (0.90, 0.88, 0.82)), "plinth", "Mini 170-pt Breadboard")
    _add(parts, box(bx + bw / 2.0 - 1.2, by + 1.5, floor_h + bh - 0.1, 2.4, bd - 3.0, 0.35, (0.72, 0.70, 0.65)), "plinth", "Breadboard Center")

    # 6) Hall KY-003 sensor (matches plinth.py: y=62.5..77.5, PCB z=31.5..33.1)
    stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
    hx0 = float(stop1["cx"]) - hw.HALL_W / 2.0
    hy0 = float(stop1["cy"]) + 4.0
    hall_pcb_z = 31.5
    _add(parts, box(hx0, hy0, hall_pcb_z, hw.HALL_W, hw.HALL_D, 1.6, pcb_dark), "plinth", "Hall KY-003 Sensor")
    _add(parts, box(float(stop1["cx"]) - 2.0, hy0 - 1.6, hall_pcb_z + 0.2, 4.0, 1.8, 2.4, P.HW_HALL), "plinth", "Hall A3144 Tip")
    _add(parts, box(hx0 + 5.5, hy0 + hw.HALL_D - 2.5, hall_pcb_z - 2.0, 8.0, 2.5, 2.0, gold_col), "plinth", "Hall KY-003 Pins")

    # 7) Front 2.0" ST7789 SPI display PCB (51 x 35 mm, tilted 30 deg inside the front bezel)
    #    + real 8-pin 2.54 mm-pitch gold header on the rear PCB face (inside open front slot)
    dpose = L.display_pose
    tilt = float(dpose["tilt"])
    cos_t, sin_t = math.cos(tilt), math.sin(tilt)
    pcb_w, pcb_h = float(dpose["module_w"]), 35.0
    dx_off = (float(dpose["w"]) - pcb_w) / 2.0
    dz_off = (float(dpose["h"]) - pcb_h) / 2.0
    bezel_recess = 1.8
    pcb_y = float(dpose["y"]) + dz_off * sin_t - bezel_recess * cos_t
    pcb_z = float(dpose["z"]) + dz_off * cos_t + bezel_recess * sin_t
    _add(parts, panel_mesh(float(dpose["x"]) + dx_off, pcb_y, pcb_z, pcb_w, pcb_h, tilt, 1.6, pcb_blue), "plinth", '2.0" ST7789 Display PCB')
    _add(
        parts,
        panel_mesh(
            float(dpose["screen_x"]),
            float(dpose["screen_y"]),
            float(dpose["screen_z"]),
            float(dpose["screen_w"]),
            float(dpose["screen_h"]),
            tilt,
            1.2,
            (0.12, 0.22, 0.34),
        ),
        "plinth",
        '2.0" ST7789 IPS Glass',
    )
    # Real 8-pin 2.54 mm-pitch header along upper rear edge of ST7789 PCB (u=29.0 mm, x=39.3..59.7, 0 STL hits)
    st_hdr_cx = float(dpose["x"]) + float(dpose["w"]) / 2.0
    st_hdr_u = 29.0
    st_hdr_y0 = pcb_y + st_hdr_u * sin_t
    st_hdr_z0 = pcb_z + st_hdr_u * cos_t
    shroud_d = 2.5
    pin_d = 6.0
    _add(
        parts,
        panel_mesh(
            st_hdr_cx - 10.3,
            st_hdr_y0 - 1.25 * sin_t + shroud_d * cos_t,
            st_hdr_z0 - 1.25 * cos_t - shroud_d * sin_t,
            20.6,
            2.5,
            tilt,
            shroud_d,
            P.HW_IC,
        ),
        "plinth",
        '2.0" ST7789 8-Pin Header',
    )
    for k_st in range(8):
        px_st = st_hdr_cx + (k_st - 3.5) * 2.54
        _add(
            parts,
            panel_mesh(
                px_st - 0.325,
                st_hdr_y0 - 0.325 * sin_t + (shroud_d + pin_d) * cos_t,
                st_hdr_z0 - 0.325 * cos_t - (shroud_d + pin_d) * sin_t,
                0.65,
                0.65,
                tilt,
                pin_d,
                gold_col,
            ),
            "plinth",
            '2.0" ST7789 Pins',
        )

    # 8) Portrait 0.96" I2C OLED (27 x 30 mm inside LW) -> moves with buildings group
    #    Aligned to LW's front window cutout (win_z = 48.80..74.20 -> glass 49.00..74.00, PCB 46.50..76.50)
    lw = L.load_west
    lw_z0 = float(L.walk_z(float(lw["x"]) + float(lw["w"]) / 2.0))
    lw_h = float(lw["h"])
    lw_body_h = lw_h - 5.5
    win_h = float(lw["display_h"]) + 0.4
    win_z = min(max(lw_z0 + (lw_h - win_h) / 2.0 - 0.8, lw_z0 + 2.0), lw_z0 + lw_body_h - win_h - 1.0)
    oled_glass_z = win_z + (win_h - hw.OLED_GLASS_H) / 2.0
    oled_z = oled_glass_z - (hw.OLED_PCB_H - hw.OLED_GLASS_H) / 2.0
    oled_x = float(lw["x"]) + (float(lw["w"]) - hw.OLED_PCB_W) / 2.0
    _add(parts, box(oled_x, float(lw["y"]) + 1.6, oled_z, hw.OLED_PCB_W, hw.OLED_PCB_T, hw.OLED_PCB_H, pcb_blue), "buildings", '0.96" OLED PCB')
    _add(
        parts,
        box(
            float(lw["x"]) + (float(lw["w"]) - hw.OLED_GLASS_W) / 2.0,
            float(lw["y"]) + 0.3,
            oled_glass_z,
            hw.OLED_GLASS_W,
            1.3,
            hw.OLED_GLASS_H,
            (0.10, 0.24, 0.38),
        ),
        "buildings",
        '0.96" OLED Glass',
    )
    _add(
        parts,
        box(float(lw["x"]) + float(lw["w"]) / 2.0 - 5.5, float(lw["y"]) + 1.6 + hw.OLED_PCB_T, oled_z + 1.5, 11.0, 2.5, 3.0, P.HW_IC),
        "buildings",
        '0.96" OLED Header',
    )
    for k_ol in range(4):
        px_ol = float(lw["x"]) + float(lw["w"]) / 2.0 + (k_ol - 1.5) * 2.54
        _add(
            parts,
            box(px_ol - 0.325, float(lw["y"]) + 1.6 + hw.OLED_PCB_T + 2.5, oled_z + 2.675, 0.65, 3.0, 0.65, gold_col),
            "buildings",
            '0.96" OLED Pins',
        )

    # 9) 4 x 2 mm N35 magnets (2x in bogie at z=36.45..38.45, 2x in car at z=40.3..42.3)
    car = L.car
    cx_c, cy_c = float(car["cx"]), float(car["cy"])
    car_z0 = float(L.plinth["h"]) + L.road_h
    for dx_m in (-3.0, 3.0):
        _add(parts, cyl(cx_c + dx_m, cy_c, 36.45, 2.0, 2.0, magnet_col), "plinth", "Bogie N35 Magnet")
        _add(parts, cyl(cx_c + dx_m, cy_c, car_z0 + 0.05, 2.0, 2.0, magnet_col), "car", "Car N35 Magnet")

    return parts


def _build_led_strips() -> list[dict]:
    """Return exact 3D placement & orientation of all 22 WS2812B 5050 strip segments (16.7 x 10.0 x 1.0 mm).

    Derives 100% of coordinates directly from city.py's DECK_STRIP_PLACEMENTS (16 deck strips)
    and mechanical.py's HARNESS_SUPPORTS (6 harness-mounted strips).
    """
    L, _hw, _drive = load_context()
    specs_by_bid = {b.bid: b for b in _city_building_specs(L)}
    support_by_idx = {s["idx"]: s for s in HARNESS_SUPPORTS}

    strips: list[dict] = []

    for bid, (idx, fw_name) in sorted(LED_CHAIN_BY_BID.items(), key=lambda kv: kv[1][0]):
        sup = support_by_idx.get(idx)
        b = specs_by_bid.get(bid)
        if bid == "MON":
            zone = "courtyard"
        elif bid == "LW":
            zone = "terrace"
        elif b is not None:
            zone = "apron" if b.z_base < 25.0 else ("terrace" if b.z_base > 44.0 else ("courtyard" if bid in ("T", "N9", "stop-9") else "main"))
        else:
            zone = "main"

        if sup is not None:
            lx, ly = float(sup["cx"]), float(sup["cy"])
            along_x = bool(sup["along_x"])
            if sup["kind"] == "tray":
                lz = 33.5
            elif sup["kind"] == "pedestal":
                lz = 35.1
            else:
                lz = 10.0
            group = "harness"
            mount = sup["kind"]
        else:
            px, py, pz, along_x = DECK_STRIP_PLACEMENTS[bid]
            lx, ly = float(px), float(py)
            # Seat the full 2.35 mm WS2812B stack (0.60 PCB + 1.60 5050 chip + 0.15 emitter) cleanly
            # underneath the deck ceiling (terrace ceiling 42.70 -> z=40.30; main deck boss 38.20 -> z=35.80,
            # strictly above led_harness.stl rail wall top 35.70!).
            lz = 40.30 if float(pz) > 40.0 else 35.80
            group = "deck"
            mount = "deck"

        strips.append({
            "idx": idx,
            "bid": bid,
            "fwName": fw_name,
            "code": ASSEMBLY_CODES.get(bid, fw_name),
            "x": round(lx, 2),
            "y": round(ly, 2),
            "z": round(lz, 2),
            "along_x": along_x,
            "rot_deg": 0.0,
            "mount": mount,
            "zone": zone,
            "group": group,
        })

    strips.sort(key=lambda item: item["idx"])
    return strips


def _strip_end_pads(strip: dict, end_sign: int, out_sign: int) -> list[tuple[float, float, float]]:
    """Return exact 3D coordinates of the 3 gold solder pads (5V, DIN/DOUT, GND) at end_sign (+1 or -1).

    Follows real physical WS2812B strip handedness: looking down at the LED face along the
    signal direction (IN -> OUT = out_sign), +5V (index 0) is ALWAYS on the LEFT (+L) and
    GND (index 2) is ALWAYS on the RIGHT (-L), eliminating 180-deg pad inversions!
    """
    cx, cy = float(strip["x"]), float(strip["y"])
    pz = float(strip["z"]) + STRIP_PCB_H + 0.12
    # Unit signal direction (dx, dy) from IN -> OUT; left perpendicular L = (-dy, dx)
    dx = float(out_sign) if strip["along_x"] else 0.0
    dy = 0.0 if strip["along_x"] else float(out_sign)
    lx, ly = -dy, dx

    if strip["along_x"]:
        px, py = cx + end_sign * STRIP_PAD_END, cy
    else:
        px, py = cx, cy + end_sign * STRIP_PAD_END

    # [5V (+L), DIN/DOUT (0), GND (-L)]
    return [
        (px + STRIP_PAD_PITCH * lx, py + STRIP_PAD_PITCH * ly, pz),
        (px, py, pz),
        (px - STRIP_PAD_PITCH * lx, py - STRIP_PAD_PITCH * ly, pz),
    ]


def _ribbon_expand(
    centerline: list[tuple[float, float, float]],
    src_pads: list[tuple[float, float, float]],
    dst_pads: list[tuple[float, float, float]],
    pitch: float = WIRE_LANE_PITCH,
) -> list[list[list[float]]]:
    """Expand an axis-aligned 3D centerline into 3 strictly-parallel mitered conductors (5V, DATA, GND)."""
    n_pts = len(centerline)
    pdx = src_pads[2][0] - src_pads[0][0]
    pdy = src_pads[2][1] - src_pads[0][1]
    plen = math.hypot(pdx, pdy)
    seed_n = (pdx / plen, pdy / plen) if plen > 1e-4 else (0.0, 1.0)

    # Real WS2812B physical handedness: k=0 (5V, off=-pitch) is ALWAYS LEFT (+L = (-dy, dx)),
    # k=2 (GND, off=+pitch) is ALWAYS RIGHT (-L = (dy, -dx)). Therefore hand is ALWAYS -1.0!
    hand = -1.0

    raw_normals: list[tuple[float, float] | None] = []
    last_h_n = seed_n
    for i in range(n_pts - 1):
        a, b = centerline[i], centerline[i + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        hlen = math.hypot(dx, dy)
        if hlen > 1e-4:
            cand = (hand * (-dy / hlen), hand * (dx / hlen))
            raw_normals.append(cand)
            last_h_n = cand
        else:
            raw_normals.append(None)

    seg_normals: list[tuple[float, float]] = [seed_n] * (n_pts - 1)
    for i in range(n_pts - 1):
        if raw_normals[i] is not None:
            seg_normals[i] = raw_normals[i]  # type: ignore[assignment]
        else:
            found = None
            for j in range(i - 1, -1, -1):
                if raw_normals[j] is not None:
                    found = raw_normals[j]
                    break
            if found is None:
                for j in range(i + 1, n_pts - 1):
                    if raw_normals[j] is not None:
                        found = raw_normals[j]
                        break
            seg_normals[i] = found if found is not None else seed_n

    v_off: list[tuple[float, float]] = []
    for i in range(n_pts):
        if i == 0:
            v_off.append(seg_normals[0])
        elif i == n_pts - 1:
            v_off.append(seg_normals[-1])
        else:
            n0 = seg_normals[i - 1]
            n1 = seg_normals[i]
            dot = n0[0] * n1[0] + n0[1] * n1[1]
            if dot > 0.99 or dot < -0.99:
                v_off.append(n0)
            else:
                denom = 1.0 + dot
                v_off.append(((n0[0] + n1[0]) / denom, (n0[1] + n1[1]) / denom))

    # Keep every vertical riser strictly plumb
    for i in range(n_pts - 1):
        if raw_normals[i] is None and v_off[i] != v_off[i + 1]:
            m0 = v_off[i][0] ** 2 + v_off[i][1] ** 2
            m1 = v_off[i + 1][0] ** 2 + v_off[i + 1][1] ** 2
            if m1 > m0:
                v_off[i] = v_off[i + 1]
            else:
                v_off[i + 1] = v_off[i]

    conductors: list[list[list[float]]] = [[], [], []]
    for k in range(3):
        off = (k - 1) * pitch
        pts_k: list[list[float]] = [[round(src_pads[k][0], 2), round(src_pads[k][1], 2), round(src_pads[k][2], 2)]]
        for i in range(n_pts):
            cx, cy, cz = centerline[i]
            ox, oy = v_off[i][0] * off, v_off[i][1] * off
            pt = [round(cx + ox, 2), round(cy + oy, 2), round(cz, 2)]
            if math.dist(pts_k[-1], pt) > 0.12:
                pts_k.append(pt)
        end_pt = [round(dst_pads[k][0], 2), round(dst_pads[k][1], 2), round(dst_pads[k][2], 2)]
        if math.dist(pts_k[-1], end_pt) > 0.12:
            pts_k.append(end_pt)
        conductors[k] = pts_k

    return conductors


def _build_3d_wires(topo: dict, strips: list[dict]) -> list[dict]:
    """Build exact per-conductor 3D wire polylines (5V, DIN/DOUT, GND) for the 22-LED chain.

    - Monotone 1-pass spatial chain: EVERY perimeter rail carries at most 1 bundle (layer 0, 3 wires)
    - Routes cleanly through the 6 HARNESS_RAIL_NOTCHES (5.5 mm side-exit notches on led_harness.stl)
      and enlarged baffle entrances (#3, #8, #18) with ZERO rail-wall, lid-wall, plinth-wall, or bogie clips!
    """
    strip_by_idx = {s["idx"]: s for s in strips}
    notch_by_id = {n["id"]: float(n["center"]) for n in HARNESS_RAIL_NOTCHES}

    r_w = HARNESS_RAILS[0]["x"] + HARNESS_RAIL_W / 2.0  # 8.1
    r_s = HARNESS_RAILS[1]["y"] + HARNESS_RAIL_W / 2.0  # 8.1
    r_e = HARNESS_RAILS[2]["x"] + HARNESS_RAIL_W / 2.0  # 141.9
    r_n = HARNESS_RAILS[3]["y"] + HARNESS_RAIL_W / 2.0  # 71.9

    z_rail_layers = (34.1, 35.1)
    occupied: dict[str, list[tuple[float, float, int]]] = {"west": [], "east": [], "south": [], "north": []}

    def alloc_rail_layer(rail_name: str, t_a: float, t_b: float) -> tuple[int, float]:
        lo, hi = min(t_a, t_b) - 1.0, max(t_a, t_b) + 1.0
        layer = 0
        for o_lo, o_hi, o_layer in occupied[rail_name]:
            if min(hi, o_hi) - max(lo, o_lo) > 1.0 and o_layer == layer:
                layer = 1
        occupied[rail_name].append((lo, hi, layer))
        return layer, z_rail_layers[layer]

    # Deterministic IN/OUT ends (+1 or -1 along strip axis) flowing monotonically along the 21-LED chain
    in_sign_by_idx: dict[int, int] = {}
    out_sign_by_idx: dict[int, int] = {}
    esp = topo["esp32"]
    for i, s in enumerate(strips):
        idx = s["idx"]
        prev_xy = (float(esp["dinX"]), float(esp["dinY"])) if i == 0 else (strips[i - 1]["x"], strips[i - 1]["y"])
        next_xy = (strips[i + 1]["x"], strips[i + 1]["y"]) if i + 1 < len(strips) else None
        if s["along_x"]:
            dx_in = prev_xy[0] - s["x"]
            dx_out = (next_xy[0] - s["x"]) if next_xy else -dx_in
            in_s = -1 if (dx_in - dx_out) <= 0 else 1
        else:
            dy_in = prev_xy[1] - s["y"]
            dy_out = (next_xy[1] - s["y"]) if next_xy else -dy_in
            in_s = -1 if (dy_in - dy_out) <= 0 else 1
        in_sign_by_idx[idx] = in_s
        out_sign_by_idx[idx] = -in_s

    def _exit_center(strip: dict, end_sign: int) -> tuple[float, float, float]:
        cx, cy = float(strip["x"]), float(strip["y"])
        z_ex = float(strip["z"]) - 0.35 if strip["mount"] == "deck" else float(strip["z"]) + STRIP_PCB_H + 0.45
        clear_dist = STRIP_L / 2.0 + 1.45  # 9.80 mm from center (1.45 mm outside PCB edge)
        if strip["along_x"]:
            return (cx + end_sign * clear_dist, cy, z_ex)
        return (cx, cy + end_sign * clear_dist, z_ex)

    wires_3d: list[dict] = []

    for edge in topo["edges"]:
        f_idx = edge["from"]
        t_idx = edge["to"]
        kind = edge["kind"]
        dst_strip = strip_by_idx[t_idx]

        if f_idx == -1:
            nx_esp = notch_by_id["esp32-north"]  # 27.5
            src_pads = [(nx_esp + (k - 1) * WIRE_LANE_PITCH, float(esp["dinY"]), 10.2) for k in range(3)]
            src_ex = (nx_esp, float(esp["dinY"]), 11.2)
        else:
            src_strip = strip_by_idx[f_idx]
            src_pads = _strip_end_pads(src_strip, out_sign_by_idx[f_idx], out_sign_by_idx[f_idx])
            src_ex = _exit_center(src_strip, out_sign_by_idx[f_idx])

        dst_pads = _strip_end_pads(dst_strip, in_sign_by_idx[t_idx], out_sign_by_idx[t_idx])
        dst_ex = _exit_center(dst_strip, in_sign_by_idx[t_idx])

        rail_layer = 0
        cl: list[tuple[float, float, float]] = []

        if f_idx == -1:
            # Exact ESP32 DevKit V1 West header pins (matching system_wires.py esp_pin("W", idx)):
            #   idx 14 = VIN (5V)  at (7.03, 61.5, 14.2)
            #   idx 12 = GPIO 13   at (7.03, 55.5, 14.2)  (DIN)
            #   idx 13 = GND       at (7.03, 58.5, 14.2)
            # Route through existing esp32-west notch (y=53.0) -> upper West rail (x=8.1, empty above y=44.0!)
            # -> NW corner -> North-W rail (y=71.9, z=34.1) -> rise into #0 (LW) West pads (x=11.75)!
            ny_esp = notch_by_id["esp32-west"]  # 53.0
            rail_layer_w, z_r = alloc_rail_layer("west", ny_esp, r_n)
            rail_layer_n, _ = alloc_rail_layer("north", r_w, float(dst_pads[1][0]))
            rail_layer = max(rail_layer_w, rail_layer_n)
            p_5v = (7.03, 61.5, 14.2)
            p_din = (7.03, 55.5, 14.2)
            p_gnd = (7.03, 58.5, 14.2)
            x_rise = 13.95  # strictly east of West rail (11.6) and centered between oled_gnd (12.69) & oled_vcc (15.23)
            dx_pad = float(dst_pads[1][0])
            conductors = [
                # 5V (Red): VIN (7.03, 61.5, 14.2) -> z=17.5 -> y=51.95 -> rise -> West rail (-X outer) -> NW corner (+Y outer) -> #0 5V pad
                [
                    [p_5v[0], p_5v[1], p_5v[2]],
                    [p_5v[0], p_5v[1], 17.5],
                    [x_rise, p_5v[1], 17.5],
                    [x_rise, round(ny_esp - WIRE_LANE_PITCH, 2), 17.5],
                    [x_rise, round(ny_esp - WIRE_LANE_PITCH, 2), z_r],
                    [round(r_w - WIRE_LANE_PITCH, 2), round(ny_esp - WIRE_LANE_PITCH, 2), z_r],
                    [round(r_w - WIRE_LANE_PITCH, 2), round(r_n + WIRE_LANE_PITCH, 2), z_r],
                    [dx_pad, round(r_n + WIRE_LANE_PITCH, 2), z_r],
                    [dx_pad, round(r_n + WIRE_LANE_PITCH, 2), 38.5],
                    [round(dst_pads[0][0], 2), round(dst_pads[0][1], 2), round(dst_pads[0][2], 2)],
                ],
                # DIN (Yellow): GPIO 13 (7.03, 55.5, 14.2) -> z=18.5 -> y=53.00 -> rise -> West rail center -> NW corner -> #0 DIN pad
                [
                    [p_din[0], p_din[1], p_din[2]],
                    [p_din[0], p_din[1], 18.5],
                    [x_rise, p_din[1], 18.5],
                    [x_rise, ny_esp, 18.5],
                    [x_rise, ny_esp, z_r],
                    [r_w, ny_esp, z_r],
                    [r_w, r_n, z_r],
                    [dx_pad, r_n, z_r],
                    [dx_pad, r_n, 38.5],
                    [round(dst_pads[1][0], 2), round(dst_pads[1][1], 2), round(dst_pads[1][2], 2)],
                ],
                # GND (Black): GND (7.03, 58.5, 14.2) -> z=19.5 -> y=54.05 -> rise -> West rail (+X inner) -> NW corner (-Y inner) -> #0 GND pad
                [
                    [p_gnd[0], p_gnd[1], p_gnd[2]],
                    [p_gnd[0], p_gnd[1], 19.5],
                    [x_rise, p_gnd[1], 19.5],
                    [x_rise, round(ny_esp + WIRE_LANE_PITCH, 2), 19.5],
                    [x_rise, round(ny_esp + WIRE_LANE_PITCH, 2), z_r],
                    [round(r_w + WIRE_LANE_PITCH, 2), round(ny_esp + WIRE_LANE_PITCH, 2), z_r],
                    [round(r_w + WIRE_LANE_PITCH, 2), round(r_n - WIRE_LANE_PITCH, 2), z_r],
                    [dx_pad, round(r_n - WIRE_LANE_PITCH, 2), z_r],
                    [dx_pad, round(r_n - WIRE_LANE_PITCH, 2), 38.5],
                    [round(dst_pads[2][0], 2), round(dst_pads[2][1], 2), round(dst_pads[2][2], 2)],
                ],
            ]
            wires_3d.append({
                "from": f_idx,
                "to": t_idx,
                "kind": kind,
                "layer": rail_layer,
                "group": "harness",
                "conductors": conductors,
            })
            continue

        elif (f_idx, t_idx) == (0, 1):
            # #0 (LW, East pads 26.25, 70.5) -> #1 (LE, West pads 31.15, 70.5):
            # Clean 4.9 mm flat direct bridge through the shallow terrace pass-through channel (z=38.90..41.80)!
            cl = []

        elif (f_idx, t_idx) == (1, 2):
            # #1 (LE, East exit 48.2, 70.5) -> #2 (stop-1, West exit 58.0, 72.5):
            # Drop OUTSIDE both PCBs -> east along North rail -> rise OUTSIDE #2 PCB to #2 West pads!
            rail_layer, z_r = alloc_rail_layer("north", src_ex[0], dst_ex[0])
            cl = [
                (src_ex[0], r_n, 38.5),
                (src_ex[0], r_n, z_r),
                (dst_ex[0], r_n, z_r),
                (dst_ex[0], r_n, RAIL_CLEAR_Z),
                (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (2, 3):
            # #2 (stop-1, East edge 76.15) -> #3 (B1W2 tray, West wall 76.70, notch y=65..73, z=33.5..35.9):
            # Keep ALL 3 wires at x=76.42 (strictly between 76.15 & 76.70!) while dropping from 36.60 to 35.1!
            cl = [
                (76.42, 71.4, RAIL_CLEAR_Z),
                (76.42, 71.4, 35.1),
                (79.2, 71.4, 35.1),
            ]

        elif (f_idx, t_idx) == (3, 4):
            # #3 (B1W2 tray, East pads 94.55, 69.0) -> #4 (stop-3, West exit 110.2, 70.0):
            # Exit #3 East 8.0x3.4 notch at y=r_n=71.9 -> east to #4 West exit (outside #4 PCB!) -> rise to RAIL_CLEAR_Z!
            rail_layer, z_r = alloc_rail_layer("north", 97.5, dst_ex[0])
            cl = [
                (95.5, r_n, 35.0),
                (97.5, r_n, 35.0),
                (97.5, r_n, z_r),
                (dst_ex[0], r_n, z_r),
                (dst_ex[0], r_n, RAIL_CLEAR_Z),
                (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (4, 5):
            # #4 (stop-3, East pads 127.25) -> #5 (BR, West pads 130.25): clean 3 mm direct bridge at z=36.60!
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), RAIL_CLEAR_Z),
                (float(dst_pads[1][0]), float(dst_pads[1][1]), RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (5, 6):
            # #5 (BR, East pads 144.75, 70.9) -> #6 (stop-4, North exit 140.8, 65.4):
            # Step clear of #5 East edge to x=146.5 (inside 147.7 wall!) -> south to y=65.4 -> west to #6 North exit!
            cl = [
                (146.5, float(src_pads[1][1]), RAIL_CLEAR_Z),
                (146.5, dst_ex[1], RAIL_CLEAR_Z),
                (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (6, 7):
            # #6 (stop-4, South pads 140.8, 48.35) -> #7 (stop-5, North pads 140.8, 45.65): clean 2.7 mm direct bridge!
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), RAIL_CLEAR_Z),
                (float(dst_pads[1][0]), float(dst_pads[1][1]), RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (7, 8):
            # #7 (stop-5, South edge 30.05) -> #8 (S5RF tray, North wall 28.9..29.9, notch x=135.2..143.2, z=33.5..35.9):
            # Keep ALL 3 wires at y=29.98 (strictly between 29.90 & 30.05!) while dropping from 36.60 to 35.1!
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), RAIL_CLEAR_Z),
                (float(src_pads[1][0]), 29.98, RAIL_CLEAR_Z),
                (float(src_pads[1][0]), 29.98, 35.1),
                (float(src_pads[1][0]), 27.6, 35.1),
            ]

        elif (f_idx, t_idx) == (8, 9):
            # #8 (S5RF tray, South pads 139.2, 12.05) -> #9 (stop-6, East exit 126.6, 10.7):
            # Exit #8 South notch to y=7.3 -> West along South rail to x=126.6 (OUTSIDE #9 PCB!) -> rise to RAIL_CLEAR_Z!
            rail_layer, z_r = alloc_rail_layer("south", r_e, dst_ex[0])
            cl = [
                (float(src_pads[1][0]), 10.0, 35.0),
                (float(src_pads[1][0]), 7.3, 35.0),
                (float(src_pads[1][0]), 7.3, z_r),
                (dst_ex[0], 7.3, z_r),
                (dst_ex[0], 7.3, RAIL_CLEAR_Z),
                (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (9, 10):
            # #9 (stop-6, West exit 107.0, 10.7) -> drop OUTSIDE #9 PCB into South rail -> west to apron-e-south notch (102.6)
            # -> drop at y=14.6 -> step east to 104.1 (two 90-deg turns instead of 180-deg hairpin!) -> APRON_E tunnel (z=4.6) -> #10!
            tx = notch_by_id["apron-e-south"] + 1.2  # 102.2 (inside 98.25..103.75 notch!)
            tx_tun = 104.8                           # 104.8 (2.6 mm east of tx, inside 96..106 tunnel!)
            rail_layer, z_r = alloc_rail_layer("south", src_ex[0], tx)
            cl = [
                (src_ex[0], src_ex[1], RAIL_CLEAR_Z),
                (src_ex[0], r_s, RAIL_CLEAR_Z),
                (src_ex[0], r_s, z_r),
                (tx, r_s, z_r),
                (tx, 13.1, z_r),
                (tx, 13.1, 4.6),
                (tx_tun, 13.1, 4.6),
                (tx_tun, -3.2, 4.6),
                (float(dst_pads[1][0]), -3.2, 4.6),
                (float(dst_pads[1][0]), -3.2, 11.45),
                (float(dst_pads[1][0]), -6.5, 11.45),
            ]

        elif (f_idx, t_idx) == (10, 11):
            # #10 (APRON_E2, West pads 114.25, -11.0) -> #11 (APRON_E1, East pads 106.25, -11.0):
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), 11.45),
                (float(dst_pads[1][0]), float(dst_pads[1][1]), 11.45),
            ]

        elif (f_idx, t_idx) == (11, 12):
            # #11 (APRON_E1, West pads 91.75, -11.0) -> APRON_E tunnel West lane (x=97.6, 4+ mm clear of W9->10!)
            # -> North to y=14.8 (north of W9->10 drop y=13.1, south of bogie!) -> East at z=6.2 to x=101.05
            # -> rise to RAIL_CLEAR_Z -> 90 deg South to y=10.7 -> 90 deg West to #12 East pads!
            tx_in = 97.6
            tx_rise = dst_ex[0]  # 101.05
            cl = [
                (src_ex[0], float(src_pads[1][1]), 11.45),
                (src_ex[0], -2.8, 11.45),
                (src_ex[0], -2.8, 6.2),
                (tx_in, -2.8, 6.2),
                (tx_in, 14.8, 6.2),
                (tx_rise, 14.8, 6.2),
                (tx_rise, 14.8, RAIL_CLEAR_Z),
                (tx_rise, dst_ex[1], RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) == (12, 13):
            # #12 (stop-7, West pads 84.0, 10.7) -> #13 (stop-8, East pads 77.25, 10.7): clean direct bridge at RAIL_CLEAR_Z!
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), RAIL_CLEAR_Z),
                (float(dst_pads[1][0]), float(dst_pads[1][1]), RAIL_CLEAR_Z),
            ]

        elif (f_idx, t_idx) in ((13, 14), (14, 15)):
            # South rail sweep: #13 (stop-8) -> #14 (W8) -> #15 (B)
            rail_layer, z_r = alloc_rail_layer("south", src_ex[0], dst_ex[0])
            cl = []
            if abs(src_ex[1] - r_s) > 1.2:
                cl.extend([
                    (src_ex[0], src_ex[1], RAIL_CLEAR_Z),
                    (src_ex[0], r_s, RAIL_CLEAR_Z),
                ])
            cl.extend([
                (src_ex[0], r_s, z_r),
                (dst_ex[0], r_s, z_r),
            ])
            if abs(dst_ex[1] - r_s) > 1.2:
                cl.extend([
                    (dst_ex[0], r_s, RAIL_CLEAR_Z),
                    (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
                ])

        elif (f_idx, t_idx) == (15, 16):
            # #15 (B, West pads 5.95, 8.0, flowing -X) -> turn 90 deg North at x=5.95, z=RAIL_CLEAR_Z to y=12.8
            # -> turn 90 deg East to x=15.8 (strictly South of ESP32 y>=14.0) -> drop to z=10.5
            # -> turn 90 deg South to y=7.0 -> West to x=9.4 -> drop to z=4.6 -> APRON_W tunnel -> #16!
            nx_aw = notch_by_id["apron-w-south"]  # 15.8
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), RAIL_CLEAR_Z),
                (float(src_pads[1][0]), 12.8, RAIL_CLEAR_Z),
                (nx_aw, 12.8, RAIL_CLEAR_Z),
                (nx_aw, 12.8, 10.5),
                (nx_aw, 7.0, 10.5),
                (9.4, 7.0, 10.5),
                (9.4, 7.0, 4.6),
                (9.4, -2.6, 4.6),
                (float(dst_pads[1][0]), -2.6, 4.6),
                (float(dst_pads[1][0]), -2.6, 11.45),
                (float(dst_pads[1][0]), -6.0, 11.45),
            ]

        elif (f_idx, t_idx) == (16, 17):
            # #16 (APRON_W, East pads 18.25, -10.5) -> north clear of cradle wall at x=18.25 (inside x<20.0 wall!) to y=-2.8
            # -> drop to z=6.2 -> APRON_W tunnel (x=12.8) -> y=9.4 -> z=11.4 -> y=15.8 -> enter West rail THROUGH apron-w-west
            # notch (y=15.8) -> ride empty West rail north to courtyard-underpass notch (y=44.0) -> exit THROUGH notch -> #17!
            ny_aw = notch_by_id["apron-w-west"]          # 15.8
            ny_cu = notch_by_id["courtyard-underpass"]   # 44.0
            rail_layer, z_rw = alloc_rail_layer("west", ny_aw, ny_cu)
            cl = [
                (float(src_pads[1][0]), -6.0, 11.45),
                (float(src_pads[1][0]), -2.8, 11.45),
                (float(src_pads[1][0]), -2.8, 6.2),
                (12.8, -2.8, 6.2),
                (12.8, 9.4, 6.2),
                (12.8, 9.4, 11.4),
                (12.8, ny_aw, 11.4),
                (12.8, ny_aw, z_rw),
                (r_w, ny_aw, z_rw),
                (r_w, ny_cu, z_rw),
                (float(dst_pads[1][0]), ny_cu, z_rw),
                (float(dst_pads[1][0]), float(dst_pads[1][1]), dst_ex[2]),
            ]

        elif (f_idx, t_idx) == (17, 18):
            # #17 (stop-10, East pads 45.65, 44.0, z=41.5) -> drop at x=47.8 (clear of terrace & bogie!) to z=16.5
            # -> rise outside #18 West notch (58.0, 40.2) -> enter notch at x=62.2 (STRICTLY west of #18's 5050 chip!)
            # -> north to y=48.1 -> east to x=66.7 -> turn 90 deg South into #18 North pads (47.45, matching -Y flow)!
            z_under = 16.5
            cl = [
                (float(src_pads[1][0]), float(src_pads[1][1]), 36.2),
                (47.8, float(src_pads[1][1]), 36.2),
                (47.8, float(src_pads[1][1]), z_under),
                (47.8, 40.2, z_under),
                (58.0, 40.2, z_under),
                (58.0, 40.2, 36.6),
                (62.2, 40.2, 36.6),
                (62.2, 48.1, 36.6),
                (float(dst_pads[1][0]), 48.1, 36.6),
            ]

        elif (f_idx, t_idx) == (18, 19):
            # #18 (N9E9 pedestal, South pads 66.7, 32.95, flowing -Y) -> #19 (stop-9, North pads 78.8, 38.75, flowing -Y):
            # Clean parallel 90-deg bends through #18 East notch (y=31.6..37.6) and corridor (x=73.7..75.7) with 1.0 mm spacing!
            z_c = 36.6
            conductors = [
                [  # 5V (East pad 69.7 -> 81.8): straight East at 32.95, never crossed by DATA/GND!
                    [round(src_pads[0][0], 2), round(src_pads[0][1], 2), round(src_pads[0][2], 2)],
                    [73.7, round(src_pads[0][1], 2), z_c],
                    [73.7, 41.5, z_c],
                    [round(dst_pads[0][0], 2), 41.5, z_c],
                    [round(dst_pads[0][0], 2), round(dst_pads[0][1], 2), round(dst_pads[0][2], 2)],
                ],
                [  # DATA (Center pad 66.7 -> 78.8): step South to 32.30 (0.65 mm clear of 5V!)
                    [round(src_pads[1][0], 2), round(src_pads[1][1], 2), round(src_pads[1][2], 2)],
                    [round(src_pads[1][0], 2), 32.30, z_c],
                    [74.7, 32.30, z_c],
                    [74.7, 40.5, z_c],
                    [round(dst_pads[1][0], 2), 40.5, z_c],
                    [round(dst_pads[1][0], 2), round(dst_pads[1][1], 2), round(dst_pads[1][2], 2)],
                ],
                [  # GND (West pad 63.7 -> 75.8): step South to 31.70 (inside 31.6..37.6 notch, 0.60 mm clear of DATA!)
                    [round(src_pads[2][0], 2), round(src_pads[2][1], 2), round(src_pads[2][2], 2)],
                    [round(src_pads[2][0], 2), 31.70, z_c],
                    [75.7, 31.70, z_c],
                    [75.7, round(dst_pads[2][1], 2), z_c],
                    [round(dst_pads[2][0], 2), round(dst_pads[2][1], 2), round(dst_pads[2][2], 2)],
                ],
            ]
            wires_3d.append({
                "from": f_idx,
                "to": t_idx,
                "kind": kind,
                "layer": rail_layer,
                "group": "harness",
                "conductors": conductors,
            })
            continue

        elif (f_idx, t_idx) == (19, 20):
            # #19 (stop-9, South pads 78.8, 24.25, flowing -Y) -> #20 (MON, West pads 86.75, 39.0, flowing +X):
            # Clean parallel 90-deg bends strictly North of bogie sled (y>=23.3) with 1.0 mm spacing!
            z_c = 36.65
            conductors = [
                [  # 5V (East pad 81.8 -> North pad 42.0): straight East at 24.25, never crossed by DATA/GND!
                    [round(src_pads[0][0], 2), round(src_pads[0][1], 2), round(src_pads[0][2], 2)],
                    [83.2, round(src_pads[0][1], 2), z_c],
                    [83.2, round(dst_pads[0][1], 2), z_c],
                    [round(dst_pads[0][0], 2), round(dst_pads[0][1], 2), round(dst_pads[0][2], 2)],
                ],
                [  # DATA (Center pad 78.8 -> Center pad 39.0): step South to 23.65 (0.60 mm clear of 5V!)
                    [round(src_pads[1][0], 2), round(src_pads[1][1], 2), round(src_pads[1][2], 2)],
                    [round(src_pads[1][0], 2), 23.65, z_c],
                    [84.2, 23.65, z_c],
                    [84.2, round(dst_pads[1][1], 2), z_c],
                    [round(dst_pads[1][0], 2), round(dst_pads[1][1], 2), round(dst_pads[1][2], 2)],
                ],
                [  # GND (West pad 75.8 -> South pad 36.0): step South to 23.05 (0.60 mm clear of DATA, > bogie!)
                    [round(src_pads[2][0], 2), round(src_pads[2][1], 2), round(src_pads[2][2], 2)],
                    [round(src_pads[2][0], 2), 23.05, z_c],
                    [85.2, 23.05, z_c],
                    [85.2, round(dst_pads[2][1], 2), z_c],
                    [round(dst_pads[2][0], 2), round(dst_pads[2][1], 2), round(dst_pads[2][2], 2)],
                ],
            ]
            wires_3d.append({
                "from": f_idx,
                "to": t_idx,
                "kind": kind,
                "layer": rail_layer,
                "group": "harness",
                "conductors": conductors,
            })
            continue

        else:
            # #20 (MON, East pads 101.25, 39.0) -> #21 (T, West pads 103.75, 49.2): courtyard hop at z=36.65!
            cl = [
                (float(src_pads[1][0]), src_ex[1], 36.65),
                (102.8, src_ex[1], 36.65),
                (102.8, dst_ex[1], 36.65),
                (float(dst_pads[1][0]), dst_ex[1], 36.65),
            ]

        if not cl:
            conductors = [
                [
                    [round(src_pads[k][0], 2), round(src_pads[k][1], 2), round(src_pads[k][2], 2)],
                    [round(dst_pads[k][0], 2), round(dst_pads[k][1], 2), round(dst_pads[k][2], 2)],
                ]
                for k in range(3)
            ]
        else:
            # Only prepend/append pad-center if separated by > 0.8 mm and not a north-approaching apron pad fan-out
            if f_idx not in (-1, 2, 16) and len(cl) >= 2:
                if math.hypot(cl[0][0] - src_pads[1][0], cl[0][1] - src_pads[1][1]) > 0.8:
                    cl = [(float(src_pads[1][0]), float(src_pads[1][1]), cl[0][2])] + cl
            if t_idx not in (10, 16) and len(cl) >= 2:
                if math.hypot(cl[-1][0] - dst_pads[1][0], cl[-1][1] - dst_pads[1][1]) > 0.8:
                    cl = cl + [(float(dst_pads[1][0]), float(dst_pads[1][1]), cl[-1][2])]

            conductors = _ribbon_expand(cl, src_pads, dst_pads)

            # For north-approaching apron pad fan-outs (#10, #16), keep each conductor at its own X
            # down to its own pad Y (-14/-11/-8) before stepping 90 deg onto the pad (3.0 mm separation!).
            if t_idx in (10, 16):
                for k in range(3):
                    prev_x = conductors[k][-2][0]
                    pad_y = conductors[k][-1][1]
                    z_top = conductors[k][-2][2]
                    if abs(prev_x - conductors[k][-1][0]) > 0.2:
                        conductors[k].insert(-1, [prev_x, pad_y, z_top])
                # Arch DATA slightly above GND's north pad (-8.0) so they never touch
                conductors[1][-2][2] = round(conductors[1][-2][2] + 0.65, 2)
                conductors[1].insert(-1, [conductors[1][-1][0], conductors[1][-1][1], conductors[1][-2][2]])
            if f_idx == 16:
                for k in range(3):
                    next_x = conductors[k][1][0]
                    pad_y = conductors[k][0][1]
                    z_top = conductors[k][1][2]
                    if abs(next_x - conductors[k][0][0]) > 0.2:
                        conductors[k].insert(1, [next_x, pad_y, z_top])
                conductors[1][1][2] = round(conductors[1][1][2] + 0.65, 2)
                conductors[1].insert(1, [conductors[1][0][0], conductors[1][0][1], conductors[1][1][2]])

        wires_3d.append({
            "from": f_idx,
            "to": t_idx,
            "kind": kind,
            "layer": rail_layer,
            "group": "harness",
            "conductors": conductors,
        })

    return wires_3d


def printable_electronics_overlay() -> dict:
    """Return full non-printable 3D electronics, 22x WS2812B strips, LED wires & system wires payload."""
    topo = led_wiring_topology()
    strips = _build_led_strips()
    wires = _build_3d_wires(topo, strips)
    electronics = _build_purchased_electronics()
    return {
        "electronics": electronics,
        "leds": strips,
        "wires": wires,
        "system_wires": build_system_wires(),
        "rails": HARNESS_RAILS,
    }
