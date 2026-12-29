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
from .road_marks import road_mark_specs

RGB = tuple[float, float, float]

# ---------------------------------------------------------------------------
# Named palette presets (switch via ACTIVE_PALETTE or DIORAMA_PALETTE env var)
# ---------------------------------------------------------------------------
ACTIVE_PALETTE: str = "paris-atelier"

PALETTES: dict[str, dict[str, RGB]] = {
    # Original baseline: cool, slightly tech-y architectural solid-color palette
    "cool-tech": {
        "PLINTH_CHARCOAL": (0.13, 0.16, 0.21),
        "DISPLAY_BEZEL": (0.18, 0.22, 0.28),
        "SIDEWALK_STONE": (0.52, 0.56, 0.61),
        "ROAD_ASPHALT": (0.19, 0.22, 0.27),
        "PARKING_ASPHALT": (0.27, 0.31, 0.37),
        "MONUMENT_STONE": (0.67, 0.72, 0.77),
        "MONUMENT_ROOF": (0.72, 0.41, 0.23),
        "SYS_TOWN_BRASS": (0.58, 0.66, 0.74),    # Brushed steel-titanium trim
        "CAR_IVORY": (0.74, 0.42, 0.23),
        "CAR_TIRES": (0.15, 0.17, 0.21),
        "ARCH_STONE": (0.49, 0.55, 0.62),
        "ARCH_ROOF": (0.18, 0.25, 0.36),
        "BENCH_WOOD": (0.30, 0.42, 0.49),
        "PLANTER_STONE": (0.60, 0.65, 0.71),
        "HEDGE_GREEN": (0.18, 0.42, 0.40),
        "BOLLARD_STONE": (0.31, 0.36, 0.43),
        "KIOSK_WALL": (0.58, 0.64, 0.70),
        "KIOSK_AWNING": (0.70, 0.40, 0.23),
        "PARKED_CAR_1": (0.68, 0.39, 0.23),
        "PARKED_CAR_2": (0.32, 0.40, 0.58),
        "PULLEY_BRASS": (0.34, 0.64, 0.76),
        "ROLLER_STEEL": (0.68, 0.73, 0.79),
        "BOGIE_RED": (0.24, 0.48, 0.58),
        "HARNESS_TEAL": (0.20, 0.62, 0.66),
        "LABEL_DECK_INK": (0.09, 0.12, 0.17),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.28, 0.42, 0.56),
        "W_SLATE_TEAL": (0.23, 0.45, 0.49),
        "W_ARCTIC_STONE": (0.63, 0.68, 0.74),
        "W_PEWTER": (0.46, 0.52, 0.59),
        "W_INDIGO_SLATE": (0.29, 0.36, 0.52),
        "W_CYAN_GRAY": (0.37, 0.52, 0.57),
        "W_ICE_BLUE": (0.48, 0.58, 0.68),
        "W_CIVIC_TITANIUM": (0.41, 0.47, 0.55),
        "R_GUNMETAL": (0.19, 0.23, 0.29),
        "R_NAVY": (0.17, 0.25, 0.38),
        "R_DARK_TEAL": (0.16, 0.35, 0.40),
        "R_CHARCOAL_BLUE": (0.24, 0.29, 0.36),
    },
    # Palette #1 (saved): Warm European Old-Town (muted storybook plaster, terracotta, sage & ochre)
    "warm-old-town": {
        "PLINTH_CHARCOAL": (0.14, 0.13, 0.12),
        "DISPLAY_BEZEL": (0.20, 0.19, 0.18),
        "SIDEWALK_STONE": (0.61, 0.58, 0.53),
        "ROAD_ASPHALT": (0.19, 0.19, 0.20),
        "PARKING_ASPHALT": (0.28, 0.27, 0.27),
        "MONUMENT_STONE": (0.78, 0.74, 0.67),
        "MONUMENT_ROOF": (0.66, 0.34, 0.24),
        "SYS_TOWN_BRASS": (0.72, 0.57, 0.32),
        "CAR_IVORY": (0.64, 0.20, 0.22),
        "CAR_TIRES": (0.14, 0.14, 0.15),
        "ARCH_STONE": (0.68, 0.64, 0.57),
        "ARCH_ROOF": (0.26, 0.42, 0.38),
        "BENCH_WOOD": (0.44, 0.30, 0.20),
        "PLANTER_STONE": (0.70, 0.66, 0.60),
        "HEDGE_GREEN": (0.25, 0.39, 0.26),
        "BOLLARD_STONE": (0.28, 0.27, 0.26),
        "KIOSK_WALL": (0.76, 0.71, 0.63),
        "KIOSK_AWNING": (0.65, 0.29, 0.24),
        "PARKED_CAR_1": (0.78, 0.74, 0.64),
        "PARKED_CAR_2": (0.28, 0.38, 0.46),
        "PULLEY_BRASS": (0.74, 0.58, 0.28),
        "ROLLER_STEEL": (0.68, 0.70, 0.72),
        "BOGIE_RED": (0.64, 0.26, 0.22),
        "HARNESS_TEAL": (0.24, 0.52, 0.48),
        "LABEL_DECK_INK": (0.10, 0.09, 0.09),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.40, 0.49, 0.56),
        "W_SLATE_TEAL": (0.45, 0.54, 0.46),
        "W_ARCTIC_STONE": (0.76, 0.72, 0.65),
        "W_PEWTER": (0.58, 0.53, 0.50),
        "W_INDIGO_SLATE": (0.66, 0.46, 0.43),
        "W_CYAN_GRAY": (0.74, 0.63, 0.43),
        "W_ICE_BLUE": (0.70, 0.67, 0.60),
        "W_CIVIC_TITANIUM": (0.54, 0.51, 0.47),
        "R_GUNMETAL": (0.25, 0.22, 0.21),
        "R_NAVY": (0.62, 0.35, 0.26),
        "R_DARK_TEAL": (0.29, 0.45, 0.41),
        "R_CHARCOAL_BLUE": (0.31, 0.36, 0.42),
    },
    # Palette #2: Midnight Noir (deep moody dark stone, oxblood, petrol & brushed brass)
    "midnight-noir": {
        "PLINTH_CHARCOAL": (0.09, 0.10, 0.12),
        "DISPLAY_BEZEL": (0.14, 0.15, 0.18),
        "SIDEWALK_STONE": (0.38, 0.40, 0.44),
        "ROAD_ASPHALT": (0.13, 0.14, 0.16),
        "PARKING_ASPHALT": (0.20, 0.21, 0.24),
        "MONUMENT_STONE": (0.66, 0.65, 0.62),
        "MONUMENT_ROOF": (0.22, 0.39, 0.37),
        "SYS_TOWN_BRASS": (0.76, 0.74, 0.68),    # Brushed silver-champagne trim
        "CAR_IVORY": (0.86, 0.84, 0.78),
        "CAR_TIRES": (0.11, 0.11, 0.13),
        "ARCH_STONE": (0.42, 0.44, 0.48),
        "ARCH_ROOF": (0.16, 0.20, 0.26),
        "BENCH_WOOD": (0.34, 0.24, 0.18),
        "PLANTER_STONE": (0.48, 0.49, 0.52),
        "HEDGE_GREEN": (0.16, 0.31, 0.24),
        "BOLLARD_STONE": (0.22, 0.23, 0.26),
        "KIOSK_WALL": (0.50, 0.49, 0.47),
        "KIOSK_AWNING": (0.52, 0.20, 0.22),
        "PARKED_CAR_1": (0.56, 0.20, 0.22),
        "PARKED_CAR_2": (0.22, 0.32, 0.42),
        "PULLEY_BRASS": (0.78, 0.63, 0.34),
        "ROLLER_STEEL": (0.64, 0.66, 0.70),
        "BOGIE_RED": (0.56, 0.22, 0.22),
        "HARNESS_TEAL": (0.20, 0.48, 0.46),
        "LABEL_DECK_INK": (0.07, 0.08, 0.10),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.23, 0.30, 0.38),      # Deep midnight slate
        "W_SLATE_TEAL": (0.20, 0.34, 0.34),      # Moody petrol-teal
        "W_ARCTIC_STONE": (0.54, 0.52, 0.49),    # Smoked limestone
        "W_PEWTER": (0.36, 0.34, 0.38),          # Charcoal-plum stone
        "W_INDIGO_SLATE": (0.44, 0.23, 0.25),    # Dark oxblood brick
        "W_CYAN_GRAY": (0.46, 0.40, 0.32),       # Weathered bronze-taupe
        "W_ICE_BLUE": (0.34, 0.38, 0.43),        # Stormy pewter-blue
        "W_CIVIC_TITANIUM": (0.29, 0.31, 0.35),  # Dark civic granite
        "R_GUNMETAL": (0.14, 0.15, 0.18),        # Wet obsidian slate
        "R_NAVY": (0.16, 0.21, 0.30),            # Deep night indigo
        "R_DARK_TEAL": (0.17, 0.32, 0.31),       # Tarnished verdigris copper
        "R_CHARCOAL_BLUE": (0.26, 0.19, 0.18),   # Dark burnt umber
    },
    # Palette #3: Copenhagen Nyhavn (Nordic harbor facades, oxidized copper & dark slate roofs)
    "copenhagen-nyhavn": {
        "PLINTH_CHARCOAL": (0.11, 0.13, 0.17),
        "DISPLAY_BEZEL": (0.16, 0.19, 0.24),
        "SIDEWALK_STONE": (0.67, 0.69, 0.71),
        "ROAD_ASPHALT": (0.18, 0.20, 0.23),
        "PARKING_ASPHALT": (0.26, 0.28, 0.32),
        "MONUMENT_STONE": (0.82, 0.81, 0.78),
        "MONUMENT_ROOF": (0.24, 0.50, 0.45),
        "SYS_TOWN_BRASS": (0.48, 0.66, 0.58),    # Oxidized Nordic verdigris trim
        "CAR_IVORY": (0.16, 0.38, 0.28),         # Classic British racing green coupe
        "CAR_TIRES": (0.13, 0.14, 0.16),
        "ARCH_STONE": (0.74, 0.73, 0.70),
        "ARCH_ROOF": (0.21, 0.25, 0.31),
        "BENCH_WOOD": (0.52, 0.36, 0.23),
        "PLANTER_STONE": (0.75, 0.76, 0.77),
        "HEDGE_GREEN": (0.22, 0.43, 0.30),
        "BOLLARD_STONE": (0.24, 0.27, 0.31),
        "KIOSK_WALL": (0.82, 0.80, 0.75),
        "KIOSK_AWNING": (0.72, 0.34, 0.29),
        "PARKED_CAR_1": (0.78, 0.64, 0.32),      # Mustard-yellow coupe
        "PARKED_CAR_2": (0.68, 0.32, 0.28),      # Coral-red coupe
        "PULLEY_BRASS": (0.79, 0.64, 0.34),
        "ROLLER_STEEL": (0.70, 0.73, 0.76),
        "BOGIE_RED": (0.72, 0.34, 0.29),
        "HARNESS_TEAL": (0.24, 0.52, 0.48),
        "LABEL_DECK_INK": (0.09, 0.11, 0.15),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.31, 0.48, 0.61),      # Nordic fjord blue
        "W_SLATE_TEAL": (0.44, 0.58, 0.52),      # Eucalyptus sage
        "W_ARCTIC_STONE": (0.83, 0.80, 0.75),    # Crisp chalk cream
        "W_PEWTER": (0.54, 0.50, 0.56),          # Muted heather-slate
        "W_INDIGO_SLATE": (0.73, 0.39, 0.34),    # Nyhavn coral-terracotta
        "W_CYAN_GRAY": (0.80, 0.65, 0.36),       # Warm harbor ochre-yellow
        "W_ICE_BLUE": (0.55, 0.67, 0.74),        # Pale coastal sky blue
        "W_CIVIC_TITANIUM": (0.58, 0.61, 0.65),  # Clean Nordic granite
        "R_GUNMETAL": (0.18, 0.20, 0.24),        # Deep charcoal slate
        "R_NAVY": (0.21, 0.26, 0.35),            # Nordic harbor navy
        "R_DARK_TEAL": (0.24, 0.48, 0.44),       # Oxidized copper patina
        "R_CHARCOAL_BLUE": (0.48, 0.27, 0.23),   # Matte Nordic red-tile
    },
    # Palette #4: Kyoto Cedar (shou sugi ban charcoal, warm hinoki/cedar, indigo & vermilion)
    "kyoto-cedar": {
        "PLINTH_CHARCOAL": (0.11, 0.10, 0.10),
        "DISPLAY_BEZEL": (0.16, 0.15, 0.15),
        "SIDEWALK_STONE": (0.58, 0.56, 0.52),
        "ROAD_ASPHALT": (0.18, 0.18, 0.19),
        "PARKING_ASPHALT": (0.26, 0.26, 0.27),
        "MONUMENT_STONE": (0.80, 0.77, 0.70),
        "MONUMENT_ROOF": (0.68, 0.24, 0.18),     # Torii vermilion accent
        "SYS_TOWN_BRASS": (0.76, 0.42, 0.28),    # Warm Kyoto copper-vermilion trim
        "CAR_IVORY": (0.70, 0.22, 0.17),         # Vermilion coupe
        "CAR_TIRES": (0.12, 0.12, 0.13),
        "ARCH_STONE": (0.56, 0.46, 0.36),        # Aged cedar bridge
        "ARCH_ROOF": (0.19, 0.21, 0.24),         # Kawara dark clay tile
        "BENCH_WOOD": (0.48, 0.32, 0.20),
        "PLANTER_STONE": (0.62, 0.60, 0.56),
        "HEDGE_GREEN": (0.24, 0.38, 0.22),       # Kyoto moss green
        "BOLLARD_STONE": (0.24, 0.23, 0.22),
        "KIOSK_WALL": (0.78, 0.73, 0.64),
        "KIOSK_AWNING": (0.20, 0.28, 0.42),      # Indigo noren awning
        "PARKED_CAR_1": (0.82, 0.79, 0.72),
        "PARKED_CAR_2": (0.22, 0.30, 0.42),
        "PULLEY_BRASS": (0.76, 0.62, 0.34),
        "ROLLER_STEEL": (0.66, 0.68, 0.70),
        "BOGIE_RED": (0.68, 0.24, 0.18),
        "HARNESS_TEAL": (0.25, 0.44, 0.38),
        "LABEL_DECK_INK": (0.08, 0.08, 0.08),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.26, 0.34, 0.45),      # Japanese indigo plaster
        "W_SLATE_TEAL": (0.38, 0.46, 0.36),      # Matcha moss plaster
        "W_ARCTIC_STONE": (0.82, 0.79, 0.72),    # Shoji warm white plaster
        "W_PEWTER": (0.42, 0.34, 0.28),          # Aged dark cedar
        "W_INDIGO_SLATE": (0.58, 0.42, 0.30),    # Warm hinoki timber
        "W_CYAN_GRAY": (0.72, 0.65, 0.52),       # Tatami sand plaster
        "W_ICE_BLUE": (0.64, 0.62, 0.57),        # Soft granite plaster
        "W_CIVIC_TITANIUM": (0.34, 0.32, 0.31),  # Charred timber civic hall
        "R_GUNMETAL": (0.17, 0.18, 0.20),        # Dark kawara tile
        "R_NAVY": (0.20, 0.24, 0.31),            # Deep indigo tile
        "R_DARK_TEAL": (0.24, 0.36, 0.33),       # Patinated bronze tile
        "R_CHARCOAL_BLUE": (0.26, 0.22, 0.20),   # Dark cedar shingle
    },
    # Palette #5: Lisbon Azulejo (sunlit Portuguese tiles, cobalt, lemon-ochre & terracotta)
    "lisbon-azulejo": {
        "PLINTH_CHARCOAL": (0.14, 0.15, 0.18),
        "DISPLAY_BEZEL": (0.20, 0.22, 0.26),
        "SIDEWALK_STONE": (0.76, 0.74, 0.69),    # Calçada portuguesa limestone
        "ROAD_ASPHALT": (0.22, 0.23, 0.25),
        "PARKING_ASPHALT": (0.30, 0.31, 0.34),
        "MONUMENT_STONE": (0.86, 0.84, 0.78),
        "MONUMENT_ROOF": (0.74, 0.36, 0.23),     # Bright Lisbon clay tile
        "SYS_TOWN_BRASS": (0.82, 0.67, 0.30),
        "CAR_IVORY": (0.84, 0.66, 0.22),         # Iconic Lisbon tram yellow coupe
        "CAR_TIRES": (0.14, 0.14, 0.16),
        "ARCH_STONE": (0.80, 0.78, 0.73),
        "ARCH_ROOF": (0.70, 0.35, 0.23),
        "BENCH_WOOD": (0.50, 0.34, 0.22),
        "PLANTER_STONE": (0.78, 0.76, 0.72),
        "HEDGE_GREEN": (0.26, 0.46, 0.30),
        "BOLLARD_STONE": (0.26, 0.28, 0.32),
        "KIOSK_WALL": (0.86, 0.85, 0.80),
        "KIOSK_AWNING": (0.20, 0.42, 0.68),      # Azulejo cobalt awning
        "PARKED_CAR_1": (0.76, 0.36, 0.32),
        "PARKED_CAR_2": (0.24, 0.48, 0.68),
        "PULLEY_BRASS": (0.82, 0.67, 0.30),
        "ROLLER_STEEL": (0.70, 0.72, 0.75),
        "BOGIE_RED": (0.74, 0.36, 0.23),
        "HARNESS_TEAL": (0.20, 0.50, 0.66),
        "LABEL_DECK_INK": (0.10, 0.11, 0.14),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.26, 0.47, 0.69),      # Azulejo cobalt blue
        "W_SLATE_TEAL": (0.48, 0.69, 0.64),      # Coastal seafoam tile
        "W_ARCTIC_STONE": (0.88, 0.86, 0.81),    # Crisp whitewash
        "W_PEWTER": (0.80, 0.58, 0.56),          # Alfama dusty rose
        "W_INDIGO_SLATE": (0.80, 0.46, 0.38),    # Sun-baked coral plaster
        "W_CYAN_GRAY": (0.86, 0.72, 0.38),       # Sunlit lemon-ochre
        "W_ICE_BLUE": (0.56, 0.72, 0.82),        # Pale azulejo sky
        "W_CIVIC_TITANIUM": (0.74, 0.71, 0.65),  # Warm civic limestone
        "R_GUNMETAL": (0.64, 0.33, 0.23),        # Classic terracotta tile
        "R_NAVY": (0.74, 0.40, 0.25),            # Sun-bright clay tile
        "R_DARK_TEAL": (0.56, 0.30, 0.22),       # Weathered rust tile
        "R_CHARCOAL_BLUE": (0.30, 0.38, 0.48),   # Occasional slate roof
    },
    # Palette #6: Grand Budapest Pastel (storybook cinema dusty rose, mint, buttercream & plum)
    "wes-grand-budapest": {
        "PLINTH_CHARCOAL": (0.20, 0.13, 0.18),   # Deep aubergine-plum plinth
        "DISPLAY_BEZEL": (0.26, 0.18, 0.24),
        "SIDEWALK_STONE": (0.76, 0.71, 0.68),    # Soft blush-stone pavement
        "ROAD_ASPHALT": (0.24, 0.22, 0.26),
        "PARKING_ASPHALT": (0.33, 0.30, 0.35),
        "MONUMENT_STONE": (0.88, 0.76, 0.74),    # Dusty pink-cream monument
        "MONUMENT_ROOF": (0.36, 0.20, 0.34),     # Royal plum roof
        "SYS_TOWN_BRASS": (0.84, 0.62, 0.56),    # Rose-gold / blush-brass trim
        "CAR_IVORY": (0.78, 0.26, 0.34),         # Crimson-rose vintage coupe
        "CAR_TIRES": (0.16, 0.14, 0.17),
        "ARCH_STONE": (0.84, 0.78, 0.72),
        "ARCH_ROOF": (0.34, 0.52, 0.50),         # Patina mint-teal
        "BENCH_WOOD": (0.54, 0.34, 0.28),
        "PLANTER_STONE": (0.82, 0.77, 0.74),
        "HEDGE_GREEN": (0.30, 0.50, 0.40),
        "BOLLARD_STONE": (0.34, 0.25, 0.32),
        "KIOSK_WALL": (0.88, 0.80, 0.78),
        "KIOSK_AWNING": (0.46, 0.22, 0.36),
        "PARKED_CAR_1": (0.48, 0.72, 0.66),      # Mint coupe
        "PARKED_CAR_2": (0.86, 0.74, 0.42),      # Buttercream coupe
        "PULLEY_BRASS": (0.84, 0.68, 0.36),
        "ROLLER_STEEL": (0.74, 0.72, 0.76),
        "BOGIE_RED": (0.76, 0.32, 0.38),
        "HARNESS_TEAL": (0.38, 0.64, 0.60),
        "LABEL_DECK_INK": (0.14, 0.09, 0.13),
        "LABEL_BLDG_INK": (0.92, 0.74, 0.38),
        "W_STEEL_BLUE": (0.56, 0.68, 0.78),      # Powder sky blue
        "W_SLATE_TEAL": (0.58, 0.74, 0.68),      # Pistachio mint
        "W_ARCTIC_STONE": (0.88, 0.83, 0.74),    # Warm buttercream
        "W_PEWTER": (0.68, 0.60, 0.70),          # Soft lavender-taupe
        "W_INDIGO_SLATE": (0.84, 0.62, 0.64),    # Signature Budapest dusty rose
        "W_CYAN_GRAY": (0.86, 0.73, 0.52),       # Apricot cream
        "W_ICE_BLUE": (0.84, 0.76, 0.78),        # Pale ballet blush
        "W_CIVIC_TITANIUM": (0.76, 0.64, 0.68),  # Civic rose-mauve
        "R_GUNMETAL": (0.36, 0.20, 0.32),        # Deep burgundy-plum
        "R_NAVY": (0.28, 0.36, 0.48),            # Storybook slate blue
        "R_DARK_TEAL": (0.28, 0.48, 0.48),       # Muted teal roof
        "R_CHARCOAL_BLUE": (0.58, 0.28, 0.32),   # Vintage claret roof
    },
    # Palette #7: Paris Haussmann (cream limestone facades, pale zinc & slate mansard roofs)
    "paris-haussmann": {
        "PLINTH_CHARCOAL": (0.13, 0.13, 0.14),
        "DISPLAY_BEZEL": (0.19, 0.19, 0.21),
        "SIDEWALK_STONE": (0.62, 0.61, 0.58),
        "ROAD_ASPHALT": (0.20, 0.21, 0.22),
        "PARKING_ASPHALT": (0.28, 0.29, 0.31),
        "MONUMENT_STONE": (0.84, 0.81, 0.74),    # Dressed Lutetian limestone
        "MONUMENT_ROOF": (0.44, 0.50, 0.55),     # Iconic Parisian zinc roof
        "SYS_TOWN_BRASS": (0.68, 0.72, 0.75),    # Pale Parisian zinc-pewter trim
        "CAR_IVORY": (0.16, 0.24, 0.38),         # Classic French midnight-navy coupe
        "CAR_TIRES": (0.13, 0.13, 0.14),
        "ARCH_STONE": (0.78, 0.75, 0.68),
        "ARCH_ROOF": (0.42, 0.48, 0.53),
        "BENCH_WOOD": (0.20, 0.34, 0.26),        # Classic Parisian park-green bench
        "PLANTER_STONE": (0.76, 0.73, 0.67),
        "HEDGE_GREEN": (0.22, 0.38, 0.26),
        "BOLLARD_STONE": (0.20, 0.25, 0.23),     # Morris-column dark green-iron
        "KIOSK_WALL": (0.20, 0.32, 0.27),        # Classic green Parisian news kiosk
        "KIOSK_AWNING": (0.64, 0.22, 0.22),      # Bistro awning red
        "PARKED_CAR_1": (0.82, 0.79, 0.72),
        "PARKED_CAR_2": (0.58, 0.20, 0.22),
        "PULLEY_BRASS": (0.75, 0.62, 0.36),
        "ROLLER_STEEL": (0.68, 0.70, 0.73),
        "BOGIE_RED": (0.62, 0.24, 0.24),
        "HARNESS_TEAL": (0.26, 0.46, 0.44),
        "LABEL_DECK_INK": (0.09, 0.09, 0.10),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.74, 0.71, 0.65),      # Cool Parisian limestone
        "W_SLATE_TEAL": (0.78, 0.75, 0.68),      # Warm buff stone
        "W_ARCTIC_STONE": (0.84, 0.81, 0.75),    # Pale cream ashlar
        "W_PEWTER": (0.69, 0.66, 0.61),          # Weathered stone
        "W_INDIGO_SLATE": (0.76, 0.70, 0.64),    # Soft blush sandstone
        "W_CYAN_GRAY": (0.81, 0.76, 0.66),       # Warm honey limestone
        "W_ICE_BLUE": (0.72, 0.71, 0.69),        # Pale dove stone
        "W_CIVIC_TITANIUM": (0.65, 0.63, 0.59),  # Civic granite-limestone
        "R_GUNMETAL": (0.23, 0.26, 0.31),        # Dark Angers slate
        "R_NAVY": (0.44, 0.50, 0.55),            # Pale weathered zinc
        "R_DARK_TEAL": (0.35, 0.43, 0.48),       # Blue-gray zinc
        "R_CHARCOAL_BLUE": (0.29, 0.33, 0.38),   # Medium slate mansard
    },
    # Palette #8: Cyber Amber 2049 (dark industrial concrete, rust-iron & warm amber accents)
    "cyber-amber-2049": {
        "PLINTH_CHARCOAL": (0.08, 0.08, 0.09),
        "DISPLAY_BEZEL": (0.14, 0.14, 0.15),
        "SIDEWALK_STONE": (0.34, 0.34, 0.33),
        "ROAD_ASPHALT": (0.12, 0.12, 0.13),
        "PARKING_ASPHALT": (0.19, 0.19, 0.20),
        "MONUMENT_STONE": (0.46, 0.44, 0.41),
        "MONUMENT_ROOF": (0.84, 0.46, 0.14),     # Glowing amber-orange crown
        "SYS_TOWN_BRASS": (0.88, 0.52, 0.16),    # Amber industrial signage
        "CAR_IVORY": (0.90, 0.54, 0.16),         # High-vis amber spinner coupe
        "CAR_TIRES": (0.10, 0.10, 0.11),
        "ARCH_STONE": (0.36, 0.36, 0.35),
        "ARCH_ROOF": (0.22, 0.20, 0.19),
        "BENCH_WOOD": (0.38, 0.28, 0.20),
        "PLANTER_STONE": (0.42, 0.41, 0.39),
        "HEDGE_GREEN": (0.24, 0.32, 0.22),       # Muted industrial moss
        "BOLLARD_STONE": (0.20, 0.20, 0.21),
        "KIOSK_WALL": (0.38, 0.38, 0.37),
        "KIOSK_AWNING": (0.82, 0.44, 0.14),
        "PARKED_CAR_1": (0.76, 0.42, 0.16),
        "PARKED_CAR_2": (0.44, 0.46, 0.48),
        "PULLEY_BRASS": (0.88, 0.52, 0.16),
        "ROLLER_STEEL": (0.60, 0.62, 0.64),
        "BOGIE_RED": (0.84, 0.46, 0.14),
        "HARNESS_TEAL": (0.80, 0.48, 0.18),
        "LABEL_DECK_INK": (0.06, 0.06, 0.07),
        "LABEL_BLDG_INK": (0.94, 0.62, 0.22),
        "W_STEEL_BLUE": (0.30, 0.32, 0.34),      # Smoked steel concrete
        "W_SLATE_TEAL": (0.32, 0.35, 0.31),      # Olive-drab bunker concrete
        "W_ARCTIC_STONE": (0.48, 0.46, 0.42),    # Dusty warm concrete
        "W_PEWTER": (0.38, 0.36, 0.35),          # Weathered gunmetal
        "W_INDIGO_SLATE": (0.46, 0.28, 0.21),    # Corten rust iron
        "W_CYAN_GRAY": (0.44, 0.38, 0.30),       # Oxidized bronze panel
        "W_ICE_BLUE": (0.36, 0.39, 0.40),        # Industrial zinc
        "W_CIVIC_TITANIUM": (0.26, 0.27, 0.28),  # Dark monolith tower
        "R_GUNMETAL": (0.16, 0.16, 0.17),        # Charcoal steel roof
        "R_NAVY": (0.24, 0.22, 0.21),            # Dark iron roof
        "R_DARK_TEAL": (0.56, 0.30, 0.16),       # Rusted copper roof
        "R_CHARCOAL_BLUE": (0.20, 0.21, 0.23),   # Matte carbon roof
    },
    # Palette #9: Amalfi Coastal (Mediterranean sun-baked sand, cerulean, lemon & peach)
    "amalfi-coastal": {
        "PLINTH_CHARCOAL": (0.14, 0.18, 0.24),   # Deep Mediterranean navy plinth
        "DISPLAY_BEZEL": (0.19, 0.24, 0.31),
        "SIDEWALK_STONE": (0.78, 0.74, 0.65),    # Sunlit travertine
        "ROAD_ASPHALT": (0.23, 0.24, 0.26),
        "PARKING_ASPHALT": (0.32, 0.33, 0.35),
        "MONUMENT_STONE": (0.89, 0.86, 0.78),
        "MONUMENT_ROOF": (0.20, 0.48, 0.68),     # Cerulean dome/tile accent
        "SYS_TOWN_BRASS": (0.86, 0.71, 0.32),
        "CAR_IVORY": (0.88, 0.74, 0.26),         # Amalfi lemon coupe
        "CAR_TIRES": (0.15, 0.15, 0.17),
        "ARCH_STONE": (0.82, 0.78, 0.70),
        "ARCH_ROOF": (0.74, 0.40, 0.26),
        "BENCH_WOOD": (0.56, 0.39, 0.25),
        "PLANTER_STONE": (0.84, 0.80, 0.73),
        "HEDGE_GREEN": (0.30, 0.44, 0.25),       # Olive grove green
        "BOLLARD_STONE": (0.30, 0.34, 0.38),
        "KIOSK_WALL": (0.90, 0.87, 0.80),
        "KIOSK_AWNING": (0.84, 0.68, 0.24),      # Lemon-striped awning
        "PARKED_CAR_1": (0.22, 0.52, 0.72),      # Sea-blue coupe
        "PARKED_CAR_2": (0.80, 0.42, 0.32),      # Terracotta coupe
        "PULLEY_BRASS": (0.86, 0.71, 0.32),
        "ROLLER_STEEL": (0.72, 0.74, 0.76),
        "BOGIE_RED": (0.76, 0.40, 0.28),
        "HARNESS_TEAL": (0.22, 0.54, 0.70),
        "LABEL_DECK_INK": (0.10, 0.13, 0.18),
        "LABEL_BLDG_INK": (0.92, 0.74, 0.34),
        "W_STEEL_BLUE": (0.32, 0.56, 0.72),      # Tyrrhenian cerulean
        "W_SLATE_TEAL": (0.50, 0.64, 0.52),      # Olive-sage plaster
        "W_ARCTIC_STONE": (0.90, 0.87, 0.81),    # Bright lime whitewash
        "W_PEWTER": (0.84, 0.66, 0.56),          # Warm coastal peach
        "W_INDIGO_SLATE": (0.82, 0.49, 0.38),    # Positano terracotta-coral
        "W_CYAN_GRAY": (0.88, 0.76, 0.44),       # Lemon-cream stucco
        "W_ICE_BLUE": (0.84, 0.78, 0.66),        # Warm sand stucco
        "W_CIVIC_TITANIUM": (0.76, 0.72, 0.64),  # Limestone civic facade
        "R_GUNMETAL": (0.68, 0.38, 0.25),        # Warm clay tile
        "R_NAVY": (0.22, 0.44, 0.62),            # Glazed majolica blue
        "R_DARK_TEAL": (0.28, 0.52, 0.48),       # Glazed majolica green
        "R_CHARCOAL_BLUE": (0.76, 0.46, 0.28),   # Sun-baked ochre tile
    },
    # Palette #10: Botanical Forest (mossy stone, sage, olive, bark & dark pine roofs)
    "botanical-forest": {
        "PLINTH_CHARCOAL": (0.11, 0.14, 0.12),   # Deep pine-charcoal plinth
        "DISPLAY_BEZEL": (0.16, 0.20, 0.18),
        "SIDEWALK_STONE": (0.54, 0.56, 0.51),    # Mossy flagstone
        "ROAD_ASPHALT": (0.18, 0.20, 0.19),
        "PARKING_ASPHALT": (0.26, 0.28, 0.27),
        "MONUMENT_STONE": (0.74, 0.73, 0.66),    # Birch-cream stone
        "MONUMENT_ROOF": (0.20, 0.36, 0.28),     # Deep pine-green roof
        "SYS_TOWN_BRASS": (0.74, 0.56, 0.30),    # Burnished copper-brass
        "CAR_IVORY": (0.76, 0.44, 0.22),         # Autumn copper coupe
        "CAR_TIRES": (0.13, 0.14, 0.13),
        "ARCH_STONE": (0.60, 0.59, 0.53),
        "ARCH_ROOF": (0.24, 0.36, 0.29),
        "BENCH_WOOD": (0.46, 0.32, 0.20),
        "PLANTER_STONE": (0.64, 0.63, 0.57),
        "HEDGE_GREEN": (0.22, 0.44, 0.26),       # Lush fern green
        "BOLLARD_STONE": (0.24, 0.27, 0.24),
        "KIOSK_WALL": (0.72, 0.70, 0.62),
        "KIOSK_AWNING": (0.24, 0.42, 0.30),
        "PARKED_CAR_1": (0.76, 0.72, 0.60),
        "PARKED_CAR_2": (0.58, 0.34, 0.24),
        "PULLEY_BRASS": (0.74, 0.56, 0.30),
        "ROLLER_STEEL": (0.65, 0.68, 0.66),
        "BOGIE_RED": (0.70, 0.40, 0.22),
        "HARNESS_TEAL": (0.24, 0.48, 0.36),
        "LABEL_DECK_INK": (0.08, 0.10, 0.09),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.36, 0.48, 0.44),      # Lichen blue-green
        "W_SLATE_TEAL": (0.44, 0.54, 0.40),      # Botanical sage
        "W_ARCTIC_STONE": (0.78, 0.76, 0.68),    # Birch-bark cream
        "W_PEWTER": (0.52, 0.46, 0.39),          # Warm bark taupe
        "W_INDIGO_SLATE": (0.60, 0.40, 0.32),    # Woodland clay brick
        "W_CYAN_GRAY": (0.66, 0.62, 0.44),       # Golden moss ochre
        "W_ICE_BLUE": (0.58, 0.63, 0.54),        # Soft eucalyptus
        "W_CIVIC_TITANIUM": (0.44, 0.46, 0.41),  # Mossy civic stone
        "R_GUNMETAL": (0.18, 0.24, 0.20),        # Deep evergreen slate
        "R_NAVY": (0.24, 0.36, 0.28),            # Forest pine roof
        "R_DARK_TEAL": (0.28, 0.22, 0.18),       # Dark walnut shingle
        "R_CHARCOAL_BLUE": (0.46, 0.28, 0.20),   # Autumn russet tile
    },
    # Palette #11: Monochrome Gallery (architectural grayscale maquette + bold vermilion hero accent)
    "monochrome-gallery": {
        "PLINTH_CHARCOAL": (0.10, 0.10, 0.11),
        "DISPLAY_BEZEL": (0.16, 0.16, 0.17),
        "SIDEWALK_STONE": (0.66, 0.66, 0.66),
        "ROAD_ASPHALT": (0.18, 0.18, 0.19),
        "PARKING_ASPHALT": (0.28, 0.28, 0.29),
        "MONUMENT_STONE": (0.86, 0.86, 0.85),
        "MONUMENT_ROOF": (0.78, 0.20, 0.18),     # Single bold gallery vermilion accent
        "SYS_TOWN_BRASS": (0.78, 0.78, 0.78),    # Brushed aluminum lettering
        "CAR_IVORY": (0.82, 0.18, 0.17),         # Hero vermilion red coupe
        "CAR_TIRES": (0.12, 0.12, 0.13),
        "ARCH_STONE": (0.74, 0.74, 0.74),
        "ARCH_ROOF": (0.26, 0.26, 0.28),
        "BENCH_WOOD": (0.36, 0.36, 0.37),
        "PLANTER_STONE": (0.76, 0.76, 0.76),
        "HEDGE_GREEN": (0.32, 0.34, 0.33),       # Architectural graphite foliage
        "BOLLARD_STONE": (0.24, 0.24, 0.25),
        "KIOSK_WALL": (0.78, 0.78, 0.78),
        "KIOSK_AWNING": (0.76, 0.20, 0.18),      # Matching vermilion awning
        "PARKED_CAR_1": (0.86, 0.86, 0.86),
        "PARKED_CAR_2": (0.36, 0.36, 0.38),
        "PULLEY_BRASS": (0.78, 0.20, 0.18),
        "ROLLER_STEEL": (0.72, 0.72, 0.74),
        "BOGIE_RED": (0.80, 0.20, 0.18),
        "HARNESS_TEAL": (0.50, 0.50, 0.52),
        "LABEL_DECK_INK": (0.08, 0.08, 0.09),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.52, 0.52, 0.54),      # Mid architectural concrete
        "W_SLATE_TEAL": (0.62, 0.62, 0.63),      # Light concrete
        "W_ARCTIC_STONE": (0.84, 0.84, 0.83),    # Alabaster maquette white
        "W_PEWTER": (0.44, 0.44, 0.46),          # Dark pewter stone
        "W_INDIGO_SLATE": (0.56, 0.55, 0.55),    # Warm graphite
        "W_CYAN_GRAY": (0.72, 0.72, 0.71),       # Dove gray
        "W_ICE_BLUE": (0.78, 0.78, 0.78),        # Pale chalk gray
        "W_CIVIC_TITANIUM": (0.38, 0.38, 0.40),  # Civic dark basalt
        "R_GUNMETAL": (0.20, 0.20, 0.21),        # Deep obsidian roof
        "R_NAVY": (0.28, 0.28, 0.30),            # Dark slate roof
        "R_DARK_TEAL": (0.34, 0.34, 0.35),       # Charcoal roof
        "R_CHARCOAL_BLUE": (0.24, 0.24, 0.25),   # Matte graphite roof
    },
    # Palette #12: Art Deco Gilded (1920s obsidian, deep emerald, navy, champagne & gold)
    "art-deco-gilded": {
        "PLINTH_CHARCOAL": (0.08, 0.08, 0.09),   # Lacquered jet-black plinth
        "DISPLAY_BEZEL": (0.16, 0.14, 0.11),     # Dark antique bronze bezel
        "SIDEWALK_STONE": (0.46, 0.45, 0.42),    # Smoked terrazzo stone
        "ROAD_ASPHALT": (0.13, 0.13, 0.15),
        "PARKING_ASPHALT": (0.20, 0.20, 0.22),
        "MONUMENT_STONE": (0.82, 0.77, 0.65),    # Champagne limestone
        "MONUMENT_ROOF": (0.82, 0.66, 0.30),     # Gilded Art Deco gold crown
        "SYS_TOWN_BRASS": (0.86, 0.70, 0.32),    # Polished Deco gold
        "CAR_IVORY": (0.85, 0.72, 0.38),         # Champagne-gold coupe
        "CAR_TIRES": (0.10, 0.10, 0.11),
        "ARCH_STONE": (0.64, 0.60, 0.52),
        "ARCH_ROOF": (0.74, 0.58, 0.26),         # Gilded bronze roof
        "BENCH_WOOD": (0.42, 0.28, 0.18),
        "PLANTER_STONE": (0.68, 0.64, 0.56),
        "HEDGE_GREEN": (0.14, 0.34, 0.26),       # Deep emerald topiary
        "BOLLARD_STONE": (0.26, 0.22, 0.16),     # Cast bronze bollard
        "KIOSK_WALL": (0.74, 0.69, 0.58),
        "KIOSK_AWNING": (0.14, 0.34, 0.28),
        "PARKED_CAR_1": (0.14, 0.36, 0.30),      # Emerald coupe
        "PARKED_CAR_2": (0.50, 0.16, 0.20),      # Ruby-burgundy coupe
        "PULLEY_BRASS": (0.86, 0.70, 0.32),
        "ROLLER_STEEL": (0.72, 0.70, 0.64),
        "BOGIE_RED": (0.58, 0.18, 0.22),
        "HARNESS_TEAL": (0.16, 0.44, 0.38),
        "LABEL_DECK_INK": (0.06, 0.06, 0.07),
        "LABEL_BLDG_INK": (0.92, 0.76, 0.36),
        "W_STEEL_BLUE": (0.18, 0.26, 0.38),      # Deco midnight navy
        "W_SLATE_TEAL": (0.16, 0.36, 0.32),      # Deep Gatsby emerald
        "W_ARCTIC_STONE": (0.78, 0.73, 0.62),    # Warm champagne stone
        "W_PEWTER": (0.34, 0.33, 0.35),          # Smoked Deco onyx
        "W_INDIGO_SLATE": (0.44, 0.19, 0.23),    # Velvet claret
        "W_CYAN_GRAY": (0.64, 0.56, 0.42),       # Brushed warm brass-stone
        "W_ICE_BLUE": (0.52, 0.55, 0.58),        # Silver-pewter Deco
        "W_CIVIC_TITANIUM": (0.24, 0.24, 0.26),  # Chrysler obsidian stone
        "R_GUNMETAL": (0.14, 0.14, 0.16),        # Jet slate
        "R_NAVY": (0.68, 0.54, 0.26),            # Burnished Deco gold roof
        "R_DARK_TEAL": (0.14, 0.30, 0.28),       # Deep emerald roof
        "R_CHARCOAL_BLUE": (0.30, 0.24, 0.18),   # Dark antique bronze
    },
    # Palette #13: Desert Adobe (Santa Fe terracotta, sandstone, desert sage & turquoise)
    "desert-adobe": {
        "PLINTH_CHARCOAL": (0.16, 0.12, 0.10),   # Deep roasted espresso plinth
        "DISPLAY_BEZEL": (0.22, 0.17, 0.14),
        "SIDEWALK_STONE": (0.74, 0.66, 0.55),    # Sun-baked sandstone
        "ROAD_ASPHALT": (0.23, 0.21, 0.20),
        "PARKING_ASPHALT": (0.32, 0.29, 0.27),
        "MONUMENT_STONE": (0.84, 0.76, 0.64),    # Warm desert sandstone
        "MONUMENT_ROOF": (0.22, 0.56, 0.56),     # Santa Fe turquoise accent
        "SYS_TOWN_BRASS": (0.36, 0.66, 0.64),    # Oxidized desert turquoise-copper trim
        "CAR_IVORY": (0.20, 0.58, 0.58),         # Vintage turquoise coupe
        "CAR_TIRES": (0.15, 0.14, 0.13),
        "ARCH_STONE": (0.76, 0.63, 0.51),
        "ARCH_ROOF": (0.52, 0.28, 0.20),
        "BENCH_WOOD": (0.48, 0.32, 0.20),
        "PLANTER_STONE": (0.78, 0.68, 0.56),
        "HEDGE_GREEN": (0.34, 0.46, 0.34),       # Dusty desert agave-sage
        "BOLLARD_STONE": (0.32, 0.25, 0.21),
        "KIOSK_WALL": (0.82, 0.73, 0.61),
        "KIOSK_AWNING": (0.22, 0.54, 0.54),
        "PARKED_CAR_1": (0.84, 0.76, 0.62),
        "PARKED_CAR_2": (0.68, 0.34, 0.24),
        "PULLEY_BRASS": (0.80, 0.56, 0.30),
        "ROLLER_STEEL": (0.70, 0.68, 0.65),
        "BOGIE_RED": (0.68, 0.34, 0.24),
        "HARNESS_TEAL": (0.22, 0.56, 0.56),
        "LABEL_DECK_INK": (0.11, 0.08, 0.07),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.32, 0.54, 0.55),      # Dusty turquoise stucco
        "W_SLATE_TEAL": (0.50, 0.58, 0.48),      # Desert sagebrush
        "W_ARCTIC_STONE": (0.85, 0.78, 0.67),    # Warm adobe cream
        "W_PEWTER": (0.68, 0.56, 0.48),          # Mesa sandstone
        "W_INDIGO_SLATE": (0.74, 0.44, 0.33),    # Red-rock terracotta
        "W_CYAN_GRAY": (0.82, 0.64, 0.42),       # Canyon ochre
        "W_ICE_BLUE": (0.78, 0.62, 0.52),        # Dusty sunset peach
        "W_CIVIC_TITANIUM": (0.62, 0.48, 0.39),  # Civic adobe earth
        "R_GUNMETAL": (0.34, 0.24, 0.19),        # Dark timber-earth roof
        "R_NAVY": (0.58, 0.30, 0.21),            # Baked canyon clay
        "R_DARK_TEAL": (0.24, 0.48, 0.48),       # Patina turquoise roof
        "R_CHARCOAL_BLUE": (0.44, 0.29, 0.22),   # Roasted cedar roof
    },
    # Palette #14: Paris Atelier (Paris Haussmann + richer stone contrast for white desk / black peripherals / wallust)
    "paris-atelier": {
        "PLINTH_CHARCOAL": (0.21, 0.21, 0.22),   # Soft matte architectural graphite plinth
        "DISPLAY_BEZEL": (0.16, 0.16, 0.17),     # Slightly deeper recessed display bezel
        "SIDEWALK_STONE": (0.64, 0.63, 0.60),    # Crisp light travertine-granite
        "ROAD_ASPHALT": (0.20, 0.21, 0.22),
        "PARKING_ASPHALT": (0.28, 0.29, 0.31),
        "MONUMENT_STONE": (0.86, 0.84, 0.79),    # Bright carved limestone centerpiece
        "MONUMENT_ROOF": (0.30, 0.44, 0.43),     # Muted oxidized zinc-verdigris crown
        "SYS_TOWN_BRASS": (0.78, 0.72, 0.58),    # Brushed champagne-pewter on graphite plinth
        "CAR_IVORY": (0.88, 0.85, 0.76),         # Crisp champagne-ivory coupe (pops on dark road, wallust-neutral)
        "CAR_TIRES": (0.11, 0.11, 0.12),
        "ARCH_STONE": (0.76, 0.74, 0.69),
        "ARCH_ROOF": (0.38, 0.45, 0.50),         # Classic pale zinc
        "BENCH_WOOD": (0.38, 0.28, 0.21),        # Warm walnut bench
        "PLANTER_STONE": (0.74, 0.72, 0.68),
        "HEDGE_GREEN": (0.22, 0.36, 0.27),       # Subtle Parisian boxwood green
        "BOLLARD_STONE": (0.18, 0.20, 0.21),
        "KIOSK_WALL": (0.20, 0.29, 0.26),        # Classic dark-green Morris kiosk
        "KIOSK_AWNING": (0.48, 0.42, 0.34),      # Neutral warm canvas awning
        "PARKED_CAR_1": (0.78, 0.76, 0.72),      # Silver-stone coupe
        "PARKED_CAR_2": (0.26, 0.32, 0.40),      # Dark slate-navy coupe
        "PULLEY_BRASS": (0.78, 0.66, 0.40),
        "ROLLER_STEEL": (0.68, 0.70, 0.73),
        "BOGIE_RED": (0.62, 0.32, 0.26),
        "HARNESS_TEAL": (0.26, 0.46, 0.44),
        "LABEL_DECK_INK": (0.07, 0.07, 0.08),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.56, 0.60, 0.64),      # Cool Parisian dove-slate stone
        "W_SLATE_TEAL": (0.69, 0.70, 0.66),      # Soft sage-limestone
        "W_ARCTIC_STONE": (0.85, 0.82, 0.76),    # Classic warm cream ashlar
        "W_PEWTER": (0.48, 0.47, 0.46),          # Smoked architectural pewter
        "W_INDIGO_SLATE": (0.62, 0.56, 0.52),    # Warm taupe-sandstone
        "W_CYAN_GRAY": (0.78, 0.73, 0.64),       # Warm honey limestone
        "W_ICE_BLUE": (0.74, 0.75, 0.74),        # Pale chalk-granite
        "W_CIVIC_TITANIUM": (0.34, 0.35, 0.37),  # Deep civic basalt-granite (anchors LW)
        "R_GUNMETAL": (0.18, 0.20, 0.24),        # Deep Angers slate
        "R_NAVY": (0.43, 0.49, 0.54),            # Iconic pale zinc mansard
        "R_DARK_TEAL": (0.28, 0.41, 0.40),       # Subtle patinated copper-verdigris
        "R_CHARCOAL_BLUE": (0.28, 0.25, 0.23),   # Dark oiled bronze-slate
    },
    # Palette #15: Paris Twilight (bridge between paris-haussmann & midnight-noir)
    "paris-twilight": {
        "PLINTH_CHARCOAL": (0.08, 0.09, 0.10),
        "DISPLAY_BEZEL": (0.13, 0.14, 0.16),
        "SIDEWALK_STONE": (0.52, 0.52, 0.51),    # Medium architectural granite
        "ROAD_ASPHALT": (0.15, 0.16, 0.18),
        "PARKING_ASPHALT": (0.23, 0.24, 0.26),
        "MONUMENT_STONE": (0.76, 0.74, 0.69),
        "MONUMENT_ROOF": (0.26, 0.41, 0.42),     # Muted twilight verdigris
        "SYS_TOWN_BRASS": (0.68, 0.70, 0.72),    # Smoked pewter-silver trim
        "CAR_IVORY": (0.87, 0.86, 0.82),         # Bright silver-ivory coupe
        "CAR_TIRES": (0.10, 0.10, 0.11),
        "ARCH_STONE": (0.62, 0.61, 0.58),
        "ARCH_ROOF": (0.30, 0.36, 0.42),
        "BENCH_WOOD": (0.34, 0.26, 0.20),
        "PLANTER_STONE": (0.60, 0.59, 0.57),
        "HEDGE_GREEN": (0.19, 0.33, 0.26),
        "BOLLARD_STONE": (0.17, 0.18, 0.20),
        "KIOSK_WALL": (0.54, 0.53, 0.50),
        "KIOSK_AWNING": (0.26, 0.34, 0.40),
        "PARKED_CAR_1": (0.76, 0.74, 0.68),
        "PARKED_CAR_2": (0.30, 0.36, 0.44),
        "PULLEY_BRASS": (0.80, 0.67, 0.38),
        "ROLLER_STEEL": (0.66, 0.68, 0.72),
        "BOGIE_RED": (0.60, 0.30, 0.26),
        "HARNESS_TEAL": (0.24, 0.46, 0.46),
        "LABEL_DECK_INK": (0.06, 0.07, 0.08),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.40, 0.46, 0.52),      # Twilight slate-blue stone
        "W_SLATE_TEAL": (0.46, 0.52, 0.50),      # Muted lichen-slate
        "W_ARCTIC_STONE": (0.74, 0.71, 0.65),    # Smoked cream limestone
        "W_PEWTER": (0.42, 0.41, 0.43),          # Deep pewter stone
        "W_INDIGO_SLATE": (0.52, 0.46, 0.44),    # Warm stone-taupe
        "W_CYAN_GRAY": (0.64, 0.59, 0.52),       # Weathered buff sandstone
        "W_ICE_BLUE": (0.58, 0.60, 0.62),        # Cool silver-stone
        "W_CIVIC_TITANIUM": (0.30, 0.32, 0.35),  # Dark civic basalt
        "R_GUNMETAL": (0.15, 0.17, 0.20),        # Wet slate
        "R_NAVY": (0.34, 0.40, 0.46),            # Dusk zinc
        "R_DARK_TEAL": (0.22, 0.35, 0.36),       # Tarnished copper
        "R_CHARCOAL_BLUE": (0.23, 0.21, 0.21),   # Dark charcoal-bronze
    },
    # Palette #16: Paris Bistro (Paris Haussmann + subtle muted heritage stone & terracotta touches)
    "paris-bistro": {
        "PLINTH_CHARCOAL": (0.10, 0.10, 0.11),
        "DISPLAY_BEZEL": (0.15, 0.15, 0.17),
        "SIDEWALK_STONE": (0.65, 0.63, 0.59),
        "ROAD_ASPHALT": (0.18, 0.19, 0.20),
        "PARKING_ASPHALT": (0.26, 0.27, 0.29),
        "MONUMENT_STONE": (0.86, 0.83, 0.77),
        "MONUMENT_ROOF": (0.58, 0.34, 0.27),     # Soft weathered clay-terracotta accent
        "SYS_TOWN_BRASS": (0.76, 0.56, 0.38),    # Weathered terracotta-brass trim
        "CAR_IVORY": (0.86, 0.82, 0.72),         # Warm cream vintage coupe
        "CAR_TIRES": (0.12, 0.12, 0.13),
        "ARCH_STONE": (0.78, 0.75, 0.69),
        "ARCH_ROOF": (0.40, 0.47, 0.52),
        "BENCH_WOOD": (0.42, 0.29, 0.20),
        "PLANTER_STONE": (0.76, 0.73, 0.67),
        "HEDGE_GREEN": (0.23, 0.38, 0.26),
        "BOLLARD_STONE": (0.19, 0.22, 0.22),
        "KIOSK_WALL": (0.20, 0.31, 0.26),
        "KIOSK_AWNING": (0.60, 0.28, 0.26),      # Classic bistro awning
        "PARKED_CAR_1": (0.82, 0.79, 0.72),
        "PARKED_CAR_2": (0.30, 0.39, 0.48),
        "PULLEY_BRASS": (0.78, 0.64, 0.36),
        "ROLLER_STEEL": (0.68, 0.70, 0.73),
        "BOGIE_RED": (0.60, 0.30, 0.26),
        "HARNESS_TEAL": (0.26, 0.46, 0.44),
        "LABEL_DECK_INK": (0.08, 0.08, 0.09),
        "LABEL_BLDG_INK": (0.90, 0.70, 0.34),
        "W_STEEL_BLUE": (0.50, 0.56, 0.62),      # Muted slate-blue limestone
        "W_SLATE_TEAL": (0.62, 0.66, 0.60),      # Pale sage-stone
        "W_ARCTIC_STONE": (0.85, 0.82, 0.76),    # Classic Lutetian cream
        "W_PEWTER": (0.58, 0.55, 0.52),          # Warm pewter ashlar
        "W_INDIGO_SLATE": (0.70, 0.54, 0.49),    # Soft Parisian muted brick
        "W_CYAN_GRAY": (0.80, 0.73, 0.60),       # Warm honey sandstone
        "W_ICE_BLUE": (0.76, 0.75, 0.72),        # Soft dove limestone
        "W_CIVIC_TITANIUM": (0.44, 0.44, 0.45),  # Medium civic granite
        "R_GUNMETAL": (0.20, 0.22, 0.26),        # Deep slate mansard
        "R_NAVY": (0.44, 0.50, 0.55),            # Pale Parisian zinc
        "R_DARK_TEAL": (0.29, 0.43, 0.41),       # Oxidized verdigris copper
        "R_CHARCOAL_BLUE": (0.54, 0.33, 0.27),   # Muted weathered clay tile
    },
}

_SELECTED_NAME = os.environ.get("DIORAMA_PALETTE", ACTIVE_PALETTE)
if _SELECTED_NAME not in PALETTES:
    raise ValueError(f"Unknown palette {_SELECTED_NAME!r}. Available: {', '.join(PALETTES)}")
_P = PALETTES[_SELECTED_NAME]

PLINTH_CHARCOAL: RGB = _P["PLINTH_CHARCOAL"]
DISPLAY_BEZEL: RGB = _P["DISPLAY_BEZEL"]
DISPLAY_FRAME: RGB = _P.get("DISPLAY_FRAME", _P["SYS_TOWN_BRASS"])
SIDEWALK_STONE: RGB = _P["SIDEWALK_STONE"]
ROAD_ASPHALT: RGB = _P["ROAD_ASPHALT"]
PARKING_ASPHALT: RGB = _P["PARKING_ASPHALT"]
ROAD_MARKING: RGB = (0.90, 0.88, 0.82)

MONUMENT_STONE: RGB = _P["MONUMENT_STONE"]
MONUMENT_ROOF: RGB = _P["MONUMENT_ROOF"]

SYS_TOWN_BRASS: RGB = _P["SYS_TOWN_BRASS"]
CAR_IVORY: RGB = _P["CAR_IVORY"]
CAR_TIRES: RGB = _P["CAR_TIRES"]
ARCH_STONE: RGB = _P["ARCH_STONE"]
ARCH_ROOF: RGB = _P["ARCH_ROOF"]

BENCH_WOOD: RGB = _P["BENCH_WOOD"]
PLANTER_STONE: RGB = _P["PLANTER_STONE"]
HEDGE_GREEN: RGB = _P["HEDGE_GREEN"]
BOLLARD_STONE: RGB = _P["BOLLARD_STONE"]
KIOSK_WALL: RGB = _P["KIOSK_WALL"]
KIOSK_AWNING: RGB = _P["KIOSK_AWNING"]
PARKED_CAR_1: RGB = _P["PARKED_CAR_1"]
PARKED_CAR_2: RGB = _P["PARKED_CAR_2"]

PULLEY_BRASS: RGB = _P["PULLEY_BRASS"]
ROLLER_STEEL: RGB = _P["ROLLER_STEEL"]
BOGIE_RED: RGB = _P["BOGIE_RED"]
HARNESS_TEAL: RGB = _P["HARNESS_TEAL"]

LABEL_DECK_INK: RGB = _P["LABEL_DECK_INK"]
LABEL_BLDG_INK: RGB = _P["LABEL_BLDG_INK"]

W_STEEL_BLUE: RGB = _P["W_STEEL_BLUE"]
W_SLATE_TEAL: RGB = _P["W_SLATE_TEAL"]
W_ARCTIC_STONE: RGB = _P["W_ARCTIC_STONE"]
W_PEWTER: RGB = _P["W_PEWTER"]
W_INDIGO_SLATE: RGB = _P["W_INDIGO_SLATE"]
W_CYAN_GRAY: RGB = _P["W_CYAN_GRAY"]
W_ICE_BLUE: RGB = _P["W_ICE_BLUE"]
W_CIVIC_TITANIUM: RGB = _P["W_CIVIC_TITANIUM"]

R_GUNMETAL: RGB = _P["R_GUNMETAL"]
R_NAVY: RGB = _P["R_NAVY"]
R_DARK_TEAL: RGB = _P["R_DARK_TEAL"]
R_CHARCOAL_BLUE: RGB = _P["R_CHARCOAL_BLUE"]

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
    # Southeast underground Hillside Cellar Tavern & Stepped Stone Passage (Concept 4)
    # Walls, arches, quoins & stairs stay PLINTH_CHARCOAL to match the base; only doors, barrels,
    # warm amber windows, and hanging tavern lantern/sign carry accent colors.
    # Lower & upper arched wooden cellar doors (dark warm wood)
    add_rule("se-cellar-door-low", "plinth_base.stl", [141.8, -5.65, 2.95], [144.4, -4.55, 6.50], BENCH_WOOD)
    add_rule("se-cellar-door-up", "plinth_base.stl", [141.55, -5.65, 12.55], [144.05, -4.55, 15.90], BENCH_WOOD)
    # Wooden wine barrels on front cobblestone landing
    add_rule("se-cellar-barrel-1", "plinth_base.stl", [146.2, -12.4, 3.05], [148.2, -10.4, 5.30], BENCH_WOOD)
    add_rule("se-cellar-barrel-2", "plinth_base.stl", [144.3, -13.6, 3.05], [146.3, -11.6, 5.15], BENCH_WOOD)
    # Warm glowing tavern windows (recessed panes on north & west walls)
    add_rule("se-cellar-win-n-low", "plinth_base.stl", [145.5, -5.55, 4.15], [147.5, -4.65, 6.75], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-n-mid", "plinth_base.stl", [145.6, -5.55, 13.55], [147.6, -4.65, 16.15], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-n-top1", "plinth_base.stl", [141.8, -5.55, 19.15], [143.8, -4.65, 21.65], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-n-top2", "plinth_base.stl", [145.6, -5.55, 19.15], [147.6, -4.65, 21.65], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-w-mid1", "plinth_base.stl", [136.05, -16.4, 13.55], [136.75, -14.4, 16.15], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-w-mid2", "plinth_base.stl", [136.05, -11.2, 13.55], [136.75, -9.2, 16.15], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-w-top1", "plinth_base.stl", [136.05, -16.4, 19.15], [136.75, -14.4, 21.65], SYS_TOWN_BRASS)
    add_rule("se-cellar-win-w-top2", "plinth_base.stl", [136.05, -11.2, 19.15], [136.75, -9.2, 21.65], SYS_TOWN_BRASS)
    # Wrought-iron hanging lantern bracket & tavern sign + warm lantern core
    add_rule("se-cellar-lantern-arm", "plinth_base.stl", [144.0, -8.0, 6.8], [145.6, -5.8, 8.95], BOLLARD_STONE)
    add_rule("se-cellar-lantern-glow", "plinth_base.stl", [144.2, -7.8, 7.15], [145.4, -6.6, 8.30], SYS_TOWN_BRASS)
    add_rule("se-cellar-sign-w", "plinth_base.stl", [137.0, -13.3, 15.5], [139.0, -12.3, 17.5], BENCH_WOOD)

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

    # Parking lot asphalt. Stall lines are painted after the lot so they stay visible.
    for lot in L.data.get("parking", []):
        px_l, py_l, pw_l, pd_l = float(lot["x"]), float(lot["y"]), float(lot["w"]), float(lot["d"])
        pz = L.walk_z(px_l + pw_l / 2.0)
        add_rule("parking-lot", deck, [px_l + 0.05, py_l + 0.05, pz - 0.85], [px_l + pw_l - 0.05, py_l + pd_l - 0.05, pz + 0.8], PARKING_ASPHALT)

    # Street & plaza props on city_deck.stl
    z_main = float(L.plinth["h"]) + L.curb
    z_terr = z_main + float(L.left_terrace["rise"])
    z_apron = float(L.apron["h"]) + L.curb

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

    # Flat painted road markings. Last-match so split faces keep the mark color.
    for mark in road_mark_specs():
        add_rule(
            mark.name,
            deck,
            [mark.x0 - 0.04, mark.y0 - 0.04, mark.z - 0.35],
            [mark.x1 + 0.04, mark.y1 + 0.04, mark.z + 0.12],
            ROAD_MARKING,
        )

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
        for bid in members:
            if bid == "LW":
                w_col, r_col = BUILDING_COLORS["LW"]
                roof_split = lw_z + float(lw["h"]) - 5.5 + 0.02
                add_rule("LW-walls", stl_file, [lw["x"], lw["y"], lw_z - 2.0], [lw["x"] + lw["w"], lw["y"] + lw["d"], roof_split], w_col)
                add_rule("LW-roof", stl_file, [lw["x"], lw["y"], roof_split], [lw["x"] + lw["w"], lw["y"] + lw["d"], lw_z + float(lw["h"]) + 1.0], r_col)
                # Dark interiors make the opened side/rear windows and the OLED-safe
                # closed south recesses read as dark window openings.
                lw_win = (0.10, 0.11, 0.13)
                add_rule(
                    "LW-interior",
                    stl_file,
                    [float(lw["x"]) + 2.20, float(lw["y"]) + 3.20, lw_z + 0.40],
                    [float(lw["x"]) + float(lw["w"]) - 2.20, float(lw["y"]) + float(lw["d"]) - 1.70, roof_split],
                    lw_win,
                )
                for wi, wx_u in enumerate((4.2, float(lw["w"]) - 4.2)):
                    for fi, fl_z in enumerate((lw_z + 3.4, lw_z + 11.2, lw_z + 20.4)):
                        add_rule(
                            f"LW-south-window-{wi}-{fi}",
                            stl_file,
                            [float(lw["x"]) + wx_u - 1.18, float(lw["y"]) + 0.36, fl_z - 0.16],
                            [float(lw["x"]) + wx_u + 1.18, float(lw["y"]) + 1.15, fl_z + 3.36],
                            lw_win,
                        )
                # Sculpted Art-Deco portrait frame proud of LW's front inset wall (colored lw_win!)
                win_w = float(lw["display_w"]) + 0.4
                win_h = float(lw["display_h"]) + 0.4
                win_x = float(lw["x"]) + (float(lw["w"]) - win_w) / 2.0
                lw_body_h = float(lw["h"]) - 5.5
                win_z = min(max(lw_z + (float(lw["h"]) - win_h) / 2.0 - 0.8, lw_z + 2.0), lw_z + lw_body_h - win_h - 1.0)
                add_rule(
                    "LW-display-frame",
                    stl_file,
                    [win_x - 2.25, float(lw["y"]) - 1.50, win_z - 1.85],
                    [win_x + win_w + 2.25, float(lw["y"]) + 0.38, win_z + win_h + 2.60],
                    lw_win,
                )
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
                    add_rule(f"{bid}-roof", stl_file, [mx0, my0, roof_split], [mx1, my1, b.z_base + b.h + 1.0], r_col)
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
    add_rule("display-frame", "display_frame.stl", [-5, -35, -5], [155, 85, 85], DISPLAY_FRAME)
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

    payload = json.dumps({"palette": _SELECTED_NAME, "rules": rules}, indent=2) + "\n"
    tmp_path = target.parent / f".{target.name}.tmp"
    tmp_path.write_text(payload, encoding="utf-8")
    os.replace(tmp_path, target)
    return target
