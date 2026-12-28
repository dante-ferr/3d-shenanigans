"""Non-printable 3D electronics, 24x WS2812B LED strip segments & 3D routed wire overlay data.

Derives 100% of dimensions and coordinates directly from:
  - cad/diorama/hardware.py (HardwareBuilder & drive geometry)
  - cad/printable/plinth.py (actual pins-up ESP32, ULN2003, Hall KY-003, bezel placement)
  - cad/printable/city.py (_city_building_specs, _led_collar_spec, LED_CHAIN_BY_BID)
  - cad/printable/mechanical.py (HARNESS_SUPPORTS, HARNESS_RAILS, led_wiring_topology)

Consumed by /api/printable-overlay for the Printable 3D Viewer's "Electronics & Wires"
visual reference overlay. Never included in STL exports or filament/print-time totals.
"""

from __future__ import annotations

import math

from diorama import palette as P
from diorama.geometry import box, cyl, panel_mesh, tube

from .city import (
    ASSEMBLY_CODES,
    LED_CHAIN_BY_BID,
    LED_STRIP_L,
    _city_building_specs,
    _led_collar_spec,
    rotate_xy,
)
from .common import load_context
from .mechanical import HARNESS_RAILS, HARNESS_SUPPORTS, led_wiring_topology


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
    esp_x = float(hw.ESP_X)             # 5.0
    esp_w = float(hw.ESP_W)             # 28.0
    esp_d = float(hw.ESP_D)             # 55.0
    esp_y1 = usb_bay_y0 - 2.0           # 69.0
    esp_y0 = esp_y1 - esp_d             # 14.0
    esp_pcb_z = floor_h + 3.6           # 5.6 (sits on 3.7 mm rails with RF shield recessed below)
    _add(parts, box(esp_x, esp_y0, esp_pcb_z, esp_w, esp_d, 1.6, pcb_green), "plinth", "ESP32 DevKit V1")
    # Silver RF shield underneath (pins-up orientation)
    _add(parts, box(esp_x + 5.0, esp_y0 + 4.5, esp_pcb_z - 3.2, 18.0, 18.0, 3.2, shield_col), "plinth", "ESP32 RF Shield")
    # Micro-USB jack at back wall (y=65..71)
    _add(parts, box(esp_x + 10.0, esp_y1 - 4.0, esp_pcb_z + 1.6, 8.0, 6.0, 3.0, shield_col), "plinth", "ESP32 Micro-USB")
    # 2x15 pin header plastic rails + 30 gold pins pointing UP
    _add(parts, box(esp_x + 0.8, esp_y0 + 4.0, esp_pcb_z + 1.6, 2.5, 45.0, 2.5, P.HW_IC), "plinth", "ESP32 Headers")
    _add(parts, box(esp_x + esp_w - 3.3, esp_y0 + 4.0, esp_pcb_z + 1.6, 2.5, 45.0, 2.5, P.HW_IC), "plinth", "ESP32 Headers")
    for i in range(15):
        py_pin = esp_y0 + 5.5 + i * 3.0
        _add(parts, box(esp_x + 1.7, py_pin, esp_pcb_z + 4.1, 0.65, 0.65, 6.0, gold_col), "plinth", "ESP32 Pins")
        _add(parts, box(esp_x + esp_w - 2.35, py_pin, esp_pcb_z + 4.1, 0.65, 0.65, 6.0, gold_col), "plinth", "ESP32 Pins")

    # 2) ULN2003 driver board (x=36..68, y=38..72.6, resting on 1.6 mm standoffs -> z=3.6)
    ux, uy, uw, ud = float(hw.ULN_X), float(hw.ULN_Y), float(hw.ULN_W), float(hw.ULN_D)
    uln_z = floor_h + 1.6  # 3.6
    _add(parts, box(ux, uy, uln_z, uw, ud, 1.6, pcb_blue), "plinth", "ULN2003 Driver")
    _add(parts, box(ux + 9.0, uy + 9.0, uln_z + 1.6, 8.0, 16.0, 3.5, P.HW_IC), "plinth", "ULN2003 IC")
    _add(parts, box(ux + 20.0, uy + 10.0, uln_z + 1.6, 8.0, 14.0, 7.5, white_conn), "plinth", "ULN2003 JST")
    # 4-pin IN1..IN4 header + 4 LEDs
    _add(parts, box(ux + 3.0, uy + 2.0, uln_z + 1.6, 10.5, 2.5, 6.0, gold_col), "plinth", "ULN2003 Pins")

    # 3) 28BYJ-48 5V Stepper Motor can + 42 mm mounting ears + blue wire cover box + offset shaft
    motor_z0 = floor_h + hw.PAD_H  # 4.0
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
    # Center trench groove accent
    _add(parts, box(bx + bw / 2.0 - 1.2, by + 1.5, floor_h + bh - 0.1, 2.4, bd - 3.0, 0.35, (0.72, 0.70, 0.65)), "plinth", "Breadboard Center")

    # 6) Hall KY-003 sensor (matches plinth.py: y=62.5..77.5, PCB z=31.5..33.1)
    stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
    hx0 = float(stop1["cx"]) - hw.HALL_W / 2.0
    hy0 = float(stop1["cy"]) + 4.0  # 62.5
    hall_pcb_z = 31.5
    _add(parts, box(hx0, hy0, hall_pcb_z, hw.HALL_W, hw.HALL_D, 1.6, pcb_dark), "plinth", "Hall KY-003 Sensor")
    _add(parts, box(float(stop1["cx"]) - 2.0, hy0 - 1.6, hall_pcb_z + 0.2, 4.0, 1.8, 2.4, P.HW_HALL), "plinth", "Hall A3144 Tip")
    _add(parts, box(hx0 + 5.5, hy0 + hw.HALL_D - 2.5, hall_pcb_z - 2.0, 8.0, 2.5, 2.0, gold_col), "plinth", "Hall KY-003 Pins")

    # 7) Front 2.0" ST7789 SPI display PCB (51 x 35 mm, tilted 30 deg inside the front bezel)
    dpose = L.display_pose
    tilt = float(dpose["tilt"])
    cos_t, sin_t = math.cos(tilt), math.sin(tilt)
    pcb_w, pcb_h = float(dpose["module_w"]), 35.0
    dx_off = (float(dpose["w"]) - pcb_w) / 2.0
    dz_off = (float(dpose["h"]) - pcb_h) / 2.0
    # Shift along the tilted bezel plane (y0 + dz_off*sin_t, z0 + dz_off*cos_t), recessed 1.8 mm behind outer face
    bezel_recess = 1.8
    pcb_y = float(dpose["y"]) + dz_off * sin_t - bezel_recess * cos_t
    pcb_z = float(dpose["z"]) + dz_off * cos_t + bezel_recess * sin_t
    _add(parts, panel_mesh(float(dpose["x"]) + dx_off, pcb_y, pcb_z, pcb_w, pcb_h, tilt, 1.6, pcb_blue), "plinth", '2.0" ST7789 Display PCB')
    # Active IPS glass panel slightly in front of PCB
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

    # 8) Portrait 0.96" I2C OLED (27 x 30 mm inside LW) -> moves with buildings group
    lw = L.load_west
    lw_z0 = float(L.plinth["h"]) + float(L.left_terrace["rise"])
    oled_x = float(lw["x"]) + (float(lw["w"]) - hw.OLED_PCB_W) / 2.0
    oled_z = lw_z0 + (float(lw["h"]) - hw.OLED_PCB_H) / 2.0
    _add(parts, box(oled_x, float(lw["y"]) + 1.6, oled_z, hw.OLED_PCB_W, hw.OLED_PCB_T, hw.OLED_PCB_H, pcb_blue), "buildings", '0.96" OLED PCB')
    _add(
        parts,
        box(
            float(lw["x"]) + (float(lw["w"]) - hw.OLED_GLASS_W) / 2.0,
            float(lw["y"]) + 0.3,
            lw_z0 + (float(lw["h"]) - hw.OLED_GLASS_H) / 2.0,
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
        box(float(lw["x"]) + float(lw["w"]) / 2.0 - 5.5, float(lw["y"]) + 1.6 + hw.OLED_PCB_T, oled_z + 1.5, 11.0, 5.5, 3.0, P.HW_IC),
        "buildings",
        '0.96" OLED Header',
    )

    # 9) 4 x 2 mm N35 magnets (2x in bogie at z=36.45..38.45, 2x in car at z=40.3..42.3)
    car = L.car
    cx_c, cy_c = float(car["cx"]), float(car["cy"])
    car_z0 = float(L.plinth["h"]) + L.road_h  # 40.3
    for dx_m in (-3.0, 3.0):
        _add(parts, cyl(cx_c + dx_m, cy_c, 36.45, 2.0, 2.0, magnet_col), "plinth", "Bogie N35 Magnet")
        _add(parts, cyl(cx_c + dx_m, cy_c, car_z0 + 0.05, 2.0, 2.0, magnet_col), "car", "Car N35 Magnet")

    return parts


def _build_led_strips() -> list[dict]:
    """Return exact 3D placement & orientation of all 24 WS2812B 5050 strip segments (16.7 x 10.0 x 1.0 mm)."""
    L, _hw, _drive = load_context()
    specs = _city_building_specs(L)
    support_by_idx = {s["idx"]: s for s in HARNESS_SUPPORTS}

    strips: list[dict] = []

    # Monument LED #22 (deck-mounted under courtyard deck z=39.3)
    m = L.monument
    strips.append({
        "idx": LED_CHAIN_BY_BID["MON"][0],
        "bid": "MON",
        "fwName": "MON",
        "code": "M",
        "x": round(float(m["cx"]), 2),
        "y": round(float(m["cy"]), 2),
        "z": 38.2,  # PCB bottom (top at 39.2 against deck underside z=39.3)
        "along_x": True,
        "rot_deg": 0.0,
        "mount": "deck",
        "zone": "courtyard",
        "group": "deck",
    })

    for b in specs:
        if b.bid not in LED_CHAIN_BY_BID:
            continue
        led = _led_collar_spec(b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot, rot_deg=b.rot_deg)
        if not led:
            continue
        idx, fw_name = LED_CHAIN_BY_BID[b.bid]
        sup = support_by_idx.get(idx)
        zone = "apron" if b.z_base < 25.0 else ("terrace" if b.z_base > 44.0 else ("courtyard" if b.bid in ("T", "N9") else "main"))

        if sup:
            lx, ly = float(sup["cx"]), float(sup["cy"])
            along_x = bool(sup["along_x"])
            if sup["kind"] == "tray":
                lz = 33.5  # z_bot(32.5) + plate_t(1.0)
            elif sup["kind"] == "pedestal":
                lz = 35.1  # z_ped(33.9) + floor(1.2)
            else:
                lz = 10.0  # z_shelf(8.6) + shelf_t(1.4)
            group = "harness"
            mount = sup["kind"]
        else:
            lx, ly = rotate_xy(float(led["lx"]), float(led["ly"]), b.x + b.w / 2.0, b.y + b.d / 2.0, b.rot_deg)
            if (b.z_base - b.z_deck_bot) > 5.0:
                # Recessed terrace LED pocket (ceiling at z_deck_bot + 3.2 = 42.5)
                along_x = bool(led["strip_along_x"]) and (lx + LED_STRIP_L / 2.0 <= 46.5)
                lz = b.z_deck_bot + 3.2 - 1.0  # 41.5
            elif (b.z_base - b.z_deck_bot) < 1.8:
                # Standard deck socket with 1.1 mm under-deck boss (boss_z_bot = z_deck_bot - 1.1 = 38.2)
                along_x = bool(led["strip_along_x"])
                lz = b.z_deck_bot - 1.1 - 1.0  # 37.2
            else:
                along_x = bool(led["strip_along_x"])
                lz = b.z_deck_bot - 1.0
            group = "deck"
            mount = "deck"

        strips.append({
            "idx": idx,
            "bid": b.bid,
            "fwName": fw_name,
            "code": ASSEMBLY_CODES.get(b.bid, fw_name),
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


def _build_3d_wires(topo: dict, strips: list[dict]) -> list[dict]:
    """Lift 2D led_wiring_topology() edges into exact 3D wire polylines (rail, deck, apron tunnel, belt underpass)."""
    strip_by_idx = {s["idx"]: s for s in strips}
    z_rail = 34.4       # Inside open-top harness rail U-channel (floor 33.5..wall top 35.7)
    z_underpass = 10.0  # Plinth floor clearance strictly below GT2 belt (z=26.5..32.5)
    z_tunnel = 6.5      # Front plinth wire tunnels (z=2.0..7.5+)
    z_esp_pad = 10.2    # ESP32 pins-up GPIO 13 / 5V / GND header level

    wires_3d: list[dict] = []
    for edge in topo["edges"]:
        pts2d = edge["points"]
        if len(pts2d) < 2:
            continue
        kind = edge["kind"]
        f_idx = edge["from"]
        t_idx = edge["to"]

        z_start = z_esp_pad if f_idx == -1 else (strip_by_idx[f_idx]["z"] + 0.5)
        z_end = strip_by_idx[t_idx]["z"] + 0.5

        pts3d: list[list[float]] = []

        if kind == "underpass":
            # Drop down to plinth floor (z=10.0) to pass cleanly underneath the GT2 belt, then rise to #20!
            p0 = pts2d[0]
            p_last = pts2d[-1]
            pts3d.append([p0[0], p0[1], round(z_start, 2)])
            pts3d.append([p0[0], p0[1], z_underpass])
            for p in pts2d[1:-1]:
                pts3d.append([p[0], p[1], z_underpass])
            pts3d.append([p_last[0], p_last[1], z_underpass])
            pts3d.append([p_last[0], p_last[1], round(z_end, 2)])

        elif kind == "apron":
            # Ride along South rail (z=34.4), dip down through front plinth tunnel (z=6.5) when crossing y <= 1.0!
            pts3d.append([pts2d[0][0], pts2d[0][1], round(z_start, 2)])
            for i in range(1, len(pts2d) - 1):
                px, py = pts2d[i]
                prev_y = pts2d[i - 1][1]
                next_y = pts2d[i + 1][1]
                # If entering or leaving the apron across y=0, add tunnel dip waypoints
                if (prev_y < 0 and py >= 0) or (prev_y >= 0 and py < 0):
                    pts3d.append([px, 2.0, z_tunnel])
                z_mid = z_tunnel if py < 0 else z_rail
                pts3d.append([px, py, z_mid])
                if (py >= 0 and next_y < 0):
                    pts3d.append([px, 2.0, z_tunnel])
                    pts3d.append([px, -2.5, z_tunnel])
            # Final approach to target
            if pts2d[-1][1] < 0 and pts3d[-1][2] > 18.0:
                pts3d.append([pts2d[-1][0], 2.0, z_tunnel])
                pts3d.append([pts2d[-1][0], -2.5, z_tunnel])
            pts3d.append([pts2d[-1][0], pts2d[-1][1], round(z_end, 2)])

        elif kind == "courtyard":
            # Smooth courtyard hops under the deck between #20, #21, #22, #23
            z_hop = min(z_start, z_end, 36.2)
            pts3d.append([pts2d[0][0], pts2d[0][1], round(z_start, 2)])
            for p in pts2d[1:-1]:
                pts3d.append([p[0], p[1], round(z_hop, 2)])
            pts3d.append([pts2d[-1][0], pts2d[-1][1], round(z_end, 2)])

        else:
            # Standard perimeter rail run: transition smoothly from strip Z -> rail trough (z=34.4) -> target strip Z
            pts3d.append([pts2d[0][0], pts2d[0][1], round(z_start, 2)])
            if f_idx == -1 and len(pts2d) >= 2:
                # Rise from ESP32 header straight up into the nearest perimeter rail
                pts3d.append([pts2d[1][0], pts2d[1][1], z_rail])
                for p in pts2d[2:-1]:
                    pts3d.append([p[0], p[1], z_rail])
            else:
                for p in pts2d[1:-1]:
                    pts3d.append([p[0], p[1], z_rail])
            pts3d.append([pts2d[-1][0], pts2d[-1][1], round(z_end, 2)])

        # Deduplicate near-identical consecutive 3D points
        clean: list[list[float]] = []
        for pt in pts3d:
            if not clean or math.dist(clean[-1], pt) > 0.25:
                clean.append(pt)

        wires_3d.append({
            "from": f_idx,
            "to": t_idx,
            "kind": kind,
            "group": "harness",
            "points": clean,
        })

    return wires_3d


def printable_electronics_overlay() -> dict:
    """Return full non-printable 3D electronics, 24x WS2812B strips & 3D routed wires payload."""
    topo = led_wiring_topology()
    strips = _build_led_strips()
    wires = _build_3d_wires(topo, strips)
    electronics = _build_purchased_electronics()
    return {
        "electronics": electronics,
        "leds": strips,
        "wires": wires,
        "rails": HARNESS_RAILS,
    }
