"""Modular keyed city deck (city_deck.stl) and plug-in building blocks (bldg_*.stl).

Features:
- city_deck.stl: snap-on road/sidewalk/ramp deck (0.25 mm plinth clearance everywhere),
  exact 1.0 mm cycle road deck, 24 LED holes, 1.2 mm deep recessed keyed sockets with
  engraved assembly codes (1-10, LW, M, T, C, W1, W2, E1-E3, A1-A4), Art-Deco 'SYS-TOWN'
  plaque, and chunky printable street/plaza props (parked mini-cars, benches, planters,
  hedges, bollards, civic steps, cafe kiosk, balustrades). Street markings stay
  flat paint on the smooth printed road.
- 20 modular bldg_*.stl blocks in assembled world coordinates, each with a flat solid
  keyed 1.0 mm base plate, centered LED aperture, matching underside engraved assembly
  code (readable when flipped!), hollow light shafts, internal light-baffle walls, and
  zero-collision OLED drop-in housing on LW.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .common import (
    fmt,
    load_context,
    scad_box,
    scad_cone,
    scad_cyl,
    scad_poly2d,
    scad_polyhedron,
    scad_prism_from_2d,
    scad_rounded_rect_2d,
)
from .palette import (
    BENCH_WOOD,
    BOLLARD_STONE,
    BUILDING_COLORS,
    HEDGE_GREEN,
    KIOSK_AWNING,
    KIOSK_WALL,
    MONUMENT_ROOF,
    MONUMENT_STONE,
    PARKED_CAR_1,
    PARKED_CAR_2,
    PARKING_ASPHALT,
    PLANTER_STONE,
    PLINTH_CHARCOAL,
    R_SLATE,
    ROAD_ASPHALT,
    SIDEWALK_STONE,
    SYS_TOWN_BRASS,
    W_WARM_STONE,
    scad_color,
)
from .plinth import _trace_2d_segments


@dataclass
class BuildingSpec:
    bid: str
    x: float
    y: float
    w: float
    d: float
    h: float
    z_base: float
    z_deck_bot: float
    roof: str            # gable_x, gable_y, hip, mansard, stepped, tower, lw
    window_style: str    # rect, arch, paired
    is_stop: bool = False
    has_awning_side: str | None = None
    chimney: bool = False
    rot_deg: float = 0.0


# 20 modular plug-in blocks (every block sits on one flat base Z plane -> zero supports!)
BUILDING_GROUPS: dict[str, list[str]] = {
    "bldg_load_pair": ["LW", "LE"],
    "bldg_monument": ["MON"],
    "bldg_stop1_b1": ["stop-1"],
    "bldg_stop2_w2": ["stop-2", "W2"],
    "bldg_stop3": ["stop-3"],
    "bldg_stop4_w4": ["stop-4", "W4"],
    "bldg_stop5_s5": ["stop-5", "S5"],
    "bldg_stop6": ["stop-6"],
    "bldg_stop7_e7": ["stop-7", "E7"],
    "bldg_stop8": ["stop-8"],
    "bldg_stop9": ["stop-9"],
    "bldg_stop10": ["stop-10"],
    "bldg_tower": ["T"],
    "bldg_court_n9e9": ["N9", "E9"],
    "bldg_fillers_west": ["B", "W8"],
    "bldg_fillers_east": ["BM", "BR", "RF"],
    "bldg_apron_w": ["P1", "P2", "P3"],
    "bldg_apron_mid": ["P4", "P5"],
    "bldg_apron_p7p8": ["P7", "P8"],
    "bldg_apron_f4": ["F4"],
}

# Short intuitive assembly codes carved BOTH inside each building underside & its city_deck socket floor!
ASSEMBLY_CODES: dict[str, str] = {
    "LE": "LW",
    "MON": "M",
    "stop-1": "1",
    "stop-2": "2",
    "stop-3": "3",
    "stop-4": "4",
    "stop-5": "5",
    "stop-6": "6",
    "stop-7": "7",
    "stop-8": "8",
    "stop-9": "9",
    "stop-10": "10",
    "T": "T",
    "N9": "C",
    "B": "W1",
    "W8": "W2",
    "BM": "E1",
    "BR": "E2",
    "RF": "E3",
    "P1": "A1",
    "P3": "A1",
    "P4": "A2",
    "P5": "A5",
    "P8": "A3",
    "F4": "A4",
}

# Exact 22-LED WS2812B 1-pass spatial daisy-chain order matching firmware/diorama/diorama.ino LED_NAMES[22]!
# Sweeps once clockwise around the perimeter (max 1 three-wire bundle per rail!) then 1 underpass into courtyard.
# Shared-light pairs: B1W2 tray lights Stop 2 + W2; stop-4 lights Stop 4 + W4; stop-7 lights Stop 7 + E7.
# E1 (BM) is unlit. East apron is split into APRON_E2 (P7+P8) -> APRON_E1 (P4+P5) along the E->W sweep.
# Maps building bid -> (chain_index, fw_name)
LED_CHAIN_BY_BID: dict[str, tuple[int, str]] = {
    "LW": (0, "LW"),
    "LE": (1, "LE"),
    "stop-1": (2, "1"),
    "W2": (3, "B1W2"),
    "stop-3": (4, "3"),
    "BR": (5, "BR"),
    "stop-4": (6, "4"),
    "stop-5": (7, "5"),
    "S5": (8, "S5RF"),
    "stop-6": (9, "6"),
    "P8": (10, "APRON_E2"),
    "P4": (11, "APRON_E1"),
    "stop-7": (12, "7"),
    "stop-8": (13, "8"),
    "W8": (14, "W8"),
    "B": (15, "B"),
    "P1": (16, "APRON_W"),
    "stop-10": (17, "10"),
    "N9": (18, "N9E9"),
    "stop-9": (19, "9"),
    "MON": (20, "MON"),
    "T": (21, "T"),
}

# Shared-light internal wall passages: list of (x0, y0, z0, x1, y1, z1) boxes cut across every touching
# multi-building cluster (except archways; LW<->LE opens strictly behind the OLED PCB slot at y>=61.0!)
# so light shares cleanly between neighbors. Also re-cut in cad/blender/sculpt_buildings.py!
SHARED_LIGHT_PASSAGES: dict[str, list[tuple[float, float, float, float, float, float]]] = {
    "bldg_load_pair": [(28.50, 61.00, 46.75, 34.00, 73.00, 53.40)],   # 12.00 x 6.65 mm (LW <-> LE behind OLED)
    "bldg_stop2_w2": [(82.0, 67.50, 40.75, 86.0, 71.50, 51.20)],      # 4.00 x 10.45 mm (stop-2 <-> W2)
    "bldg_stop4_w4": [(139.0, 45.50, 40.75, 143.2, 50.50, 48.25)],    # 5.00 x 7.50 mm (stop-4 <-> W4)
    "bldg_stop5_s5": [(141.50, 22.0, 40.75, 146.50, 26.0, 48.20)],    # 5.00 x 7.45 mm (stop-5 <-> S5)
    "bldg_stop7_e7": [(93.0, 6.45, 40.75, 97.2, 12.55, 44.00)],       # 6.10 x 3.25 mm (stop-7 <-> E7)
    "bldg_court_n9e9": [(68.0, 44.00, 40.75, 72.0, 46.00, 47.20)],    # 2.00 x 6.45 mm (N9 <-> E9)
    "bldg_apron_w": [
        (11.0, -8.50, 16.75, 15.0, -1.50, 21.30),                     # 7.00 x 4.55 mm (P1 <-> P2)
        (5.50, -13.0, 16.75, 11.50, -9.0, 23.10),                     # 6.00 x 6.35 mm (P1 <-> P3)
    ],
    "bldg_apron_p7p8": [(120.6, -15.00, 16.75, 124.6, -13.00, 21.10)],  # 2.00 x 4.35 mm (P7 <-> P8)
}

# Exact world-space 16.7 x 10.0 x 1.0 mm WS2812B strip placement for all 16 deck-mounted LEDs:
# bid -> (cx, cy, z_bot, along_x). Used BOTH to carve underside pockets/rails in city_deck_main.stl
# and to verify 0.000 mm^3 collision against city_deck_main, city_deck_apron, plinth_base, and led_harness.
DECK_STRIP_PLACEMENTS: dict[str, tuple[float, float, float, bool]] = {
    # 5 left-terrace underside pockets (cut z=38.90..42.65 -> strip seats cleanly at z=41.50..42.50!)
    "LW": (19.0, 70.5, 41.50, True),
    "LE": (38.4, 70.5, 41.50, True),
    "W8": (38.4, 8.0, 41.50, True),
    "B": (13.2, 8.0, 41.50, True),
    "stop-10": (38.4, 44.0, 41.50, True),
    # 11 main-deck & courtyard underside mounts (strictly below z=38.20 bosses -> z=37.15..38.15, clear of all skirts!)
    "stop-1": (67.8, 72.5, 37.15, True),
    "stop-3": (120.0, 70.0, 37.15, True),
    "BR": (137.5, 70.9, 37.15, True),
    "stop-4": (140.8, 55.6, 37.15, False),
    "stop-5": (140.8, 38.4, 37.15, False),
    "stop-6": (114.8, 10.7, 37.15, True),
    "stop-7": (91.25, 10.7, 37.15, True),
    "stop-8": (70.0, 10.7, 37.15, True),
    "stop-9": (78.8, 31.5, 37.15, False),
    "MON": (94.0, 39.0, 37.15, True),
    "T": (112.0, 49.2, 37.15, True),
}

# WS2812B 5050 LED strip segment mount dimensions (60 LEDs/m: 10.0 x 16.7 mm cut PCB, 5.0 x 5.0 mm chip)
LED_BORE_R = 2.60       # Legacy fallback radius for narrow buildings
LED_STRIP_W = 10.5      # 10.0 mm strip width + 0.5 mm alignment margin
LED_STRIP_L = 17.5      # 16.7 mm cut segment length + 0.8 mm alignment margin
LED_CHIP_HOLE = 5.8     # 5.8 x 5.8 mm square uplight aperture for 5.0 x 5.0 mm 5050 LED chip
LED_OD_FULL_R = 3.80
LED_OD_SLIM_R = 3.40
LED_COLLAR_CLR = 0.25

# Socket & keyed peg geometry constants (0.25 mm radial clearance!)
SOCKET_DEPTH = 1.20
PEG_HEIGHT = 1.00
SOCKET_CLR = 0.25


def rotate_xy(px: float, py: float, cx: float, cy: float, rot_deg: float) -> tuple[float, float]:
    """Rotate (px, py) CCW about (cx, cy) by rot_deg degrees."""
    if abs(rot_deg) < 1e-12:
        return px, py
    ang = math.radians(rot_deg)
    dx, dy = px - cx, py - cy
    c, s = math.cos(ang), math.sin(ang)
    return cx + dx * c - dy * s, cy + dx * s + dy * c


def rotated_aabb(
    x: float, y: float, w: float, d: float, rot_deg: float,
) -> tuple[float, float, float, float]:
    """Axis-aligned XY bounds of a footprint after CCW rotation about its center."""
    cx, cy = x + w / 2.0, y + d / 2.0
    corners = ((x, y), (x + w, y), (x + w, y + d), (x, y + d))
    pts = [rotate_xy(px, py, cx, cy, rot_deg) for px, py in corners]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def scad_rotate_xy(expr: str, cx: float, cy: float, rot_deg: float) -> str:
    """Wrap OpenSCAD geometry in a CCW XY rotation about (cx, cy)."""
    if abs(rot_deg) < 1e-12:
        return expr
    return (
        f"translate([{fmt(cx)}, {fmt(cy)}, 0]) rotate([0, 0, {fmt(rot_deg)}]) "
        f"translate([{fmt(-cx)}, {fmt(-cy)}, 0]) {{ {expr} }}"
    )


def _socket_params(w: float, d: float) -> tuple[float, float]:
    """Return (socket_inset, peg_inset) from outer footprint edge."""
    if min(w, d) < 6.5:
        return 0.45, 0.70
    return 0.55, 0.80


def _snap_dimple_geometry(
    x: float, y: float, w: float, d: float, z_base: float, *, is_socket: bool,
    inset_override: float | None = None,
) -> list[str]:
    """Option A side-dimple snap: 45-degree beveled nubs on two opposite peg walls + matching deck socket dimples.

    Zero supports (45-deg slopes) and mathematically 0.000 mm^3 overlap when seated!
    """
    s_ins, p_ins = _socket_params(w, d)
    ins = inset_override if inset_override is not None else (s_ins if is_socket else p_ins)
    x0, y0 = x + ins, y + ins
    bw, bd = w - 2.0 * ins, d - 2.0 * ins
    z_mid = z_base - 0.55
    small = min(w, d) < 9.0

    # Nub protrudes 0.34 mm (0.30 mm on tiny buildings) from peg wall (0.05..0.09 mm past the 0.25 mm socket wall);
    # matching socket dimple is cut 0.42 mm deep from socket wall so seated interference is 0.000 mm^3!
    depth = 0.42 if is_socket else (0.30 if small else 0.34)
    half_h = 0.34 if is_socket else 0.28
    # Embed 0.15 mm back into the host wall for watertight manifold union/cut
    embed = 0.15

    def _wedge_y(cx_w: float, y_face: float, sign_out: float, length: float) -> str:
        # Diamond-beveled horizontal prism along X, protruding along sign_out * Y
        pts_yz = [
            (y_face - sign_out * embed, z_mid - half_h),
            (y_face, z_mid - half_h),
            (y_face + sign_out * depth, z_mid),
            (y_face, z_mid + half_h),
            (y_face - sign_out * embed, z_mid + half_h),
        ]
        xa, xb = cx_w - length / 2.0, cx_w + length / 2.0
        verts = [[xa, py, pz] for py, pz in pts_yz] + [[xb, py, pz] for py, pz in pts_yz]
        faces = [
            [0, 4, 3, 2, 1],
            [5, 6, 7, 8, 9],
            [0, 1, 6, 5],
            [1, 2, 7, 6],
            [2, 3, 8, 7],
            [3, 4, 9, 8],
            [4, 0, 5, 9],
        ]
        return scad_polyhedron(verts, faces)

    def _wedge_x(x_face: float, cy_w: float, sign_out: float, length: float) -> str:
        pts_xz = [
            (x_face - sign_out * embed, z_mid - half_h),
            (x_face, z_mid - half_h),
            (x_face + sign_out * depth, z_mid),
            (x_face, z_mid + half_h),
            (x_face - sign_out * embed, z_mid + half_h),
        ]
        ya, yb = cy_w - length / 2.0, cy_w + length / 2.0
        verts = [[px, ya, pz] for px, pz in pts_xz] + [[px, yb, pz] for px, pz in pts_xz]
        faces = [
            [0, 1, 2, 3, 4],
            [5, 9, 8, 7, 6],
            [0, 5, 6, 1],
            [1, 6, 7, 2],
            [2, 7, 8, 3],
            [3, 8, 9, 4],
            [4, 9, 5, 0],
        ]
        return scad_polyhedron(verts, faces)

    if w >= d:
        span = bw
        nub_len = max(1.6, min(3.4, span * 0.32)) + (0.50 if is_socket else 0.0)
        cx_w = x0 + bw / 2.0
        return [
            _wedge_y(cx_w, y0, -1.0, nub_len),
            _wedge_y(cx_w, y0 + bd, 1.0, nub_len),
        ]
    span = bd
    nub_len = max(1.6, min(3.4, span * 0.32)) + (0.50 if is_socket else 0.0)
    cy_w = y0 + bd / 2.0
    return [
        _wedge_x(x0, cy_w, -1.0, nub_len),
        _wedge_x(x0 + bw, cy_w, 1.0, nub_len),
    ]


# ---------------------------------------------------------------------------
# Crisp 0.4 mm-Nozzle Vector Glyph Engine for Assembly Codes (Zero Font Deps!)
# ---------------------------------------------------------------------------

def _assembly_code_2d(code: str, cx: float, cy: float, char_h: float = 2.8, stroke: float = 0.62) -> str:
    """Emit centered 2D OpenSCAD strokes for short assembly codes (0-9, A, C, E, L, M, T, W)."""
    char_w = char_h * 0.64
    gap = stroke * 0.85

    def seg(ax: float, ay: float, bx: float, by: float) -> str:
        r = stroke / 2.0
        return (
            f"hull() {{ "
            f"translate([{fmt(ax)}, {fmt(ay)}]) circle(r={fmt(r)}, $fn=10); "
            f"translate([{fmt(bx)}, {fmt(by)}]) circle(r={fmt(r)}, $fn=10); "
            f"}}"
        )

    # Normalized stroke segments in [0..1] x [0..1]
    glyphs: dict[str, list[tuple[float, float, float, float]]] = {
        "0": [(0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0)],
        "1": [(0.2, 0.82, 0.55, 1), (0.55, 1, 0.55, 0), (0.15, 0, 0.95, 0)],
        "2": [(0, 0.85, 0.2, 1), (0.2, 1, 0.85, 1), (0.85, 1, 1, 0.8), (1, 0.8, 0, 0), (0, 0, 1, 0)],
        "3": [(0, 1, 1, 1), (1, 1, 1, 0), (1, 0, 0, 0), (0.2, 0.5, 1, 0.5)],
        "4": [(0, 1, 0, 0.45), (0, 0.45, 1, 0.45), (0.8, 1, 0.8, 0)],
        "5": [(1, 1, 0, 1), (0, 1, 0, 0.52), (0, 0.52, 1, 0.52), (1, 0.52, 1, 0), (1, 0, 0, 0)],
        "6": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 1, 0.5), (1, 0.5, 0, 0.5)],
        "7": [(0, 1, 1, 1), (1, 1, 0.35, 0)],
        "8": [(0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0), (0, 0.5, 1, 0.5)],
        "9": [(0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0.5), (0, 0.5, 1, 0.5)],
        "A": [(0, 0, 0.5, 1), (0.5, 1, 1, 0), (0.2, 0.35, 0.8, 0.35)],
        "C": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)],
        "E": [(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0.5, 0.8, 0.5)],
        "L": [(0, 1, 0, 0), (0, 0, 1, 0)],
        "M": [(0, 0, 0, 1), (0, 1, 0.5, 0.38), (0.5, 0.38, 1, 1), (1, 1, 1, 0)],
        "T": [(0, 1, 1, 1), (0.5, 1, 0.5, 0)],
        "W": [(0, 1, 0.22, 0), (0.22, 0, 0.5, 0.58), (0.5, 0.58, 0.78, 0), (0.78, 0, 1, 1)],
    }

    n = len(code)
    total_w = n * char_w + max(0, n - 1) * gap
    x0 = cx - total_w / 2.0
    y0 = cy - char_h / 2.0
    parts: list[str] = []
    for idx, ch in enumerate(code):
        ox = x0 + idx * (char_w + gap)
        for ax, ay, bx, by in glyphs.get(ch, []):
            parts.append(seg(ox + ax * char_w, y0 + ay * char_h, ox + bx * char_w, y0 + by * char_h))
    return "union() { " + " ".join(parts) + " }"


def _led_collar_spec(
    bid: str, x: float, y: float, w: float, d: float, z_base: float, z_deck_bot: float,
    rot_deg: float = 0.0,
) -> dict | None:
    """Compute exact 5050 WS2812B LED aperture & placement for one of the 24 LED zones (guaranteed clear of label)."""
    if bid not in LED_CHAIN_BY_BID:
        return None
    led_idx, _fw_name = LED_CHAIN_BY_BID[bid]
    code = ASSEMBLY_CODES.get(bid)
    _s_ins, p_ins = _socket_params(w, d)
    px0, py0 = x + p_ins, y + p_ins
    px1, py1 = x + w - p_ins, y + d - p_ins
    pw, pd = px1 - px0, py1 - py0
    cx, cy = x + w / 2.0, y + d / 2.0
    m = min(w, d)

    # Size the square 5050 LED uplight aperture so there is always clean room beside it for the engraved assembly code
    if bid == "MON":
        chip_sz = LED_CHIP_HOLE
    elif code:
        if min(pw, pd) >= 10.5:
            chip_sz = 5.4
        elif max(pw, pd) >= 9.0:
            chip_sz = min(5.0, min(pw, pd) - 1.2)
        elif min(pw, pd) >= 5.2:
            chip_sz = 2.8 if len(code) == 1 else 2.4
        else:
            chip_sz = 1.9  # compact 6x6 mm BM (E1) still lets 5050 LED shine cleanly beside the code!
    else:
        chip_sz = LED_CHIP_HOLE if m >= 9.0 else max(3.4, min(4.8, m - 2.6))

    # Position the LED aperture directly over the actual 5050 emitter in DECK_STRIP_PLACEMENTS
    # (clamped safely inside the peg with room for the engraved assembly code).
    margin = 0.45
    if bid == "MON":
        lx, ly = cx, cy
    elif bid in DECK_STRIP_PLACEMENTS:
        sx_w, sy_w, _sz_w, _ax_w = DECK_STRIP_PLACEMENTS[bid]
        # Transform world strip center into unrotated local peg coordinates for rotated buildings
        lx_t, ly_t = rotate_xy(sx_w, sy_w, cx, cy, -rot_deg) if abs(rot_deg) > 1e-12 else (sx_w, sy_w)
        # Keep the hole inside the peg with >= 0.35 mm wall margin
        m_peg = 0.35 if min(pw, pd) < 6.5 else 0.45
        lx = min(max(lx_t, px0 + chip_sz / 2.0 + m_peg), px1 - chip_sz / 2.0 - m_peg)
        ly = min(max(ly_t, py0 + chip_sz / 2.0 + m_peg), py1 - chip_sz / 2.0 - m_peg)
    elif bid == "stop-2":
        lx, ly = cx, min(py1 - chip_sz / 2.0 - margin, 75.8 - chip_sz / 2.0 - 0.5)
    elif code:
        if pw >= pd and pw >= 7.0:
            # Wide building: push LED hole east, label goes west!
            lx = px1 - chip_sz / 2.0 - margin
            ly = cy
        else:
            # Deep or ultra-compact (6x6) building: push LED hole north, label goes south!
            lx = cx
            ly = py1 - chip_sz / 2.0 - 0.30
    else:
        lx, ly = cx, cy

    # Keep LED hole strictly inside plinth/apron wall margins.
    # Rotated buildings keep the hole in the unrotated local peg; rails clamp in world later.
    if abs(rot_deg) < 1e-12:
        if z_base > 25.0:
            lx = min(max(lx, 4.5 + chip_sz / 2.0), 145.5 - chip_sz / 2.0)
            ly = min(max(ly, 4.5 + chip_sz / 2.0), 75.5 - chip_sz / 2.0)
        else:
            lx = min(max(lx, 4.5 + chip_sz / 2.0), 131.0 - chip_sz / 2.0)
            ly = min(max(ly, -17.5 + chip_sz / 2.0), -3.5 - chip_sz / 2.0)

    strip_along_x = (w >= d)
    return {
        "idx": led_idx,
        "lx": lx,
        "ly": ly,
        "bore_r": chip_sz / 2.0,
        "chip_sz": chip_sz,
        "strip_along_x": strip_along_x,
        "od_r": LED_OD_FULL_R,
        "z_top": z_base - SOCKET_DEPTH,
        "has_upward_collar": False,
    }


def _annex_light_hole(bid: str, x: float, y: float, w: float, d: float, code: str | None) -> tuple[float, float, float] | None:
    """Return (hx, hy, hr) for a non-LED building's passive light hole, offset cleanly from any assembly code."""
    _s_ins, p_ins = _socket_params(w, d)
    px0, py0 = x + p_ins, y + p_ins
    px1, py1 = x + w - p_ins, y + d - p_ins
    pw, pd = px1 - px0, py1 - py0
    lr = min(1.8 if code else 2.2, min(pw, pd) / 2.0 - 0.65)
    if code and min(pw, pd) < 5.0:
        lr = 0.95  # compact 7x6 RF: clean 1.9 mm passive vent at north edge leaves room for 'E3' on south!
    if lr < 0.90:
        return None
    if not code:
        return (x + w / 2.0, y + d / 2.0, lr)
    if pw >= pd and pw >= 7.0:
        return (px1 - lr - 0.45, y + d / 2.0, lr)
    return (x + w / 2.0, py1 - lr - 0.30, lr)


def _led_and_label_layout(
    bid: str, x: float, y: float, w: float, d: float, z_base: float, z_deck_bot: float, code: str | None,
    rot_deg: float = 0.0,
) -> tuple[dict | None, tuple[float, float, float] | None]:
    """Compute guaranteed non-overlapping LED hole spec and (lbl_cx, lbl_cy, char_h) assembly code inside a socket."""
    led = _led_collar_spec(bid, x, y, w, d, z_base, z_deck_bot, rot_deg=rot_deg)
    cx, cy = x + w / 2.0, y + d / 2.0
    if not code:
        return led, None

    if bid == "MON":
        return led, (cx, cy - 5.2, 3.0)

    _s_ins, p_ins = _socket_params(w, d)
    px0, py0 = x + p_ins, y + p_ins
    px1, py1 = x + w - p_ins, y + d - p_ins

    # Determine the light hole bounding box to place the label cleanly in the largest free region beside it
    if led is not None:
        cs = led["chip_sz"]
        hx0, hy0, hx1, hy1 = led["lx"] - cs / 2.0, led["ly"] - cs / 2.0, led["lx"] + cs / 2.0, led["ly"] + cs / 2.0
    else:
        ah = _annex_light_hole(bid, x, y, w, d, code)
        if ah is None:
            ch = min(2.4, min(px1 - px0, py1 - py0) * 0.45)
            return None, (cx, cy, ch)
        hx, hy, hr = ah
        hx0, hy0, hx1, hy1 = hx - hr, hy - hr, hx + hr, hy + hr

    # Candidate free strips inside peg [px0..px1, py0..py1] keeping >= 0.45 mm from hole & >= 0.20 mm from peg walls
    wall_m = 0.25 if min(px1 - px0, py1 - py0) < 5.5 else 0.30
    hole_m = 0.48
    stroke = 0.46 if min(px1 - px0, py1 - py0) < 4.9 else 0.62
    n = len(code)
    gap = stroke * 0.85

    candidates = [
        (px0 + wall_m, py0 + wall_m, hx0 - hole_m, py1 - wall_m),  # West of hole
        (hx1 + hole_m, py0 + wall_m, px1 - wall_m, py1 - wall_m),  # East of hole
        (px0 + wall_m, py0 + wall_m, px1 - wall_m, hy0 - hole_m),  # South of hole
        (px0 + wall_m, hy1 + hole_m, px1 - wall_m, py1 - wall_m),  # North of hole
    ]
    best: tuple[float, float, float] | None = None
    best_h = 0.0
    for rx0, ry0, rx1, ry1 in candidates:
        aw, ah = rx1 - rx0, ry1 - ry0
        if aw <= stroke + 0.35 or ah <= stroke + 0.35:
            continue
        # Max char_h that fits both aw (n * 0.64 * ch + (n-1)*gap + stroke <= aw) and ah (ch + stroke <= ah)
        max_h_w = (aw - stroke - max(0, n - 1) * gap) / (n * 0.64)
        max_h_h = ah - stroke
        ch = min(2.35, max_h_w, max_h_h)
        if ch > best_h:
            best_h = ch
            best = ((rx0 + rx1) / 2.0, (ry0 + ry1) / 2.0, round(ch, 2))

    if best is not None and best_h >= 0.85:
        return led, best
    return led, (cx, py0 + 1.2, 1.1)


def _faces_touching(b: BuildingSpec, all_b: list[BuildingSpec]) -> dict[str, float]:
    touch: dict[str, float] = {"S": 0.0, "N": 0.0, "W": 0.0, "E": 0.0}
    eps = 0.65
    for o in all_b:
        if o.bid == b.bid:
            continue
        top_rel = (o.z_base + o.h) - b.z_base
        if top_rel <= 0.5:
            continue
        x_ov = min(b.x + b.w, o.x + o.w) - max(b.x, o.x)
        y_ov = min(b.y + b.d, o.y + o.d) - max(b.y, o.y)
        if x_ov > 1.0:
            if abs((o.y + o.d) - b.y) <= eps:
                touch["S"] = max(touch["S"], top_rel)
            if abs(o.y - (b.y + b.d)) <= eps:
                touch["N"] = max(touch["N"], top_rel)
        if y_ov > 1.0:
            if abs((o.x + o.w) - b.x) <= eps:
                touch["W"] = max(touch["W"], top_rel)
            if abs(o.x - (b.x + b.w)) <= eps:
                touch["E"] = max(touch["E"], top_rel)
    # Retaining/plinth wall-facing faces that must stay 100% solid (no windows, doors, sills, hoods, or dentils):
    #   P1 North (y=0 plinth wall), P2 North (y=0 plinth wall) & East (x=20 ST7789 display cheek),
    #   P8 North (y=-8.65 filled ramp pocket wall, z=40.7) & East (x=133.6 east high terrace wall, z=40.7).
    solid_wall_faces: dict[str, tuple[str, ...]] = {
        "P1": ("N",),
        "P2": ("N", "E"),
        "P8": ("N", "E"),
    }
    for face in solid_wall_faces.get(b.bid, ()):
        touch[face] = max(touch[face], b.h)
    return touch


def _roof_prism(x: float, y: float, w: float, d: float, z0: float, rh: float, style: str) -> str:
    solids: list[str] = []
    eave_h = min(0.75, rh * 0.25)
    solids.append(scad_box(x, y, z0, w, d, eave_h))
    zr = z0 + eave_h
    h_top = max(rh - eave_h, 0.8)

    if style == "gable_x":
        verts = [
            [x, y, zr], [x + w, y, zr], [x + w, y + d, zr], [x, y + d, zr],
            [x, y + d / 2.0, zr + h_top], [x + w, y + d / 2.0, zr + h_top],
        ]
        faces = [[0, 3, 2, 1], [0, 1, 5, 4], [2, 3, 4, 5], [0, 4, 3], [1, 2, 5]]
        solids.append(scad_polyhedron(verts, faces))
        solids.append(scad_box(x + 0.2, y + d / 2.0 - 0.35, zr + h_top - 0.45, w - 0.4, 0.7, 0.45))

    elif style == "gable_y":
        verts = [
            [x, y, zr], [x + w, y, zr], [x + w, y + d, zr], [x, y + d, zr],
            [x + w / 2.0, y, zr + h_top], [x + w / 2.0, y + d, zr + h_top],
        ]
        faces = [[0, 3, 2, 1], [0, 4, 5, 3], [1, 2, 5, 4], [0, 1, 4], [2, 3, 5]]
        solids.append(scad_polyhedron(verts, faces))
        solids.append(scad_box(x + w / 2.0 - 0.35, y + 0.2, zr + h_top - 0.45, 0.7, d - 0.4, 0.45))

    elif style in ("hip", "tower"):
        ins_x = min(w * 0.34, h_top * 0.95) if style == "hip" else min(w * 0.42, h_top * 0.85)
        ins_y = min(d * 0.34, h_top * 0.95) if style == "hip" else min(d * 0.42, h_top * 0.85)
        verts = [
            [x, y, zr], [x + w, y, zr], [x + w, y + d, zr], [x, y + d, zr],
            [x + ins_x, y + ins_y, zr + h_top], [x + w - ins_x, y + ins_y, zr + h_top],
            [x + w - ins_x, y + d - ins_y, zr + h_top], [x + ins_x, y + d - ins_y, zr + h_top],
        ]
        faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
        solids.append(scad_polyhedron(verts, faces))
        if style == "tower":
            solids.append(scad_box(x + ins_x - 0.2, y + ins_y - 0.2, zr + h_top - 0.6, w - 2 * ins_x + 0.4, d - 2 * ins_y + 0.4, 0.6))

    elif style in ("mansard", "lw"):
        ins = min(w * 0.16, d * 0.16, 2.2)
        h_lower = h_top * 0.76
        verts = [
            [x, y, zr], [x + w, y, zr], [x + w, y + d, zr], [x, y + d, zr],
            [x + ins, y + ins, zr + h_lower], [x + w - ins, y + ins, zr + h_lower],
            [x + w - ins, y + d - ins, zr + h_lower], [x + ins, y + d - ins, zr + h_lower],
        ]
        faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
        solids.append(scad_polyhedron(verts, faces))
        solids.append(scad_box(x + ins - 0.2, y + ins - 0.2, zr + h_lower - 0.2, w - 2 * ins + 0.4, d - 2 * ins + 0.4, 0.55))
        ins2 = ins + min(w * 0.08, d * 0.08, 1.0)
        verts2 = [
            [x + ins, y + ins, zr + h_lower + 0.2], [x + w - ins, y + ins, zr + h_lower + 0.2],
            [x + w - ins, y + d - ins, zr + h_lower + 0.2], [x + ins, y + d - ins, zr + h_lower + 0.2],
            [x + ins2, y + ins2, zr + h_top], [x + w - ins2, y + ins2, zr + h_top],
            [x + w - ins2, y + d - ins2, zr + h_top], [x + ins2, y + d - ins2, zr + h_top],
        ]
        solids.append(scad_polyhedron(verts2, faces))

        n_dorm = 3 if w >= 15.0 else (2 if w >= 9.5 else 1)
        dorm_w = min(2.4, (w - 2.4) / max(n_dorm, 1) * 0.55)
        dorm_h = min(h_lower * 0.72, 2.5)
        if dorm_w >= 1.2 and dorm_h >= 1.2:
            for k in range(n_dorm):
                cx = x + w * (k + 0.5) / n_dorm
                solids.append(scad_box(cx - dorm_w / 2.0, y + 0.15, zr + 0.2, dorm_w, ins + 0.8, dorm_h))
                solids.append(scad_box(cx - dorm_w / 2.0 - 0.15, y + 0.05, zr + 0.2 + dorm_h - 0.35, dorm_w + 0.3, ins + 0.9, 0.45))
                solids.append(scad_box(cx - dorm_w / 2.0, y + d - ins - 0.95, zr + 0.2, dorm_w, ins + 0.8, dorm_h))
            if d >= 16.0:
                n_sd = 3 if d >= 22.0 else 2
                for k in range(n_sd):
                    cy = y + d * (k + 0.5) / n_sd
                    solids.append(scad_box(x + 0.15, cy - dorm_w / 2.0, zr + 0.2, ins + 0.8, dorm_w, dorm_h))
                    solids.append(scad_box(x + w - ins - 0.95, cy - dorm_w / 2.0, zr + 0.2, ins + 0.8, dorm_w, dorm_h))

    elif style == "stepped":
        parapet_h = min(h_top * 0.70, 1.8)
        solids.append(scad_box(x, y, zr, w, d, parapet_h))
        attic_w = w * 0.52
        solids.append(scad_box(x + (w - attic_w) / 2.0, y, zr + parapet_h - 0.1, attic_w, 1.3, h_top - parapet_h + 0.1))
        solids.append(scad_box(x + (w - attic_w) / 2.0, y + d - 1.3, zr + parapet_h - 0.1, attic_w, 1.3, h_top - parapet_h + 0.1))
        ins = 1.1
        if w > 3.5 and d > 3.5:
            solids.append(scad_box(x + ins, y + ins, zr + parapet_h - 0.2, w - 2 * ins, d - 2 * ins, h_top - parapet_h))

    return "union() {\n" + "\n".join(f"  {s}" for s in solids) + "\n}"


def _window_aperture(
    face: str, bx: float, by: float, bw: float, bd: float,
    u_center: float, z_bot: float, win_w: float, win_h: float, depth: float, arched: bool,
) -> str:
    if arched:
        arch_r = win_w / 2.0
        rect_h = max(win_h - arch_r, 0.5)
        shape_2d = (
            f"union() {{ translate([-{fmt(win_w / 2.0)}, 0]) square([{fmt(win_w)}, {fmt(rect_h)}]); "
            f"translate([0, {fmt(rect_h)}]) circle(r={fmt(arch_r)}, $fn=16); }}"
        )
    else:
        shape_2d = f"translate([-{fmt(win_w / 2.0)}, 0]) square([{fmt(win_w)}, {fmt(win_h)}]);"

    if face == "S":
        return f"translate([{fmt(bx + u_center)}, {fmt(by + depth)}, {fmt(z_bot)}]) rotate([90, 0, 0]) linear_extrude(height={fmt(depth + 0.6)}) {shape_2d}"
    if face == "N":
        return f"translate([{fmt(bx + u_center)}, {fmt(by + bd + 0.6)}, {fmt(z_bot)}]) rotate([90, 0, 0]) linear_extrude(height={fmt(depth + 0.6)}) {shape_2d}"
    if face == "W":
        return f"translate([{fmt(bx - 0.6)}, {fmt(by + u_center)}, {fmt(z_bot)}]) rotate([90, 0, 90]) linear_extrude(height={fmt(depth + 0.6)}) {shape_2d}"
    return f"translate([{fmt(bx + bw - depth)}, {fmt(by + u_center)}, {fmt(z_bot)}]) rotate([90, 0, 90]) linear_extrude(height={fmt(depth + 0.6)}) {shape_2d}"


def _window_sill_and_lintel(
    face: str, bx: float, by: float, bw: float, bd: float,
    u_center: float, z_bot: float, win_w: float, win_h: float, inset: float,
) -> list[str]:
    out: list[str] = []
    sw, sh, proj = win_w + 0.7, 0.55, inset
    if proj < 0.25:
        return out
    if face == "S":
        out.append(scad_box(bx + u_center - sw / 2.0, by, z_bot - sh, sw, proj + 0.3, sh))
        out.append(scad_box(bx + u_center - sw / 2.0, by, z_bot + win_h, sw, proj + 0.3, 0.45))
    elif face == "N":
        out.append(scad_box(bx + u_center - sw / 2.0, by + bd - proj - 0.3, z_bot - sh, sw, proj + 0.3, sh))
        out.append(scad_box(bx + u_center - sw / 2.0, by + bd - proj - 0.3, z_bot + win_h, sw, proj + 0.3, 0.45))
    elif face == "W":
        out.append(scad_box(bx, by + u_center - sw / 2.0, z_bot - sh, proj + 0.3, sw, sh))
        out.append(scad_box(bx, by + u_center - sw / 2.0, z_bot + win_h, proj + 0.3, sw, 0.45))
    elif face == "E":
        out.append(scad_box(bx + bw - proj - 0.3, by + u_center - sw / 2.0, z_bot - sh, proj + 0.3, sw, sh))
        out.append(scad_box(bx + bw - proj - 0.3, by + u_center - sw / 2.0, z_bot + win_h, proj + 0.3, sw, 0.45))
    return out


def _build_keyed_peg_base(
    bid: str, x: float, y: float, w: float, d: float, z_base: float, z_deck_bot: float,
    code: str | None, *, add_key_tab: bool = True, rot_deg: float = 0.0,
) -> tuple[str, list[str]]:
    """Flat solid 1.0 mm keyed base plate with upward-collar clearance bore & mirrored underside assembly code."""
    _s_ins, p_ins = _socket_params(w, d)
    px0, py0 = x + p_ins, y + p_ins
    pw, pd = w - 2 * p_ins, d - 2 * p_ins
    peg_parts = [scad_box(px0, py0, z_base - PEG_HEIGHT, pw, pd, PEG_HEIGHT + 0.1)]
    if add_key_tab and min(w, d) >= 7.5:
        peg_parts.append(scad_box(px0 - 0.35, py0 + 1.0, z_base - PEG_HEIGHT, 0.55, 1.8, PEG_HEIGHT + 0.1))
    peg_parts.extend(_snap_dimple_geometry(x, y, w, d, z_base, is_socket=False))
    peg_solid = "union() {\n" + "\n".join(f"  {p}" for p in peg_parts) + "\n}"

    led, lbl_spec = _led_and_label_layout(bid, x, y, w, d, z_base, z_deck_bot, code, rot_deg=rot_deg)
    peg_cuts: list[str] = []
    if led:
        if led["has_upward_collar"]:
            # Clean 0.25 mm radial clearance bore through bottom plate & lower cavity for the upward LED collar!
            clr_r = led["od_r"] + LED_COLLAR_CLR
            clr_h = (led["z_top"] + 0.35) - (z_base - PEG_HEIGHT - 0.4)
            peg_cuts.append(scad_cyl(led["lx"], led["ly"], z_base - PEG_HEIGHT - 0.4, clr_r, clr_h, fn=28))
        else:
            # Narrow building: light pass-through hole over the flush 5.2 mm deck bore
            light_r = min(led["bore_r"], min(w, d) / 2.0 - 1.35)
            if light_r >= 1.1:
                peg_cuts.append(scad_cyl(led["lx"], led["ly"], z_base - PEG_HEIGHT - 0.4, light_r, PEG_HEIGHT + 1.2, fn=24))
    else:
        # Secondary annex/apron building without its own dedicated LED (offset cleanly from assembly code!)
        ah = _annex_light_hole(bid, x, y, w, d, code)
        if ah is not None:
            peg_cuts.append(scad_cyl(ah[0], ah[1], z_base - PEG_HEIGHT - 0.4, ah[2], PEG_HEIGHT + 1.2, fn=20))

    if lbl_spec and code:
        tcx, tcy, ch = lbl_spec
        st_w = 0.46 if ch < 1.30 else 0.62
        g2d = _assembly_code_2d(code, 0.0, 0.0, char_h=ch, stroke=st_w)
        peg_cuts.append(
            f"translate([{fmt(tcx)}, {fmt(tcy)}, {fmt(z_base - PEG_HEIGHT - 0.05)}]) "
            f"mirror([1, 0, 0]) linear_extrude(height=0.50) {g2d}"
        )
    return peg_solid, peg_cuts


def _under_deck_cavity_scad(z_bot: float, z_h: float = 2.2) -> str:
    """Clear under-deck cavity used to clamp rotated bosses after rotation."""
    z0 = z_bot - 0.25
    return (
        "difference() {\n"
        "  union() {\n"
        f"    {scad_box(4.2, 4.2, z0, 141.6, 71.6, z_h)}\n"
        f"    {scad_box(51.0, 75.8, z0, 28.0, 1.9, z_h)}\n"
        "  }\n"
        "  union() {\n"
        f"    {scad_box(82.0, 4.2, z0 - 0.05, 26.0, 1.6, z_h + 0.1)}\n"
        f"    {scad_box(4.2, 68.0, z0 - 0.05, 26.8, 9.7, z_h + 0.1)}\n"
        "  }\n"
        "}"
    )


def _axis_aligned_strip_mounts(
    bid: str, led: dict, lx: float, ly: float, z_base: float, z_deck_bot: float, boss: str, boss_z_bot: float,
) -> tuple[str, list[str]]:
    """Keep 5050 strip rails / terrace pocket axis-aligned around the exact DECK_STRIP_PLACEMENTS center."""
    extra_cuts: list[str] = []
    placement = DECK_STRIP_PLACEMENTS.get(bid)
    if placement is not None:
        sx, sy, _sz, along_x = placement
    else:
        sx, sy, along_x = lx, ly, bool(led["strip_along_x"])

    sw_st = LED_STRIP_L if along_x else LED_STRIP_W
    sd_st = LED_STRIP_W if along_x else LED_STRIP_L
    if (z_base - z_deck_bot) > 5.0:
        # Full-size 17.5 x 10.5 mm underside terrace pocket (z=38.90..42.65) so real 16.7 x 10.0 x 1.0 mm
        # WS2812B strips seat at z=41.50..42.50 with 0.000 mm^3 interference and >= 1.25 mm clear of 10-LE stairs!
        tx0 = sx - sw_st / 2.0
        ty0 = sy - sd_st / 2.0
        extra_cuts.append(scad_box(tx0, ty0, z_deck_bot - 0.4, sw_st, sd_st, 3.75))
        return boss, extra_cuts

    def _strip_rails(z_bot_r: float) -> list[str]:
        if along_x:
            rx0, rx1 = max(sx - sw_st / 2.0, 4.5), min(sx + sw_st / 2.0, 145.5)
            return [
                scad_box(rx0, sy - sd_st / 2.0, z_bot_r - 0.08, max(rx1 - rx0, 1.0), 0.70, 0.48),
                scad_box(rx0, sy + sd_st / 2.0 - 0.70, z_bot_r - 0.08, max(rx1 - rx0, 1.0), 0.70, 0.48),
            ]
        ry0 = max(sy - sd_st / 2.0, 4.5 if z_base > 25.0 else -18.5)
        ry1 = min(sy + sd_st / 2.0, 75.5 if z_base > 25.0 else -2.5)
        return [
            scad_box(sx - sw_st / 2.0, ry0, z_bot_r - 0.08, 0.70, max(ry1 - ry0, 1.0), 0.48),
            scad_box(sx + sw_st / 2.0 - 0.70, ry0, z_bot_r - 0.08, 0.70, max(ry1 - ry0, 1.0), 0.48),
        ]

    if boss:
        boss = f"difference() {{\n  {boss}\n  union() {{ {' '.join(_strip_rails(boss_z_bot))} }}\n}}"
    elif (z_base - SOCKET_DEPTH) - z_deck_bot >= 0.70:
        extra_cuts.extend(_strip_rails(z_deck_bot))
    return boss, extra_cuts


def _build_deck_socket(
    bid: str, x: float, y: float, w: float, d: float, z_base: float, z_deck_bot: float,
    code: str | None, *, add_key_tab: bool = True, reinforce_under: bool = True, rot_deg: float = 0.0,
) -> tuple[str, str, str]:
    """Return (under_deck_boss, upward_led_collar, socket_and_underside_cuts) for city_deck.stl."""
    s_ins, _p_ins = _socket_params(w, d)
    sx0, sy0 = x + s_ins, y + s_ins
    sw, sd = w - 2 * s_ins, d - 2 * s_ins
    led, lbl_spec = _led_and_label_layout(bid, x, y, w, d, z_base, z_deck_bot, code, rot_deg=rot_deg)
    rotated = abs(rot_deg) > 1e-12
    cx, cy = x + w / 2.0, y + d / 2.0

    # Under-deck thickening collar clamped STRICTLY inside clear plinth interior (ZERO plinth_base overlap!)
    # Note: boss_z_bot = 38.2 mm clears Hall KY-003 (top 35.6 mm) & its bracket (top 36.6 mm) by >= 1.6 mm!
    boss = ""
    boss_z_bot = z_deck_bot
    if reinforce_under and (z_base - z_deck_bot) < 1.8:
        if y < 0.0 and z_base > 25.0:
            # East high apron terrace (F4): clamp strictly inside east apron hollow cavity (x=135.8..147.8, y=-17.8..-2.2)
            bx0 = max(x + 0.2, 135.8)
            by0 = max(y + 0.2, -17.8)
            bx1 = min(x + w - 0.2, 147.8)
            by1 = min(y + d - 0.2, -2.2)
        elif rotated:
            # Build the unrotated inset boss; cavity clamp happens AFTER rotation.
            bx0, by0 = x + 0.2, y + 0.2
            bx1, by1 = x + w - 0.2, y + d - 0.2
        else:
            bx0 = max(x + 0.2, 4.2)
            by0 = max(y + 0.2, 4.2)
            bx1 = min(x + w - 0.2, 145.8)
            by1 = min(y + d - 0.2, 75.8)
            if bx0 < 31.0 and by1 > 68.0:
                by1 = min(by1, 68.0)
            if bid == "stop-1":
                by1 = min(y + d - 0.2, 77.7)
        if bx1 - bx0 >= 2.0 and by1 - by0 >= 2.0:
            boss_z_bot = z_deck_bot - 1.1
            raw_boss = scad_box(bx0, by0, boss_z_bot, bx1 - bx0, by1 - by0, 1.25)
            boss = scad_color(PLINTH_CHARCOAL, raw_boss)

    # Recessed 1.2 mm socket floor + asymmetric SW keying notch + Option A side-dimple snap recesses
    cuts: list[str] = [scad_box(sx0, sy0, z_base - SOCKET_DEPTH, sw, sd, SOCKET_DEPTH + 0.4)]
    if add_key_tab and min(w, d) >= 7.5:
        cuts.append(scad_box(sx0 - 0.35, sy0 + 0.75, z_base - SOCKET_DEPTH, 0.65, 2.30, SOCKET_DEPTH + 0.4))
    cuts.extend(_snap_dimple_geometry(x, y, w, d, z_base, is_socket=True))

    # Flat 5050 WS2812B strip-segment mount (60 LEDs/m: 10.0 x 16.7 mm PCB, 5.0 x 5.0 mm LED chip)
    upward_collar = ""
    world_mounts: list[str] = []
    if led:
        lx, ly, cs = led["lx"], led["ly"], led["chip_sz"]
        # Clean square 5050 LED uplight aperture from underside of city_deck straight up into building!
        cuts.append(scad_box(lx - cs / 2.0, ly - cs / 2.0, boss_z_bot - 0.5, cs, cs, (z_base - boss_z_bot) + 1.0))
        if not rotated and bid in DECK_STRIP_PLACEMENTS:
            sx_w, sy_w, _sz_w, _ax_w = DECK_STRIP_PLACEMENTS[bid]
            if math.hypot(sx_w - lx, sy_w - ly) > 1.0 and z_base > 25.0:
                # Hidden under-deck light funnel (leaves >= 0.90 mm solid sidewalk above) bridging offset 5050 chip to hole
                fx0 = max(min(lx - cs / 2.0, sx_w - 2.6), 4.5)
                fy0 = max(min(ly - cs / 2.0, sy_w - 2.6), 4.5)
                fx1 = min(max(lx + cs / 2.0, sx_w + 2.6), 145.5)
                fy1 = min(max(ly + cs / 2.0, sy_w + 2.6), 75.5)
                fz_top = z_base - 0.90
                if fx1 > fx0 + 1.0 and fy1 > fy0 + 1.0 and fz_top > boss_z_bot + 0.5:
                    cuts.append(scad_box(fx0, fy0, boss_z_bot - 0.5, fx1 - fx0, fy1 - fy0, (fz_top - boss_z_bot) + 0.5))
        if not rotated:
            boss, rail_cuts = _axis_aligned_strip_mounts(bid, led, lx, ly, z_base, z_deck_bot, boss, boss_z_bot)
            cuts.extend(rail_cuts)

        # Carve daisy-chain LED index (0..23) on the UNDERSIDE of city_deck.stl right beside the 5.2 mm hole!
        # Mirrored in X so it reads cleanly right-side-up when viewing city_deck.stl from underneath!
        idx_str = str(led["idx"])
        # Place cleanly off any socket top label, counterbore, or boss step edge (zero through-punch!)
        if bid == "stop-1":
            idx_x, idx_y = lx + 5.2, ly          # Squarely on Stop 1's thickened boss, east of bore!
        elif bid in ("stop-6", "stop-7", "stop-8"):
            idx_x, idx_y = lx + 4.8, ly          # Squarely on flat thickened boss east of bore (clear of west code)!
        elif bid == "E7":
            idx_x, idx_y = lx, ly + 5.2          # Cleanly north of E7 boss on flat main deck underside!
        elif bid == "T":
            idx_x, idx_y = lx + 5.2, ly          # Cleanly east of Tower boss (avoids y=45.2 grazing edge!)
        elif bid in ("B", "W8"):
            idx_x, idx_y = lx, ly + 5.4          # Cleanly north of Ø 7.0 mm terrace counterbore!
        elif bid in ("LE", "stop-10"):
            idx_x, idx_y = lx, ly - 5.2          # Cleanly south of Ø 7.0 mm terrace counterbore!
        elif bid == "stop-4":
            idx_x, idx_y = lx - 0.6, ly - 4.8    # Centered cleanly on Stop 4 boss away from east plinth wall!
        elif bid == "P4":
            idx_x, idx_y = lx, ly + 4.8          # Cleanly north of bore on flat apron underside (away from y=-20)!
        elif z_base < 25.0 and ly - 4.6 < -18.0:
            idx_x, idx_y = lx, ly + 4.6
        else:
            idx_x, idx_y = lx, ly - 4.6
        if z_base > 25.0 and not rotated:
            idx_x = min(max(idx_x, 5.5), 144.5)
            idx_y = min(max(idx_y, 5.5), 74.5)
        idx_2d = _assembly_code_2d(idx_str, 0.0, 0.0, char_h=2.5, stroke=0.62)
        if boss:
            boss = (
                f"difference() {{\n  {boss}\n"
                f"  translate([{fmt(idx_x)}, {fmt(idx_y)}, {fmt(boss_z_bot - 0.05)}]) "
                f"mirror([1, 0, 0]) linear_extrude(height=0.45) {idx_2d}\n}}"
            )
        elif (z_base - SOCKET_DEPTH) - z_deck_bot >= 0.70:
            cuts.append(
                f"translate([{fmt(idx_x)}, {fmt(idx_y)}, {fmt(z_deck_bot - 0.05)}]) "
                f"mirror([1, 0, 0]) linear_extrude(height=0.45) {idx_2d}"
            )
    else:
        # Annex/apron building without its own dedicated LED: offset cleanly from assembly code!
        ah = _annex_light_hole(bid, x, y, w, d, code)
        if ah is not None:
            cuts.append(scad_cyl(ah[0], ah[1], boss_z_bot - 0.5, ah[2], (z_base - boss_z_bot) + 1.0, fn=20))

    # Engraved assembly code on the TOP of the recessed socket floor (0.30 mm on thin apron deck, 0.45 mm on main/terrace)!
    if lbl_spec and code:
        tcx, tcy, ch = lbl_spec
        if bid == "stop-4":
            tcx = min(tcx, 144.2)  # Keep '4' strictly inside solid bossed region (x <= 145.8) -> zero through-punch!
        elif bid == "stop-8":
            tcy = max(tcy, 5.4)    # Keep '8' strictly inside solid bossed region (y >= 4.2) -> zero through-punch!
        st_w = 0.46 if ch < 1.30 else 0.62
        g2d = _assembly_code_2d(code, tcx, tcy, char_h=ch, stroke=st_w)
        c_depth = 0.30 if z_base < 25.0 else 0.45
        cuts.append(f"translate([0, 0, {fmt(z_base - SOCKET_DEPTH - c_depth)}]) linear_extrude(height={fmt(c_depth + 0.10)}) {g2d}")

    if rotated:
        if boss:
            boss = scad_rotate_xy(boss, cx, cy, rot_deg)
            if z_base > 25.0 and not (y < 0.0):
                boss = (
                    f"intersection() {{\n  {boss}\n  {_under_deck_cavity_scad(boss_z_bot)}\n}}"
                )
        cuts = [scad_rotate_xy(c, cx, cy, rot_deg) for c in cuts]
        if led:
            wlx, wly = rotate_xy(led["lx"], led["ly"], cx, cy, rot_deg)
            boss, world_mounts = _axis_aligned_strip_mounts(
                bid, led, wlx, wly, z_base, z_deck_bot, boss, boss_z_bot,
            )
            cuts.extend(world_mounts)

    cut_scad = scad_color(PLINTH_CHARCOAL, "union() {\n" + "\n".join(f"  {c}" for c in cuts) + "\n}")
    return boss, upward_collar, cut_scad


def _build_standard_building_block(
    b: BuildingSpec,
    touch: dict[str, float],
    *,
    arch_pocket: str = "",
    arch_exclusions: list[tuple[str, float, float, float, float]] | None = None,
) -> str:
    """Build one modular ornamented hollow building with flat keyed base, LED hole & underside code."""
    solids: list[str] = []
    cuts: list[str] = []

    if b.roof == "mansard":
        roof_h = min(max(b.h * 0.20, 3.0), 5.6)
    elif b.roof == "tower":
        roof_h = min(max(b.h * 0.14, 3.4), 4.2)
    elif b.roof == "stepped":
        roof_h = min(max(b.h * 0.12, 2.4), 3.6)
    elif b.roof in ("gable_x", "gable_y"):
        span = b.d if b.roof == "gable_x" else b.w
        roof_h = min(max(span * 0.32, 2.4), b.h * 0.38, 4.4)
    else:
        roof_h = min(max(min(b.w, b.d) * 0.30, 2.4), b.h * 0.36, 4.2)

    body_h = b.h - roof_h
    inset = 0.40

    ix0 = b.x + (0.0 if touch["W"] > 1.0 else inset)
    ix1 = b.x + b.w - (0.0 if touch["E"] > 1.0 else inset)
    iy0 = b.y + (0.0 if touch["S"] > 1.0 else inset)
    iy1 = b.y + b.d - (0.0 if touch["N"] > 1.0 else inset)

    # 1) Main body & ground plinth skirt — strictly capped at z_base + body_h (zero roof-color wall bleed!)
    solids.append(scad_box(ix0, iy0, b.z_base, ix1 - ix0, iy1 - iy0, body_h))
    solids.append(scad_box(b.x, b.y, b.z_base, b.w, b.d, 1.35))

    # Flat keyed 1.0 mm bottom plate with upward-collar clearance bore & mirrored underside assembly code
    code = ASSEMBLY_CODES.get(b.bid)
    peg_solid, peg_cuts = _build_keyed_peg_base(
        b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot, code,
        add_key_tab=(touch["W"] <= 1.0), rot_deg=b.rot_deg,
    )
    solids.append(peg_solid)
    cuts.extend(peg_cuts)

    # 2) Corner pilasters (strictly capped at body_h!)
    pil = min(1.15, b.w * 0.16, b.d * 0.16)
    for cx_p in (b.x, b.x + b.w - pil):
        for cy_p in (b.y, b.y + b.d - pil):
            solids.append(scad_box(cx_p, cy_p, b.z_base, pil, pil, body_h))

    # 3) Horizontal string courses
    floor_pitch = 4.6 if body_h >= 12.0 else 4.2
    n_floors = max(1, int((body_h - 1.4) // floor_pitch))
    actual_pitch = (body_h - 1.6) / n_floors
    for fl in range(1, n_floors):
        if fl == 1 or b.roof == "tower" or (fl % 2 == 1 and n_floors >= 4):
            zc = b.z_base + 1.1 + fl * actual_pitch - 0.55
            solids.append(scad_box(b.x, b.y, zc, b.w, b.d, 0.55))

    # 4) Roof + optional chimney
    wall_col, roof_col = BUILDING_COLORS.get(b.bid, (W_WARM_STONE, R_SLATE))
    roof_parts = [_roof_prism(b.x, b.y, b.w, b.d, b.z_base + body_h, roof_h, b.roof)]
    if b.chimney and b.roof in ("gable_x", "gable_y", "hip") and b.w >= 7.0 and b.d >= 6.5:
        ch_w = 1.5
        ch_x = b.x + b.w * 0.25 - ch_w / 2.0
        ch_y = b.y + b.d * 0.72 - ch_w / 2.0
        roof_parts.append(scad_box(ch_x, ch_y, b.z_base + body_h + 0.3, ch_w, ch_w, max(roof_h - 0.4, 1.2)))

    # 5) Hollow interior light shaft (starts at z_base + 0.1 so the flat keyed bottom plate & code stay solid!)
    wall_t = 1.45 if min(b.w, b.d) >= 7.0 else 1.25
    hx0, hx1 = b.x + wall_t, b.x + b.w - wall_t
    hy0, hy1 = b.y + wall_t, b.y + b.d - wall_t
    if hx1 - hx0 >= 2.2 and hy1 - hy0 >= 2.2:
        hollow_top = b.z_base + body_h - 0.8
        if hollow_top > b.z_base + 1.0:
            cuts.append(scad_box(hx0, hy0, b.z_base + 0.05, hx1 - hx0, hy1 - hy0, hollow_top - (b.z_base + 0.05)))

    # 6) Open lit windows + sills/lintels + recessed ground doorway
    for face in ("S", "N", "W", "E"):
        span = b.w if face in ("S", "N") else b.d
        blocked_h = touch[face]
        avail_span = span - 2.0 * max(pil, 1.2)
        if avail_span < 2.2:
            continue
        if avail_span >= 12.0:
            n_bays = 4 if b.bid == "stop-7" else 3
        elif avail_span >= 6.2:
            n_bays = 2
        else:
            n_bays = 1

        bay_step = avail_span / n_bays
        win_w = min(max(bay_step * 0.46, 1.35), 2.1)
        win_h = min(max(actual_pitch * 0.56, 1.65), 2.55)
        u_start = (span - avail_span) / 2.0

        for fl in range(n_floors):
            z_fl = b.z_base + 1.4 + fl * actual_pitch
            if (z_fl - b.z_base) < blocked_h + 0.6:
                continue
            if z_fl + win_h > b.z_base + body_h - 0.6:
                continue

            is_belfry = b.roof == "tower" and fl == n_floors - 1
            use_arch = (b.window_style == "arch") or is_belfry or (b.window_style == "paired" and fl == n_floors - 1)
            fh = win_h * 1.18 if is_belfry else win_h
            if z_fl + fh > b.z_base + body_h - 0.4:
                fh = max(b.z_base + body_h - 0.5 - z_fl, 1.4)

            for bi in range(n_bays):
                u_c = u_start + (bi + 0.5) * bay_step
                is_door = (fl == 0 and b.has_awning_side == face and bi == n_bays // 2)
                # Omit any window/doorway intersecting an archway contact zone (within 1.5 mm margin)
                if arch_exclusions and face in ("S", "N"):
                    wx0 = b.x + u_c - win_w / 2.0
                    wx1 = b.x + u_c + win_w / 2.0
                    wz0 = (b.z_base + 0.4) if is_door else z_fl
                    wz1 = (b.z_base + 0.4 + min(actual_pitch * 0.72, 2.9)) if is_door else (z_fl + fh)
                    if any(
                        ef == face and wx1 > ex0 and wx0 < ex1 and wz1 > ez0 and wz0 < ez1
                        for ef, ex0, ex1, ez0, ez1 in arch_exclusions
                    ):
                        continue
                if is_door:
                    dw = min(win_w + 0.35, 2.3)
                    dh = min(actual_pitch * 0.72, 2.9)
                    dz = b.z_base + 0.4
                    cuts.append(_window_aperture(face, b.x, b.y, b.w, b.d, u_c, dz, dw, dh, wall_t + 0.6, arched=True))
                    aw_w = dw + 0.8
                    aw_z = dz + dh + 0.1
                    if face == "S":
                        solids.append(scad_box(b.x + u_c - aw_w / 2.0, b.y, aw_z, aw_w, inset + 0.35, 0.65))
                    elif face == "N":
                        solids.append(scad_box(b.x + u_c - aw_w / 2.0, b.y + b.d - inset - 0.35, aw_z, aw_w, inset + 0.35, 0.65))
                    elif face == "W":
                        solids.append(scad_box(b.x, b.y + u_c - aw_w / 2.0, aw_z, inset + 0.35, aw_w, 0.65))
                    elif face == "E":
                        solids.append(scad_box(b.x + b.w - inset - 0.35, b.y + u_c - aw_w / 2.0, aw_z, inset + 0.35, aw_w, 0.65))
                else:
                    cuts.append(_window_aperture(face, b.x, b.y, b.w, b.d, u_c, z_fl, win_w, fh, wall_t + 0.6, arched=use_arch))
                    solids.extend(_window_sill_and_lintel(face, b.x, b.y, b.w, b.d, u_c, z_fl, win_w, fh, inset))

    if arch_pocket:
        cuts.append(arch_pocket)

    # Subtle cybernetic vertical data-conduit grooves on the tall civic Tower (T) corner pilasters
    # Staggered Z spans + 0.28 mm depth keep adjacent face grooves completely separated -> 100% manifold!
    if b.bid == "T":
        t_z0, t_z1 = b.z_base + 2.6, b.z_base + body_h - 2.8
        t_tr_s = [
            [(b.x + 0.62, t_z0), (b.x + 0.62, t_z1)],
            [(b.x + b.w - 0.62, t_z0), (b.x + b.w - 0.62, t_z1)],
        ]
        tr_s_2d = "\n".join(_trace_2d_segments(t, width=0.45, pad_r=0.42) for t in t_tr_s)
        cuts.append(f"translate([0, {fmt(b.y + 0.28)}, 0]) rotate([90, 0, 0]) linear_extrude(height=0.40) union() {{ {tr_s_2d} }}")
        t_tr_side = [
            [(b.y + 0.62, t_z0 + 1.8), (b.y + 0.62, t_z1 - 1.8)],
            [(b.y + b.d - 0.62, t_z0 + 1.8), (b.y + b.d - 0.62, t_z1 - 1.8)],
        ]
        tr_side_2d = "\n".join(_trace_2d_segments(t, width=0.45, pad_r=0.42) for t in t_tr_side)
        cuts.append(f"translate([{fmt(b.x - 0.12)}, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.40) union() {{ {tr_side_2d} }}")
        cuts.append(f"translate([{fmt(b.x + b.w - 0.28)}, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.40) union() {{ {tr_side_2d} }}")

    wall_block = scad_color(wall_col, "union() {\n" + "\n".join(f"  {s}" for s in solids) + "\n}")
    roof_block = scad_color(roof_col, "union() {\n" + "\n".join(f"  {r}" for r in roof_parts) + "\n}")
    if cuts:
        cut_block = scad_color((0.15, 0.18, 0.22), "union() {\n" + "\n".join(f"  {c}" for c in cuts) + "\n}")
        body = f"union() {{\n  difference() {{\n    {wall_block}\n    {cut_block}\n  }}\n  {roof_block}\n}}"
    else:
        body = f"union() {{\n  {wall_block}\n  {roof_block}\n}}"
    if abs(b.rot_deg) > 1e-12:
        return scad_rotate_xy(body, b.x + b.w / 2.0, b.y + b.d / 2.0, b.rot_deg)
    return body


def _build_lw_block(load: dict, z_base: float, hw) -> str:
    """Modular LW block (31 x 26 x 34 mm) with zero-collision 27 x 30 mm OLED PCB + header cavity."""
    x, y, w, d, h = float(load["x"]), float(load["y"]), float(load["w"]), float(load["d"]), float(load["h"])
    solids: list[str] = []
    cuts: list[str] = []

    roof_h = 5.5
    body_h = h - roof_h   # 28.5 mm (mansard starts at z_base + 28.5 = 75.2)
    inset = 0.40

    solids.append(scad_box(x + inset, y + inset, z_base, w - inset, d - 2 * inset, body_h))
    solids.append(scad_box(x, y, z_base, w, d, 1.6))
    for zc in (z_base + 9.2, z_base + 18.4, z_base + body_h - 0.8):
        solids.append(scad_box(x, y, zc, w, d, 0.75))
    for cx_p in (x, x + w - 1.8):
        for cy_p in (y, y + d - 1.8):
            solids.append(scad_box(cx_p, cy_p, z_base, 1.8, 1.8, body_h))

    # Keyed 1.0 mm perimeter registration skirt + SW keying lug + Option A side-dimple snap nubs
    solids.append(scad_box(x + 0.80, y + 0.80, z_base - PEG_HEIGHT, w - 1.60, d - 1.60, PEG_HEIGHT + 0.15))
    solids.append(scad_box(x + 0.45, y + 3.0, z_base - PEG_HEIGHT, 0.55, 2.4, PEG_HEIGHT + 0.1))
    solids.extend(_snap_dimple_geometry(x, y, w, d, z_base, is_socket=False, inset_override=0.80))

    win_w = float(load["display_w"]) + 0.4
    win_h = float(load["display_h"]) + 0.4
    win_x = x + (w - win_w) / 2.0
    win_z = min(max(z_base + (h - win_h) / 2.0 - 0.8, z_base + 2.0), z_base + body_h - win_h - 1.0)
    # Keep the front wall clean around the OLED opening so Blender's sculpted portrait
    # frame rises smoothly from y + inset with no boxy OpenSCAD corners peeking behind it.

    lw_wall_col, lw_roof_col = BUILDING_COLORS["LW"]
    roof_scad = _roof_prism(x, y, w, d, z_base + body_h, roof_h, "mansard")

    # Internal OLED PCB drop-in slot (z = z_base - 1.0 .. z_base + 32.3 = 79.0 -> clears 78.7 real OLED PCB!)
    # Subtracted from BOTH walls AND roof_scad so the mansard roof never blocks the top 3.5 mm of the PCB!
    pcb_slot_w = hw.OLED_PCB_W + 0.5   # 27.5 mm (+0.25 mm/side clearance)
    pcb_slot_x = x + (w - pcb_slot_w) / 2.0
    pcb_top_rel = (h - hw.OLED_PCB_H) / 2.0 + hw.OLED_PCB_H + 0.4  # 32.4 mm (79.1 mm, leaves 1.6 mm solid roof!)
    oled_pcb_cut = scad_box(pcb_slot_x, y + 1.55, z_base - PEG_HEIGHT - 0.5, pcb_slot_w, 2.2, pcb_top_rel + PEG_HEIGHT + 0.5)
    cuts.append(oled_pcb_cut)

    # Rear cavity leaves 2.0 mm west/east/north walls so the side and rear
    # windows can open into the hollow interior. The OLED slot stays in front.
    rear_wall = 2.0
    rear_x = x + rear_wall
    rear_w = w - 2.0 * rear_wall
    cuts.append(scad_box(rear_x, y + 3.4, z_base - PEG_HEIGHT - 0.5, rear_w, d - 5.4, (body_h - 0.5) + PEG_HEIGHT + 0.5))
    cuts.append(scad_box(win_x, y - 0.5, win_z, win_w, 3.0, win_h))

    lw_traces = [
        [(win_x - 1.15, win_z + 1.5), (win_x - 1.15, win_z + 9.0), (win_x - 1.45, win_z + 10.5), (win_x - 1.45, win_z + 23.5)],
        [(win_x + win_w + 1.15, win_z + 1.5), (win_x + win_w + 1.15, win_z + 9.0), (win_x + win_w + 1.45, win_z + 10.5), (win_x + win_w + 1.45, win_z + 23.5)],
        [(x + 1.0, z_base + 2.5), (x + 1.0, z_base + 14.5), (x + 1.5, z_base + 15.5), (x + 1.5, z_base + 26.0)],
        [(x + w - 1.0, z_base + 2.5), (x + w - 1.0, z_base + 14.5), (x + w - 1.5, z_base + 15.5), (x + w - 1.5, z_base + 26.0)],
    ]
    tr_2d = "\n".join(_trace_2d_segments(t, width=0.65, pad_r=0.75) for t in lw_traces)
    cuts.append(f"translate([0, {fmt(y + 0.45)}, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) union() {{ {tr_2d} }}")

    # Matching cybernetic vertical bus traces on LW West & North pilasters (kept cleanly off corner seams!)
    lw_side_traces = [
        [(y + 1.2, z_base + 2.8), (y + 1.2, z_base + 13.5), (y + 1.65, z_base + 14.5), (y + 1.65, z_base + 25.8)],
        [(y + d - 1.2, z_base + 2.8), (y + d - 1.2, z_base + 13.5), (y + d - 1.65, z_base + 14.5), (y + d - 1.65, z_base + 25.8)],
    ]
    tr_w_2d = "\n".join(_trace_2d_segments(t, width=0.60, pad_r=0.65) for t in lw_side_traces)
    cuts.append(f"translate([{fmt(x - 0.15)}, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.48) union() {{ {tr_w_2d} }}")

    lw_north_traces = [
        [(x + 2.6, z_base + 2.8), (x + 2.6, z_base + 14.0), (x + 3.05, z_base + 15.0), (x + 3.05, z_base + 25.8)],
        [(x + w - 2.6, z_base + 2.8), (x + w - 2.6, z_base + 14.0), (x + w - 3.05, z_base + 15.0), (x + w - 3.05, z_base + 25.8)],
    ]
    tr_n_2d = "\n".join(_trace_2d_segments(t, width=0.60, pad_r=0.65) for t in lw_north_traces)
    cuts.append(f"translate([0, {fmt(y + d + 0.15)}, 0]) rotate([90, 0, 0]) linear_extrude(height=0.48) union() {{ {tr_n_2d} }}")

    # Recessed geometric server-cooling vents cleanly engraved into LW's flat upper mansard crown (stays inside h=34!)
    lw_roof_vent_cuts: list[str] = [oled_pcb_cut]
    for vi in range(5):
        vx = x + 6.5 + vi * 3.8
        lw_roof_vent_cuts.append(scad_box(vx, y + 6.8, z_base + h - 0.55, 1.8, d - 13.6, 0.80))

    # South windows stay 0.70 mm closed recesses so they never break into the OLED
    # slot at y + 1.55 (>= 0.85 mm solid backing wall). Side and rear windows punch
    # through the 2.0 mm walls into the hollow cavity for LED #0 backlighting.
    # (Molded sills, jambs, pedimented hoods, archivolts & keystones are sculpted in Blender.)
    for wx_u in (4.2, w - 4.2):
        for fl_z in (z_base + 3.4, z_base + 11.2, z_base + 20.4):
            cuts.append(_window_aperture("S", x, y, w, d, wx_u, fl_z, 2.0, 3.2, 0.70, arched=(fl_z > z_base + 18.0)))
    for face, blocked in (("W", 0.0), ("N", 0.0), ("E", 12.8)):
        span = d if face in ("W", "E") else w
        n_bays = 4 if span >= 28.0 else 3
        avail = span - 4.4
        step = avail / n_bays
        for fl_idx, fl_z in enumerate((z_base + 3.4, z_base + 11.2, z_base + 20.4)):
            if (fl_z - z_base) < blocked:
                continue
            for bi in range(n_bays):
                u_c = 2.2 + (bi + 0.5) * step
                if face in ("W", "E") and (y + u_c) < y + 5.2:
                    continue
                cuts.append(_window_aperture(face, x, y, w, d, u_c, fl_z, 2.0, 3.0, rear_wall + 0.6, arched=(fl_idx == 2)))

    lw_wall_block = scad_color(lw_wall_col, "union() {\n" + "\n".join(f"  {s}" for s in solids) + "\n}")
    lw_cut_block = scad_color((0.15, 0.18, 0.22), "union() {\n" + "\n".join(f"  {c}" for c in cuts) + "\n}")
    # Cut the upper 3.5 mm of the OLED PCB slot + recessed rooftop server-cooling vents out of the mansard roof!
    lw_roof_cuts_union = "union() {\n" + "\n".join(f"  {c}" for c in lw_roof_vent_cuts) + "\n}"
    lw_roof_block = f"difference() {{\n  {scad_color(lw_roof_col, roof_scad)}\n  {scad_color((0.15, 0.18, 0.22), lw_roof_cuts_union)}\n}}"
    return f"union() {{\n  difference() {{\n    {lw_wall_block}\n    {lw_cut_block}\n  }}\n  {lw_roof_block}\n}}"


def _build_monument_block(L) -> str:
    """Modular clean 4-column classical pavilion with keyed 1.0 mm base plate, rosette & 'M' underside code."""
    m = L.monument
    pose = L.monument_pose
    cx, cy = float(m["cx"]), float(m["cy"])
    court_z = float(pose["court_z"])
    pw, pd = float(m["platform_w"]), float(m["platform_d"])
    col_r, col_h = float(m["column_r"]), float(m["column_h"])
    sx, sy = float(m["span_x"]), float(m["span_y"])
    rw, rd = float(pose["roof_w"]), float(pose["roof_d"])
    rz, rh = float(pose["roof_z"]), float(m["roof_h"])

    solids: list[str] = []

    # Mirrored underside 'M' assembly code (placed cleanly south of the central Ø 4.8 mm uplight hole!)
    m_code_2d = _assembly_code_2d("M", 0.0, 0.0, char_h=3.0, stroke=0.68)
    m_code_cut = (
        f"translate([{fmt(cx)}, {fmt(cy - 5.2)}, {fmt(court_z - PEG_HEIGHT - 0.05)}]) "
        f"mirror([1, 0, 0]) linear_extrude(height=0.50) {m_code_2d}"
    )

    podium_with_rosette = f"""
    union() {{
      difference() {{
        union() {{
          {scad_box(cx - pw / 2.0, cy - pd / 2.0, court_z, pw, pd, 0.65)}
          {scad_box(cx - pw / 2.0 + 1.0, cy - pd / 2.0 + 1.0, court_z + 0.55, pw - 2.0, pd - 2.0, 0.65)}
          {scad_cyl(cx, cy, court_z + 1.0, 3.2, 0.55, fn=28)}
          // Flat solid 1.0 mm keyed base plate + SW keying lug + Option A side-dimple snap nubs
          {scad_box(cx - pw / 2.0 + 0.90, cy - pd / 2.0 + 0.90, court_z - PEG_HEIGHT, pw - 1.80, pd - 1.80, PEG_HEIGHT + 0.15)}
          {scad_box(cx - pw / 2.0 + 0.55, cy - pd / 2.0 + 2.5, court_z - PEG_HEIGHT, 0.55, 2.2, PEG_HEIGHT + 0.1)}
          {" ".join(_snap_dimple_geometry(cx - pw / 2.0, cy - pd / 2.0, pw, pd, court_z, is_socket=False, inset_override=0.90))}
        }}
        union() {{
          // Upper Ø 4.8 mm uplight aperture through rosette + wider 8.1 mm bottom recess over LED #11 collar!
          {scad_cyl(cx, cy, court_z + 0.30, 2.4, 2.5, fn=28)}
          {scad_cyl(cx, cy, court_z - PEG_HEIGHT - 0.5, LED_OD_FULL_R + LED_COLLAR_CLR, PEG_HEIGHT + 1.05, fn=28)}
          {m_code_cut}
        }}
      }}
      {scad_box(cx - 2.6, cy - 0.40, court_z + 0.85, 5.2, 0.80, 0.50)}
      {scad_box(cx - 0.40, cy - 2.6, court_z + 0.85, 0.80, 5.2, 0.50)}
      {scad_cyl(cx, cy, court_z + 0.85, 0.95, 0.60, fn=16)}
    }}
    """
    solids.append(scad_color(MONUMENT_STONE, podium_with_rosette))

    col_z0 = court_z + 1.2
    for dx in (-sx / 2.0, sx / 2.0):
        for dy in (-sy / 2.0, sy / 2.0):
            x_c, y_c = cx + dx, cy + dy
            solids.append(scad_color(MONUMENT_STONE, scad_box(x_c - 2.1, y_c - 2.1, col_z0 - 0.1, 4.2, 4.2, 1.1)))
            solids.append(scad_color(MONUMENT_STONE, scad_cyl(x_c, y_c, col_z0 + 0.9, col_r + 0.35, 0.6, fn=28)))
            solids.append(scad_color(MONUMENT_STONE, scad_cone(x_c, y_c, col_z0 + 1.4, col_r, col_r - 0.18, col_h - 3.0, fn=28)))
            solids.append(scad_color(MONUMENT_STONE, scad_cone(x_c, y_c, col_z0 + col_h - 1.6, col_r - 0.18, col_r + 0.45, 0.85, fn=28)))
            solids.append(scad_color(MONUMENT_STONE, scad_box(x_c - 2.2, y_c - 2.2, col_z0 + col_h - 0.8, 4.4, 4.4, 0.9)))

    solids.append(scad_color(MONUMENT_STONE, scad_box(cx - rw / 2.0 + 0.4, cy - rd / 2.0 + 0.4, rz, rw - 0.8, rd - 0.8, 1.4)))
    solids.append(scad_color(MONUMENT_STONE, scad_box(cx - rw / 2.0, cy - rd / 2.0, rz + 1.3, rw, rd, 0.85)))
    ins = 2.6
    verts = [
        [cx - rw / 2.0, cy - rd / 2.0, rz + 2.1], [cx + rw / 2.0, cy - rd / 2.0, rz + 2.1],
        [cx + rw / 2.0, cy + rd / 2.0, rz + 2.1], [cx - rw / 2.0, cy + rd / 2.0, rz + 2.1],
        [cx - rw / 2.0 + ins, cy - rd / 2.0 + ins, rz + rh], [cx + rw / 2.0 - ins, cy - rd / 2.0 + ins, rz + rh],
        [cx + rw / 2.0 - ins, cy + rd / 2.0 - ins, rz + rh], [cx - rw / 2.0 + ins, cy + rd / 2.0 - ins, rz + rh],
    ]
    faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    solids.append(scad_color(MONUMENT_ROOF, scad_polyhedron(verts, faces)))
    return "union() {\n" + "\n".join(f"  {s}" for s in solids) + "\n}"


def _build_apron_ramp_and_roads(L) -> tuple[str, str]:
    """Smooth, zero-crease swept 12-segment apron ramp (x=89..122) + level 90° upper curve (x=122..133.35).

    Uses a single watertight 6-vertex cross-section swept across 12 slope stations (plus flat 0.05 mm
    fusion collars at x=88.95 and x=122.05) so the ramp has:
      - ZERO coplanar seams / non-manifold edges,
      - ZERO twisted triangle crease at the upper curve transition (x=122.0, right_c[0]),
      - Crisp recessed 7 mm dark asphalt road (y=-7..0) + raised 2 mm south sidewalk (y=-9..-7).
    """
    apron, plinth = L.apron, L.plinth
    sidewalk = L.sidewalk
    low_x = L.apron_ramp_low_x                # 89.0
    curve_x = float(L.right_exit["x"]) - 3.0  # 122.0 (exact tangent start of upper 90° curve!)
    terrace_x = L.apron_terrace_x             # 133.6
    z_low, z_high = float(apron["h"]), float(plinth["h"])  # 16.0, 40.0
    curb, road_h = L.curb, L.road_h           # 0.7, 0.3
    apron_bot = 14.8

    outer_poly = L.apron_road_outline(sidewalk)
    road_poly = L.apron_road_outline(0.0)

    ramp_solids: list[str] = []
    ramp_road_cuts: list[str] = []

    # 1. ONE continuous solid ramp + level curved upper terrace (x = 89..133.30, y <= 0.25, z = 15.1..40.7)
    #    Fuses 0.25 mm into city_deck's own y=0..1.55 tie-plate (x <= 133.30 strictly inside tie-plate x <= 133.35!)
    #    and pierces cleanly below apron deck at x=88.0 -> ZERO coplanar seams, 100% MANIFOLD!
    ramp_bot = apron_bot + 0.30
    slope = (z_high - z_low) / (curve_x - low_x)
    solid_profile = [
        (low_x - 1.0, ramp_bot),
        (terrace_x - 0.30, ramp_bot),
        (terrace_x - 0.30, z_high + curb),
        (curve_x, z_high + curb),
        (low_x - 1.0, z_low + curb - 1.0 * slope - 0.02),
    ]
    ramp_solids.append(
        scad_color(
            SIDEWALK_STONE,
            f"intersection() {{\n"
            f"  {scad_prism_from_2d(outer_poly, apron_bot, z_high + 2.0)}\n"
            f"  translate([0, 0.25, 0]) rotate([90, 0, 0]) linear_extrude(height=21.25) {scad_poly2d(solid_profile)}\n"
            f"}}",
        )
    )
    # Fill the deep dark triangular pocket behind A3 (P8, y <= -9.0) between the curved ramp sidewalk
    # and the east high terrace (x = 133.6) up to flush sidewalk height (z = 40.7), staying 0.35 mm clear of P8's socket!
    ramp_solids.append(
        scad_color(
            SIDEWALK_STONE,
            scad_box(curve_x + 0.05, -8.65, ramp_bot + 0.05, (terrace_x - 0.30) - (curve_x + 0.05), 0.25 - (-8.65), (z_high + curb) - (ramp_bot + 0.05)),
        )
    )

    # 2. ONE single continuous road cut from lower apron (y=-20), up the sloped ramp (x=89..122),
    #    around the level 90° curve, and straight up right_exit into the cycle road (y=32) -> ZERO seams!
    re = L.right_exit
    curve_y = L.apron_curve_start_y
    cut_profile = [
        (70.0, z_low + road_h),
        (low_x, z_low + road_h),
        (curve_x, z_high + road_h - 0.005),
        (140.0, z_high + road_h - 0.005),
        (140.0, z_high + 5.0),
        (70.0, z_high + 5.0),
    ]
    road_plus_exit_2d = (
        f"union() {{ {scad_poly2d(road_poly)} "
        f"translate([{fmt(re['x'])}, {fmt(curve_y - 0.5)}]) "
        f"square([{fmt(re['w'])}, {fmt(re['y'] + re['d'] + 0.5 - (curve_y - 0.5))}]); }}"
    )
    ramp_road_cuts.append(
        f"intersection() {{\n"
        f"  translate([0, 0, {fmt(z_low)}]) linear_extrude(height={fmt(z_high - z_low + 8.0)}) {road_plus_exit_2d}\n"
        f"  translate([0, 36.0, 0]) rotate([90, 0, 0]) linear_extrude(height=60.0) {scad_poly2d(cut_profile)}\n"
        f"}}"
    )
    return "\n".join(ramp_solids), "\n".join(ramp_road_cuts)


def _city_building_specs(L) -> list[BuildingSpec]:
    specs: list[BuildingSpec] = []
    deck_bot_main = 39.3
    deck_bot_apron = 14.8

    stop_styles: dict[int, tuple[str, str, str | None, bool]] = {
        1: ("gable_x", "rect", "S", True),
        2: ("mansard", "arch", "S", False),
        3: ("stepped", "paired", "S", False),
        4: ("gable_y", "rect", "W", True),
        5: ("hip", "arch", "W", True),
        6: ("gable_x", "rect", "N", True),
        7: ("gable_x", "arch", "N", False),
        8: ("hip", "rect", "N", True),
        9: ("mansard", "arch", "W", False),
        10: ("mansard", "rect", "W", True),
    }
    filler_styles: dict[str, tuple[str, str, str | None, bool]] = {
        "T": ("tower", "arch", "N", False),
        "B": ("gable_x", "rect", "N", True),
        "W8": ("hip", "rect", "N", True),
        "B1": ("gable_x", "rect", None, False),
        "W2": ("stepped", "arch", "S", False),
        "N9": ("gable_x", "rect", "S", True),
        "E9": ("hip", "rect", "E", False),
        "E7": ("gable_y", "rect", None, True),
        "W4": ("gable_y", "rect", "W", False),
        "S5": ("hip", "rect", "W", True),
        "BR": ("gable_x", "rect", "S", True),
        "RF": ("hip", "rect", "W", False),
        "BM": ("mansard", "rect", None, False),
    }
    apron_styles: dict[str, tuple[str, str, str | None, bool]] = {
        "P1": ("mansard", "arch", "S", False),
        "P2": ("gable_y", "rect", "S", True),
        "P3": ("gable_x", "rect", "S", True),
        "P4": ("gable_x", "rect", "S", True),
        "P5": ("hip", "rect", "S", False),
        "P7": ("gable_x", "rect", "S", True),
        "P8": ("mansard", "arch", "S", False),
        "F4": ("hip", "arch", "S", True),
    }

    le = next(item for item in L.data["load"] if item["label"] == "LE")
    specs.append(
        BuildingSpec(
            bid="LE", x=float(le["x"]), y=float(le["y"]), w=float(le["w"]), d=float(le["d"]),
            h=float(le["h"]), z_base=L.walk_z(le["x"] + le["w"] / 2.0), z_deck_bot=deck_bot_main,
            roof="hip", window_style="arch",
        )
    )
    for st in L.data["stop"]:
        sid = int(st["id"])
        roof, wstyle, awn, chim = stop_styles[sid]
        specs.append(
            BuildingSpec(
                bid=f"stop-{sid}", x=float(st["x"]), y=float(st["y"]), w=float(st["w"]), d=float(st["d"]),
                h=float(st["h"]), z_base=L.walk_z(st["x"] + st["w"] / 2.0), z_deck_bot=deck_bot_main,
                roof=roof, window_style=wstyle, is_stop=True, has_awning_side=awn, chimney=chim,
                rot_deg=float(st.get("rot_deg", 0.0) or 0.0),
            )
        )
    for f in L.data["filler"]:
        lbl = f.get("label", f["name"])
        roof, wstyle, awn, chim = filler_styles.get(lbl, ("gable_x", "rect", None, False))
        specs.append(
            BuildingSpec(
                bid=lbl, x=float(f["x"]), y=float(f["y"]), w=float(f["w"]), d=float(f["d"]),
                h=float(f["h"]), z_base=L.walk_z(f["x"] + f["w"] / 2.0, f["y"] + f["d"] / 2.0),
                z_deck_bot=deck_bot_main, roof=roof, window_style=wstyle, has_awning_side=awn, chimney=chim,
                rot_deg=float(f.get("rot_deg", 0.0) or 0.0),
            )
        )
    for f in L.data.get("apron_filler", []):
        lbl = f.get("label", f["name"])
        roof, wstyle, awn, chim = apron_styles.get(lbl, ("gable_x", "rect", "S", False))
        z_item = L.apron_item_z(f) + L.curb
        z_bot = deck_bot_main if lbl == "F4" else deck_bot_apron
        specs.append(
            BuildingSpec(
                bid=lbl, x=float(f["x"]), y=float(f["y"]), w=float(f["w"]), d=float(f["d"]),
                h=float(f["h"]), z_base=z_item, z_deck_bot=z_bot, roof=roof, window_style=wstyle,
                has_awning_side=awn, chimney=chim, rot_deg=float(f.get("rot_deg", 0.0) or 0.0),
            )
        )
    return specs


def _build_sys_town_plaque() -> str:
    """Volumetric raised 'SYS-TOWN' lettering in C059 Bold (Century Schoolbook) on the front plinth wall (y=0)."""
    depth, z0 = 0.95, 33.82

    # C059:style=Bold (/usr/share/fonts/gsfonts/C059-Bold.otf) — classic European civic / municipal plaque serif.
    # At size=4.45, spacing=0.95, offset(r=0.03): x=78.99..111.87 (w=32.88 mm), z=33.70..38.40 (h=4.70 mm,
    # centered between the z=32.85..39.25 Art-Deco rails), cleanly >=1.3 mm above the x=89..122 ramp and
    # with >=0.45 mm minimum serif stroke width for crisp 0.2 mm nozzle printing!
    letters_3d = f"""
    translate([78.70, 0.30, {fmt(z0)}])
      rotate([90, 0, 0])
        linear_extrude(height={fmt(depth + 0.30)})
          offset(r=0.03)
            text("SYS-TOWN", size=4.45, font="C059:style=Bold", spacing=0.95, $fn=28);
    """

    def chamfered_rail(x0_r: float, x1_r: float, z_bot_r: float, rh_r: float, proj: float) -> str:
        yz = [(0.30, z_bot_r - proj), (-proj, z_bot_r), (-proj, z_bot_r + rh_r), (0.30, z_bot_r + rh_r)]
        verts = [[x0_r, py, pz] for py, pz in yz] + [[x1_r, py, pz] for py, pz in yz]
        faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
        return scad_polyhedron(verts, faces)

    return scad_color(
        SYS_TOWN_BRASS,
        "\n".join([
            "union() {",
            letters_3d,
            f"  {chamfered_rail(78.6, 113.5, 39.25, 0.70, 0.85)}",
            f"  {chamfered_rail(78.6, 106.5, 32.15, 0.70, 0.85)}",
            f"  {chamfered_rail(78.6, 102.0, 30.95, 0.50, 0.60)}",
            "}",
        ]),
    )


# ---------------------------------------------------------------------------
# Chunky Street & Plaza Props (Zero Supports, 100% Car-Clear)
# ---------------------------------------------------------------------------

def _prop_parked_car(cx: float, cy: float, z0: float, color_rgb: tuple[float, float, float]) -> str:
    body_pts = [
        (-3.9, 0.0), (-3.9, 1.55), (-3.2, 1.95), (-1.9, 3.25),
        (1.0, 3.35), (2.1, 2.05), (3.7, 1.80), (3.9, 1.25), (3.9, 0.0),
    ]
    cabin_pts = [
        (-3.4, 0.0), (-3.4, 1.65), (-2.0, 3.35), (1.1, 3.35), (2.2, 2.0), (3.4, 1.6), (3.4, 0.0),
    ]
    return scad_color(
        color_rgb,
        f"""translate([{fmt(cx)}, {fmt(cy)}, {fmt(z0 - 0.15)}])
  union() {{
    translate([-2.2, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=4.4) {scad_poly2d(body_pts)}
    translate([-1.8, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=3.6) {scad_poly2d(cabin_pts)}
    for (wy = [-2.2, 2.1]) {{
      for (wx = [-2.15, 2.15]) {{
        translate([wx, wy, 0.85]) rotate([0, 90, 0]) cylinder(h=0.65, r=0.85, center=true, $fn=16);
      }}
    }}
  }}""",
    )


def _prop_park_bench(cx: float, cy: float, z0: float, *, rot_z: float = 0.0) -> str:
    return f"""translate([{fmt(cx)}, {fmt(cy)}, {fmt(z0 - 0.1)}])
  rotate([0, 0, {fmt(rot_z)}])
    union() {{
      {scad_color(BOLLARD_STONE, scad_box(-2.1, -0.75, 0.0, 0.85, 1.50, 0.95))}
      {scad_color(BOLLARD_STONE, scad_box(1.25, -0.75, 0.0, 0.85, 1.50, 0.95))}
      {scad_color(BENCH_WOOD, scad_box(-2.2, -0.75, 0.80, 4.40, 1.45, 0.45))}
      {scad_color(BENCH_WOOD, scad_box(-2.2, 0.25, 1.15, 4.40, 0.55, 0.75))}
    }}"""


def _prop_planter_hedge(cx: float, cy: float, z0: float, w: float = 3.2, d: float = 2.0) -> str:
    return f"""translate([{fmt(cx)}, {fmt(cy)}, {fmt(z0 - 0.1)}])
  union() {{
    {scad_color(PLANTER_STONE, scad_box(-w / 2.0, -d / 2.0, 0.0, w, d, 0.95))}
    {scad_color(PLANTER_STONE, scad_box(-w / 2.0 - 0.12, -d / 2.0 - 0.12, 0.75, w + 0.24, d + 0.24, 0.30))}
    {scad_color(HEDGE_GREEN, f"hull() {{ {scad_box(-w / 2.0 + 0.30, -d / 2.0 + 0.30, 0.95, w - 0.60, d - 0.60, 0.75)} {scad_box(-w / 2.0 + 0.65, -d / 2.0 + 0.60, 1.70, max(w - 1.30, 0.8), max(d - 1.20, 0.6), 0.35)} }}")}
  }}"""


def _prop_bollard(cx: float, cy: float, z0: float) -> str:
    return scad_color(
        BOLLARD_STONE,
        f"""translate([{fmt(cx)}, {fmt(cy)}, {fmt(z0 - 0.1)}])
  union() {{
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }}""",
    )


def _prop_cyber_pylon(cx: float, cy: float, z0: float, height: float = 3.6) -> str:
    """Chunky 0.4 mm-printable cybernetic telemetry pylon (zero supports, muted burnt-orange cap)."""
    body_h = height - 0.70
    return f"""translate([{fmt(cx)}, {fmt(cy)}, {fmt(z0 - 0.1)}])
  union() {{
    {scad_color(BOLLARD_STONE, f"difference() {{ union() {{ {scad_box(-1.15, -1.15, 0.0, 2.30, 2.30, 0.65)} {scad_box(-0.90, -0.90, 0.55, 1.80, 1.80, body_h - 0.45)} }} {scad_box(-0.35, -1.05, 0.95, 0.70, 2.10, body_h - 1.15)} }}")}
    {scad_color(MONUMENT_ROOF, f"union() {{ {scad_box(-1.02, -1.02, body_h, 2.04, 2.04, 0.42)} {scad_box(-0.62, -0.62, body_h + 0.38, 1.24, 1.24, 0.34)} }}")}
  }}"""


def _prop_balustrade(x0: float, y0: float, z0: float, length: float, *, along_y: bool = False) -> str:
    rot = 90.0 if along_y else 0.0
    n_piers = max(2, int(round(length / 6.5)) + 1)
    piers = [scad_box(length * i / (n_piers - 1) - 0.70, -0.70, 0.0, 1.40, 1.40, 1.75) for i in range(n_piers)]
    return scad_color(
        PLANTER_STONE,
        f"""translate([{fmt(x0)}, {fmt(y0)}, {fmt(z0 - 0.1)}])
  rotate([0, 0, {fmt(rot)}])
    union() {{
      {scad_box(0.0, -0.48, 0.0, length, 0.96, 1.35)}
      {scad_box(-0.15, -0.60, 1.25, length + 0.30, 1.20, 0.32)}
      {"".join(piers)}
    }}""",
    )


def _prop_cafe_kiosk(cx: float, cy: float, z0: float) -> str:
    w, d, h_body, h_roof = 5.0, 3.2, 2.8, 1.4
    r_verts = [
        [-w / 2.0 - 0.3, -d / 2.0 - 0.3, h_body], [w / 2.0 + 0.3, -d / 2.0 - 0.3, h_body],
        [w / 2.0 + 0.3, d / 2.0 + 0.3, h_body], [-w / 2.0 - 0.3, d / 2.0 + 0.3, h_body],
        [-w / 2.0 + 0.7, -d / 2.0 + 0.7, h_body + h_roof], [w / 2.0 - 0.7, -d / 2.0 + 0.7, h_body + h_roof],
        [w / 2.0 - 0.7, d / 2.0 - 0.7, h_body + h_roof], [-w / 2.0 + 0.7, d / 2.0 - 0.7, h_body + h_roof],
    ]
    r_faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    return f"""translate([{fmt(cx)}, {fmt(cy)}, {fmt(z0 - 0.1)}])
  union() {{
    {scad_color(KIOSK_WALL, f"difference() {{ {scad_box(-w / 2.0, -d / 2.0, 0.0, w, d, h_body)} {scad_box(-1.6, d / 2.0 - 0.7, 1.1, 3.2, 0.9, 1.25)} }}")}
    {scad_color(BENCH_WOOD, scad_box(-1.8, d / 2.0 - 0.15, 0.95, 3.6, 0.45, 0.35))}
    {scad_color(KIOSK_AWNING, scad_polyhedron(r_verts, r_faces))}
  }}"""


def _build_street_props(L) -> list[str]:
    props: list[str] = []

    z_main = float(L.plinth["h"]) + L.curb
    z_terr = z_main + float(L.left_terrace["rise"])
    z_apron = float(L.apron["h"]) + L.curb

    props.append(_prop_parked_car(7.5, 32.0, z_terr - 0.15, PARKED_CAR_1))
    props.append(_prop_parked_car(21.5, 32.2, z_terr - 0.15, PARKED_CAR_2))

    props.append(_prop_park_bench(84.2, 26.8, z_main, rot_z=180.0))
    props.append(_prop_park_bench(103.8, 26.8, z_main, rot_z=180.0))
    props.append(_prop_park_bench(84.2, 51.2, z_main, rot_z=0.0))
    props.append(_prop_park_bench(103.8, 51.2, z_main, rot_z=0.0))

    props.append(_prop_planter_hedge(79.4, 28.4, z_main, w=2.8, d=2.0))
    props.append(_prop_planter_hedge(79.4, 49.6, z_main, w=2.8, d=2.0))
    props.append(_prop_planter_hedge(109.6, 28.4, z_main, w=2.8, d=2.0))
    props.append(_prop_planter_hedge(94.0, 51.4, z_main, w=4.4, d=2.0))

    for bx, by in [(88.6, 25.6), (90.8, 25.6), (97.2, 25.6), (99.4, 25.6), (109.4, 34.5), (109.4, 43.5)]:
        props.append(_prop_bollard(bx, by, z_main))

    # Civic steps & flanking planters centered strictly in front of LW (x=1..32, cleanly west of stop-10 x>=34!)
    props.append(scad_color(PLANTER_STONE, scad_box(7.0, 46.0, z_terr - 0.05, 22.0, 4.0, 0.35)))
    props.append(scad_color(PLANTER_STONE, scad_box(8.5, 47.3, z_terr + 0.25, 19.0, 2.7, 0.35)))
    props.append(scad_color(PLANTER_STONE, scad_box(10.0, 48.6, z_terr + 0.55, 16.0, 1.4, 0.35)))
    props.append(_prop_planter_hedge(4.2, 48.0, z_terr, w=3.0, d=2.4))
    props.append(_prop_planter_hedge(31.2, 48.0, z_terr, w=3.0, d=2.4))

    props.append(_prop_cafe_kiosk(27.5, 5.6, z_terr))
    props.append(_prop_planter_hedge(22.2, 5.6, z_terr, w=2.8, d=2.0))
    props.append(_prop_planter_hedge(32.8, 5.6, z_terr, w=2.8, d=2.0))
    props.append(_prop_balustrade(20.5, 0.9, z_terr, 14.0, along_y=False))
    props.append(_prop_balustrade(46.8, 26.5, z_terr, 9.5, along_y=True))

    props.append(_prop_park_bench(130.5, 72.0, z_main, rot_z=0.0))
    props.append(_prop_planter_hedge(130.5, 67.2, z_main, w=3.6, d=2.0))

    props.append(_prop_balustrade(134.8, -19.1, z_main, 13.6, along_y=False))
    props.append(_prop_planter_hedge(136.5, -16.2, z_main, w=2.8, d=1.8))
    props.append(_prop_planter_hedge(145.5, -16.2, z_main, w=2.8, d=1.8))
    props.append(_prop_balustrade(15.2, -19.1, z_apron, 3.6, along_y=False))

    # SE corner plaza props (between exit road x<=132, RF x=137..144 y=6..12, and F4 y<=0)
    props.append(_prop_planter_hedge(141.0, 2.8, z_main, w=4.6, d=2.0))
    props.append(_prop_park_bench(147.0, 8.8, z_main, rot_z=90.0))
    for bx, by in [(133.6, 8.0), (133.6, 12.5)]:
        props.append(_prop_bollard(bx, by, z_main))

    # 5 chunky cybernetic telemetry pylons in open, 100% car-clear plaza corners
    props.append(_prop_cyber_pylon(53.5, 6.5, z_main, height=3.8))
    props.append(_prop_cyber_pylon(52.5, 71.5, z_main, height=3.8))
    props.append(_prop_cyber_pylon(130.5, 76.2, z_main, height=3.6))
    props.append(_prop_cyber_pylon(120.5, 36.5, z_main, height=2.9))
    props.append(_prop_cyber_pylon(134.8, 3.0, z_main, height=3.4))

    return props


def _build_stop10_le_staircase(L) -> tuple[list[str], list[str]]:
    """Stepped stone staircase in the stop-10 / LE alley on the left terrace.

    Eight 1.125 mm treads × 0.75 mm risers descend east from x=39.0 (z=46.7)
    to x=48.0 (z=40.7), landing flush on the 2 mm main sidewalk. The recess
    stays inside y=50.6..54.4 so both building sockets keep a 0.6 mm margin.
    Cuts stop at z=40.7, leaving the 1.4 mm deck floor (z=39.3..40.7) solid.
    """
    z_high = float(L.plinth["h"]) + L.curb + float(L.left_terrace["rise"])  # 46.7
    z_low = float(L.plinth["h"]) + L.curb  # 40.7
    x_top, x_bot = 39.0, 48.0
    y_cut0, y_cut1 = 50.5, 54.5  # 3.8 mm alley plus 0.1 mm cheek overlap; no terrace fins
    n_steps = 8
    tread = (x_bot - x_top) / n_steps  # 1.125
    rise = (z_high - z_low) / n_steps  # 0.75
    cheek_h = 1.0
    cuts: list[str] = []
    parapets: list[str] = []
    for i in range(n_steps):
        xa = x_top + i * tread
        z_step = z_high - (i + 1) * rise
        cuts.append(
            scad_color(
                PLANTER_STONE,
                scad_box(xa, y_cut0, z_step, tread, y_cut1 - y_cut0, (z_high - z_step) + 0.45),
            )
        )
        parapets.append(scad_color(PLANTER_STONE, scad_box(xa, 50.5, z_step, tread, 0.8, cheek_h)))
        parapets.append(scad_color(PLANTER_STONE, scad_box(xa, 53.7, z_step, tread, 0.8, cheek_h)))
    return cuts, parapets


def _build_plaza_circuit_traces(L) -> list[str]:
    """Subtle engraved 45°/90° PCB circuit-trace lines (0.65 mm wide x 0.32 mm deep) on flat plazas.

    Strictly avoids the entire cycle road, exit roads, ramps, building sockets, and street props
    so the moving car glides over 100% smooth asphalt.
    """
    z_main = float(L.plinth["h"]) + L.curb               # 40.7
    z_terr = z_main + float(L.left_terrace["rise"])      # 46.7
    z_apron = float(L.apron["h"]) + L.curb               # 16.7
    w, pad_r, depth = 0.65, 0.65, 0.32

    def extrude_traces(paths: list[list[tuple[float, float]]], z_surf: float) -> str:
        body_2d = "\n".join(_trace_2d_segments(p, width=w, pad_r=pad_r) for p in paths)
        return (
            f"translate([0, 0, {fmt(z_surf - depth)}]) "
            f"linear_extrude(height={fmt(depth + 0.25)}) "
            f"union() {{\n{body_2d}\n}}"
        )

    # 1. Central Monument Courtyard (radiating cleanly out from monument podium x=80..108, y=30..48)
    #    Start points stay >=0.30 mm clear of monument socket walls (x=80.65..107.35, y=30.65..47.35) -> 100% manifold!
    main_plaza_paths: list[list[tuple[float, float]]] = [
        # East forecourt radiating traces (open flat plaza x=110.8..122, y=27..42.5)
        [(108.35, 39.0), (114.0, 39.0), (116.5, 36.5), (120.5, 36.5)],
        [(111.5, 39.0), (114.5, 42.0), (120.0, 42.0)],
        [(108.35, 36.8), (111.5, 36.8), (115.0, 33.3), (115.0, 29.0), (118.5, 29.0)],
        [(112.5, 33.3), (112.5, 30.8)],
        # South monument promenade (center axis toward crosswalk + flanking traces between podium & benches)
        [(93.0, 29.65), (93.0, 24.4)],
        [(95.0, 29.65), (95.0, 24.4)],
        [(91.0, 29.65), (89.8, 28.8), (82.2, 28.8)],
        [(97.0, 29.65), (98.2, 28.8), (106.8, 28.8)],
        # North monument promenade (between podium y=48 & benches y=50.4 + outer north lane y=53.6)
        [(90.5, 48.35), (89.3, 49.2), (82.2, 49.2)],
        [(97.5, 48.35), (98.7, 49.2), (106.8, 49.2)],
        [(81.5, 53.6), (89.0, 53.6), (90.2, 52.6)],
        [(106.5, 53.6), (99.0, 53.6), (97.8, 52.6)],
        # West monument gap (between stop-9 y<=37 and E9 y>=43)
        [(79.65, 39.0), (74.5, 39.0), (72.5, 41.0), (71.2, 41.0)],
        [(79.65, 40.8), (76.0, 40.8)],
        # Open NE plaza corner (east of Stop 3 & planter/bench)
        [(126.8, 64.5), (132.5, 64.5), (134.5, 66.5), (134.5, 73.5)],
        [(127.0, 76.2), (130.5, 76.2), (134.5, 76.2)],
        # Open SW plaza hub radiating from SW telemetry pylon (53.5, 6.5) — clears Stop 8 (x>=64) & road (y>=16)
        [(53.5, 6.5), (53.5, 12.2), (56.0, 14.0), (61.5, 14.0)],
        [(53.5, 6.5), (58.0, 6.5), (60.5, 9.0), (62.2, 9.0)],
        [(53.5, 6.5), (58.0, 6.5), (60.5, 4.0), (62.2, 4.0)],
        [(53.5, 6.5), (50.2, 6.5), (50.2, 12.8)],
        [(53.5, 6.5), (53.5, 2.8), (58.5, 2.8)],
        # Open NW plaza bus radiating from NW telemetry pylon (52.5, 71.5) — clears LE (x<=48) & Stop 1 (x>=57)
        [(52.5, 71.5), (52.5, 65.5), (54.8, 63.5)],
        [(52.5, 71.5), (52.5, 76.8), (55.2, 76.8)],
        [(50.2, 67.0), (50.2, 75.5)],
        # North avenue & East avenue inter-building cyber bus traces (strictly outside sockets & roads!)
        [(75.5, 64.2), (82.2, 64.2)],
        [(102.0, 64.2), (107.2, 64.2), (107.2, 68.2)],
        [(134.2, 15.0), (134.2, 22.5), (138.2, 22.5)],
        [(134.2, 54.5), (134.2, 65.5), (135.8, 67.0)],
        # Open SE corner plaza hub radiating from SE telemetry pylon (134.8, 3.0) around RF (x=137..144, y=6..12)
        [(134.8, 3.0), (134.8, 10.5), (135.8, 11.5)],
        [(134.8, 3.0), (137.2, 4.6), (146.2, 4.6), (147.8, 3.0)],
        [(145.4, 4.6), (145.4, 12.6), (147.5, 12.6)],
        # East high apron terrace front promenade (between F4 y=-14..0 and south balustrade y=-19.1)
        [(141.0, -14.4), (141.0, -16.4), (139.6, -17.8)],
        [(141.0, -16.4), (142.4, -17.8)],
    ]

    # 2. Left Civic Terrace (in front of LW/civic steps + around parking lot border + front promenade)
    terrace_paths: list[list[tuple[float, float]]] = [
        # Radiating civic data bus between civic steps (y=46) and parking lot (y=38)
        [(12.0, 45.6), (12.0, 42.8), (9.5, 40.3), (4.2, 40.3)],
        [(17.5, 45.6), (17.5, 41.8), (15.5, 39.8), (11.5, 39.8)],
        [(23.5, 45.6), (23.5, 41.8), (25.5, 39.8), (30.5, 39.8)],
        [(29.0, 45.6), (29.0, 42.8), (31.0, 40.8), (32.4, 40.8)],
        # West & south parking-lot perimeter traces (cleanly north of left exit road y=16..23)
        [(3.0, 36.5), (2.0, 35.5), (2.0, 26.0), (3.0, 25.0), (14.5, 25.0)],
        [(18.5, 25.0), (31.5, 25.0), (33.2, 26.7), (33.2, 33.5)],
        # Front left terrace promenade (between B/kiosk/W8 and left exit road y=16)
        [(4.5, 14.3), (18.5, 14.3), (19.8, 13.0)],
        [(35.5, 13.8), (44.5, 13.8)],
    ]

    # 3. Open Lower East & West Apron Ground (z = 16.7)
    apron_paths: list[list[tuple[float, float]]] = [
        # Open east lower apron plaza between P5 (x<=108) and P7 (x>=115.6)
        [(110.2, -10.5), (110.2, -14.5), (112.2, -16.5), (112.2, -18.8)],
        [(113.6, -11.5), (113.6, -14.5)],
        # Open west lower apron borders around P1/P2/P3
        [(1.8, -17.5), (1.8, -11.5), (2.5, -10.8)],
        [(17.6, -17.2), (17.6, -13.0), (18.6, -12.0)],
    ]

    # 4. Subtle front retaining-wall cyber traces on y=0 (below SYS-TOWN & above P2)
    wall_traces = [
        [(79.2, 28.2), (88.5, 28.2), (91.0, 25.7), (95.5, 25.7)],
        [(79.2, 25.4), (86.0, 25.4), (88.0, 23.4), (91.5, 23.4)],
        [(14.5, 28.0), (14.5, 34.0), (16.5, 36.0), (16.5, 38.5)],
        [(17.8, 28.0), (17.8, 33.0)],
    ]
    wall_2d = "\n".join(_trace_2d_segments(t, width=0.65, pad_r=0.75) for t in wall_traces)
    wall_cut = (
        f"translate([0, 0.42, 0]) rotate([90, 0, 0]) "
        f"linear_extrude(height=0.55) union() {{\n{wall_2d}\n}}"
    )

    return [
        scad_color(BOLLARD_STONE, extrude_traces(main_plaza_paths, z_main)),
        scad_color(BOLLARD_STONE, extrude_traces(terrace_paths, z_terr)),
        scad_color(BOLLARD_STONE, extrude_traces(apron_paths, z_apron)),
        scad_color(PLINTH_CHARCOAL, wall_cut),
    ]


# ---------------------------------------------------------------------------
# Public Generators: city_deck.stl and all 20 modular bldg_*.stl blocks
# ---------------------------------------------------------------------------

def generate_city_deck_scad() -> str:
    """Generate the snap-on keyed city deck (print/city_deck.stl) with zero plinth interference."""
    L, hw, _drive = load_context()
    plinth, apron, pose = L.plinth, L.apron, L.display_pose
    road, terrace = L.road, L.left_terrace

    pw, pd = float(plinth["w"]), float(plinth["d"])
    z0, curb, road_h = float(plinth["h"]), L.curb, L.road_h
    rise = float(terrace["rise"])
    t_end = float(terrace["x"] + terrace["w"])
    t_ramp = float(terrace["ramp_run"])
    t_ramp_start = t_end - t_ramp
    deck_bot, apron_bot = 39.3, 14.8
    apron_top = float(apron["h"]) + curb
    ay0 = float(apron["y"])
    terrace_x = L.apron_terrace_x
    right_x = pose["x"] + pose["w"]

    solids: list[str] = []
    cuts: list[str] = []
    post_union: list[str] = []

    # 1. Main city deck, left raised terrace, apron decks (strictly y <= 0.0 -> zero plinth overlap!),
    #    recessed retaining tie-plates (0.25 mm clear of plinth walls!), and apron ramp
    solids.append(scad_color(SIDEWALK_STONE, scad_box(0, 0, deck_bot, pw, pd, (z0 + curb) - deck_bot)))
    le_y0 = float(L.left_exit["y"])
    le_y1 = le_y0 + float(L.left_exit["d"])
    sw = L.sidewalk
    solids.append(scad_color(SIDEWALK_STONE, scad_box(0, 0, z0 + curb - 0.1, t_ramp_start, pd, rise + 0.1)))
    solids.append(scad_color(SIDEWALK_STONE, scad_box(t_ramp_start, 0, z0 + curb - 0.1, t_ramp, le_y0 - sw, rise + 0.1)))
    solids.append(scad_color(SIDEWALK_STONE, scad_box(t_ramp_start, le_y1 + sw, z0 + curb - 0.1, t_ramp, pd - (le_y1 + sw), rise + 0.1)))

    lr_verts = [
        [t_ramp_start, le_y0 - sw, z0], [t_end, le_y0 - sw, z0],
        [t_end, le_y1 + sw, z0], [t_ramp_start, le_y1 + sw, z0],
        [t_ramp_start, le_y0 - sw, z0 + rise + curb], [t_end, le_y0 - sw, z0 + curb],
        [t_end, le_y1 + sw, z0 + curb], [t_ramp_start, le_y1 + sw, z0 + rise + curb],
    ]
    lr_faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    solids.append(scad_color(SIDEWALK_STONE, scad_polyhedron(lr_verts, lr_faces)))

    # Lower apron horizontal decks strictly within y = -20..0.0 (zero overlap with plinth_base walls!)
    # Left apron deck clears left display cheek (x=20..22) by keeping x <= 19.75 at z >= 14.8,
    # Wait: P2 ends at x=20.0, display cheek is at x=20..22 -> keep left apron deck x=0..19.75!
    solids.append(scad_color(SIDEWALK_STONE, scad_box(0, ay0, apron_bot, pose["x"] - 2.25, -ay0, apron_top - apron_bot)))
    solids.append(scad_color(PLINTH_CHARCOAL, scad_box(2.25, 0.0, apron_bot, 17.5, 1.55, (z0 + curb) - apron_bot)))
    # Right apron deck starts cleanly at x = 77.25 (0.25 mm clear of display right cheek x=75..77!)
    solids.append(scad_color(SIDEWALK_STONE, scad_box(right_x + 0.25, ay0, apron_bot, (terrace_x - 0.25) - (right_x + 0.25), -ay0, apron_top - apron_bot)))
    solids.append(scad_color(PLINTH_CHARCOAL, scad_box(right_x + 0.75, 0.0, apron_bot, (terrace_x - 0.25) - (right_x + 0.75), 1.55, (z0 + curb) - apron_bot)))
    # East high apron terrace sits on top of plinth at z = 39.3..40.7 (zero overlap with plinth z <= 39.3!)
    solids.append(scad_color(SIDEWALK_STONE, scad_box(terrace_x, ay0, deck_bot, pw - terrace_x, -ay0 + 0.1, (z0 + curb) - deck_bot)))

    ramp_solid, ramp_road_cut = _build_apron_ramp_and_roads(L)
    solids.append(ramp_solid)
    cuts.append(scad_color(ROAD_ASPHALT, ramp_road_cut))

    # 2. Snap-fit perimeter registration skirt (strictly 0.25 mm clear of plinth walls & detent nubs!)
    lip_h, lip_z0, lip_t, w_in = 2.4, deck_bot - 2.4, 1.45, 2.25
    lip_solids = [
        scad_box(w_in, 5.0, lip_z0, lip_t, pd - 10.0, lip_h + 0.1),
        scad_box(pw - w_in - lip_t, 5.0, lip_z0, lip_t, pd - 10.0, lip_h + 0.1),
        scad_box(32.0, pd - w_in - lip_t, lip_z0, 19.0, lip_t, lip_h + 0.1),
        scad_box(79.0, pd - w_in - lip_t, lip_z0, pw - 79.0 - w_in - 2.0, lip_t, lip_h + 0.1),
        scad_box(82.0, 4.05, lip_z0, 26.0, lip_t, lip_h + 0.1),
    ]
    lip_cuts = [
        scad_box(gx, gy, 37.35, gw, gd, 1.05)
        for gx, gy, gw, gd in [
            (w_in - 0.15, 19.6, 0.55, 6.8), (w_in - 0.15, 53.6, 0.55, 6.8),
            (pw - w_in - 0.40, 19.6, 0.55, 6.8), (pw - w_in - 0.40, 53.6, 0.55, 6.8),
            (99.6, pd - w_in - 0.40, 6.8, 0.55), (91.6, 3.90, 6.8, 0.55),
        ]
    ]
    post_union.append(
        scad_color(
            PLINTH_CHARCOAL,
            f"difference() {{ union() {{ {' '.join(lip_solids)} }} union() {{ {' '.join(lip_cuts)} }} }}",
        )
    )

    # 3. Carved Main Cycle Road & Exit Roads (leaves EXACT 1.0 mm deck over cycle!)
    r_left, r_right = float(road["left"]), float(road["right"])
    r_front, r_back = float(road["front"]), float(road["back"])
    r_w, r_rad = float(road["width"]), float(road["radius"])
    r_inner_rad = max(r_rad - r_w, 0.5)

    road_cuts_list: list[str] = []
    cycle_ring_2d = (
        f"difference() {{ "
        f"{scad_rounded_rect_2d(r_left, r_front, r_right, r_back, r_rad, fn=48)} "
        f"{scad_rounded_rect_2d(r_left + r_w, r_front + r_w, r_right - r_w, r_back - r_w, r_inner_rad, fn=40)} "
        f"}}"
    )
    road_cuts_list.append(f"translate([0, 0, {fmt(z0 + road_h)}]) linear_extrude(height=2.0) {cycle_ring_2d}")
    lx, ly, lw_r, ld_r = L.left_junction_straight_rect
    if ld_r > 0:
        road_cuts_list.append(scad_box(lx, ly, z0 + road_h, lw_r, ld_r, 2.0))
    road_cuts_list.append(scad_prism_from_2d(L.front_right_fillet_poly, z0 + road_h, 2.0))
    # Note: right_exit + upper apron curve are cut seamlessly together in _build_apron_ramp_and_roads()!
    road_cuts_list.append(scad_box(-0.5, le_y0, z0 + rise + road_h, t_ramp_start + 0.55, le_y1 - le_y0, 3.0))
    road_cuts_list.append(scad_box(t_end - 0.05, le_y0, z0 + road_h, float(L.left_exit["w"]) - t_end + 0.1, le_y1 - le_y0, 3.0))
    lr_cut_verts = [
        [t_ramp_start - 0.05, le_y0, z0 + rise + road_h], [t_end + 0.05, le_y0, z0 + road_h],
        [t_end + 0.05, le_y1, z0 + road_h], [t_ramp_start - 0.05, le_y1, z0 + rise + road_h],
        [t_ramp_start - 0.05, le_y0, z0 + rise + 4.0], [t_end + 0.05, le_y0, z0 + rise + 4.0],
        [t_end + 0.05, le_y1, z0 + rise + 4.0], [t_ramp_start - 0.05, le_y1, z0 + rise + 4.0],
    ]
    road_cuts_list.append(scad_polyhedron(lr_cut_verts, lr_faces))
    cuts.append(scad_color(ROAD_ASPHALT, "union() {\n" + "\n".join(road_cuts_list) + "\n}"))

    # 4. Parking lot recess & wheel stops. Stall lines stay flat paint.
    for lot in L.data.get("parking", []):
        px_l, py_l, pw_l, pd_l = float(lot["x"]), float(lot["y"]), float(lot["w"]), float(lot["d"])
        pz_l = L.walk_z(px_l + pw_l / 2.0)
        stalls = int(lot.get("stalls", 4))
        z_lot = pz_l - 0.20
        cuts.append(scad_color(PARKING_ASPHALT, scad_box(px_l, py_l, z_lot, pw_l, pd_l, 1.0)))
        stall_w = pw_l / stalls
        for k in range(stalls):
            post_union.append(scad_color(PLANTER_STONE, scad_box(px_l + (k + 0.5) * stall_w - 2.0, py_l + pd_l - 1.5, pz_l - 0.25, 4.0, 0.9, 0.75)))

    # 5. Keyed 1.2 mm Recessed Building & Monument Sockets + Engraved Assembly Codes + LED Holes
    # 5a. LW OLED drop-in socket + LED #0 left-terrace underside pocket (code 'LW' sits in LE's adjacent flat socket floor!)
    lw = L.load_west
    lw_z = L.walk_z(lw["x"] + lw["w"] / 2.0)
    lw_x, lw_y, lw_w, lw_d = float(lw["x"]), float(lw["y"]), float(lw["w"]), float(lw["d"])
    pcb_slot_w = hw.OLED_PCB_W + 0.5
    pcb_slot_x = lw_x + (lw_w - pcb_slot_w) / 2.0
    rear_w = pcb_slot_w - 2.4
    rear_x = lw_x + (lw_w - rear_w) / 2.0
    lw_lx, lw_ly, _lw_lz, lw_along_x = DECK_STRIP_PLACEMENTS["LW"]
    lw_sw = LED_STRIP_L if lw_along_x else LED_STRIP_W
    lw_sd = LED_STRIP_W if lw_along_x else LED_STRIP_L
    lw_idx_2d = _assembly_code_2d(str(LED_CHAIN_BY_BID["LW"][0]), 0.0, 0.0, char_h=2.5, stroke=0.62)
    lw_sock_cuts = [
        scad_box(lw_x + 0.55, lw_y + 0.55, lw_z - SOCKET_DEPTH, lw_w - 1.10, lw_d - 1.10, SOCKET_DEPTH + 0.4),
        scad_box(lw_x + 0.20, lw_y + 2.75, lw_z - SOCKET_DEPTH, 0.65, 2.90, SOCKET_DEPTH + 0.4),
        scad_box(pcb_slot_x, lw_y + 1.55, deck_bot - 0.6, pcb_slot_w, 2.2, (lw_z - deck_bot) + 1.0),
        # Narrowed OLED wire-drop opening (y=55.4..64.5) leaves solid terrace behind y=64.5 for LED #0 pocket
        scad_box(rear_x, lw_y + 3.4, deck_bot - 0.6, rear_w, 9.10, (lw_z - deck_bot) + 1.0),
        # Full-size 17.5 x 10.5 mm terrace underside pocket (z=38.90..42.65) + 5.8 x 5.8 mm uplight aperture into LW cavity
        scad_box(lw_lx - lw_sw / 2.0, lw_ly - lw_sd / 2.0, deck_bot - 0.4, lw_sw, lw_sd, 3.75),
        scad_box(lw_lx - LED_CHIP_HOLE / 2.0, lw_ly - LED_CHIP_HOLE / 2.0, deck_bot - 0.5, LED_CHIP_HOLE, LED_CHIP_HOLE, (lw_z - deck_bot) + 1.0),
        # Shallow jumper pass-through (z=38.90..41.80) between #0 (LW) East pads and #1 (LE) West pads
        scad_box(lw_lx + lw_sw / 2.0 - 0.2, lw_ly - 4.0, deck_bot - 0.4, 2.3, 8.0, 2.90),
        # Underside engraved daisy-chain index '0' cleanly west of LW pocket (x=7.5, y=70.5)
        f"translate([7.5, {fmt(lw_ly)}, {fmt(deck_bot - 0.05)}]) mirror([1, 0, 0]) linear_extrude(height=0.45) {lw_idx_2d}",
        *_snap_dimple_geometry(lw_x, lw_y, lw_w, lw_d, lw_z, is_socket=True, inset_override=0.55),
    ]
    cuts.append(scad_color(PLINTH_CHARCOAL, "union() {\n" + "\n".join(lw_sock_cuts) + "\n}"))

    # 5b. Monument keyed socket + engraved 'M' code + LED #20 upward 5.2 ID x 7.6 OD collar & underside index
    m = L.monument
    mcx, mcy = float(m["cx"]), float(m["cy"])
    mpw, mpd = float(m["platform_w"]), float(m["platform_d"])
    mon_boss_z = deck_bot - 1.1
    mon_idx_2d = _assembly_code_2d(str(LED_CHAIN_BY_BID["MON"][0]), 0.0, 0.0, char_h=2.5, stroke=0.62)
    mon_idx_cut = (
        f"translate([{fmt(mcx)}, {fmt(mcy + 5.2)}, {fmt(mon_boss_z - 0.05)}]) "
        f"mirror([1, 0, 0]) linear_extrude(height=0.50) {mon_idx_2d}"
    )
    post_union.append(
        scad_color(
            PLINTH_CHARCOAL,
            f"difference() {{ {scad_box(mcx - mpw / 2.0 + 0.2, mcy - mpd / 2.0 + 0.2, mon_boss_z, mpw - 0.4, mpd - 0.4, 1.25)} "
            f"union() {{ {scad_cyl(mcx, mcy, mon_boss_z - 0.4, LED_BORE_R, 2.2, fn=28)} {mon_idx_cut} }} }}",
        )
    )
    # Upward 5.2 ID x 7.6 OD LED #11 collar rising from socket floor (39.5) to 41.05 (clears rosette at 41.55!)
    z_mon_sock = (z0 + curb) - SOCKET_DEPTH
    post_union.append(
        scad_color(
            PLINTH_CHARCOAL,
            f"difference() {{ {scad_cyl(mcx, mcy, z_mon_sock - 0.2, LED_OD_FULL_R, 1.75, fn=28)} "
            f"{scad_cyl(mcx, mcy, z_mon_sock - 0.5, LED_BORE_R, 2.40, fn=28)} }}",
        )
    )
    m_deck_code = f"translate([0, 0, {fmt(z_mon_sock - 0.45)}]) linear_extrude(height=0.55) {_assembly_code_2d('M', mcx, mcy - 5.2, char_h=3.0, stroke=0.68)}"
    mon_sock_cuts = [
        scad_box(mcx - mpw / 2.0 + 0.65, mcy - mpd / 2.0 + 0.65, z_mon_sock, mpw - 1.30, mpd - 1.30, SOCKET_DEPTH + 0.4),
        scad_box(mcx - mpw / 2.0 + 0.30, mcy - mpd / 2.0 + 2.25, z_mon_sock, 0.65, 2.70, SOCKET_DEPTH + 0.4),
        scad_cyl(mcx, mcy, mon_boss_z - 0.5, LED_BORE_R, 3.5, fn=28),
        m_deck_code,
        *_snap_dimple_geometry(mcx - mpw / 2.0, mcy - mpd / 2.0, mpw, mpd, z0 + curb, is_socket=True, inset_override=0.65),
    ]
    cuts.append(scad_color(PLINTH_CHARCOAL, "union() {\n" + "\n".join(mon_sock_cuts) + "\n}"))

    # 5c. All 32 other buildings (with 23 remaining 5.2 mm ID press-fit LED collars + underside 0..23 indices!)
    all_specs = _city_building_specs(L)
    lw_stub = BuildingSpec(
        bid="LW", x=lw_x, y=lw_y, w=lw_w, d=lw_d, h=float(lw["h"]),
        z_base=lw_z, z_deck_bot=deck_bot, roof="lw", window_style="rect",
    )
    touch_list = all_specs + [lw_stub]
    for b in all_specs:
        touch = _faces_touching(b, touch_list)
        boss, upward_collar, sock_cut = _build_deck_socket(
            b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot,
            ASSEMBLY_CODES.get(b.bid),
            add_key_tab=(touch["W"] <= 1.0),
            reinforce_under=True,
            rot_deg=b.rot_deg,
        )
        if boss:
            solids.append(boss)  # Union BEFORE cuts so socket floor codes carve full 0.45 mm depth into solid boss!
        if upward_collar:
            post_union.append(upward_collar)
        cuts.append(sock_cut)

    # 6. Chunky Street/Plaza Details + Subtle Plaza PCB Circuit Traces
    street_props = _build_street_props(L)
    cuts.extend(_build_plaza_circuit_traces(L))
    stair_cuts, stair_parapets = _build_stop10_le_staircase(L)
    cuts.extend(stair_cuts)

    # Ensure screen bay stays 100% open & clean + matching pockets for plinth_base's 2 apron snap-nubs (z=25.0)
    cuts.append(scad_color(PLINTH_CHARCOAL, scad_box(pose["x"] - 0.1, ay0 - 5.0, -5.0, pose["w"] + 0.2, -ay0 + 5.0, 50.0)))
    cuts.append(scad_color(PLINTH_CHARCOAL, scad_box(7.6, 1.10, 24.45, 6.8, 0.55, 1.10)))
    cuts.append(scad_color(PLINTH_CHARCOAL, scad_box(101.6, 1.10, 24.45, 6.8, 0.55, 1.10)))

    post_union.extend([_build_sys_town_plaque(), *street_props, *stair_parapets])

    scad = [
        "// System Diorama - Printable Modular Keyed City Deck + Street Props + Engraved Socket Codes",
        "// World coordinates match layout.toml origin (0, 0, 0) at front-left of main plinth.",
        "$fn = 32;",
        "",
        "union() {",
        "  difference() {",
        "    union() {",
        *[f"      {s}" for s in solids],
        "    }",
        "    union() {",
        *[f"      {c}" for c in cuts],
        "    }",
        "  }",
        *[f"  {p}" for p in post_union],
        "}",
        "",
    ]
    return "\n".join(scad)


def generate_city_deck_main_scad() -> str:
    """Upper main city deck + east high apron terrace (z >= 36.9 mm, zero 24.5 mm mid-air overhang!)."""
    full = generate_city_deck_scad()
    body = full.split("union() {", 1)[1]
    return "\n".join([
        "// System Diorama - Printable Upper Main City Deck (print/city_deck_main.stl)",
        "// Lays nearly flat on build plate (z=36.9..46.7 mm) — eliminates 24.5 mm mid-air supports!",
        "$fn = 32;",
        "",
        "intersection() {",
        "  union() {" + body,
        "  difference() {",
        "    union() {",
        "      translate([-5, 0.0, 35.0]) cube([160, 90, 25]);",
        "      translate([133.55, -25, 39.15]) cube([22, 26, 15]);",
        "    }",
        "    translate([1.8, -0.1, 14.0]) cube([18.2, 1.75, 25.25]);",
        "    translate([77.3, -0.1, 14.0]) cube([56.2, 1.75, 25.25]);",
        "  }",
        "}",
        "",
    ])


def generate_city_deck_apron_scad() -> str:
    """Lower front apron shelves + diagonal ramp + SYS-TOWN retaining wall (flat at z=14.8 mm, ZERO supports!)."""
    full = generate_city_deck_scad()
    body = full.split("union() {", 1)[1]
    return "\n".join([
        "// System Diorama - Printable Lower Front Apron & SYS-TOWN Ramp (print/city_deck_apron.stl)",
        "// Lays 100% flat on build plate at z=14.8 mm — ZERO supports!",
        "$fn = 32;",
        "",
        "intersection() {",
        "  union() {" + body,
        "  union() {",
        "    translate([-5, -25, 14.0]) cube([138.50, 24.98, 28.0]);",
        "    translate([1.8, -0.50, 14.0]) cube([18.2, 2.15, 25.20]);",
        "    translate([77.3, -0.50, 14.0]) cube([56.2, 2.15, 25.20]);",
        "  }",
        "}",
        "",
    ])


def generate_building_block_scad(group_name: str) -> str:
    if group_name not in BUILDING_GROUPS:
        raise ValueError(f"Unknown building group: {group_name}")

    L, hw, _drive = load_context()
    members = BUILDING_GROUPS[group_name]
    all_specs = _city_building_specs(L)
    lw_data = L.load_west
    lw_z = L.walk_z(lw_data["x"] + lw_data["w"] / 2.0)
    lw_stub = BuildingSpec(
        bid="LW", x=float(lw_data["x"]), y=float(lw_data["y"]), w=float(lw_data["w"]),
        d=float(lw_data["d"]), h=float(lw_data["h"]), z_base=lw_z, z_deck_bot=39.3,
        roof="lw", window_style="rect",
    )
    touch_list = all_specs + [lw_stub]
    spec_by_id = {b.bid: b for b in all_specs}

    arch_pockets_by_bid = {
        "stop-8": scad_box(67.75, 12.6, 49.35, 4.50, 1.80, 2.70),
        "stop-9": scad_box(67.75, 24.6, 49.35, 4.50, 1.80, 2.70),
        "T": scad_box(110.75, 51.6, 50.20, 4.50, 1.80, 5.00),
        "stop-3": scad_box(110.75, 63.6, 50.20, 4.50, 1.80, 5.00),
    }
    # Solid masonry window-exclusion zones around both snap-in archways (arch body + 1.5 mm margin)
    # Arch 8-to-9: x=67..73, z=47.9..52.7 -> margin x=[65.5, 74.5], z=[46.4, 54.2]
    # Arch 3-to-tower: x=110..116, z=47.7..56.7 -> margin x=[108.5, 117.5], z=[46.2, 58.2]
    arch_exclusions_by_bid: dict[str, list[tuple[str, float, float, float, float]]] = {
        "stop-8": [("N", 65.5, 74.5, 46.4, 54.2)],
        "stop-9": [("S", 65.5, 74.5, 46.4, 54.2)],
        "T": [("N", 108.5, 117.5, 46.2, 58.2)],
        "stop-3": [("S", 108.5, 117.5, 46.2, 58.2)],
    }

    parts: list[str] = []
    for bid in members:
        if bid == "LW":
            parts.append(_build_lw_block(lw_data, lw_z, hw))
        elif bid == "MON":
            parts.append(_build_monument_block(L))
        else:
            b = spec_by_id[bid]
            touch = _faces_touching(b, touch_list)
            parts.append(
                _build_standard_building_block(
                    b,
                    touch,
                    arch_pocket=arch_pockets_by_bid.get(bid, ""),
                    arch_exclusions=arch_exclusions_by_bid.get(bid),
                )
            )

    body_union = "union() {\n" + "\n".join(f"  {p}" for p in parts) + "\n}"
    if group_name in SHARED_LIGHT_PASSAGES:
        passage_cuts = [
            scad_box(px0, py0, pz0, px1 - px0, py1 - py0, pz1 - pz0)
            for px0, py0, pz0, px1, py1, pz1 in SHARED_LIGHT_PASSAGES[group_name]
        ]
        cut_union = "union() {\n" + "\n".join(f"    {c}" for c in passage_cuts) + "\n  }"
        body_expr = f"difference() {{\n  {body_union}\n  {cut_union}\n}}"
    else:
        body_expr = body_union

    return "\n".join([
        f"// System Diorama - Modular Keyed Building Block: {group_name} ({', '.join(members)})",
        "// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.",
        "$fn = 32;",
        "",
        body_expr,
        "",
    ])
