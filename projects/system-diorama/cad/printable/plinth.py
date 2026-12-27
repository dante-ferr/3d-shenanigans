"""Printable hollow plinth base generator (plinth_base.stl).

Includes:
- 150 x 80 x 39.3 mm hollow main plinth (2.0 mm walls & floor)
- 150 x 20 x 14.8 mm hollow lower apron (left & right LED cavities + east high terrace)
- Hidden wire channels connecting APRON_W, APRON_E, and F4 terrace to main plinth cavity
- Tilted 30 deg front 2.0" ST7789 SPI display bezel (51 x 35 mm PCB pocket, 41.4 x 31.2 mm
  viewing window, triangular side cheeks, front wall header pass-through slot)
- Sunken 9 mm back-wall Micro-USB cable bay with desk-level cable-exit slot & 45 deg roof
- Internal snap-in hardware cradles (ESP32 DevKit V1, ULN2003, 28BYJ-48 + ear bosses,
  rotated mini 170-pt breadboard, Hall KY-003 bracket, 8x 3.0 mm roller pins on 45 deg corbels)
- Subtle engraved PCB circuit-trace relief (0.75 mm wide x 0.45 mm deep) on outer plinth walls
  and front display bezel
"""

from __future__ import annotations

import math

from .common import (
    fmt,
    load_context,
    scad_box,
    scad_cone,
    scad_cyl,
    scad_polyhedron,
)
from .palette import DISPLAY_BEZEL, PLINTH_CHARCOAL, scad_color


def _trace_2d_segments(
    pts: list[tuple[float, float]],
    width: float = 0.75,
    pad_r: float = 0.9,
) -> str:
    """Return an OpenSCAD 2D union of crisp 45/90-degree PCB trace segments + terminal pads."""
    items: list[str] = []
    r = width / 2.0
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        items.append(
            f"hull() {{ translate([{fmt(x0)}, {fmt(y0)}]) circle(r={fmt(r)}, $fn=12); "
            f"translate([{fmt(x1)}, {fmt(y1)}]) circle(r={fmt(r)}, $fn=12); }}"
        )
    for px, py in (pts[0], pts[-1]):
        items.append(f"translate([{fmt(px)}, {fmt(py)}]) circle(r={fmt(pad_r)}, $fn=16);")
    return "union() {\n" + "\n".join(f"  {it}" for it in items) + "\n}"


def _side_wall_traces(length: float, height: float) -> str:
    """Crisp dual-bus geometric PCB circuit-trace motif in local 2D (u=0..length, v=0..height)."""
    traces = [
        # Lower dual data bus with 45° jogs
        [(5.5, 6.2), (length * 0.28, 6.2), (length * 0.28 + 4.5, 10.7), (length * 0.56, 10.7)],
        [(5.5, 8.6), (length * 0.26, 8.6), (length * 0.26 + 4.5, 13.1), (length * 0.54, 13.1)],
        [(length * 0.62, 11.8), (length * 0.76, 11.8), (length * 0.76 + 4.0, 7.8), (length - 5.5, 7.8)],
        [(length * 0.64, 14.2), (length * 0.78, 14.2), (length * 0.78 + 4.0, 10.2), (length - 5.5, 10.2)],
        # Upper dual data bus
        [(8.5, height - 7.5), (length * 0.24, height - 7.5), (length * 0.24 + 3.5, height - 11.0), (length * 0.44, height - 11.0)],
        [(11.5, height - 10.2), (length * 0.22, height - 10.2), (length * 0.22 + 3.5, height - 13.7), (length * 0.42, height - 13.7)],
        [(length * 0.52, height - 8.2), (length * 0.72, height - 8.2), (length * 0.72 + 4.0, height - 12.2), (length - 7.5, height - 12.2)],
        [(length * 0.55, height - 10.8), (length * 0.70, height - 10.8), (length * 0.70 + 4.0, height - 14.8), (length - 7.5, height - 14.8)],
        # Mid vertical riser & branching nodes
        [(length * 0.40, 6.2), (length * 0.40 + 3.5, 9.7), (length * 0.40 + 3.5, 18.0), (length * 0.40 + 6.5, 21.0)],
        [(length * 0.59, 11.8), (length * 0.59, 20.5), (length * 0.59 - 2.8, 23.3)],
    ]
    blocks = [_trace_2d_segments(t, width=0.72, pad_r=0.92) for t in traces]
    return "union() {\n" + "\n".join(blocks) + "\n}"


def _apron_front_traces(x0: float, x1: float, z_mid: float) -> str:
    """Crisp dual-line circuit motif on an apron front wall segment."""
    w = x1 - x0
    if w < 12.0:
        return ""
    traces = [
        [
            (x0 + 2.8, z_mid - 2.0),
            (x0 + w * 0.34, z_mid - 2.0),
            (x0 + w * 0.34 + 2.6, z_mid + 0.6),
            (x1 - 2.8, z_mid + 0.6),
        ],
    ]
    if w >= 24.0:
        traces.append([
            (x0 + 6.5, z_mid + 0.8),
            (x0 + w * 0.28, z_mid + 0.8),
            (x0 + w * 0.28 + 2.4, z_mid + 3.2),
            (x0 + w * 0.68, z_mid + 3.2),
            (x0 + w * 0.68 + 2.4, z_mid + 0.8),
        ])
    elif z_mid >= 15.0:
        # East high apron face (tall ~39 mm): add upper cyber bus trace
        traces.append([
            (x0 + 2.5, z_mid + 7.5),
            (x0 + w * 0.45, z_mid + 7.5),
            (x0 + w * 0.45 + 2.2, z_mid + 9.7),
            (x1 - 2.5, z_mid + 9.7),
        ])
        traces.append([
            (x0 + 2.5, z_mid - 7.5),
            (x0 + w * 0.55, z_mid - 7.5),
            (x0 + w * 0.55 + 2.0, z_mid - 5.5),
            (x1 - 2.5, z_mid - 5.5),
        ])
    return "union() {\n" + "\n".join(_trace_2d_segments(t, width=0.72, pad_r=0.90) for t in traces) + "\n}"


def _display_bezel_solid_and_cuts(pose: dict) -> tuple[str, str]:
    """Build the 30 deg tilted front 2.0" ST7789 bezel, cheeks, PCB pocket, window, and cyber trim."""
    x = pose["x"]          # 22.0
    w = pose["w"]          # 55.0
    h = pose["h"]          # 40.0
    y0 = pose["y"]         # -20.0
    z0 = pose["z"]         # 2.6795
    rise = pose["rise"]    # 34.641
    tilt_deg = math.degrees(pose["tilt"])  # 30.0
    t_frame = 4.4

    cheek_pts = [
        (y0, 0.0),
        (0.0, 0.0),
        (0.0, z0 + rise),
        (y0, z0),
    ]

    def cheek_scad(cx0: float, cw: float) -> str:
        verts = [[cx0, py, pz] for py, pz in cheek_pts] + [[cx0 + cw, py, pz] for py, pz in cheek_pts]
        faces = [
            [0, 3, 2, 1],
            [4, 5, 6, 7],
            [0, 1, 5, 4],
            [1, 2, 6, 5],
            [2, 3, 7, 6],
            [3, 0, 4, 7],
        ]
        return scad_polyhedron(verts, faces)

    # Solid base floor shoe under the screen bay (z = 0..2.68)
    base_shoe = scad_box(x, y0, 0.0, w, -y0 + 0.5, z0 + 0.6)

    # Outer bezel plate tilted 30 deg back from vertical
    bezel_outer = f"""
    translate([{fmt(x)}, {fmt(y0)}, {fmt(z0)}])
      rotate([-{fmt(tilt_deg)}, 0, 0])
        translate([0, -{fmt(t_frame)}, 0])
          cube([{fmt(w)}, {fmt(t_frame + 1.5)}, {fmt(h)}]);
    """
    # Top fillet joining bezel top smoothly into front plinth wall up to z = 39.3
    top_cap = scad_box(x, -2.5, z0 + rise - 1.5, w, 4.5, 39.3 - (z0 + rise - 1.5))

    solid = "\n".join([
        base_shoe,
        cheek_scad(x - 2.0, 2.0),
        cheek_scad(x + w - 2.0, 2.0),
        bezel_outer,
        top_cap,
    ])

    win_w = pose["screen_w"] + 0.6   # 41.4 mm
    win_h = pose["screen_h"] + 0.6   # 31.2 mm
    win_x = (w - win_w) / 2.0
    win_z = (h - win_h) / 2.0

    pcb_w = pose["module_w"] + 0.6   # 51.6 mm
    pcb_h = 35.0 + 0.6               # 35.6 mm
    pcb_x = (w - pcb_w) / 2.0
    pcb_z = (h - pcb_h) / 2.0

    bezel_traces = [
        [(2.0, 2.0), (10.0, 2.0), (12.0, 3.2)],
        [(w - 2.0, 2.0), (w - 10.0, 2.0), (w - 12.0, 3.2)],
        [(2.0, h - 2.0), (11.0, h - 2.0), (13.0, h - 3.2)],
        [(w - 2.0, h - 2.0), (w - 11.0, h - 2.0), (w - 13.0, h - 3.2)],
        [(2.6, 8.0), (2.6, 17.0), (4.2, 18.6), (4.2, 26.0)],
        [(w - 2.6, 8.0), (w - 2.6, 17.0), (w - 4.2, 18.6), (w - 4.2, 26.0)],
    ]
    trace_2d = "\n".join(_trace_2d_segments(t, width=0.70, pad_r=0.85) for t in bezel_traces)

    # Rear PCB recess pocket intersected with z >= 2.0 so the bottom desk floor stays solid!
    rear_bay_cut = f"""
    intersection() {{
      {scad_box(x - 2.0, y0 - 8.0, 2.0, w + 4.0, 30.0, 36.0)}
      translate([{fmt(x)}, {fmt(y0)}, {fmt(z0)}])
        rotate([-{fmt(tilt_deg)}, 0, 0])
          translate([{fmt(pcb_x)}, -{fmt(t_frame - 1.8)}, {fmt(pcb_z)}])
            cube([{fmt(pcb_w)}, 24.0, {fmt(pcb_h)}]);
    }}
    """
    window_cut = f"""
    translate([{fmt(x)}, {fmt(y0)}, {fmt(z0)}])
      rotate([-{fmt(tilt_deg)}, 0, 0]) {{
        translate([{fmt(win_x)}, -{fmt(t_frame + 1.0)}, {fmt(win_z)}])
          cube([{fmt(win_w)}, {fmt(t_frame + 4.0)}, {fmt(win_h)}]);
        translate([0, -{fmt(t_frame - 0.45)}, 0])
          rotate([90, 0, 0])
            linear_extrude(height=0.60)
              union() {{ {trace_2d} }}
      }}
    """
    cuts = "\n".join([rear_bay_cut, window_cut])
    return solid, cuts


def _corbel_pin_assembly(
    pin_pts: list[tuple[float, float]],
    pillar_xy: tuple[float, float],
    z_floor: float,
    z_deck: float,
    z_pin_top: float,
    pin_r: float = 1.5,
    min_corbel_z: float = 3.0,
) -> str:
    """Build a zero-support 45-degree corbel bracket from a clear floor pillar to a pair of roller pins."""
    px, py = pillar_xy
    parts: list[str] = []
    parts.append(scad_cyl(px, py, z_floor - 0.1, 2.8, z_deck - z_floor + 0.1, fn=24))
    for idx_p, (rx, ry) in enumerate(pin_pts):
        dist = math.hypot(rx - px, ry - py)
        z_corbel_bot = max(min_corbel_z, z_deck - dist - 1.5) + idx_p * 0.35
        parts.append(
            f"hull() {{\n"
            f"  {scad_cyl(px, py, z_corbel_bot, 2.6, z_deck - z_corbel_bot, fn=20)}\n"
            f"  {scad_cyl(rx, ry, z_deck - 2.2, 2.5, 2.2, fn=20)}\n"
            f"}}"
        )
        parts.append(scad_cyl(rx, ry, z_deck - 0.1, 2.25, 0.9, fn=24))
        parts.append(scad_cyl(rx, ry, z_deck + 0.7, pin_r, z_pin_top - (z_deck + 0.7), fn=28))
        parts.append(scad_cone(rx, ry, z_pin_top - 0.01, pin_r, pin_r - 0.35, 0.5, fn=28))
    return "union() {\n" + "\n".join(f"  {p}" for p in parts) + "\n}"


def _wire_tunnel(x0: float, x1: float, y0_t: float, y1_t: float, z_bot: float, z_mid: float) -> str:
    """Peaked 45-degree wire pass-through tunnel (zero supports)."""
    cx = (x0 + x1) / 2.0
    half_w = (x1 - x0) / 2.0
    z_peak = z_mid + half_w
    pts_xz = [(x0, z_bot), (x1, z_bot), (x1, z_mid), (cx, z_peak), (x0, z_mid)]
    verts = [[px, y0_t, pz] for px, pz in pts_xz] + [[px, y1_t, pz] for px, pz in pts_xz]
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


def generate_plinth_scad() -> str:
    """Generate the full OpenSCAD source for print/plinth_base.stl."""
    L, hw, drive = load_context()
    plinth = L.plinth
    apron = L.apron
    pose = L.display_pose

    pw, pd = float(plinth["w"]), float(plinth["d"])     # 150, 80
    wall = 2.0
    floor_h = 2.0
    rim_z = 39.3
    apron_rim_z = 14.8
    ay0 = float(apron["y"])   # -20.0
    terrace_x = L.apron_terrace_x  # 133.6
    right_x = pose["x"] + pose["w"]   # 77.0

    # Sunken back-wall Micro-USB cable bay parameters
    usb_bay_x0, usb_bay_x1 = 10.0, 28.0     # 18 mm wide alcove
    usb_bay_y0 = 71.0                       # 9.0 mm deep inward from y=80
    usb_bay_z_top = 22.0

    # ESP32 DevKit V1 positioned so Micro-USB port sits flush with y = usb_bay_y0 - 2.0 = 69.0
    esp_x = hw.ESP_X                        # 5.0
    esp_w = hw.ESP_W                        # 28.0
    esp_d = hw.ESP_D                        # 55.0
    esp_y1 = usb_bay_y0 - 2.0               # 69.0
    esp_y0 = esp_y1 - esp_d                 # 14.0

    # Stage A: Outer shell solids and shell hollowing cuts
    shell_solids: list[str] = [
        scad_color(PLINTH_CHARCOAL, scad_box(0, 0, 0, pw, pd, rim_z)),
        scad_color(PLINTH_CHARCOAL, scad_box(0, ay0, 0, pose["x"], -ay0, apron_rim_z)),
        scad_color(PLINTH_CHARCOAL, scad_box(right_x, ay0, 0, terrace_x - right_x, -ay0, apron_rim_z)),
        scad_color(PLINTH_CHARCOAL, scad_box(terrace_x, ay0, 0, pw - terrace_x, -ay0, rim_z)),
    ]
    shell_cuts: list[str] = [
        # Main plinth hollow cavity
        scad_box(wall, wall, floor_h, pw - 2 * wall, pd - 2 * wall, rim_z + 2.0),
        # Left apron hollow cavity (APRON_W LED)
        scad_box(wall, ay0 + wall, floor_h, pose["x"] - 2 * wall, -ay0 - wall + 0.2, apron_rim_z + 2.0),
        # Right apron hollow cavity (APRON_E LED)
        scad_box(right_x + wall, ay0 + wall, floor_h, (terrace_x - right_x) - 2 * wall, -ay0 - wall + 0.2, apron_rim_z + 2.0),
        # East high apron terrace hollow cavity (F4 LED)
        scad_box(terrace_x + wall, ay0 + wall, floor_h, (pw - terrace_x) - 2 * wall, -ay0 - wall + 0.2, rim_z + 2.0),
        # Front wall recessed slide-in slots for city_lid apron back-tie plates (y=0..1.8, z=14.8..39.3)
        scad_box(2.0, -0.2, apron_rim_z, 19.5, 2.0, rim_z - apron_rim_z + 1.0),
        scad_box(77.5, -0.2, apron_rim_z, terrace_x - 77.5, 2.0, rim_z - apron_rim_z + 1.0),
        # Front display header pass-through slot (x=24..75, z=8..34)
        scad_box(hw.FRONT_SLOT_X0, -1.0, hw.FRONT_SLOT_Z0, hw.FRONT_SLOT_X1 - hw.FRONT_SLOT_X0, 5.0, hw.FRONT_SLOT_Z1 - hw.FRONT_SLOT_Z0),
    ]

    # Tilted front 2.0" display bezel added to shell, cut by bezel window & PCB pocket
    bezel_solid, bezel_cuts = _display_bezel_solid_and_cuts(pose)
    shell_solids.append(scad_color(DISPLAY_BEZEL, bezel_solid))
    shell_cuts.append(scad_color(DISPLAY_BEZEL, bezel_cuts))

    # Stage B: Internal features (added AFTER main cavity is hollowed!)
    internals: list[str] = []
    # Stage C: Post-cuts (USB bay, wire tunnels, M3 pilot holes, outer PCB traces, Z bounds trim)
    post_cuts: list[str] = []

    # Inner front backing walls behind the city_lid apron tie-plates (y=1.8..3.8, z=14.8..39.3)
    internals.append(scad_box(2.0, 1.8, apron_rim_z - 0.5, 19.5, 2.0, rim_z - apron_rim_z + 0.5))
    internals.append(scad_box(77.5, 1.8, apron_rim_z - 0.5, terrace_x - 77.5, 2.0, rim_z - apron_rim_z + 0.5))

    # Hidden wire channels connecting apron cavities into main plinth cavity
    post_cuts.append(_wire_tunnel(7.0, 15.0, -3.0, 4.5, floor_h, 7.5))      # APRON_W
    post_cuts.append(_wire_tunnel(96.0, 106.0, -3.0, 4.5, floor_h, 7.5))    # APRON_E
    post_cuts.append(_wire_tunnel(137.0, 146.0, -3.0, 4.5, floor_h, 10.0))  # F4 terrace
    post_cuts.append(scad_box(terrace_x - 1.5, -13.0, floor_h, 5.0, 8.0, 8.0))

    # Sunken Back-Wall Micro-USB Cable Bay (9 mm deep alcove: y=71..80, x=10..28, 45 deg roof)
    alcove_roof_pts = [
        (usb_bay_y0 - 2.0, 0.0),
        (pd, 0.0),
        (pd, usb_bay_z_top + (pd - (usb_bay_y0 - 2.0))),
        (usb_bay_y0 - 2.0, usb_bay_z_top + 2.0),
    ]
    averts = [[usb_bay_x0 - 2.0, py, pz] for py, pz in alcove_roof_pts] + [
        [usb_bay_x1 + 2.0, py, pz] for py, pz in alcove_roof_pts
    ]
    afaces = [
        [0, 3, 2, 1],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 7],
    ]
    internals.append(scad_polyhedron(averts, afaces))

    bay_cut_pts = [
        (usb_bay_y0, floor_h),
        (pd + 2.0, floor_h),
        (pd + 2.0, usb_bay_z_top + (pd + 2.0 - usb_bay_y0)),
        (usb_bay_y0, usb_bay_z_top),
    ]
    bverts = [[usb_bay_x0, py, pz] for py, pz in bay_cut_pts] + [
        [usb_bay_x1, py, pz] for py, pz in bay_cut_pts
    ]
    post_cuts.append(scad_polyhedron(bverts, afaces))
    # Micro-USB port opening through inner alcove wall (y=68.5..71.5, centered on ESP32 jack x=19, z=11.2)
    post_cuts.append(scad_box(12.5, usb_bay_y0 - 2.5, 8.0, 13.0, 3.5, 8.0))
    # Smooth bottom desk-level cable-exit slot (x=15.5..22.5, y=71..82, z=-0.5..8.5)
    post_cuts.append(scad_box(15.5, usb_bay_y0, -0.5, 7.0, pd - usb_bay_y0 + 2.0, 9.0))

    # ------------------------------------------------------------------
    # Internal Snap-In Hardware Cradles
    # ------------------------------------------------------------------
    tol = 0.30

    # 1) ESP32 DevKit V1 cradle (x=5..33, y=14..69, raised center rails + 4 gentle FR4 edge-grip ribs)
    internals.append(scad_box(esp_x + 5.5, esp_y0 + 1.0, floor_h - 0.1, 3.0, esp_d - 2.0, 6.2))
    internals.append(scad_box(esp_x + esp_w - 8.5, esp_y0 + 1.0, floor_h - 0.1, 3.0, esp_d - 2.0, 6.2))
    internals.append(scad_box(esp_x - tol - 1.5, esp_y0 + 4.0, floor_h - 0.1, 1.5, 14.0, 9.5))
    internals.append(scad_box(esp_x - tol - 1.5, esp_y0 + 36.0, floor_h - 0.1, 1.5, 14.0, 9.5))
    internals.append(scad_box(esp_x + 4.0, esp_y0 - tol - 1.6, floor_h - 0.1, 20.0, 1.6, 9.5))
    # Shared divider wall between ESP32 (x=33) and ULN2003 (x=36)
    internals.append(scad_box(esp_x + esp_w + tol, esp_y0 + 4.0, floor_h - 0.1, 2.4, 14.0, 9.5))
    internals.append(scad_box(esp_x + esp_w + tol, hw.ULN_Y + 3.0, floor_h - 0.1, 2.4, 28.0, 8.5))
    # 0.25 mm PCB-edge friction grip ribs (stops ESP32 from rattling upside down; 0.05 mm clearance to PCB)
    for ry_e in (esp_y0 + 10.5, esp_y0 + 42.5):
        internals.append(scad_box(esp_x - tol - 0.1, ry_e, floor_h + 5.5, 0.35, 1.4, 4.0))
        internals.append(scad_box(esp_x + esp_w + 0.05, ry_e, floor_h + 5.5, 0.35, 1.4, 4.0))

    # 2) ULN2003 driver cradle (x=36..68, y=38..72.6; standoffs stop cleanly at z=3.55 below mod_z=3.6) + edge-grip ribs
    ux, uy, uw, ud = hw.ULN_X, hw.ULN_Y, hw.ULN_W, hw.ULN_D
    for sx_u in (ux + 0.5, ux + uw - 4.0):
        for sy_u in (uy + 0.5, uy + ud - 4.0):
            internals.append(scad_box(sx_u, sy_u, floor_h - 0.1, 3.5, 3.5, 1.60))
    internals.append(scad_box(ux + 4.0, uy - tol - 1.5, floor_h - 0.1, uw - 8.0, 1.5, 6.0))
    internals.append(scad_box(ux + 4.0, uy + ud + tol, floor_h - 0.1, uw - 8.0, 1.5, 6.0))
    internals.append(scad_box(ux + uw + tol, uy + 2.0, floor_h - 0.1, 1.5, 7.0, 6.0))
    internals.append(scad_box(ux + uw + tol, uy + ud - 9.0, floor_h - 0.1, 1.5, 7.0, 6.0))
    for rx_u in (ux + 9.0, ux + uw - 10.4):
        internals.append(scad_box(rx_u, uy - tol - 0.1, floor_h + 1.2, 1.4, 0.35, 4.4))
        internals.append(scad_box(rx_u, uy + ud + 0.05, floor_h + 1.2, 1.4, 0.35, 4.4))

    # 3) 28BYJ-48 Stepper cradle (mx=91.0, my=50.82, R=14.0, wire box +X, 42 mm ears along Y)
    mx, my = drive["motor_x"], drive["motor_y"]
    internals.append(scad_cyl(mx, my, floor_h - 0.1, hw.MOTOR_R + 1.8, hw.PAD_H + 0.1, fn=48))
    motor_ring = f"""
    difference() {{
      {scad_cyl(mx, my, floor_h + hw.PAD_H - 0.1, hw.MOTOR_R + 2.0, 10.1, fn=48)}
      {scad_cyl(mx, my, floor_h + hw.PAD_H - 0.2, hw.MOTOR_R + 0.3, 10.5, fn=48)}
      {scad_box(mx + 2.0, my - 8.5, floor_h + hw.PAD_H - 0.2, 20.0, 17.0, 11.0)}
    }}
    """
    internals.append(motor_ring)
    for dy_ear in (-17.5, 17.5):
        ey = my + dy_ear
        internals.append(scad_cyl(mx, ey, floor_h - 0.1, 3.4, 20.1, fn=24))
        post_cuts.append(scad_cyl(mx, ey, floor_h + 10.0, 1.45, 12.5, fn=20))

    # 4) Rotated Mini 170-pt Breadboard cradle (x=112..146.5, y=8..53)
    bx, by, bw, bd = hw.BB_X, hw.BB_Y, hw.BB_W, hw.BB_D
    internals.append(scad_box(bx - tol - 1.4, by + 2.0, floor_h - 0.1, 1.4, 12.0, 5.0))
    internals.append(scad_box(bx - tol - 1.4, by + bd - 14.0, floor_h - 0.1, 1.4, 12.0, 5.0))
    internals.append(scad_box(bx + 3.0, by - tol - 1.4, floor_h - 0.1, bw - 6.0, 1.4, 5.0))
    internals.append(scad_box(bx + 3.0, by + bd + tol, floor_h - 0.1, bw - 6.0, 1.4, 5.0))

    # 5) 8x 3.0 mm Diameter Vertical Corner Roller Pins on Zero-Support Corbels
    guides = drive["guides"]
    z_roller_deck = 24.5
    z_pin_top = 34.5

    # Front-left pair (clear floor directly beneath)
    for gx, gy in guides[0:2]:
        internals.append(scad_cyl(gx, gy, floor_h - 0.1, 3.0, z_roller_deck - floor_h + 0.1, fn=24))
        internals.append(scad_cyl(gx, gy, z_roller_deck - 0.1, 2.25, 0.9, fn=24))
        internals.append(scad_cyl(gx, gy, z_roller_deck + 0.7, 1.5, z_pin_top - (z_roller_deck + 0.7), fn=28))
        internals.append(scad_cone(gx, gy, z_pin_top - 0.01, 1.5, 1.15, 0.5, fn=28))

    # Front-right pair (pillar at x=106.5 clear of breadboard x>=112; corbel starts above bb top z=10.5!)
    internals.append(_corbel_pin_assembly(guides[2:4], (106.5, 27.0), floor_h, z_roller_deck, z_pin_top, min_corbel_z=12.5))
    # Back-right pair (pillar at y=58.2 clearly behind breadboard rail y<=54.7; corbel starts above bb top z=10.5!)
    internals.append(_corbel_pin_assembly(guides[4:6], (121.0, 58.2), floor_h, z_roller_deck, z_pin_top, min_corbel_z=12.5))
    # Back-left pair (pillar at x=72.0 clear of ULN x<=68 & motor x>=77; corbel starts above ULN top z=13.6!)
    internals.append(_corbel_pin_assembly(guides[6:8], (72.0, 51.5), floor_h, z_roller_deck, z_pin_top, min_corbel_z=15.0))

    # 6) Hall KY-003 Bracket behind Stop 1 (PCB at x=55.5..74.5, y=60.5..75.5, z=34.0..35.6)
    stop1 = next(s for s in L.data["stop"] if s["id"] == 1)
    hx0 = stop1["cx"] - hw.HALL_W / 2.0
    hy0 = stop1["cy"] + 2.0
    hw_w, hw_d = hw.HALL_W, hw.HALL_D
    hz0 = hw.HALL_Z0                         # 32.0 (PCB bottom at 34.0 -> shelf top at 33.7 gives 0.3 mm gap!)
    hall_shelf_z = hz0 + 1.7                 # 33.7 mm (cleanly below PCB bottom 34.0)
    hall_gusset_yz = [
        (hy0 + 0.5, hall_shelf_z - 1.8),
        (pd - wall + 0.2, hall_shelf_z - 1.8 - 15.0),
        (pd - wall + 0.2, hall_shelf_z),
        (hy0 + 0.5, hall_shelf_z),
    ]
    hverts = [[hx0 - 1.8, py, pz] for py, pz in hall_gusset_yz] + [
        [hx0 + hw_w + 1.8, py, pz] for py, pz in hall_gusset_yz
    ]
    internals.append(scad_polyhedron(hverts, afaces))
    # Side clip rails strictly outside PCB X bounds (0.30 mm clearance per side)
    internals.append(scad_box(hx0 - tol - 1.5, hy0 + 0.5, hall_shelf_z - 0.1, 1.5, hw_d - 0.5, 3.0))
    internals.append(scad_box(hx0 + hw_w + tol, hy0 + 0.5, hall_shelf_z - 0.1, 1.5, hw_d - 0.5, 3.0))
    # Front stop tabs strictly IN FRONT of PCB front edge (y = 58.6..60.2 -> 0.30 mm clear of y=60.5!)
    internals.append(scad_box(hx0 - tol - 1.5, hy0 - 1.9, hall_shelf_z - 1.8, 6.5, 1.6, 4.7))
    internals.append(scad_box(stop1["cx"] + 3.0, hy0 - 1.9, hall_shelf_z - 1.8, 6.5, 1.6, 4.7))
    post_cuts.append(scad_box(hx0 + 4.5, hy0 + hw_d - 3.5, hall_shelf_z - 5.0, 10.0, 4.5, 6.0))

    # 7) 6x Real 45-deg Beveled Lid Snap-Click Nubs (0.45 mm proud -> engages 0.20 mm into city_deck skirt pockets!)
    def _lid_nub_x(x_wall: float, sign_in: float, y0_n: float, y1_n: float) -> str:
        zm, hh, d_out, emb = 37.85, 0.40, 0.45, 0.15
        pts = [
            (x_wall - sign_in * emb, zm - hh), (x_wall, zm - hh),
            (x_wall + sign_in * d_out, zm), (x_wall, zm + hh),
            (x_wall - sign_in * emb, zm + hh),
        ]
        vs = [[px, y0_n, pz] for px, pz in pts] + [[px, y1_n, pz] for px, pz in pts]
        fs = [[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]]
        return scad_polyhedron(vs, fs)

    def _lid_nub_y(y_wall: float, sign_in: float, x0_n: float, x1_n: float) -> str:
        zm, hh, d_out, emb = 37.85, 0.40, 0.45, 0.15
        pts = [
            (y_wall - sign_in * emb, zm - hh), (y_wall, zm - hh),
            (y_wall + sign_in * d_out, zm), (y_wall, zm + hh),
            (y_wall - sign_in * emb, zm + hh),
        ]
        vs = [[x0_n, py, pz] for py, pz in pts] + [[x1_n, py, pz] for py, pz in pts]
        fs = [[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]]
        return scad_polyhedron(vs, fs)

    # 2 on left wall, 2 on right wall, 1 on back wall, 1 on front inner backing wall (city_deck_main)
    internals.append(_lid_nub_x(wall, 1.0, 20.0, 26.0))
    internals.append(_lid_nub_x(wall, 1.0, 54.0, 60.0))
    internals.append(_lid_nub_x(pw - wall, -1.0, 20.0, 26.0))
    internals.append(_lid_nub_x(pw - wall, -1.0, 54.0, 60.0))
    internals.append(_lid_nub_y(pd - wall, -1.0, 100.0, 106.0))
    internals.append(_lid_nub_y(3.8, 1.0, 92.0, 98.0))

    # 8) 6x 45-deg Self-Supporting Inner Wall Ledges (z_top=34.4) for Drop-In Open-Top LED Wire Harness (zero supports, zero glue!)
    def _harness_ledge_x(x_wall: float, sign_in: float, y0_l: float, y1_l: float) -> str:
        z_top, proj, thick, emb = 34.4, 4.8, 1.4, 0.2
        pts = [
            (x_wall - sign_in * emb, z_top - thick - proj),
            (x_wall, z_top - thick - proj),
            (x_wall + sign_in * proj, z_top - thick),
            (x_wall + sign_in * proj, z_top),
            (x_wall - sign_in * emb, z_top),
        ]
        vs = [[px, y0_l, pz] for px, pz in pts] + [[px, y1_l, pz] for px, pz in pts]
        fs = [[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]]
        return scad_polyhedron(vs, fs)

    def _harness_ledge_y(y_wall: float, sign_in: float, x0_l: float, x1_l: float) -> str:
        z_top, proj, thick, emb = 34.4, 4.8, 1.4, 0.2
        pts = [
            (y_wall - sign_in * emb, z_top - thick - proj),
            (y_wall, z_top - thick - proj),
            (y_wall + sign_in * proj, z_top - thick),
            (y_wall + sign_in * proj, z_top),
            (y_wall - sign_in * emb, z_top),
        ]
        vs = [[x0_l, py, pz] for py, pz in pts] + [[x1_l, py, pz] for py, pz in pts]
        fs = [[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]]
        return scad_polyhedron(vs, fs)

    internals.append(_harness_ledge_x(wall, 1.0, 14.0, 22.0))
    internals.append(_harness_ledge_x(wall, 1.0, 54.0, 62.0))
    internals.append(_harness_ledge_x(pw - wall, -1.0, 14.0, 22.0))
    internals.append(_harness_ledge_x(pw - wall, -1.0, 54.0, 62.0))
    internals.append(_harness_ledge_y(pd - wall, -1.0, 20.0, 28.0))
    internals.append(_harness_ledge_y(pd - wall, -1.0, 104.0, 112.0))

    # 9) Courtyard LED #13 (N9+E9) Standing Pedestal Locator Collar on Plinth Floor (x=69.8..73.7, y=43.8..48.2)
    internals.append(
        f"difference() {{ {scad_box(68.6, 42.6, floor_h - 0.1, 6.3, 6.8, 2.2)} "
        f"{scad_box(69.8, 43.8, floor_h - 0.3, 3.9, 4.4, 2.6)} }}"
    )
    # 2 front-apron tie-plate snap nubs at z=25.0 pointing -Y from inner backing wall y=1.80 -> engages city_deck_apron!
    def _apron_nub_y(x0_n: float, x1_n: float, zm: float = 25.0) -> str:
        hh, d_out, emb = 0.45, 0.45, 0.15
        pts = [
            (1.80 + emb, zm - hh), (1.80, zm - hh),
            (1.80 - d_out, zm), (1.80, zm + hh),
            (1.80 + emb, zm + hh),
        ]
        vs = [[x0_n, py, pz] for py, pz in pts] + [[x1_n, py, pz] for py, pz in pts]
        fs = [[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]]
        return scad_polyhedron(vs, fs)

    internals.append(_apron_nub_y(8.0, 14.0))
    internals.append(_apron_nub_y(102.0, 108.0))

    # 8) Subtle Engraved PCB Circuit-Trace Relief on Outer Plinth Walls
    left_trace = _side_wall_traces(pd, rim_z)
    post_cuts.append(f"translate([-0.05, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.50) {left_trace}")
    right_trace = _side_wall_traces(pd, rim_z)
    post_cuts.append(f"translate([149.55, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.50) {right_trace}")
    back_trace = _side_wall_traces(110.0, rim_z)
    post_cuts.append(f"translate([35.0, {fmt(pd + 0.05)}, 0]) rotate([90, 0, 0]) linear_extrude(height=0.50) {back_trace}")
    for tr in (
        _apron_front_traces(2.0, 20.0, 7.5),
        _apron_front_traces(80.0, 131.0, 7.5),
        _apron_front_traces(135.5, 148.0, 20.0),
    ):
        if tr:
            post_cuts.append(f"translate([0, {fmt(ay0 + 0.45)}, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) {tr}")

    # Clean bottom (z >= 0) and top (z <= 39.3) bounds trim
    post_cuts.append(scad_box(-10.0, ay0 - 10.0, -10.0, pw + 20.0, pd - ay0 + 20.0, 10.0))
    post_cuts.append(scad_box(-10.0, ay0 - 10.0, rim_z, pw + 20.0, pd - ay0 + 20.0, 15.0))

    scad = [
        "// System Diorama - Printable Hollow Plinth Base (Bambu Lab A1 mini)",
        "// World coordinates match layout.toml origin (0, 0, 0) at front-left of main plinth.",
        "$fn = 36;",
        "",
        "difference() {",
        "  union() {",
        "    // Stage A: Hollow outer shell + front tilted bezel",
        "    difference() {",
        "      union() {",
        *[f"        {s}" for s in shell_solids],
        "      }",
        f"      color([{PLINTH_CHARCOAL[0]:.3f}, {PLINTH_CHARCOAL[1]:.3f}, {PLINTH_CHARCOAL[2]:.3f}]) union() {{",
        *[f"        {c}" for c in shell_cuts],
        "      }",
        "    }",
        "    // Stage B: Internal cradles, roller pins, USB alcove, Hall bracket",
        f"    color([{PLINTH_CHARCOAL[0]:.3f}, {PLINTH_CHARCOAL[1]:.3f}, {PLINTH_CHARCOAL[2]:.3f}]) union() {{",
        *[f"      {i}" for i in internals],
        "    }",
        "  }",
        "  // Stage C: Post-cuts (USB bay, wire tunnels, pilot holes, outer PCB traces)",
        f"  color([{PLINTH_CHARCOAL[0]:.3f}, {PLINTH_CHARCOAL[1]:.3f}, {PLINTH_CHARCOAL[2]:.3f}]) union() {{",
        *[f"    {c}" for c in post_cuts],
        "  }",
        "}",
        "",
    ]
    return "\n".join(scad)
