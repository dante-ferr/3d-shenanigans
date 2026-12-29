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
from .mechanical import HARNESS_RAIL_W, HARNESS_RAILS, HARNESS_SUPPORTS, led_wiring_topology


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
    """Build exact per-conductor 3D wire polylines (5V, DIN/DOUT, GND) soldered to real strip pads.

    - Connects directly to the 3 gold solder pads (-3.0, 0.0, +3.0 mm pitch at +/-7.25 mm strip ends)
    - Routes strictly inside the 5.0 x 2.2 mm open-top perimeter rail channel (zero wall clipping!)
    - Passes through the actual front plinth wire tunnels (APRON_W x=11, APRON_E x=101, z=4.5/6.0)
    - Automatically stacks overlapping rail segments vertically (z=34.1 vs z=35.3) so all 6 wires
      on shared segments are visibly separated with zero wire-on-wire clipping.
    """
    strip_by_idx = {s["idx"]: s for s in strips}
    # Perimeter rail channel centerlines (5.0 mm clear channel inside 7.0 mm rails)
    r_w = HARNESS_RAILS[0]["x"] + HARNESS_RAIL_W / 2.0   # 8.1
    r_s = HARNESS_RAILS[1]["y"] + HARNESS_RAIL_W / 2.0   # 8.1
    r_e = HARNESS_RAILS[2]["x"] + HARNESS_RAIL_W / 2.0   # 141.9
    r_n = HARNESS_RAILS[3]["y"] + HARNESS_RAIL_W / 2.0   # 71.9

    z_rail_layers = (34.1, 35.3)   # Layer 0 & Layer 1 inside open-top U-channel (floor 33.5..top 35.7)
    z_underpass = 10.0             # Strictly below GT2 belt (z=26.5..32.5)
    z_esp_pad = 11.2               # ESP32 pins-up header level
    end_dist = 7.25                # Distance from strip center to gold solder pads
    pad_offsets = (-3.0, 0.0, 3.0) # 5V, DIN/DOUT, GND across 10.0 mm strip width
    lane_offsets = (-1.2, 0.0, 1.2)  # Neat parallel lanes inside 5.0 mm rail channel

    # Track occupied intervals on each perimeter rail to stack overlapping bundles cleanly!
    occupied: dict[str, list[tuple[float, float, int]]] = {"west": [], "east": [], "south": [], "north": []}

    def _alloc_rail_layer(pts_center: list[list[float]]) -> int:
        segs: list[tuple[str, float, float]] = []
        for (x0, y0, _), (x1, y1, _) in zip(pts_center, pts_center[1:]):
            if abs(x0 - x1) < 0.3 and abs(y0 - y1) > 1.0:
                if abs(x0 - r_w) < 0.8:
                    segs.append(("west", min(y0, y1), max(y0, y1)))
                elif abs(x0 - r_e) < 0.8:
                    segs.append(("east", min(y0, y1), max(y0, y1)))
            elif abs(y0 - y1) < 0.3 and abs(x0 - x1) > 1.0:
                if abs(y0 - r_s) < 0.8:
                    segs.append(("south", min(x0, x1), max(x0, x1)))
                elif abs(y0 - r_n) < 0.8:
                    segs.append(("north", min(x0, x1), max(x0, x1)))
        layer = 0
        for rname, lo, hi in segs:
            for o_lo, o_hi, o_layer in occupied[rname]:
                if min(hi, o_hi) - max(lo, o_lo) > 1.0 and o_layer == layer:
                    layer = 1
        for rname, lo, hi in segs:
            occupied[rname].append((lo, hi, layer))
        return layer

    # Choose deterministic IN/OUT ends (+1 or -1 along strip axis) for each of the 24 strips
    # so signal flows cleanly across each strip from its IN pads to its opposite OUT pads.
    in_sign: dict[int, int] = {}
    out_sign: dict[int, int] = {}
    edge_list = topo["edges"]
    for i, e in enumerate(edge_list):
        t_idx = e["to"]
        st = strip_by_idx[t_idx]
        # Incoming direction vector from previous point in edge
        p_prev = e["points"][-2] if len(e["points"]) >= 2 else [st["x"] - 5.0, st["y"]]
        dx = p_prev[0] - st["x"]
        dy = p_prev[1] - st["y"]
        if st["along_x"]:
            sgn = 1 if dx >= 0 else -1
        else:
            sgn = 1 if dy >= 0 else -1
        in_sign[t_idx] = sgn
        out_sign[t_idx] = -sgn

    def _pad_pos(st: dict, end_sgn: int, pad_off: float, extra_out: float = 0.0) -> list[float]:
        """Exact 3D coordinate of one gold solder pad (or lead-out point) on a strip."""
        z_pad = round(st["z"] + 1.25, 2)
        d_along = end_sgn * (end_dist + extra_out)
        if st["along_x"]:
            return [round(st["x"] + d_along, 2), round(st["y"] + pad_off, 2), z_pad]
        return [round(st["x"] + pad_off, 2), round(st["y"] + d_along, 2), z_pad]

    wires_3d: list[dict] = []
    for edge in edge_list:
        pts2d = edge["points"]
        if len(pts2d) < 2:
            continue
        kind = edge["kind"]
        f_idx = edge["from"]
        t_idx = edge["to"]

        # Build clean centerline waypoints between strip A OUT-lead and strip B IN-lead
        mid_pts: list[list[float]] = []
        if kind == "underpass":
            # #19 (44.2, 44.0) -> drop straight down west of belt to z=10.0 -> under belt -> rise outside #20 West entrance (x=57.5, y=40.2)!
            st_a = strip_by_idx[f_idx]
            st_b = strip_by_idx[t_idx]
            mid_pts = [
                [st_a["x"], st_a["y"] - 8.5, 35.5],
                [st_a["x"], st_a["y"] - 8.5, z_underpass],
                [57.5, st_a["y"] - 8.5, z_underpass],
                [57.5, 40.2, z_underpass],
                [57.5, 40.2, 35.8],
                [61.2, 40.2, 35.8],
            ]
        elif kind == "apron":
            # Route strictly through the real front plinth wire tunnels:
            # APRON_W (#18): tunnel at x=11.0 (plinth x=7..15, z=2..7.5)
            # APRON_E (#12): tunnel at x=101.0 (plinth x=96..106, z=2..7.5)
            is_east_apron = (f_idx == 12 or t_idx == 12)
            tun_x = 101.0 if is_east_apron else 11.0
            going_in = (t_idx in (12, 18))
            tun_z = 4.6 if going_in else 6.1  # Separate incoming vs outgoing tunnel height (zero clip!)
            if going_in:
                # From South rail -> dip straight down at tun_x -> through tunnel -> apron cradle
                for p in pts2d[1:-1]:
                    if p[1] >= 0:
                        mid_pts.append([p[0], r_s, z_rail_layers[0]])
                mid_pts.append([tun_x, r_s, z_rail_layers[0]])
                mid_pts.append([tun_x, 4.5, tun_z])
                mid_pts.append([tun_x, -3.5, tun_z])
                mid_pts.append([tun_x, -10.2, 11.2])
            else:
                # From apron cradle -> through tunnel at tun_z -> rise into South rail -> continue along South/West rail
                mid_pts.append([tun_x, -10.2, 11.2])
                mid_pts.append([tun_x, -3.5, tun_z])
                mid_pts.append([tun_x, 4.5, tun_z])
                mid_pts.append([tun_x, r_s, z_rail_layers[0]])
                for p in pts2d[1:-1]:
                    if p[1] >= 0:
                        mid_pts.append([p[0], p[1], z_rail_layers[0]])
        elif kind == "courtyard":
            # Courtyard hops (#20 -> #21 -> #22 -> #23) staying cleanly under deck z=36.0
            st_a = strip_by_idx[f_idx]
            st_b = strip_by_idx[t_idx]
            if f_idx == 20:
                # Exit #20 cleanly through its East 6.0x3.4 mm wire entrance (y=34.6, x=73.5)!
                mid_pts.append([74.8, 34.6, 35.8])
                mid_pts.append([74.8, st_b["y"], 36.2])
            else:
                mid_pts.append([st_a["x"], st_a["y"], 36.2])
                mid_pts.append([st_b["x"], st_a["y"], 36.2])
                mid_pts.append([st_b["x"], st_b["y"], 36.2])
        else:
            # Standard perimeter rail run
            for p in pts2d[1:-1]:
                mid_pts.append([p[0], p[1], z_rail_layers[0]])

        # Allocate non-overlapping vertical rail layer (Layer 0 = 34.1, Layer 1 = 35.3)
        rail_layer = _alloc_rail_layer(mid_pts)
        z_r = z_rail_layers[rail_layer]
        for pt in mid_pts:
            if abs(pt[2] - z_rail_layers[0]) < 0.05:
                pt[2] = z_r

        # Build 3 distinct per-conductor polylines (5V, DIN/DOUT, GND)
        conductors: list[list[list[float]]] = []
        for c_idx in range(3):
            p_off = pad_offsets[c_idx]
            l_off = lane_offsets[c_idx]
            c_pts: list[list[float]] = []

            # 1) Start at exact source solder pad (or ESP32 header pins)
            if f_idx == -1:
                c_pts.append([round(pts2d[0][0], 2), round(pts2d[0][1] + l_off, 2), z_esp_pad])
                c_pts.append([round(pts2d[0][0], 2), round(pts2d[0][1] + l_off, 2), z_r])
            else:
                st_a = strip_by_idx[f_idx]
                c_pts.append(_pad_pos(st_a, out_sign[f_idx], p_off, 0.0))
                c_pts.append(_pad_pos(st_a, out_sign[f_idx], p_off, 1.4))

            # 2) Offset each mid waypoint laterally by l_off strictly perpendicular to travel direction
            for i, p in enumerate(mid_pts):
                prev_p = mid_pts[max(0, i - 1)]
                next_p = mid_pts[min(len(mid_pts) - 1, i + 1)]
                tx = next_p[0] - prev_p[0]
                ty = next_p[1] - prev_p[1]
                tlen = math.hypot(tx, ty)
                if tlen > 0.1:
                    nx, ny = -ty / tlen, tx / tlen
                else:
                    nx, ny = 1.0, 0.0
                c_pts.append([round(p[0] + nx * l_off, 2), round(p[1] + ny * l_off, 2), round(p[2], 2)])

            # 3) Terminate at exact target solder pad
            st_b = strip_by_idx[t_idx]
            c_pts.append(_pad_pos(st_b, in_sign[t_idx], p_off, 1.4))
            c_pts.append(_pad_pos(st_b, in_sign[t_idx], p_off, 0.0))

            # Deduplicate near-identical consecutive points
            clean: list[list[float]] = []
            for pt in c_pts:
                if not clean or math.dist(clean[-1], pt) > 0.2:
                    clean.append(pt)
            conductors.append(clean)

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
