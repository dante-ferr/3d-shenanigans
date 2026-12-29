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
from .system_wires import build_system_wires

# Real 60-LED/m 5050 WS2812B cut strip dimensions (mm)
STRIP_L = 16.7
STRIP_W = 10.0
STRIP_PCB_H = 1.0
STRIP_PAD_PITCH = 3.0
STRIP_PAD_END = STRIP_L / 2.0 - 1.1  # 7.25 mm from center

# Realistic 28 AWG silicone hookup wire gauge & ribbon spacing (mm)
WIRE_RADIUS = 0.32
WIRE_LANE_PITCH = 1.10  # 3 lanes at -1.10, 0.0, +1.10 -> 2.84 mm span inside 5.0 mm channel
RAIL_Z_BOT = 32.5
RAIL_FLOOR_TOP = 33.5
RAIL_WALL_TOP = 35.7
RAIL_CLEAR_Z = 36.15    # Strictly above 35.7 mm U-channel walls (bottom 35.83 > 35.70)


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
    _add(parts, box(ux + 3.0, uy + 2.0, uln_z + 1.6, 10.5, 2.5, 6.0, gold_col), "plinth", "ULN2003 Pins")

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
    car_z0 = float(L.plinth["h"]) + L.road_h
    for dx_m in (-3.0, 3.0):
        _add(parts, cyl(cx_c + dx_m, cy_c, 36.45, 2.0, 2.0, magnet_col), "plinth", "Bogie N35 Magnet")
        _add(parts, cyl(cx_c + dx_m, cy_c, car_z0 + 0.05, 2.0, 2.0, magnet_col), "car", "Car N35 Magnet")

    return parts


def _build_led_strips() -> list[dict]:
    """Return exact 3D placement & orientation of all 24 WS2812B 5050 strip segments (16.7 x 10.0 x 1.0 mm)."""
    L, _hw, _drive = load_context()
    specs = _city_building_specs(L)
    support_by_idx = {s["idx"]: s for s in HARNESS_SUPPORTS}

    # Cavity-safe orientation overrides for perimeter deck strips so none ever poke through
    # outer plinth walls (y=2 / y=78 / x=148) or into the bogie road loop:
    force_along_x: dict[int, bool] = {
        0: True,   # LE (north terrace wall)
        9: False,  # stop-5 (east wall)
        13: True,  # E7 (south wall, clear of bogie & front wall)
        15: True,  # stop-8 (south wall, clear of bogie)
        16: True,  # W8 (south terrace wall, clear of front wall)
    }
    # Slight Z stagger (+1.05 mm into deck recess) where adjacent deck strips sit < 16.7 mm apart in XY
    z_stagger: dict[int, float] = {
        4: 1.05,   # BM beside stop-2 (#3)
        8: 1.05,   # W4 beside stop-4 (#7)
        14: 1.05,  # stop-7 beside E7 (#13)
    }

    strips: list[dict] = []

    m = L.monument
    strips.append({
        "idx": LED_CHAIN_BY_BID["MON"][0],
        "bid": "MON",
        "fwName": "MON",
        "code": "M",
        "x": round(float(m["cx"]), 2),
        "y": round(float(m["cy"]), 2),
        "z": 38.2,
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
                lz = 33.5
            elif sup["kind"] == "pedestal":
                lz = 35.1
            else:
                lz = 10.0
            group = "harness"
            mount = sup["kind"]
        else:
            lx, ly = rotate_xy(float(led["lx"]), float(led["ly"]), b.x + b.w / 2.0, b.y + b.d / 2.0, b.rot_deg)
            if (b.z_base - b.z_deck_bot) > 5.0:
                along_x = force_along_x.get(idx, bool(led["strip_along_x"]) and (lx + LED_STRIP_L / 2.0 <= 46.5))
                lz = b.z_deck_bot + 3.2 - 1.0
            elif (b.z_base - b.z_deck_bot) < 1.8:
                along_x = force_along_x.get(idx, bool(led["strip_along_x"]))
                lz = b.z_deck_bot - 1.1 - 1.0
            else:
                along_x = force_along_x.get(idx, bool(led["strip_along_x"]))
                lz = b.z_deck_bot - 1.0

            lz += z_stagger.get(idx, 0.0)

            half_x = (STRIP_L if along_x else STRIP_W) / 2.0
            half_y = (STRIP_W if along_x else STRIP_L) / 2.0
            if zone != "apron":
                lx = min(max(lx, 2.3 + half_x), 147.7 - half_x)
                ly = min(max(ly, 2.3 + half_y), 77.7 - half_y)
            # Keep #23 (T) strictly clear of the bogie sled's NE corner curve
            if idx == 23:
                lx = min(lx, 110.0)
                ly = min(ly, 49.0)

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


def _strip_end_pads(strip: dict, end_sign: int) -> list[tuple[float, float, float]]:
    """Return exact 3D coordinates of the 3 gold solder pads (5V, DIN/DOUT, GND) at end_sign (+1 or -1)."""
    cx, cy = float(strip["x"]), float(strip["y"])
    # Deck strips face up against the deck (wires solder at underside edge z - 0.12);
    # harness-shelf strips sit face-up on shelves (wires solder on top gold pads z + 1.15).
    pz = float(strip["z"]) - 0.12 if strip["mount"] == "deck" else float(strip["z"]) + STRIP_PCB_H + 0.15
    offsets = (-STRIP_PAD_PITCH, 0.0, STRIP_PAD_PITCH)
    if strip["along_x"]:
        px = cx + end_sign * STRIP_PAD_END
        return [(px, cy + off, pz) for off in offsets]
    py = cy + end_sign * STRIP_PAD_END
    return [(cx + off, py, pz) for off in offsets]


def _ribbon_expand(
    centerline: list[tuple[float, float, float]],
    src_pads: list[tuple[float, float, float]],
    dst_pads: list[tuple[float, float, float]],
    pitch: float = WIRE_LANE_PITCH,
) -> list[list[list[float]]]:
    """Expand an axis-aligned 3D centerline into 3 strictly-parallel mitered conductors (5V, DATA, GND).

    Uses consistent handedness across every 90-degree corner, keeps vertical risers strictly plumb,
    and preserves lane ordering across 180-degree Z-overpass reversals so strands NEVER cross or z-fight.
    """
    n_pts = len(centerline)
    pdx = src_pads[2][0] - src_pads[0][0]
    pdy = src_pads[2][1] - src_pads[0][1]
    plen = math.hypot(pdx, pdy)
    seed_n = (pdx / plen, pdy / plen) if plen > 1e-4 else (0.0, 1.0)

    hand = 1.0
    for i in range(n_pts - 1):
        dx = centerline[i + 1][0] - centerline[i][0]
        dy = centerline[i + 1][1] - centerline[i][1]
        hlen = math.hypot(dx, dy)
        if hlen > 1e-4:
            left_n = (-dy / hlen, dx / hlen)
            hand = 1.0 if (left_n[0] * seed_n[0] + left_n[1] * seed_n[1]) >= 0.0 else -1.0
            break

    raw_normals: list[tuple[float, float] | None] = []
    last_h_n = seed_n
    for i in range(n_pts - 1):
        a, b = centerline[i], centerline[i + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        hlen = math.hypot(dx, dy)
        if hlen > 1e-4:
            cand = (hand * (-dy / hlen), hand * (dx / hlen))
            if cand[0] * last_h_n[0] + cand[1] * last_h_n[1] < -0.9:
                cand = last_h_n
                hand = -hand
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

    # Untwist destination pad attachment if the ribbon turned an odd number of 90-deg corners
    if len(conductors[0]) >= 2 and len(conductors[2]) >= 2:
        d_same = math.dist(conductors[0][-2], dst_pads[0]) + math.dist(conductors[2][-2], dst_pads[2])
        d_flip = math.dist(conductors[0][-2], dst_pads[2]) + math.dist(conductors[2][-2], dst_pads[0])
        if d_flip + 0.5 < d_same:
            conductors[0][-1] = [round(dst_pads[2][0], 2), round(dst_pads[2][1], 2), round(dst_pads[2][2], 2)]
            conductors[2][-1] = [round(dst_pads[0][0], 2), round(dst_pads[0][1], 2), round(dst_pads[0][2], 2)]
    return conductors


def _build_3d_wires(topo: dict, strips: list[dict]) -> list[dict]:
    """Build exact per-conductor 3D wire polylines (5V, DIN/DOUT, GND) soldered to real strip pads.

    - Monotone 1-pass spatial chain: EVERY perimeter rail carries at most 1 bundle (layer 0, 3 wires)
      with ZERO South-rail backtracking at APRON_E (tun_x=101.0) and APRON_W (tun_x=11.0)!
    - Connects directly to the 3 gold solder pads (-3.0, 0.0, +3.0 mm pitch at +/-7.25 mm strip ends)
    - Clears open-top U-channel walls (z=36.15 > 35.7) when entering/exiting rails
    - Routes #19->#20 underpass at z=16.5 mm (above ULN2003 z<=13.6, below GT2 belt z>=26.5 & bogie z>=27.3)
    """
    strip_by_idx = {s["idx"]: s for s in strips}

    # Perimeter rail channel centerlines (5.0 mm clear channel inside 7.0 mm rails)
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

    # Deterministic IN/OUT ends (+1 or -1 along strip axis) flowing monotonically along the 24-LED chain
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
            src_pads = [(27.5 + (k - 1) * WIRE_LANE_PITCH, float(esp["dinY"]), 10.2) for k in range(3)]
            src_ex = (27.5, float(esp["dinY"]), 11.2)
        else:
            src_strip = strip_by_idx[f_idx]
            src_pads = _strip_end_pads(src_strip, out_sign_by_idx[f_idx])
            src_ex = _exit_center(src_strip, out_sign_by_idx[f_idx])

        dst_pads = _strip_end_pads(dst_strip, in_sign_by_idx[t_idx])
        dst_ex = _exit_center(dst_strip, in_sign_by_idx[t_idx])

        rail_layer = 0
        cl: list[tuple[float, float, float]] = []

        if f_idx == -1:
            # ESP32 -> #0 (LE): rise vertically outside north-w rail to RAIL_CLEAR_Z, cross OVER rail wall to #0!
            cl = [
                src_ex,
                (src_ex[0], src_ex[1], RAIL_CLEAR_Z),
                (src_ex[0], dst_ex[1], RAIL_CLEAR_Z),
                (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
                dst_ex,
            ]

        elif kind == "underpass":
            # #19 (stop-10) -> #20 (N9E9): drop west of belt to z=16.5 mm (above ULN2003, below GT2 belt & bogie),
            # rise outside pedestal to #20's enlarged 6.0 x 3.4 mm West entrance (x=59.9, y=40.2)!
            z_under = 16.5
            cl = [
                src_ex,
                (src_ex[0], src_ex[1], z_under),
                (src_ex[0], 40.2, z_under),
                (58.0, 40.2, z_under),
                (58.0, 40.2, 36.6),
                (float(dst_strip["x"]), 40.2, 36.6),
                (float(dst_strip["x"]), float(dst_pads[1][1]), 36.6),
            ]

        elif kind == "apron":
            # Monotone 1-pass apron routing — ZERO South-rail backtracking!
            #   APRON_E tunnel (x=96..106): #11(115.3) -> straight west on South rail to tun_x=101.0 -> down tunnel;
            #                               #12(APRON_E) -> up tunnel at tun_x=101.0 -> west to #13(98.5)!
            #   APRON_W tunnel (x=7..15):   #17(12.7) -> straight to tun_x=11.0 -> down tunnel;
            #                               #18(APRON_W) -> up tunnel at tun_x=11.0 -> West rail (x=8.1) -> #19!
            is_east_apron = (t_idx == 12 or f_idx == 12)
            going_into_apron = (dst_strip["zone"] == "apron")
            tun_x = 101.0 if is_east_apron else 11.0
            # Separate incoming vs outgoing tunnel Z (4.6 vs 6.2) and apron-cavity Y (-2.8 vs -4.4)
            # plus slight X lane offset inside the 10 mm / 8 mm tunnel so vertical risers stay >= 3.0 mm apart!
            #   APRON_E (tun_x=101.0): #11(East) -> tx=102.8 down; #12 -> tx=99.2 up to #13(West)
            #   APRON_W (tun_x=11.0):  #17 West pads(5.46) -> tx=9.2 down; #18 -> tx=12.8 up -> West rail (8.1)!
            if is_east_apron:
                tx = (tun_x + 2.2) if going_into_apron else (tun_x - 0.5)
            else:
                tx = (tun_x - 1.8) if going_into_apron else (tun_x + 1.8)
            tun_z = 4.6 if going_into_apron else 6.2
            y_ap = -2.8 if going_into_apron else -4.4
            z_hop_ap = 36.05 if going_into_apron else 36.70

            if going_into_apron and is_east_apron:
                # #11 (115.31) -> hop over South rail north wall directly at tx=103.2 -> y=13.2 (clear of backing wall!)
                # -> drop to tun_z=4.6 -> south under South rail through APRON_E tunnel -> #12!
                cl = [
                    (tx, float(src_pads[1][1]), z_hop_ap),
                    (tx, 13.2, z_hop_ap),
                    (tx, 13.2, tun_z),
                    (tx, y_ap, tun_z),
                    (dst_ex[0], y_ap, tun_z),
                    (dst_ex[0], dst_ex[1], tun_z),
                    dst_ex,
                ]
            elif not going_into_apron and is_east_apron:
                # #12 (APRON_E) -> north through APRON_E tunnel at tx=100.5, tun_z=6.2 -> under South rail to y=13.2
                # -> rise inside cavity (clear of backing wall & South rail!) to z_hop_ap -> straight to #13!
                cl = [
                    src_ex,
                    (src_ex[0], src_ex[1], tun_z),
                    (src_ex[0], y_ap, tun_z),
                    (tx, y_ap, tun_z),
                    (tx, 13.2, tun_z),
                    (tx, 13.2, z_hop_ap),
                    (tx, float(dst_pads[1][1]), z_hop_ap),
                    (float(dst_pads[1][0]), float(dst_pads[1][1]), z_hop_ap),
                ]
            elif going_into_apron and not is_east_apron:
                # #17 West pads (5.46) -> hop to y=12.8 -> drop to z=10.5 (above ESP32 cradle wall z<=9.2)
                # -> south to y=8.0 -> drop to tun_z=4.6 -> APRON_W tunnel -> rise inside x=3.75..18.25 cavity to #18 pads!
                cl = [
                    (tx, float(src_pads[1][1]), z_hop_ap),
                    (tx, 12.8, z_hop_ap),
                    (tx, 12.8, 10.5),
                    (tx, 8.0, 10.5),
                    (tx, 8.0, tun_z),
                    (tx, y_ap, tun_z),
                    (float(dst_pads[1][0]), y_ap, tun_z),
                    (float(dst_pads[1][0]), y_ap, 11.45),
                    (float(dst_pads[1][0]), float(dst_pads[1][1]), 11.45),
                ]
            else:
                # #18 (APRON_W) -> leave pads north inside cavity (x=18.25 < 20.0 wall!) -> APRON_W tunnel at tx=12.8, tun_z=6.2
                # -> y=8.0 -> rise to z=11.4 (above ESP32 cradle wall) -> north to y=13.6 -> empty West rail (8.1) -> #19!
                rail_layer, z_rw = alloc_rail_layer("west", 14.5, dst_ex[1])
                cl = [
                    (float(src_pads[1][0]), float(src_pads[1][1]), 11.45),
                    (float(src_pads[1][0]), y_ap, 11.45),
                    (float(src_pads[1][0]), y_ap, tun_z),
                    (tx, y_ap, tun_z),
                    (tx, 8.0, tun_z),
                    (tx, 8.0, 11.4),
                    (tx, 13.6, 11.4),
                    (tx, 13.6, z_hop_ap),
                    (r_w, 13.6, z_hop_ap),
                    (r_w, 13.6, z_rw),
                    (r_w, dst_ex[1], z_rw),
                    (r_w, dst_ex[1], z_hop_ap),
                    (dst_ex[0], dst_ex[1], z_hop_ap),
                    dst_ex,
                ]

        elif kind == "courtyard":
            z_cy = 36.1
            if f_idx == 20:
                # #20 South pads (66.7, 32.95, z=36.25) -> #21 West pads (66.0, 31.0, z=37.08): direct 2 mm solder bridge
                cl = []
            elif (f_idx, t_idx) == (21, 22):
                cl = [
                    (82.5, float(src_pads[1][1]), 36.55),
                    (82.5, float(dst_pads[1][1]), 36.55),
                    (84.8, float(dst_pads[1][1]), 36.55),
                ]
            else:
                cl = [
                    src_ex,
                    (src_ex[0], src_ex[1], z_cy),
                    (dst_ex[0], src_ex[1], z_cy),
                    (dst_ex[0], dst_ex[1], z_cy),
                    dst_ex,
                ]

        elif (f_idx, t_idx) in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (7, 8), (8, 9), (9, 10), (13, 14), (14, 15)):
            if (f_idx, t_idx) == (1, 2):
                cl = [
                    (76.8, float(src_pads[1][1]), 36.6),
                    (76.8, float(dst_pads[1][1]), 34.95),
                    (78.6, float(dst_pads[1][1]), 34.95),
                ]
            elif (f_idx, t_idx) == (2, 3):
                cl = [
                    (96.8, float(src_pads[1][1]), 34.95),
                    (96.8, float(src_pads[1][1]), 36.05),
                    (82.8, float(src_pads[1][1]), 36.05),
                    (82.8, float(dst_pads[1][1]), 36.05),
                    (82.8, float(dst_pads[1][1]), 36.85),
                ]
            elif (f_idx, t_idx) == (9, 10):
                cl = [
                    (float(src_pads[1][0]), float(src_pads[1][1]), 36.5),
                    (float(dst_pads[1][0]), float(dst_pads[1][1]), 35.15),
                ]
            elif (f_idx, t_idx) in ((4, 5), (5, 6), (8, 9), (14, 15)):
                cl = [
                    (float(src_pads[1][0]), float(src_pads[1][1]), 36.55),
                    (float(dst_pads[1][0]), float(dst_pads[1][1]), 36.55),
                ]
            else:
                # Direct neighbor bridges (#3->#4, #7->#8, #13->#14)
                z_br = 36.75 if (f_idx, t_idx) != (13, 14) else 35.95
                cl = [
                    (float(src_pads[1][0]), float(src_pads[1][1]), z_br),
                    (float(dst_pads[1][0]), float(dst_pads[1][1]), z_br),
                ]

        else:
            # Standard perimeter rail run
            pts2d = edge["points"]
            rail_pts = pts2d[1:-1] if len(pts2d) >= 3 else pts2d
            x_mid = sum(p[0] for p in rail_pts) / len(rail_pts)
            y_mid = sum(p[1] for p in rail_pts) / len(rail_pts)
            d_rails = {
                "north": abs(y_mid - r_n),
                "east": abs(x_mid - r_e),
                "south": abs(y_mid - r_s),
                "west": abs(x_mid - r_w),
            }
            main_rail = min(d_rails, key=lambda rn: d_rails[rn])
            if main_rail in ("north", "south"):
                rail_layer, z_r = alloc_rail_layer(main_rail, src_ex[0], dst_ex[0])
            else:
                rail_layer, z_r = alloc_rail_layer(main_rail, src_ex[1], dst_ex[1])

            if f_idx == 6 and t_idx == 7:
                # Keep NE corner exit strictly inside East plinth cavity (x <= 146.5, clear of x=148..150 wall!)
                cl = [
                    (r_e, r_n, RAIL_CLEAR_Z),
                    (r_e, r_n, z_r),
                    (r_e, dst_ex[1], z_r),
                    (r_e, dst_ex[1], RAIL_CLEAR_Z),
                    (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z),
                    dst_ex,
                ]
            elif f_idx == 10 and t_idx == 11:
                cl = [
                    (float(src_pads[1][0]), 10.2, 34.95),
                    (float(src_pads[1][0]), r_s, 34.95),
                    (float(src_pads[1][0]), r_s, z_r),
                    (dst_ex[0], r_s, z_r),
                    (dst_ex[0], r_s, RAIL_CLEAR_Z),
                    dst_ex,
                ]
            elif main_rail in ("north", "south"):
                ry = r_n if main_rail == "north" else r_s
                cl = [src_ex]
                if abs(src_ex[1] - ry) >= 1.6:
                    cl.extend([(src_ex[0], src_ex[1], RAIL_CLEAR_Z), (src_ex[0], ry, RAIL_CLEAR_Z)])
                cl.extend([(src_ex[0], ry, z_r), (dst_ex[0], ry, z_r)])
                if abs(dst_ex[1] - ry) >= 1.6:
                    cl.extend([(dst_ex[0], ry, RAIL_CLEAR_Z), (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z)])
                cl.append(dst_ex)
            else:
                rx = r_e if main_rail == "east" else r_w
                cl = [src_ex]
                if abs(src_ex[0] - rx) >= 1.6:
                    cl.extend([(src_ex[0], src_ex[1], RAIL_CLEAR_Z), (rx, src_ex[1], RAIL_CLEAR_Z)])
                cl.extend([(rx, src_ex[1], z_r), (rx, dst_ex[1], z_r)])
                if abs(dst_ex[0] - rx) >= 1.6:
                    cl.extend([(rx, dst_ex[1], RAIL_CLEAR_Z), (dst_ex[0], dst_ex[1], RAIL_CLEAR_Z)])
                cl.append(dst_ex)

        if not cl:
            # Direct short pad-to-pad solder bridge (untwisted)
            conductors = [
                [
                    [round(src_pads[k][0], 2), round(src_pads[k][1], 2), round(src_pads[k][2], 2)],
                    [round(dst_pads[k][0], 2), round(dst_pads[k][1], 2), round(dst_pads[k][2], 2)],
                ]
                for k in range(3)
            ]
        else:
            # Align first/last centerline segment with src_pads / dst_pads for untwisted fan-out
            if f_idx != -1 and len(cl) >= 2:
                if not (abs(cl[0][0] - src_pads[1][0]) < 0.05 and abs(cl[0][1] - src_pads[1][1]) < 0.05):
                    cl = [(float(src_pads[1][0]), float(src_pads[1][1]), cl[0][2])] + cl
            if len(cl) >= 2:
                if not (abs(cl[-1][0] - dst_pads[1][0]) < 0.05 and abs(cl[-1][1] - dst_pads[1][1]) < 0.05):
                    cl = cl + [(float(dst_pads[1][0]), float(dst_pads[1][1]), cl[-1][2])]

            conductors = _ribbon_expand(cl, src_pads, dst_pads)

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
        "system_wires": build_system_wires(),
        "rails": HARNESS_RAILS,
    }
