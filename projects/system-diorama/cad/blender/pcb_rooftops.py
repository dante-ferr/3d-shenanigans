"""Modular, toggleable rooftop PCB hardware greebles for System Diorama (SYS-Town).

Places tasteful, architectural PCB-component silhouettes on selected building
rooftops so the city subtly reads as a living miniature of a computer system:
  - Finned Heatsink Penthouse: LW, stop-2, stop-3
  - QFP / BGA Square IC Chip:  LE, stop-5, stop-8
  - Electrolytic Capacitors:   stop-4, stop-7, P8 (A3)
  - SMD Array / Pin-Header:    stop-10, P1 (A1), F4 (A4)
  - Oscillator Crystal Can:    T (Tower)

Monument (M / bldg_monument.stl) is intentionally left untouched.

Design constraints (0.4 mm-nozzle proportions, printed on 0.2 mm nozzle):
  - Minimum solid feature >= 0.60 mm everywhere (fins, leads, shroud walls, pins, collars, flanges)
  - Zero floating overhangs (every base embeds cleanly into the roof)
  - Zero interference with keyed bases, LED bores, shared light passages,
    LW's OLED PCB slot, or arch tenon sockets.

Set ENABLE_PCB_ROOFTOPS = False to cleanly revert all rooftop PCB geometry and
associated preview color rules.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import bpy
    from printable.city import BuildingSpec

# Master toggle: flip to False to cleanly disable all rooftop PCB hardware.
ENABLE_PCB_ROOFTOPS: bool = True


# ---------------------------------------------------------------------------
# Color-rule metadata (pure Python — safe to import from palette.py outside Blender)
# ---------------------------------------------------------------------------
# Each entry maps bid -> list of (rule_suffix, (x0, y0, z0), (x1, y1, z1), material_tag)
# where material_tag is one of: "heatsink", "ic_silicon", "ic_leads", "cap_can",
# "cap_collar", "smd_body", "smd_cap", "header_shroud", "header_pin", "crystal_can".
# Populated parametrically from BuildingSpec/LW geometry via get_pcb_rooftop_color_boxes().


def _roof_top_info(bid: str, x: float, y: float, w: float, d: float, h: float, z_base: float, roof: str) -> dict:
    """Return roof top Z and useful plateau center for a given building."""
    z_top = z_base + h
    if roof == "stepped":
        # Inner flat roof deck sits 0.20 mm below parapet top in city.py
        z_surface = z_top - 0.20
    else:
        z_surface = z_top
    return {
        "x": x,
        "y": y,
        "w": w,
        "d": d,
        "cx": x + w / 2.0,
        "cy": y + d / 2.0,
        "z_top": z_top,
        "z_surface": z_surface,
        "roof": roof,
    }


def _placements_for(bid: str, x: float, y: float, w: float, d: float, h: float, z_base: float, roof: str) -> list[dict]:
    """Single source of truth for rooftop PCB component placements & dimensions."""
    if not ENABLE_PCB_ROOFTOPS:
        return []

    info = _roof_top_info(bid, x, y, w, d, h, z_base, roof)
    cx, cy, zs = info["cx"], info["cy"], info["z_surface"]

    # 1. Finned Heatsink Penthouse: LW, stop-2, stop-3 (>= 0.65 mm chunky fins)
    if bid == "LW":
        # LW flat mansard plateau: x=4.2..28.8, y=55.2..74.8 at z=80.70.
        # Keep y >= 59.5 so it stays 100% aft of the OLED PCB slot (y=53.55..55.75).
        return [{
            "kind": "heatsink",
            "cx": cx,
            "cy": y + 14.2,       # y = 66.2 -> spans 60.2..72.2
            "z0": zs,
            "sx": 15.8,
            "sy": 11.8,
            "base_h": 0.72,
            "fin_h": 2.45,
            "fin_t": 0.68,
            "fin_gap": 0.68,
            "center_channel": 1.50,
            "embed": 0.45,
        }]
    if bid == "stop-2":
        # Mansard flat plateau: 9.6 x 7.6 mm at z=74.70
        return [{
            "kind": "heatsink",
            "cx": cx,
            "cy": cy,
            "z0": zs,
            "sx": 7.8,
            "sy": 5.8,
            "base_h": 0.65,
            "fin_h": 1.95,
            "fin_t": 0.65,
            "fin_gap": 0.65,
            "center_channel": 0.0,
            "embed": 0.42,
        }]
    if bid == "stop-3":
        # Stepped inner roof deck: 13.8 x 9.8 mm at z=72.50
        return [{
            "kind": "heatsink",
            "cx": cx,
            "cy": cy,
            "z0": zs,
            "sx": 10.0,
            "sy": 6.8,
            "base_h": 0.68,
            "fin_h": 2.15,
            "fin_t": 0.65,
            "fin_gap": 0.65,
            "center_channel": 1.25,
            "embed": 0.45,
        }]

    # 2. QFP / BGA Square IC Chip: LE, stop-5, stop-8 (>= 0.60 mm chunky leads & pads)
    if bid == "LE":
        # Hip flat plateau: 9.44 x 13.44 mm at z=58.70
        return [{
            "kind": "qfp",
            "cx": cx,
            "cy": cy,
            "z0": zs,
            "body": 6.2,
            "body_h": 1.65,
            "pad_h": 0.60,
            "n_leads": 4,
            "lead_w": 0.66,
            "lead_len": 0.65,
            "lead_h": 0.65,
            "embed": 0.45,
        }]
    if bid == "stop-5":
        # Hip flat plateau: 7.44 x 7.44 mm at z=58.70; NW chimney at x<=138.45, y>=33.17
        return [{
            "kind": "qfp",
            "cx": x + 7.6,        # 141.6 -> leads span 138.78..144.42
            "cy": y + 6.4,        # 30.4  -> leads span 27.58..33.22
            "z0": zs,
            "body": 4.4,
            "body_h": 1.45,
            "pad_h": 0.60,
            "n_leads": 3,
            "lead_w": 0.62,
            "lead_len": 0.62,
            "lead_h": 0.62,
            "embed": 0.45,
        }]
    if bid == "stop-8":
        # Hip flat plateau: 6.58 x 7.58 mm at z=55.70; NW chimney at x<=67.95, y>=9.45
        return [{
            "kind": "qfp",
            "cx": x + 6.5,        # 70.5 -> leads span 67.9..73.1
            "cy": y + 5.8,        # 6.8  -> leads span 4.2..9.4
            "z0": zs,
            "body": 4.0,
            "body_h": 1.40,
            "pad_h": 0.60,
            "n_leads": 3,
            "lead_w": 0.62,
            "lead_len": 0.60,
            "lead_h": 0.62,
            "embed": 0.45,
        }]

    # 3. Cylindrical Electrolytic Capacitors: stop-4, stop-7, P8 (A3)
    if bid == "stop-4":
        # gable_y ridge at x=145.0; NW chimney at y=50.77..52.27 -> place pair on south half of ridge
        return [{
            "kind": "capacitors",
            "centers": [(cx, y + 4.9), (cx, y + 8.4)],
            "z0": zs,
            "radius": 1.35,
            "heights": [2.85, 2.45],
            "plinth_sx": 3.25,
            "plinth_sy": 6.80,
            "plinth_cx": cx,
            "plinth_cy": y + 6.65,
            "plinth_h": 0.60,
            "embed": 1.40,        # embeds cleanly into gable slope with zero floating edge
        }]
    if bid == "stop-7":
        # gable_x ridge at y=9.5; no chimney
        return [{
            "kind": "capacitors",
            "centers": [(cx - 1.95, cy), (cx + 1.95, cy)],
            "z0": zs,
            "radius": 1.42,
            "heights": [2.85, 2.85],
            "plinth_sx": 7.20,
            "plinth_sy": 3.35,
            "plinth_cx": cx,
            "plinth_cy": cy,
            "plinth_h": 0.60,
            "embed": 1.40,
        }]
    if bid == "P8":
        # A3 (bldg_apron_p7p8): mansard flat plateau 7.64 x 3.64 mm at z=46.70
        return [{
            "kind": "capacitors",
            "centers": [(cx - 1.70, cy), (cx + 1.70, cy)],
            "z0": zs,
            "radius": 1.22,
            "heights": [2.60, 2.20],
            "plinth_sx": 6.30,
            "plinth_sy": 2.90,
            "plinth_cx": cx,
            "plinth_cy": cy,
            "plinth_h": 0.60,
            "embed": 0.45,
        }]

    # 4. SMD Resistor / Capacitor Array & Mini Pin-Header Bank: stop-10, P1 (A1), F4 (A4)
    if bid == "stop-10":
        # Mansard flat plateau: 8.24 x 6.24 mm at z=60.70
        return [
            {
                "kind": "pin_header",
                "cx": cx,
                "cy": cy + 1.40,
                "z0": zs,
                "n_pins": 4,
                "pitch": 1.45,
                "shroud_d": 2.45,
                "shroud_h": 1.60,
                "wall_t": 0.62,
                "pin_w": 0.62,
                "pin_h": 1.38,
                "embed": 0.42,
            },
            {
                "kind": "smd_array",
                "cx": cx,
                "cy": cy - 1.45,
                "z0": zs,
                "count": 3,
                "pitch": 2.25,
                "chip_w": 1.45,
                "chip_l": 2.20,
                "chip_h": 1.05,
                "embed": 0.42,
            },
        ]
    if bid == "P1":
        # A1 (bldg_apron_w): mansard flat plateau 5.20 x 6.20 mm at z=38.70
        return [
            {
                "kind": "pin_header",
                "cx": cx,
                "cy": cy + 1.40,
                "z0": zs,
                "n_pins": 3,
                "pitch": 1.24,
                "shroud_d": 2.35,
                "shroud_h": 1.50,
                "wall_t": 0.62,
                "pin_w": 0.60,
                "pin_h": 1.30,
                "embed": 0.42,
            },
            {
                "kind": "smd_array",
                "cx": cx,
                "cy": cy - 1.35,
                "z0": zs,
                "count": 2,
                "pitch": 2.25,
                "chip_w": 1.45,
                "chip_l": 2.10,
                "chip_h": 1.00,
                "embed": 0.42,
            },
        ]
    if bid == "F4":
        # A4 (bldg_apron_f4): hip flat plateau 7.44 x 7.44 mm at z=52.70; NW chimney at x<=138.05, y>=-4.87
        return [
            {
                "kind": "pin_header",
                "cx": x + 7.6,    # 141.2 -> spans ~138.47..143.93
                "cy": y + 5.1,    # -8.9  -> spans ~-10.1..-7.7
                "z0": zs,
                "n_pins": 3,
                "pitch": 1.45,
                "shroud_d": 2.40,
                "shroud_h": 1.55,
                "wall_t": 0.62,
                "pin_w": 0.62,
                "pin_h": 1.35,
                "embed": 0.42,
            },
            {
                "kind": "smd_array",
                "cx": x + 7.6,
                "cy": y + 7.8,    # -6.2  -> spans ~-7.25..-5.15 (clear of chimney y>=-4.87!)
                "z0": zs,
                "count": 2,
                "pitch": 2.45,
                "chip_w": 1.48,
                "chip_l": 2.10,
                "chip_h": 1.02,
                "embed": 0.42,
            },
        ]

    # 5. Subtle Micro-Oscillator Crystal Can on Tower T (>= 0.62 mm sturdy proportions)
    if bid == "T":
        # Tower crown cap is 1.90 x 1.90 mm centered at (113.0, 49.0), z_top = 68.70
        return [{
            "kind": "crystal_can",
            "cx": cx,
            "cy": cy,
            "z0": zs,
            "flange_sx": 2.50,
            "flange_sy": 1.75,
            "flange_h": 0.62,
            "can_sx": 1.90,
            "can_sy": 1.22,
            "can_h": 1.50,
            "antenna_r": 0.42,
            "antenna_h": 0.90,
            "embed": 0.40,
        }]

    return []


# ---------------------------------------------------------------------------
# Color-box helper for cad/printable/palette.py
# ---------------------------------------------------------------------------
def get_pcb_rooftop_color_boxes(
    bid: str,
    x: float,
    y: float,
    w: float,
    d: float,
    h: float,
    z_base: float,
    roof: str,
) -> list[tuple[str, list[float], list[float], str]]:
    """Return list of (suffix, min_xyz, max_xyz, material_tag) for preview_colors.json."""
    items = _placements_for(bid, x, y, w, d, h, z_base, roof)
    if not items:
        return []

    boxes: list[tuple[str, list[float], list[float], str]] = []
    for idx, spec in enumerate(items):
        kind = spec["kind"]
        z0 = spec["z0"]

        if kind == "heatsink":
            cx, cy = spec["cx"], spec["cy"]
            hx, hy = spec["sx"] / 2.0 + 0.10, spec["sy"] / 2.0 + 0.10
            zt = z0 + spec["base_h"] + spec["fin_h"] + 0.20
            boxes.append((f"pcb-hs-{idx}", [cx - hx, cy - hy, z0 + 0.04], [cx + hx, cy + hy, zt], "heatsink"))

        elif kind == "qfp":
            cx, cy = spec["cx"], spec["cy"]
            hb = spec["body"] / 2.0
            hl = hb + spec["lead_len"] + 0.10
            z_pad = z0 + spec["pad_h"]
            z_top = z_pad + spec["body_h"] + 0.20
            # Leads & interposer pad (metallic silver-tin)
            boxes.append((f"pcb-qfp-leads-{idx}", [cx - hl, cy - hl, z0 + 0.04], [cx + hl, cy + hl, z_pad + spec["lead_h"] + 0.06], "ic_leads"))
            # Dark silicon package body (last-match-wins over inner leads)
            boxes.append((f"pcb-qfp-body-{idx}", [cx - hb - 0.04, cy - hb - 0.04, z_pad - 0.02], [cx + hb + 0.04, cy + hb + 0.04, z_top], "ic_silicon"))

        elif kind == "capacitors":
            pcx, pcy = spec["plinth_cx"], spec["plinth_cy"]
            phx, phy = spec["plinth_sx"] / 2.0 + 0.10, spec["plinth_sy"] / 2.0 + 0.10
            z_pl = z0 + spec["plinth_h"]
            boxes.append((f"pcb-cap-base-{idx}", [pcx - phx, pcy - phy, z0 + 0.04], [pcx + phx, pcy + phy, z_pl + 0.62], "cap_collar"))
            for ci, ((ccx, ccy), ch) in enumerate(zip(spec["centers"], spec["heights"])):
                r = spec["radius"] + 0.10
                boxes.append((f"pcb-cap-can-{idx}-{ci}", [ccx - r, ccy - r, z_pl + 0.56], [ccx + r, ccy + r, z_pl + ch + 0.20], "cap_can"))

        elif kind == "pin_header":
            cx, cy = spec["cx"], spec["cy"]
            n = spec["n_pins"]
            pitch = spec["pitch"]
            tot_w = (n - 1) * pitch + spec["pin_w"] + 2.0 * (spec["wall_t"] + 0.28)
            hx = tot_w / 2.0 + 0.10
            hy = spec["shroud_d"] / 2.0 + 0.10
            # Shroud housing (dark polymer)
            boxes.append((f"pcb-hdr-shroud-{idx}", [cx - hx, cy - hy, z0 + 0.04], [cx + hx, cy + hy, z0 + spec["shroud_h"] + 0.20], "header_shroud"))
            # Inner gold/copper pin tips
            ihx = ((n - 1) * pitch + spec["pin_w"]) / 2.0 + 0.05
            ihy = spec["pin_w"] / 2.0 + 0.05
            boxes.append((f"pcb-hdr-pins-{idx}", [cx - ihx, cy - ihy, z0 + 0.55], [cx + ihx, cy + ihy, z0 + spec["pin_h"] + 0.20], "header_pin"))

        elif kind == "smd_array":
            cx, cy = spec["cx"], spec["cy"]
            cnt = spec["count"]
            pitch = spec["pitch"]
            cw, cl, ch = spec["chip_w"], spec["chip_l"], spec["chip_h"]
            cap_l = max(0.62, cl * 0.28)
            x_start = cx - (cnt - 1) * pitch / 2.0
            for si in range(cnt):
                scx = x_start + si * pitch
                # Metallic end-cap solder terminations
                boxes.append((f"pcb-smd-cap-{idx}-{si}", [scx - cw / 2.0 - 0.08, cy - cl / 2.0 - 0.08, z0 + 0.04], [scx + cw / 2.0 + 0.08, cy + cl / 2.0 + 0.08, z0 + ch + 0.20], "smd_cap"))
                # Dark resistor/capacitor ceramic center body
                boxes.append((f"pcb-smd-body-{idx}-{si}", [scx - cw / 2.0 - 0.08, cy - cl / 2.0 + cap_l, z0 + 0.04], [scx + cw / 2.0 + 0.08, cy + cl / 2.0 - cap_l, z0 + ch + 0.20], "smd_body"))

        elif kind == "crystal_can":
            cx, cy = spec["cx"], spec["cy"]
            hx = spec["flange_sx"] / 2.0 + 0.10
            hy = spec["flange_sy"] / 2.0 + 0.10
            zt = z0 + spec["flange_h"] + spec["can_h"] + spec["antenna_h"] + 0.20
            boxes.append((f"pcb-xtal-{idx}", [cx - hx, cy - hy, z0 + 0.04], [cx + hx, cy + hy, zt], "crystal_can"))

    return boxes


# ---------------------------------------------------------------------------
# Blender BMesh Geometry Builders
# ---------------------------------------------------------------------------
def _build_heatsink(
    pid: str,
    spec: dict,
    adds: list[bpy.types.Object],
) -> None:
    from .common import make_box_obj

    cx, cy, z0 = spec["cx"], spec["cy"], spec["z0"]
    sx, sy = spec["sx"], spec["sy"]
    base_h = spec["base_h"]
    fin_h = spec["fin_h"]
    fin_t = spec["fin_t"]
    fin_gap = spec["fin_gap"]
    ch_w = spec["center_channel"]
    embed = spec["embed"]

    # Flat beveled heatsink base plate embedded cleanly into the roof
    adds.append(
        make_box_obj(
            f"{pid}_pcb_hs_base",
            cx - sx / 2.0,
            cy - sy / 2.0,
            z0 - embed,
            cx + sx / 2.0,
            cy + sy / 2.0,
            z0 + base_h,
            bevel=0.10,
            bevel_segs=2,
        )
    )

    # Parallel cooling fins arrayed along X (running along Y so fin slots read crisply from front view!)
    pitch = fin_t + fin_gap
    usable_x = sx - 0.36
    n_fins = max(3, int((usable_x + fin_gap) // pitch))
    total_span = (n_fins - 1) * pitch + fin_t
    x_start = cx - total_span / 2.0
    fin_y0 = cy - sy / 2.0 + 0.14
    fin_y1 = cy + sy / 2.0 - 0.14
    z_fin0 = z0 + base_h - 0.18
    z_fin1 = z0 + base_h + fin_h

    for i in range(n_fins):
        fx0 = x_start + i * pitch
        fx1 = fx0 + fin_t
        if ch_w >= 0.80 and sy >= 6.0:
            # Split fins into south & north banks across a central CPU retention-clip channel
            adds.append(
                make_box_obj(
                    f"{pid}_pcb_hs_fin_s_{i}",
                    fx0, fin_y0, z_fin0,
                    fx1, cy - ch_w / 2.0, z_fin1,
                    bevel=0.06, bevel_segs=1,
                )
            )
            adds.append(
                make_box_obj(
                    f"{pid}_pcb_hs_fin_n_{i}",
                    fx0, cy + ch_w / 2.0, z_fin0,
                    fx1, fin_y1, z_fin1,
                    bevel=0.06, bevel_segs=1,
                )
            )
        else:
            adds.append(
                make_box_obj(
                    f"{pid}_pcb_hs_fin_{i}",
                    fx0, fin_y0, z_fin0,
                    fx1, fin_y1, z_fin1,
                    bevel=0.06, bevel_segs=1,
                )
            )


def _build_qfp(
    pid: str,
    spec: dict,
    adds: list[bpy.types.Object],
    cuts: list[bpy.types.Object],
) -> None:
    from .common import make_box_obj, make_cyl_obj

    cx, cy, z0 = spec["cx"], spec["cy"], spec["z0"]
    body = spec["body"]
    body_h = spec["body_h"]
    pad_h = spec["pad_h"]
    n_leads = spec["n_leads"]
    lead_w = spec["lead_w"]
    lead_len = spec["lead_len"]
    lead_h = spec["lead_h"]
    embed = spec["embed"]

    hb = body / 2.0
    pad_half = hb + lead_len + 0.12

    # Interposer/mounting pad embedded into roof (guarantees zero floating overhangs under leads!)
    adds.append(
        make_box_obj(
            f"{pid}_pcb_qfp_pad",
            cx - pad_half, cy - pad_half, z0 - embed,
            cx + pad_half, cy + pad_half, z0 + pad_h,
            bevel=0.08, bevel_segs=1,
        )
    )

    # Chamfered dark-silicon square IC package body
    z_body0 = z0 + pad_h - 0.14
    z_body1 = z0 + pad_h + body_h
    adds.append(
        make_box_obj(
            f"{pid}_pcb_qfp_body",
            cx - hb, cy - hb, z_body0,
            cx + hb, cy + hb, z_body1,
            bevel=0.22, bevel_segs=2,
        )
    )

    # Chunky perimeter lead stubs on all 4 sides (>= 0.48 mm wide, fused into pad & package body)
    lead_span = body - 1.10
    z_l0 = z0 + pad_h - 0.12
    z_l1 = z0 + pad_h + lead_h
    for k in range(n_leads):
        off = 0.0 if n_leads == 1 else (-lead_span / 2.0 + k * lead_span / (n_leads - 1))
        # South & North leads
        adds.append(make_box_obj(f"{pid}_pcb_qfp_ls_{k}", cx + off - lead_w / 2.0, cy - hb - lead_len, z_l0, cx + off + lead_w / 2.0, cy - hb + 0.20, z_l1, bevel=0.06, bevel_segs=1))
        adds.append(make_box_obj(f"{pid}_pcb_qfp_ln_{k}", cx + off - lead_w / 2.0, cy + hb - 0.20, z_l0, cx + off + lead_w / 2.0, cy + hb + lead_len, z_l1, bevel=0.06, bevel_segs=1))
        # West & East leads
        adds.append(make_box_obj(f"{pid}_pcb_qfp_lw_{k}", cx - hb - lead_len, cy + off - lead_w / 2.0, z_l0, cx - hb + 0.20, cy + off + lead_w / 2.0, z_l1, bevel=0.06, bevel_segs=1))
        adds.append(make_box_obj(f"{pid}_pcb_qfp_le_{k}", cx + hb - 0.20, cy + off - lead_w / 2.0, z_l0, cx + hb + lead_len, cy + off + lead_w / 2.0, z_l1, bevel=0.06, bevel_segs=1))

    # Crisp circular Pin-1 dimple recessed into the SW corner of the IC top face (>= 1.0 mm Ø)
    dimple_r = max(0.50, min(0.62, body * 0.12))
    dimple_off = hb - dimple_r - 0.46
    cuts.append(
        make_cyl_obj(
            f"{pid}_pcb_qfp_pin1",
            cx - dimple_off,
            cy - dimple_off,
            z_body1 - 0.36,
            0.60,
            dimple_r,
            dimple_r,
            segs=20,
        )
    )


def _build_capacitors(
    pid: str,
    spec: dict,
    adds: list[bpy.types.Object],
    cuts: list[bpy.types.Object],
) -> None:
    from .common import make_box_obj, make_cyl_obj

    z0 = spec["z0"]
    pcx, pcy = spec["plinth_cx"], spec["plinth_cy"]
    psx, psy = spec["plinth_sx"], spec["plinth_sy"]
    plinth_h = spec["plinth_h"]
    embed = spec["embed"]
    r = spec["radius"]

    # Shared low mounting plinth / gable saddle embedded cleanly into roof
    adds.append(
        make_box_obj(
            f"{pid}_pcb_cap_plinth",
            pcx - psx / 2.0, pcy - psy / 2.0, z0 - embed,
            pcx + psx / 2.0, pcy + psy / 2.0, z0 + plinth_h,
            bevel=0.10, bevel_segs=2,
        )
    )

    z_pl = z0 + plinth_h
    for ci, ((ccx, ccy), ch) in enumerate(zip(spec["centers"], spec["heights"])):
        # Base rubber collar ring (>= 0.60 mm tall above plinth)
        adds.append(
            make_cyl_obj(
                f"{pid}_pcb_cap_collar_{ci}",
                ccx, ccy,
                z_pl - 0.12, 0.74,
                r + 0.16, r + 0.12,
                segs=24, cap_bevel=0.06,
            )
        )
        # Main electrolytic aluminum can body with beveled top rim
        adds.append(
            make_cyl_obj(
                f"{pid}_pcb_cap_can_{ci}",
                ccx, ccy,
                z_pl - 0.10, ch + 0.10,
                r, r,
                segs=24, cap_bevel=0.14,
            )
        )
        # Chunky top cross-vent score (+) recessed 0.32 mm into the can crown (0.60 mm wide)
        vent_l = r * 1.22
        vent_w = 0.60
        z_vt = z_pl + ch
        cuts.append(
            make_box_obj(
                f"{pid}_pcb_cap_vx_{ci}",
                ccx - vent_l / 2.0, ccy - vent_w / 2.0, z_vt - 0.32,
                ccx + vent_l / 2.0, ccy + vent_w / 2.0, z_vt + 0.25,
            )
        )
        cuts.append(
            make_box_obj(
                f"{pid}_pcb_cap_vy_{ci}",
                ccx - vent_w / 2.0, ccy - vent_l / 2.0, z_vt - 0.32,
                ccx + vent_w / 2.0, ccy + vent_l / 2.0, z_vt + 0.25,
            )
        )


def _build_pin_header(
    pid: str,
    spec: dict,
    adds: list[bpy.types.Object],
    cuts: list[bpy.types.Object],
) -> None:
    from .common import make_box_obj

    cx, cy, z0 = spec["cx"], spec["cy"], spec["z0"]
    n = spec["n_pins"]
    pitch = spec["pitch"]
    shroud_d = spec["shroud_d"]
    shroud_h = spec["shroud_h"]
    wall_t = spec["wall_t"]
    pin_w = spec["pin_w"]
    pin_h = spec["pin_h"]
    embed = spec["embed"]

    inner_w = (n - 1) * pitch + pin_w + 0.56
    outer_w = inner_w + 2.0 * wall_t
    inner_d = max(shroud_d - 2.0 * wall_t, pin_w + 0.48)
    notch_w = min(1.20, max(0.75, outer_w - 2.0 * (wall_t + 0.65)))

    # Floor slab embedded cleanly into roof (>= 0.60 mm above roof)
    adds.append(
        make_box_obj(
            f"{pid}_pcb_hdr_floor",
            cx - outer_w / 2.0, cy - shroud_d / 2.0, z0 - embed,
            cx + outer_w / 2.0, cy + shroud_d / 2.0, z0 + 0.60,
            bevel=0.06, bevel_segs=1,
        )
    )
    z_w0 = z0 + 0.40
    z_w1 = z0 + shroud_h
    # North, West, East full shroud walls
    adds.append(make_box_obj(f"{pid}_pcb_hdr_wn", cx - outer_w / 2.0, cy + inner_d / 2.0, z_w0, cx + outer_w / 2.0, cy + shroud_d / 2.0, z_w1, bevel=0.06, bevel_segs=1))
    adds.append(make_box_obj(f"{pid}_pcb_hdr_ww", cx - outer_w / 2.0, cy - shroud_d / 2.0, z_w0, cx - inner_w / 2.0, cy + shroud_d / 2.0, z_w1, bevel=0.06, bevel_segs=1))
    adds.append(make_box_obj(f"{pid}_pcb_hdr_we", cx + inner_w / 2.0, cy - shroud_d / 2.0, z_w0, cx + outer_w / 2.0, cy + shroud_d / 2.0, z_w1, bevel=0.06, bevel_segs=1))
    # South shroud wall split cleanly for the polarized keying notch
    adds.append(make_box_obj(f"{pid}_pcb_hdr_wsl", cx - outer_w / 2.0, cy - shroud_d / 2.0, z_w0, cx - notch_w / 2.0, cy - inner_d / 2.0, z_w1, bevel=0.06, bevel_segs=1))
    adds.append(make_box_obj(f"{pid}_pcb_hdr_wsr", cx + notch_w / 2.0, cy - shroud_d / 2.0, z_w0, cx + outer_w / 2.0, cy - inner_d / 2.0, z_w1, bevel=0.06, bevel_segs=1))

    # Row of chunky square pins inside the shroud
    x_start = cx - (n - 1) * pitch / 2.0
    for i in range(n):
        px = x_start + i * pitch
        adds.append(
            make_box_obj(
                f"{pid}_pcb_hdr_pin_{i}",
                px - pin_w / 2.0, cy - pin_w / 2.0, z0 + 0.25,
                px + pin_w / 2.0, cy + pin_w / 2.0, z0 + pin_h,
                bevel=0.06, bevel_segs=1,
            )
        )


def _build_smd_array(
    pid: str,
    spec: dict,
    adds: list[bpy.types.Object],
) -> None:
    from .common import make_box_obj

    cx, cy, z0 = spec["cx"], spec["cy"], spec["z0"]
    cnt = spec["count"]
    pitch = spec["pitch"]
    cw, cl, ch = spec["chip_w"], spec["chip_l"], spec["chip_h"]
    embed = spec["embed"]
    cap_l = max(0.62, cl * 0.28)

    x_start = cx - (cnt - 1) * pitch / 2.0
    for i in range(cnt):
        scx = x_start + i * pitch
        # Ceramic resistor/capacitor center body
        adds.append(
            make_box_obj(
                f"{pid}_pcb_smd_body_{i}",
                scx - cw / 2.0, cy - cl / 2.0 + cap_l * 0.70, z0 - embed,
                scx + cw / 2.0, cy + cl / 2.0 - cap_l * 0.70, z0 + ch,
                bevel=0.08, bevel_segs=1,
            )
        )
        # Slightly proud beveled solder end-caps on S & N ends
        cap_w = cw + 0.14
        cap_h = ch + 0.06
        adds.append(
            make_box_obj(
                f"{pid}_pcb_smd_caps_{i}",
                scx - cap_w / 2.0, cy - cl / 2.0, z0 - embed,
                scx + cap_w / 2.0, cy - cl / 2.0 + cap_l, z0 + cap_h,
                bevel=0.09, bevel_segs=2,
            )
        )
        adds.append(
            make_box_obj(
                f"{pid}_pcb_smd_capn_{i}",
                scx - cap_w / 2.0, cy + cl / 2.0 - cap_l, z0 - embed,
                scx + cap_w / 2.0, cy + cl / 2.0, z0 + cap_h,
                bevel=0.09, bevel_segs=2,
            )
        )


def _build_crystal_can(
    pid: str,
    spec: dict,
    adds: list[bpy.types.Object],
) -> None:
    from .common import make_box_obj, make_cyl_obj

    cx, cy, z0 = spec["cx"], spec["cy"], spec["z0"]
    fsx, fsy, fh = spec["flange_sx"], spec["flange_sy"], spec["flange_h"]
    csx, csy, ch = spec["can_sx"], spec["can_sy"], spec["can_h"]
    ar, ah = spec["antenna_r"], spec["antenna_h"]
    embed = spec["embed"]

    # Base oblong mounting flange (HC-49 quartz crystal base)
    adds.append(
        make_box_obj(
            f"{pid}_pcb_xtal_flange",
            cx - fsx / 2.0, cy - fsy / 2.0, z0 - embed,
            cx + fsx / 2.0, cy + fsy / 2.0, z0 + fh,
            bevel=0.14, bevel_segs=2,
        )
    )
    # Metallic oscillator can body (generous rounded bevel on top & ends)
    z_c0 = z0 + fh - 0.14
    z_c1 = z0 + fh + ch
    adds.append(
        make_box_obj(
            f"{pid}_pcb_xtal_can",
            cx - csx / 2.0, cy - csy / 2.0, z_c0,
            cx + csx / 2.0, cy + csy / 2.0, z_c1,
            bevel=0.22, bevel_segs=2,
        )
    )
    # Subtle micro-antenna / clock-reference finial stub on top
    adds.append(
        make_cyl_obj(
            f"{pid}_pcb_xtal_ant",
            cx, cy,
            z_c1 - 0.14, ah + 0.14,
            ar, ar * 0.78,
            segs=16, cap_bevel=0.06,
        )
    )


def add_pcb_rooftop_details(
    bid: str,
    x: float,
    y: float,
    w: float,
    d: float,
    h: float,
    z_base: float,
    roof: str,
    adds: list[bpy.types.Object],
    cuts: list[bpy.types.Object],
) -> None:
    """Append rooftop PCB hardware greebles for `bid` into `adds` and `cuts`."""
    items = _placements_for(bid, x, y, w, d, h, z_base, roof)
    if not items:
        return

    for idx, spec in enumerate(items):
        tag = f"{bid}_{idx}" if len(items) > 1 else bid
        kind = spec["kind"]
        if kind == "heatsink":
            _build_heatsink(tag, spec, adds)
        elif kind == "qfp":
            _build_qfp(tag, spec, adds, cuts)
        elif kind == "capacitors":
            _build_capacitors(tag, spec, adds, cuts)
        elif kind == "pin_header":
            _build_pin_header(tag, spec, adds, cuts)
        elif kind == "smd_array":
            _build_smd_array(tag, spec, adds)
        elif kind == "crystal_can":
            _build_crystal_can(tag, spec, adds)
