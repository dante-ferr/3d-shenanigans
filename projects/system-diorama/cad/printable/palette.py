"""Cohesive cool, slightly tech-y solid-color palette & file-scoped preview_colors.json exporter.

Every color rule in print/preview_colors.json is scoped with `"file": "<stl>"` so plinth/deck
rules NEVER bleed onto modular bldg_*.stl meshes, and building wall/roof splits align strictly
on body_h so zero diagonal wall triangles get mis-colored.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from .common import PRINT_DIR, load_context

RGB = tuple[float, float, float]

# ---------------------------------------------------------------------------
# Cool, slightly tech-y architectural solid-color palette (zero warm brown/olive/purple)
# ---------------------------------------------------------------------------
PLINTH_CHARCOAL: RGB = (0.13, 0.16, 0.21)    # Deep carbon-slate (#212936)
DISPLAY_BEZEL: RGB = (0.18, 0.22, 0.28)      # Brushed gunmetal-slate
SIDEWALK_STONE: RGB = (0.52, 0.56, 0.61)     # Cool architectural pewter-concrete
ROAD_ASPHALT: RGB = (0.19, 0.22, 0.27)       # Deep cool graphite asphalt
PARKING_ASPHALT: RGB = (0.27, 0.31, 0.37)    # Cool slate asphalt
ROAD_MARKING: RGB = (0.74, 0.80, 0.85)       # Crisp arctic-ice gray

MONUMENT_STONE: RGB = (0.67, 0.72, 0.77)     # Crisp cool limestone-titanium
MONUMENT_ROOF: RGB = (0.72, 0.41, 0.23)      # Muted burnt-orange / terracotta-amber accent

SYS_TOWN_BRASS: RGB = (0.28, 0.33, 0.40)     # Subtle tone-on-tone cool medium-dark gunmetal over plinth
CAR_IVORY: RGB = (0.74, 0.42, 0.23)          # Muted burnt-orange / terracotta-amber hero vintage car
CAR_TIRES: RGB = (0.15, 0.17, 0.21)
ARCH_STONE: RGB = (0.49, 0.55, 0.62)         # Cool pewter bridge stone
ARCH_ROOF: RGB = (0.18, 0.25, 0.36)          # Deep slate navy

# Street & plaza props palette (cool architectural tones + subtle burnt-orange accents)
BENCH_WOOD: RGB = (0.30, 0.42, 0.49)         # Cool steel-slate bench
PLANTER_STONE: RGB = (0.60, 0.65, 0.71)      # Cool concrete planter / balustrade / steps
HEDGE_GREEN: RGB = (0.18, 0.42, 0.40)        # Cool pine-teal topiary hedge
BOLLARD_STONE: RGB = (0.31, 0.36, 0.43)      # Dark brushed titanium
KIOSK_WALL: RGB = (0.58, 0.64, 0.70)         # Arctic stone kiosk
KIOSK_AWNING: RGB = (0.70, 0.40, 0.23)       # Subtle muted burnt-orange kiosk awning accent
PARKED_CAR_1: RGB = (0.68, 0.39, 0.23)       # Subtle terracotta-amber parked coupe accent
PARKED_CAR_2: RGB = (0.32, 0.40, 0.58)       # Cobalt-indigo coupe

# Internal hardware accents (visible in exploded view)
PULLEY_BRASS: RGB = (0.34, 0.64, 0.76)       # Anodized cyber-cyan pulley
ROLLER_STEEL: RGB = (0.68, 0.73, 0.79)       # Brushed steel rollers
BOGIE_RED: RGB = (0.24, 0.48, 0.58)          # Cool slate-teal bogie
HARNESS_TEAL: RGB = (0.20, 0.62, 0.66)       # Crisp cyber-teal under-deck LED wire harness & standoffs

# Engraved assembly label colors (high contrast on socket floors & building undersides)
LABEL_DECK_INK: RGB = (0.09, 0.12, 0.17)     # Crisp deep carbon-ink inside recessed socket floors
LABEL_BLDG_INK: RGB = (0.90, 0.70, 0.34)     # High-contrast warm amber-gold inside building peg undersides

# Cool, slightly tech-y architectural building wall colors (contrasted across neighbors)
W_STEEL_BLUE: RGB = (0.28, 0.42, 0.56)       # Cool steel blue
W_SLATE_TEAL: RGB = (0.23, 0.45, 0.49)       # Crisp slate teal
W_ARCTIC_STONE: RGB = (0.63, 0.68, 0.74)     # Cool silver-limestone
W_PEWTER: RGB = (0.46, 0.52, 0.59)           # Brushed pewter
W_INDIGO_SLATE: RGB = (0.29, 0.36, 0.52)     # Midnight indigo-slate
W_CYAN_GRAY: RGB = (0.37, 0.52, 0.57)        # Muted cyber cyan-gray
W_ICE_BLUE: RGB = (0.48, 0.58, 0.68)         # Pale glacier blue
W_CIVIC_TITANIUM: RGB = (0.41, 0.47, 0.55)   # LW civic titanium-slate

# Cool dark architectural roof colors
R_GUNMETAL: RGB = (0.19, 0.23, 0.29)         # Deep gunmetal
R_NAVY: RGB = (0.17, 0.25, 0.38)             # Deep slate navy
R_DARK_TEAL: RGB = (0.16, 0.35, 0.40)        # Dark oxidized teal
R_CHARCOAL_BLUE: RGB = (0.24, 0.29, 0.36)    # Cool blue-charcoal

# Rooftop PCB hardware greeble accents (toggled automatically by blender.pcb_rooftops.ENABLE_PCB_ROOFTOPS)
PCB_ROOFTOP_COLORS: dict[str, RGB] = {
    "heatsink": (0.58, 0.63, 0.69),          # Brushed anodized aluminum cooling fins
    "ic_silicon": (0.11, 0.13, 0.17),        # Matte dark-silicon QFP epoxy package
    "ic_leads": (0.74, 0.78, 0.83),          # Bright tin-silver perimeter leads
    "cap_can": (0.62, 0.68, 0.74),           # Brushed electrolytic aluminum can
    "cap_collar": (0.14, 0.17, 0.22),        # Deep charcoal rubber base collar
    "smd_body": (0.13, 0.16, 0.21),          # Matte dark SMD ceramic body
    "smd_cap": (0.74, 0.78, 0.83),           # Solder-tin SMD end-caps
    "header_shroud": (0.12, 0.15, 0.20),     # Dark polymer shrouded header housing
    "header_pin": (0.78, 0.60, 0.30),        # Warm muted gold/copper header pins
    "crystal_can": (0.74, 0.79, 0.84),       # Brushed silver-titanium oscillator crystal can
}

# Keep legacy aliases exported cleanly if referenced
CLOCK_DIAL: RGB = MONUMENT_STONE
CLOCK_HANDS: RGB = PLINTH_CHARCOAL
LAMP_POST: RGB = PLINTH_CHARCOAL
LAMP_LANTERN: RGB = SYS_TOWN_BRASS
W_WARM_STONE: RGB = W_ARCTIC_STONE
R_SLATE: RGB = R_NAVY

BUILDING_COLORS: dict[str, tuple[RGB, RGB]] = {
    # Civic load pair
    "LW": (W_CIVIC_TITANIUM, R_NAVY),
    "LE": (W_STEEL_BLUE, R_DARK_TEAL),
    # 10 Workspace stops
    "stop-1": (W_ICE_BLUE, R_NAVY),
    "stop-2": (W_INDIGO_SLATE, R_GUNMETAL),
    "stop-3": (W_ARCTIC_STONE, R_NAVY),
    "stop-4": (W_STEEL_BLUE, R_GUNMETAL),
    "stop-5": (W_CYAN_GRAY, R_NAVY),
    "stop-6": (W_ICE_BLUE, R_DARK_TEAL),
    "stop-7": (W_PEWTER, R_GUNMETAL),
    "stop-8": (W_ARCTIC_STONE, R_DARK_TEAL),
    "stop-9": (W_SLATE_TEAL, R_NAVY),
    "stop-10": (W_STEEL_BLUE, R_GUNMETAL),
    # 13 Main fillers
    "T": (W_SLATE_TEAL, R_DARK_TEAL),
    "B": (W_CYAN_GRAY, R_GUNMETAL),
    "W8": (W_ICE_BLUE, R_NAVY),
    "B1": (W_STEEL_BLUE, R_CHARCOAL_BLUE),
    "W2": (W_SLATE_TEAL, R_DARK_TEAL),
    "N9": (W_PEWTER, R_GUNMETAL),
    "E9": (W_ICE_BLUE, R_CHARCOAL_BLUE),
    "E7": (W_SLATE_TEAL, R_DARK_TEAL),
    "W4": (W_ARCTIC_STONE, R_NAVY),
    "S5": (W_ICE_BLUE, R_DARK_TEAL),
    "BR": (W_INDIGO_SLATE, R_GUNMETAL),
    "RF": (W_CYAN_GRAY, R_NAVY),
    "BM": (W_STEEL_BLUE, R_CHARCOAL_BLUE),
    # 8 Apron fillers
    "P1": (W_SLATE_TEAL, R_NAVY),
    "P2": (W_ICE_BLUE, R_GUNMETAL),
    "P3": (W_STEEL_BLUE, R_CHARCOAL_BLUE),
    "P4": (W_ICE_BLUE, R_NAVY),
    "P5": (W_PEWTER, R_GUNMETAL),
    "P7": (W_STEEL_BLUE, R_CHARCOAL_BLUE),
    "P8": (W_INDIGO_SLATE, R_GUNMETAL),
    "F4": (W_CYAN_GRAY, R_DARK_TEAL),
}


def scad_color(rgb: RGB, expr: str) -> str:
    return f"color([{rgb[0]:.3f}, {rgb[1]:.3f}, {rgb[2]:.3f}]) {{\n{expr}\n}}"


def _roof_height_for(b) -> float:
    if b.roof == "mansard":
        return min(max(b.h * 0.20, 3.0), 5.6)
    if b.roof == "tower":
        return min(max(b.h * 0.14, 3.4), 4.2)
    if b.roof == "stepped":
        return min(max(b.h * 0.12, 2.4), 3.6)
    if b.roof in ("gable_x", "gable_y"):
        span = b.d if b.roof == "gable_x" else b.w
        return min(max(span * 0.32, 2.4), b.h * 0.38, 4.4)
    return min(max(min(b.w, b.d) * 0.30, 2.4), b.h * 0.36, 4.2)


def generate_preview_colors_json(out_path: Path | None = None) -> Path:
    """Build file-scoped last-match-wins color rules and write print/preview_colors.json atomically."""
    from .city import (
        ASSEMBLY_CODES,
        BUILDING_GROUPS,
        PEG_HEIGHT,
        SOCKET_DEPTH,
        _city_building_specs,
        _led_and_label_layout,
        rotate_xy,
        rotated_aabb,
    )

    L, _hw, drive = load_context()
    target = out_path or (PRINT_DIR / "preview_colors.json")
    target.parent.mkdir(parents=True, exist_ok=True)

    rules: list[dict] = []

    def add_rule(name: str, file_name: str, mn: list[float], mx: list[float], col: RGB) -> None:
        rules.append(
            {
                "name": name,
                "file": file_name,
                "min": [round(float(v), 3) for v in mn],
                "max": [round(float(v), 3) for v in mx],
                "color": [round(float(c), 3) for c in col],
            }
        )

    pose = L.display_pose
    low_x, high_x = L.apron_ramp_low_x, L.apron_ramp_high_x

    # ------------------------------------------------------------------
    # 1. plinth_base.stl (strictly file-scoped -> NEVER bleeds onto apron buildings!)
    # ------------------------------------------------------------------
    add_rule("plinth-body", "plinth_base.stl", [-5, -30, -5], [155, 85, 45], PLINTH_CHARCOAL)
    add_rule(
        "display-bezel",
        "plinth_base.stl",
        [pose["x"] - 2.1, -25.0, -0.5],
        [pose["x"] + pose["w"] + 0.1, 0.2, 40.0],
        DISPLAY_BEZEL,
    )

    # ------------------------------------------------------------------
    # 2. city_deck_main.stl & city_deck_apron.stl (roads, sidewalks, retaining walls, props, SYS-TOWN plaque)
    # ------------------------------------------------------------------
    deck = "city_deck_main.stl"
    # Base fallback: deep carbon-slate for retaining walls, under-deck skirt & socket interiors
    add_rule("deck-retaining-base", deck, [-5, -25, -5], [155, 85, 39.15], PLINTH_CHARCOAL)
    # Lower apron horizontal decks
    add_rule("deck-apron-left", deck, [-0.5, -20.5, 14.7], [pose["x"] + 0.1, -0.02, 16.9], SIDEWALK_STONE)
    add_rule("deck-apron-right", deck, [pose["x"] + pose["w"] - 0.1, -20.5, 14.7], [L.apron_terrace_x + 0.1, -0.02, 16.9], SIDEWALK_STONE)
    # Apron ramp sidewalks & support walls (x=89..122 sloped ramp + x=122..133.35 level 90° curve).
    # Because PrintablePanel nudges sample points 0.15 mm inward along face normals:
    #   - Front vertical support wall (y=-9.0) nudges to y=-8.85 -> stays PLINTH_CHARCOAL (< -8.60)
    #   - Top 2 mm south sidewalk (y=-9..-7, centroids -8.33 & -7.67) + curb riser (-7.15) -> SIDEWALK_STONE
    curve_x = float(L.right_exit["x"]) - 3.0  # 122.0
    add_rule("deck-ramp-south-walk", deck, [low_x - 0.02, -8.60, 16.50], [curve_x + 0.02, -7.01, 40.90], SIDEWALK_STONE)
    # Level curved upper terrace sidewalk cap (x=122..133.4, y=-9.5..0.0, z=40.0..40.8)
    add_rule("deck-ramp-top-walk", deck, [curve_x - 0.05, -9.5, 39.95], [L.apron_terrace_x + 0.2, 0.1, 41.0], SIDEWALK_STONE)
    # Main city deck, left terrace & east high apron ground/sidewalks
    add_rule("deck-sidewalks-ground", deck, [-0.5, -20.5, 39.15], [150.5, 80.5, 47.5], SIDEWALK_STONE)
    # Keep level curved upper ramp support wall dark charcoal below z=39.95
    add_rule("deck-ramp-top-support", deck, [curve_x - 0.05, -9.5, 16.85], [L.apron_terrace_x - 0.1, -0.02, 39.95], PLINTH_CHARCOAL)

    # Roads (dark cool graphite asphalt — placed AFTER all sidewalk rules so zero ramps get overwritten!)
    r = L.road
    add_rule("road-cycle-front", deck, [r["left"], r["front"], 39.35], [r["right"], r["front"] + r["width"], 40.48], ROAD_ASPHALT)
    add_rule("road-cycle-back", deck, [r["left"], r["back"] - r["width"], 39.35], [r["right"], r["back"], 40.48], ROAD_ASPHALT)
    add_rule("road-cycle-left", deck, [r["left"], r["front"], 39.35], [r["left"] + r["width"], r["back"], 40.48], ROAD_ASPHALT)
    add_rule("road-cycle-right", deck, [r["right"] - r["width"], r["front"], 39.35], [r["right"], r["back"], 40.48], ROAD_ASPHALT)
    re = L.right_exit
    add_rule("road-exit-front-right", deck, [re["x"], -7.0, 39.35], [re["x"] + re["w"], re["y"] + re["d"], 40.48], ROAD_ASPHALT)
    # Level 90° upper curve road (x=122..132, y=-7..3, z=40.3) connecting straight ramp into right exit!
    add_rule("road-exit-upper-curve", deck, [curve_x - 0.02, -7.0, 39.95], [re["x"] + re["w"], L.apron_curve_start_y + 0.05, 40.48], ROAD_ASPHALT)
    fx, fy, fr = L.front_right_fillet
    add_rule("road-front-right-fillet", deck, [fx, fy, 39.35], [fx + fr, r["front"] + r["width"], 40.48], ROAD_ASPHALT)
    le_ex = L.left_exit
    add_rule("road-exit-left-high", deck, [-0.5, le_ex["y"], 45.8], [40.2, le_ex["y"] + le_ex["d"], 46.48], ROAD_ASPHALT)
    add_rule("road-exit-left-low", deck, [47.8, le_ex["y"], 39.35], [le_ex["x"] + le_ex["w"], le_ex["y"] + le_ex["d"], 40.48], ROAD_ASPHALT)
    # Higher left-terrace ramp road (x=40..48, y=16..23, z=40.3..46.3): single clean Y-scoped box matches 100% of road faces!
    add_rule("road-exit-left-ramp", deck, [39.95, le_ex["y"] + 0.05, 40.05], [48.05, le_ex["y"] + le_ex["d"] - 0.05, 46.55], ROAD_ASPHALT)
    add_rule("road-apron-front", deck, [79.0, -20.5, 15.8], [86.0, -6.5, 16.48], ROAD_ASPHALT)
    add_rule("road-apron-cross-low", deck, [79.0, -7.0, 15.8], [low_x + 0.2, -0.05, 16.48], ROAD_ASPHALT)
    # Sloped lower apron ramp road (x=89..122, y=-7..0, z=16.3..40.3): placed AFTER deck-sidewalks-ground!
    add_rule("road-apron-ramp", deck, [low_x - 0.02, -6.99, 16.15], [curve_x + 0.02, -0.02, 40.50], ROAD_ASPHALT)

    # Parking lot + crisp white stall divider lines & entry bar (accounts for 0.15 mm inward normal nudge!)
    for lot in L.data.get("parking", []):
        px_l, py_l, pw_l, pd_l = float(lot["x"]), float(lot["y"]), float(lot["w"]), float(lot["d"])
        pz = L.walk_z(px_l + pw_l / 2.0)
        stalls = int(lot.get("stalls", 4))
        add_rule("parking-lot", deck, [px_l + 0.05, py_l + 0.05, pz - 0.85], [px_l + pw_l - 0.05, py_l + pd_l - 0.05, pz + 0.8], PARKING_ASPHALT)
        stall_w = pw_l / stalls
        z_lot = pz - 0.20
        for k in range(1, stalls):
            add_rule(
                f"parking-stall-line-{k}",
                deck,
                [px_l + k * stall_w - 0.36, py_l + 2.15, z_lot - 0.10],
                [px_l + k * stall_w + 0.36, py_l + pd_l - 0.35, z_lot + 0.30],
                ROAD_MARKING,
            )
        add_rule(
            "parking-entry-line",
            deck,
            [px_l + 0.35, py_l + 1.45, z_lot - 0.10],
            [px_l + pw_l - 0.35, py_l + 2.20, z_lot + 0.30],
            ROAD_MARKING,
        )

    # Street & plaza props on city_deck.stl
    z_main = float(L.plinth["h"]) + L.curb
    z_road = float(L.plinth["h"]) + L.road_h
    z_terr = z_main + float(L.left_terrace["rise"])
    z_apron = float(L.apron["h"]) + L.curb

    # Plain white crosswalk & exit stop bars sitting 0.20 mm above the road.
    for k in range(-2, 3):
        cx_bar = 94.0 + k * 1.55
        add_rule(f"crosswalk-{k+3}", deck, [cx_bar - 0.42, 16.85, z_road - 0.10], [cx_bar + 0.42, 22.15, z_road + 0.30], ROAD_MARKING)
    add_rule("stopbar-left", deck, [48.05, 16.85, z_road - 0.10], [48.90, 22.15, z_road + 0.30], ROAD_MARKING)
    add_rule("stopbar-right", deck, [125.85, 7.95, z_road - 0.10], [131.15, 8.80, z_road + 0.30], ROAD_MARKING)

    add_rule("parked-car-1", deck, [5.0, 27.9, z_terr - 0.1], [10.0, 36.1, z_terr + 3.6], PARKED_CAR_1)
    add_rule("parked-car-2", deck, [19.0, 28.1, z_terr - 0.1], [24.0, 36.3, z_terr + 3.6], PARKED_CAR_2)
    for idx, (bx, by) in enumerate([(84.2, 26.8), (103.8, 26.8), (84.2, 51.2), (103.8, 51.2), (130.5, 72.0)]):
        add_rule(f"bench-{idx+1}", deck, [bx - 2.3, by - 0.9, z_main + 0.05], [bx + 2.3, by + 0.9, z_main + 2.2], BENCH_WOOD)
    add_rule("bench-se", deck, [147.0 - 0.9, 8.8 - 2.3, z_main + 0.05], [147.0 + 0.9, 8.8 + 2.3, z_main + 2.2], BENCH_WOOD)

    planters = [
        (79.4, 28.4, z_main, 2.8, 2.0), (79.4, 49.6, z_main, 2.8, 2.0),
        (109.6, 28.4, z_main, 2.8, 2.0), (94.0, 51.4, z_main, 4.4, 2.0),
        (4.2, 48.0, z_terr, 3.0, 2.4), (31.2, 48.0, z_terr, 3.0, 2.4),
        (22.2, 5.6, z_terr, 2.8, 2.0), (32.8, 5.6, z_terr, 2.8, 2.0),
        (130.5, 67.2, z_main, 3.6, 2.0),
        (141.0, 2.8, z_main, 4.6, 2.0),
        (136.5, -16.2, z_main, 2.8, 1.8), (145.5, -16.2, z_main, 2.8, 1.8),
    ]
    for idx, (px, py, pz, pw_p, pd_p) in enumerate(planters):
        add_rule(f"planter-stone-{idx+1}", deck, [px - pw_p / 2 - 0.2, py - pd_p / 2 - 0.2, pz + 0.02], [px + pw_p / 2 + 0.2, py + pd_p / 2 + 0.2, pz + 1.0], PLANTER_STONE)
        add_rule(f"planter-hedge-{idx+1}", deck, [px - pw_p / 2 - 0.1, py - pd_p / 2 - 0.1, pz + 1.0], [px + pw_p / 2 + 0.1, py + pd_p / 2 + 0.1, pz + 2.4], HEDGE_GREEN)

    for idx, (bx, by) in enumerate([(88.6, 25.6), (90.8, 25.6), (97.2, 25.6), (99.4, 25.6), (109.4, 34.5), (109.4, 43.5), (133.6, 8.0), (133.6, 12.5)]):
        add_rule(f"bollard-{idx+1}", deck, [bx - 0.8, by - 0.8, z_main + 0.05], [bx + 0.8, by + 0.8, z_main + 2.1], BOLLARD_STONE)

    # 5 cybernetic telemetry pylons (dark titanium body + muted burnt-orange beacon cap!)
    for idx, (px_p, py_p, ph_p) in enumerate([
        (53.5, 6.5, 3.8), (52.5, 71.5, 3.8), (130.5, 76.2, 3.6), (120.5, 36.5, 2.9), (134.8, 3.0, 3.4),
    ]):
        cap_z = z_main + (ph_p - 0.72)
        add_rule(f"cyber-pylon-body-{idx+1}", deck, [px_p - 1.25, py_p - 1.25, z_main + 0.02], [px_p + 1.25, py_p + 1.25, cap_z], BOLLARD_STONE)
        add_rule(f"cyber-pylon-cap-{idx+1}", deck, [px_p - 1.15, py_p - 1.15, cap_z], [px_p + 1.15, py_p + 1.15, z_main + ph_p + 0.3], MONUMENT_ROOF)

    add_rule("kiosk-walls", deck, [24.8, 3.8, z_terr + 0.05], [30.2, 7.6, z_terr + 2.85], KIOSK_WALL)
    add_rule("kiosk-awning", deck, [24.5, 3.5, z_terr + 2.85], [30.5, 7.9, z_terr + 4.6], KIOSK_AWNING)
    add_rule("lw-civic-steps", deck, [6.9, 45.9, z_terr + 0.02], [29.1, 50.1, z_terr + 1.1], PLANTER_STONE)
    # Stop-10 / LE alley staircase + stepped cheek walls (last-match over sidewalk stone).
    add_rule("stop10-le-staircase", deck, [38.90, 50.45, z_main - 0.05], [48.05, 54.55, z_terr + 1.15], PLANTER_STONE)
    add_rule("balustrade-terr-front", deck, [19.7, 0.1, z_terr + 0.05], [35.3, 1.7, z_terr + 2.0], PLANTER_STONE)
    add_rule("balustrade-terr-ramp", deck, [46.0, 25.7, z_terr + 0.05], [47.6, 36.8, z_terr + 2.0], PLANTER_STONE)
    add_rule("balustrade-apron-f4", deck, [134.0, -19.9, z_main + 0.05], [149.2, -18.3, z_main + 2.0], PLANTER_STONE)
    add_rule("balustrade-apron-w", deck, [16.2, -19.9, z_apron + 0.05], [21.6, -18.3, z_apron + 2.0], PLANTER_STONE)
    add_rule("sys-town-letters-top", deck, [78.4, -1.15, 33.55], [113.8, -0.05, 40.05], SYS_TOWN_BRASS)
    add_rule("sys-town-bottom-rails", deck, [78.4, -1.05, 30.30], [106.8, -0.05, 33.55], SYS_TOWN_BRASS)

    # Paint ALL engraved deck socket assembly codes (main deck, left terrace, and apron!) in crisp dark ink
    spec_by_id = {b.bid: b for b in _city_building_specs(L)}

    def _lbl_xy_box(code_str: str, cx_l: float, cy_l: float, ch_l: float, stroke_l: float) -> tuple[float, float, float, float]:
        tw = len(code_str) * (ch_l * 0.64) + max(0, len(code_str) - 1) * (stroke_l * 0.85) + stroke_l
        th = ch_l + stroke_l
        return (cx_l - tw / 2.0 - 0.10, cy_l - th / 2.0 - 0.10, cx_l + tw / 2.0 + 0.10, cy_l + th / 2.0 + 0.10)

    # Monument 'M' socket label
    mon_d = L.monument
    z_mon_sock = z_main - SOCKET_DEPTH
    mx0, my0, mx1, my1 = _lbl_xy_box("M", float(mon_d["cx"]), float(mon_d["cy"]) - 5.2, 3.0, 0.68)
    add_rule("deck-label-M", deck, [mx0, my0, z_mon_sock - 0.72], [mx1, my1, z_mon_sock - 0.18], LABEL_DECK_INK)

    for bid, code in ASSEMBLY_CODES.items():
        if bid == "MON" or bid not in spec_by_id:
            continue
        b = spec_by_id[bid]
        _led, lbl_spec = _led_and_label_layout(
            b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot, code, rot_deg=b.rot_deg,
        )
        if not lbl_spec:
            continue
        tcx, tcy, ch = lbl_spec
        st_w = 0.46 if ch < 1.30 else 0.62
        lx0, ly0, lx1, ly1 = _lbl_xy_box(code, tcx, tcy, ch, st_w)
        if abs(b.rot_deg) > 1e-12:
            cx, cy = b.x + b.w / 2.0, b.y + b.d / 2.0
            corners = ((lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1))
            pts = [rotate_xy(px, py, cx, cy, b.rot_deg) for px, py in corners]
            lx0, ly0 = min(p[0] for p in pts), min(p[1] for p in pts)
            lx1, ly1 = max(p[0] for p in pts), max(p[1] for p in pts)
        z_sock = b.z_base - SOCKET_DEPTH
        add_rule(f"deck-label-{bid}", deck, [lx0, ly0, z_sock - 0.72], [lx1, ly1, z_sock - 0.18], LABEL_DECK_INK)

    rules.extend([{**rule, "file": "city_deck_apron.stl"} for rule in list(rules) if rule.get("file") == deck])

    # ------------------------------------------------------------------
    # 3. Modular bldg_*.stl Blocks (strictly file-scoped! Zero diagonal bleed or dark apron frames!)
    # ------------------------------------------------------------------
    lw = L.load_west
    lw_z = L.walk_z(lw["x"] + lw["w"] / 2.0)

    for group_name, members in BUILDING_GROUPS.items():
        stl_file = f"{group_name}.stl"
        # Clean monument rule
        if members == ["MON"]:
            mp = L.monument_pose
            add_rule("monument-stone", stl_file, [-5, -25, 0], [155, 85, mp["roof_z"] + 2.12], MONUMENT_STONE)
            add_rule("monument-roof", stl_file, [-5, -25, mp["roof_z"] + 2.12], [155, 85, mp["top"] + 2.0], MONUMENT_ROOF)
            z_mon_peg = z_main - PEG_HEIGHT
            add_rule("monument-label-M", stl_file, [mx0, my0, z_mon_peg + 0.18], [mx1, my1, z_mon_peg + 0.72], LABEL_BLDG_INK)
            continue

        # For single-building blocks, use generous full-file wall fallback + strict Z roof cutoff above cornice.
        # For multi-building blocks, bound every house tightly to its exact footprint (zero XY padding!)
        # so inward-nudged face normals never bleed roof/wall colors across shared walls!
        is_single = len(members) == 1
        from blender.pcb_rooftops import ENABLE_PCB_ROOFTOPS, get_pcb_rooftop_color_boxes
        for bid in members:
            if bid == "LW":
                w_col, r_col = BUILDING_COLORS["LW"]
                roof_split = lw_z + float(lw["h"]) - 5.5 + 0.02
                add_rule("LW-walls", stl_file, [lw["x"], lw["y"], lw_z - 2.0], [lw["x"] + lw["w"], lw["y"] + lw["d"], roof_split], w_col)
                add_rule("LW-roof", stl_file, [lw["x"], lw["y"], roof_split], [lw["x"] + lw["w"], lw["y"] + lw["d"], lw_z + float(lw["h"]) + 5.0], r_col)
                if ENABLE_PCB_ROOFTOPS:
                    for suf, bmin, bmax, tag in get_pcb_rooftop_color_boxes(
                        "LW", float(lw["x"]), float(lw["y"]), float(lw["w"]), float(lw["d"]), float(lw["h"]), lw_z, "lw",
                    ):
                        add_rule(f"LW-{suf}", stl_file, bmin, bmax, PCB_ROOFTOP_COLORS[tag])
            else:
                b = spec_by_id[bid]
                w_col, r_col = BUILDING_COLORS.get(bid, (W_ARCTIC_STONE, R_NAVY))
                rh = _roof_height_for(b)
                # Split strictly above body_h (0.02 mm above cornice base) so ZERO vertical wall triangles cross into roof color!
                roof_split = b.z_base + (b.h - rh) + 0.02
                mx0, my0, mx1, my1 = rotated_aabb(b.x, b.y, b.w, b.d, b.rot_deg)
                if is_single:
                    add_rule(f"{bid}-walls", stl_file, [-5, -25, -5], [155, 85, roof_split], w_col)
                    add_rule(f"{bid}-roof", stl_file, [-5, -25, roof_split], [155, 85, b.z_base + b.h + 5.0], r_col)
                else:
                    add_rule(f"{bid}-walls", stl_file, [mx0, my0, b.z_base - 2.0], [mx1, my1, roof_split], w_col)
                    add_rule(f"{bid}-roof", stl_file, [mx0, my0, roof_split], [mx1, my1, b.z_base + b.h + 5.0], r_col)
                if ENABLE_PCB_ROOFTOPS:
                    for suf, bmin, bmax, tag in get_pcb_rooftop_color_boxes(
                        b.bid, b.x, b.y, b.w, b.d, b.h, b.z_base, b.roof,
                    ):
                        add_rule(f"{bid}-{suf}", stl_file, bmin, bmax, PCB_ROOFTOP_COLORS[tag])
                # Paint engraved underside peg label in crisp high-contrast amber-gold!
                code = ASSEMBLY_CODES.get(bid)
                if code:
                    _led, lbl_spec = _led_and_label_layout(
                        b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot, code, rot_deg=b.rot_deg,
                    )
                    if lbl_spec:
                        tcx, tcy, ch = lbl_spec
                        st_w = 0.46 if ch < 1.30 else 0.62
                        lx0, ly0, lx1, ly1 = _lbl_xy_box(code, tcx, tcy, ch, st_w)
                        if abs(b.rot_deg) > 1e-12:
                            cx, cy = b.x + b.w / 2.0, b.y + b.d / 2.0
                            corners = ((lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1))
                            pts = [rotate_xy(px, py, cx, cy, b.rot_deg) for px, py in corners]
                            lx0, ly0 = min(p[0] for p in pts), min(p[1] for p in pts)
                            lx1, ly1 = max(p[0] for p in pts), max(p[1] for p in pts)
                        z_peg = b.z_base - PEG_HEIGHT
                        add_rule(f"{bid}-label-{code}", stl_file, [lx0, ly0, z_peg + 0.18], [lx1, ly1, z_peg + 0.72], LABEL_BLDG_INK)

    # ------------------------------------------------------------------
    # 4. Separate Mechanical & Architectural Parts (file-scoped)
    # ------------------------------------------------------------------
    add_rule("pulley-20t", "pulley_20t.stl", [-5, -25, -5], [155, 85, 85], PULLEY_BRASS)
    add_rule("corner-rollers", "corner_rollers.stl", [-5, -25, -5], [155, 85, 85], ROLLER_STEEL)
    add_rule("bogie", "bogie.stl", [-5, -25, -5], [155, 85, 85], BOGIE_RED)
    add_rule("led-harness", "led_harness.stl", [-5, -25, -5], [155, 85, 85], HARNESS_TEAL)
    add_rule("arch-stone", "arches.stl", [-5, -25, -5], [155, 85, 55.22], ARCH_STONE)
    add_rule("arch-skybridge-roof", "arches.stl", [108, 51, 55.22], [118, 66, 58.0], ARCH_ROOF)

    car = L.car
    cz = float(L.plinth["h"]) + L.road_h
    add_rule("car-body", "car.stl", [-5, -25, -5], [155, 85, 85], CAR_IVORY)
    for wx in (-3.35, 3.35):
        for wy in (-2.65, 2.65):
            add_rule(
                f"car-wheel-{wx:+.0f}-{wy:+.0f}",
                "car.stl",
                [car["cx"] + wx - 1.15, car["cy"] + wy - 0.45, cz - 0.1],
                [car["cx"] + wx + 1.15, car["cy"] + wy + 0.45, cz + 1.4],
                CAR_TIRES,
            )

    payload = json.dumps({"rules": rules}, indent=2) + "\n"
    tmp_path = target.parent / f".{target.name}.tmp"
    tmp_path.write_text(payload, encoding="utf-8")
    os.replace(tmp_path, target)
    return target
