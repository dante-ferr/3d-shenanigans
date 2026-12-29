#!/usr/bin/env python3
"""Prepare ready-to-slice, bed-oriented, support-minimized build plates for Bambu Lab A1 mini.

Reads all 29 assembled-coordinate STLs from `projects/system-diorama/print/*.stl`,
splits multi-body STLs into connected components, applies optimal support-minimizing
orientations, packs them onto 180 x 180 x 180 mm plates matching the gradual test
workflow in `print/TESTING.md`, verifies bounds/spacing/z_min mathematically, and
exports both `.3mf` (multi-object, individually selectable in Bambu Studio) and
binary `.stl` plates into `projects/system-diorama/print/plates/`.

`PLATE_SPECS` and `BAMBU_SLICED_STATS` are the single source of truth for nozzle,
filament, and print-time numbers. This script writes those numbers into
`print/print_plan.json`, `print/TESTING.md`, `print/plates/README.md`, and the
print totals in `print/README.md` and `README.md`.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import struct
import zipfile
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PRINT_DIR = ROOT / "print"
PLATES_DIR = PRINT_DIR / "plates"

# Bambu Lab A1 mini constraints
BED_X = 180.0
BED_Y = 180.0
BED_Z = 180.0
MIN_BED_MARGIN = 6.0
MIN_PART_SPACING = 5.0

# Multi-body STLs that should be split into connected components before orienting/packing.
# Single-body assemblies (plinth_base.stl, city_deck_main.stl) stay intact.
MULTI_BODY_STLS = {
    "arches.stl",
    "corner_rollers.stl",
    "led_harness.stl",
    "bldg_fillers_west.stl",
    "bldg_fillers_east.stl",
    "bldg_apron_mid.stl",
    "city_deck_apron.stl",
}

# Friendly component names for split multi-body STLs (sorted by min X, Y, Z)
COMPONENT_NAMES: dict[str, list[str]] = {
    "arches.stl": ["arch_south", "arch_north"],
    "bldg_fillers_west.stl": ["bldg_filler_west_B_W1", "bldg_filler_west_W8_W2"],
    "bldg_fillers_east.stl": [
        "bldg_filler_east_E1",
        "bldg_filler_east_E2",
        "bldg_filler_east_E3",
    ],
    "bldg_apron_mid.stl": ["bldg_apron_mid_P4_A2", "bldg_apron_mid_P5_A5"],
    "city_deck_apron.stl": ["city_deck_apron_west", "city_deck_apron_east"],
    "led_harness.stl": [
        "led_harness_apron_cradle_w",
        "led_harness_main_tray",
        "led_harness_riser",
        "led_harness_apron_cradle_e1",
        "led_harness_apron_cradle_e2",
    ],
}

# Optimal bed orientation per part name:
#   "orig"  = upright as modeled (flat base down)
#   "rx180" = flipped 180 deg around X (flat top sled down)
#   "rx90"  = rotated +90 deg around X (side face down)
#   "ry90"  = rotated +90 deg around Y (E/W side face down)
PART_ORIENTATIONS: dict[str, tuple[str, str]] = {
    "arch_south": ("ry90", "90° flat on E/W side (0-support arch)"),
    "arch_north": ("ry90", "90° flat on E/W side (0-support arch)"),
    "bogie": ("rx180", "180° flat on top sled face"),
    "led_harness_apron_cradle_w": ("rx90", "90° flat side down"),
    "led_harness_main_tray": ("orig", "Flat upright (0% overhang)"),
    "led_harness_riser": ("ry90", "90° flat on vertical east wall + flush column (zero floating leg!)"),
    "led_harness_apron_cradle_e1": ("rx90", "90° flat side down"),
    "led_harness_apron_cradle_e2": ("rx90", "90° flat side down"),
    "display_frame": ("rx-60", "-60° flat face-up (0-support sunburst relief)"),
}


@dataclass
class OrientedPart:
    name: str
    source_stl: str
    orient_code: str
    orient_note: str
    tris_local: np.ndarray  # (N, 3, 3) centered in XY, z_min == 0.0
    dims: np.ndarray  # (3,) dx, dy, dz
    vol_cm3: float
    ovh_before: float
    ovh_after: float
    bed_area_mm2: float
    # Placed on bed (filled by packer):
    tx: float = 0.0
    ty: float = 0.0
    tz: float = 0.0

    @property
    def tris_bed(self) -> np.ndarray:
        return self.tris_local + np.array([self.tx, self.ty, self.tz], dtype=np.float64)

    @property
    def bed_min(self) -> np.ndarray:
        return np.array(
            [self.tx - self.dims[0] / 2.0, self.ty - self.dims[1] / 2.0, self.tz],
            dtype=np.float64,
        )

    @property
    def bed_max(self) -> np.ndarray:
        return np.array(
            [
                self.tx + self.dims[0] / 2.0,
                self.ty + self.dims[1] / 2.0,
                self.tz + self.dims[2],
            ],
            dtype=np.float64,
        )


@dataclass
class PlateSpec:
    number: int
    slug: str
    title: str
    stage: str
    nozzle: str
    layer_height: str
    walls_infill: str
    supports: str
    notes: str
    part_filter: list[str]  # list of source STL filenames (in desired order)
    brim: str = "no brim"
    testing_parts: str = ""
    spacing: float = 6.0


PLATE_SPECS: list[PlateSpec] = [
    PlateSpec(
        number=0,
        slug="plate_00_quality_test",
        title="Plate 00 — Stage 0: Print Quality Quick-Check",
        stage="Stage 0 (Quality Quick-Check)",
        nozzle="0.2 mm",
        layer_height="0.08 mm High Quality",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="Ultra-fast detail check of the sculpted coupe (`car`) and rotated building `6`. Add a 5 mm outer brim. (Also slices on 0.4 mm @ 0.08 mm in ~27 min / 0.86 g.)",
        part_filter=["car.stl", "bldg_stop6.stl"],
        brim="5 mm brim",
        testing_parts="`car` + `6` (`bldg_stop6`) **ONLY**",
        spacing=8.0,
    ),
    PlateSpec(
        number=1,
        slug="plate_01_drive_test",
        title="Plate 01 — Stage 1: Drive & Fit Micro-Test",
        stage="Stage 1 (Drive Micro-Test)",
        nozzle="0.4 mm",
        layer_height="0.12 mm High Quality",
        walls_infill="4 walls, 40% gyroid (100% on pulley_20t)",
        supports="NONE",
        notes="Keep 0.4 mm nozzle for stronger gear teeth & rollers. Add 3 mm outer brim. Reuse `car` from Plate 0.",
        part_filter=["pulley_20t.stl", "bogie.stl", "corner_rollers.stl"],
        brim="3 mm brim",
        testing_parts="Pulley, bogie, 8× rollers",
        spacing=8.0,
    ),
    PlateSpec(
        number=2,
        slug="plate_02_led_harness",
        title="Plate 02 — Stage 2: Interlocking LED Harness (5 pcs)",
        stage="Stage 2 (LED Harness — 0.4 mm)",
        nozzle="0.4 mm",
        layer_height="0.16 mm High Quality",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="100% hidden inside plinth — print on 0.4 mm nozzle with 5 mm outer brim. All 4 pieces (including flush-column riser) lie 100% flat with zero floating legs.",
        part_filter=["led_harness.stl"],
        brim="5 mm brim",
        testing_parts="LED harness ×5 (wire frame + baffles + 3 apron cradles)",
        spacing=6.0,
    ),
    PlateSpec(
        number=3,
        slug="plate_03_plinth_base",
        title="Plate 03 — Stage 3: Hollow Plinth Base",
        stage="Stage 3 (Plinth & Bench Run — 0.4 mm)",
        nozzle="0.4 mm",
        layer_height="0.20 mm Standard",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="Last 0.4 mm plate! 30° display bezel, 45° pin corbels, Hall gusset, and USB bay roof are self-supporting.",
        part_filter=["plinth_base.stl"],
        brim="no brim",
        testing_parts="Hollow plinth base",
        spacing=6.0,
    ),
    PlateSpec(
        number=4,
        slug="plate_04_city_deck_main",
        title="Plate 04 — Stage 4: City Deck Main",
        stage="Stage 4 (City Deck Main — 0.2 mm)",
        nozzle="0.2 mm",
        layer_height="0.10 mm Standard",
        walls_infill="3 walls, 15% gyroid",
        supports="Tree (auto), On build plate only",
        notes="ONLY plate requiring supports. 0.2 mm nozzle makes benches, planters, café kiosk, bollards, 0.72 mm plaza circuit traces, stairs, and SYS-TOWN lettering crisp.",
        part_filter=["city_deck_main.stl"],
        brim="no brim",
        testing_parts="Main city deck (plazas, benches, stairs, `SYS-TOWN`)",
        spacing=6.0,
    ),
    PlateSpec(
        number=5,
        slug="plate_05_city_deck_apron",
        title="Plate 05 — Stage 5: Front Apron Deck & SE Cellar (3 pcs)",
        stage="Stage 5 (Front Apron Deck & SE Cellar — 0.2 mm)",
        nozzle="0.2 mm",
        layer_height="0.10 mm Standard",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="0.2 mm nozzle makes the lower apron ramp, A1–A5 sockets, and SE cellar tavern (barrels, doors, lantern, stone voussoirs) razor-sharp. Zero supports.",
        part_filter=["city_deck_apron.stl", "se_cellar.stl"],
        brim="no brim",
        testing_parts="Front apron deck ×2 + `se_cellar` insert",
        spacing=6.0,
    ),
    PlateSpec(
        number=6,
        slug="plate_06_fit_coupon",
        title="Plate 06 — Stage 6: OLED Fit, Hero Arches & Display Frame (5 pcs)",
        stage="Stage 6 (OLED, Arches & Display Frame — 0.2 mm)",
        nozzle="0.2 mm",
        layer_height="0.08 mm High Quality",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="0.2 mm nozzle makes LW/LE louvers, stop8 windows, balustraded arches, and stepped-sunburst display frame ultra-crisp. Add 3 mm outer brim.",
        part_filter=["bldg_load_pair.stl", "bldg_stop8.stl", "arches.stl", "display_frame.stl"],
        brim="3 mm brim",
        testing_parts="`LW+LE`, `stop8`, 2× arches, `display_frame`",
        spacing=8.0,
    ),
    PlateSpec(
        number=7,
        slug="plate_07_buildings_a",
        title="Plate 07 — Stage 7: Hero Landmarks & Tall Buildings (8 pcs)",
        stage="Stage 7 (Buildings Part 1 — Tall & Hero)",
        nozzle="0.2 mm",
        layer_height="0.08 mm High Quality",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="0.2 mm nozzle for the 8 tallest/hero blocks (`M`, `T`, `1`–`4`, `A1`, `A3`). Add 3 mm outer brim.",
        part_filter=[
            "bldg_monument.stl",
            "bldg_stop2_w2.stl",
            "bldg_stop3.stl",
            "bldg_apron_p7p8.stl",
            "bldg_tower.stl",
            "bldg_apron_w.stl",
            "bldg_stop1_b1.stl",
            "bldg_stop4_w4.stl",
        ],
        brim="3 mm brim",
        testing_parts="Tall & hero buildings (8 pcs: `M`, `T`, `1`–`4`, `A1`, `A3`)",
        spacing=6.0,
    ),
    PlateSpec(
        number=8,
        slug="plate_08_buildings_b",
        title="Plate 08 — Stage 8: Remaining Low Buildings & Scenery (13 pcs)",
        stage="Stage 8 (Buildings Part 2 — Low & Scenery)",
        nozzle="0.2 mm",
        layer_height="0.08 mm High Quality",
        walls_infill="3 walls, 15% gyroid",
        supports="NONE",
        notes="0.2 mm nozzle for the 13 shorter blocks (`5`, `7`, `9`, `10`, `C`, `A2`, `A4`, `A5`, `W1`–`W2`, `E1`–`E3`; max Z = 19 mm). Add 3 mm outer brim for small filler bases.",
        part_filter=[
            "bldg_stop5_s5.stl",
            "bldg_stop9.stl",
            "bldg_stop10.stl",
            "bldg_apron_f4.stl",
            "bldg_apron_mid.stl",
            "bldg_fillers_west.stl",
            "bldg_court_n9e9.stl",
            "bldg_fillers_east.stl",
            "bldg_stop7_e7.stl",
        ],
        brim="3 mm brim",
        testing_parts="Low buildings & scenery (13 pcs: `5`/`7`/`9`/`10`, `C`, `A2`/`A4`/`A5`, `W1`–`W2`, `E1`–`E3`)",
        spacing=6.0,
    ),
]


def load_stl_tris(path: Path) -> np.ndarray:
    """Load binary or ASCII STL as float64 array of shape (N, 3, 3)."""
    data = path.read_bytes()
    if len(data) >= 84:
        n_tris = struct.unpack_from("<I", data, 80)[0]
        if 84 + n_tris * 50 == len(data):
            dt = np.dtype([("n", "<3f4"), ("v", "<3f4", (3,)), ("attr", "<u2")])
            arr = np.frombuffer(data, dtype=dt, offset=84, count=n_tris)
            return arr["v"].astype(np.float64).copy()
    verts: list[tuple[float, float, float]] = []
    for line in data.decode("utf-8", errors="ignore").splitlines():
        s = line.strip()
        if s.startswith("vertex "):
            p = s.split()
            verts.append((float(p[1]), float(p[2]), float(p[3])))
    return np.array(verts, dtype=np.float64).reshape((-1, 3, 3))


def save_binary_stl(path: Path, tris: np.ndarray, header_text: str) -> None:
    """Write triangles (N, 3, 3) to a clean binary STL file."""
    n = len(tris)
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    cross = np.cross(v1 - v0, v2 - v0)
    norms = np.linalg.norm(cross, axis=1, keepdims=True)
    unit_n = np.divide(cross, norms, out=np.zeros_like(cross), where=norms > 1e-12)

    dt = np.dtype([("n", "<3f4"), ("v", "<3f4", (3,)), ("attr", "<u2")])
    buf = np.zeros(n, dtype=dt)
    buf["n"] = unit_n.astype(np.float32)
    buf["v"] = tris.astype(np.float32)
    buf["attr"] = 0

    hdr = header_text.encode("ascii", errors="ignore")[:80].ljust(80, b" ")
    with path.open("wb") as f:
        f.write(hdr)
        f.write(struct.pack("<I", n))
        f.write(buf.tobytes())


def split_components(tris: np.ndarray) -> list[np.ndarray]:
    """Split a triangle soup into connected components via quantized vertices."""
    n = len(tris)
    q = np.round(tris * 10000.0).astype(np.int64)
    q_view = (
        np.ascontiguousarray(q.reshape(-1, 3))
        .view([("x", np.int64), ("y", np.int64), ("z", np.int64)])
        .ravel()
    )
    _, inv = np.unique(q_view, return_inverse=True)
    tri_v = inv.reshape(n, 3)
    num_v = int(tri_v.max()) + 1

    parent = list(range(num_v))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(n):
        a, b, c = int(tri_v[i, 0]), int(tri_v[i, 1]), int(tri_v[i, 2])
        ra, rb, rc = find(a), find(b), find(c)
        parent[rb] = ra
        parent[rc] = ra

    groups: dict[int, list[int]] = defaultdict(list)
    for i in range(n):
        groups[find(int(tri_v[i, 0]))].append(i)

    comps = [tris[idxs] for idxs in groups.values()]
    comps.sort(key=lambda t: (float(t[:, :, 0].min()), float(t[:, :, 1].min()), float(t[:, :, 2].min())))
    return comps


def apply_rotation(tris: np.ndarray, code: str) -> np.ndarray:
    """Apply exact 90/180-degree axis rotation."""
    if code == "orig":
        return tris.copy()
    if code == "rx180":
        R = np.array([[1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, -1.0]])
    elif code == "rx90":
        R = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, -1.0], [0.0, 1.0, 0.0]])
    elif code == "rx-90":
        R = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, -1.0, 0.0]])
    elif code == "rx-60":
        c, s = math.cos(math.radians(-60.0)), math.sin(math.radians(-60.0))
        R = np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])
    elif code == "ry90":
        R = np.array([[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [-1.0, 0.0, 0.0]])
    elif code == "ry-90":
        R = np.array([[0.0, 0.0, -1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]])
    else:
        raise ValueError(f"Unknown rotation code: {code}")
    return tris @ R.T


def compute_metrics(tris: np.ndarray) -> tuple[np.ndarray, float, float, float]:
    """Return (dims, vol_cm3, steep_overhang_pct, bed_contact_mm2)."""
    pts = tris.reshape(-1, 3)
    bmin = pts.min(axis=0)
    bmax = pts.max(axis=0)
    dims = bmax - bmin

    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    cross = np.cross(v1 - v0, v2 - v0)
    norms = np.linalg.norm(cross, axis=1)
    areas = 0.5 * norms
    vol_mm3 = abs(float(np.sum(np.einsum("ij,ij->i", v0, cross)))) / 6.0
    unit_n = np.divide(
        cross, norms[:, None], out=np.zeros_like(cross), where=norms[:, None] > 1e-12
    )
    cz = (v0[:, 2] + v1[:, 2] + v2[:, 2]) / 3.0
    steep_mask = (unit_n[:, 2] < -0.85) & (cz > bmin[2] + 0.6)
    steep_pct = 100.0 * float(np.sum(areas[steep_mask])) / max(float(np.sum(areas)), 1e-6)
    bed_mask = (unit_n[:, 2] < -0.95) & (cz <= bmin[2] + 0.15)
    bed_area = float(np.sum(areas[bed_mask]))
    return dims, vol_mm3 / 1000.0, steep_pct, bed_area


def normalize_to_local(tris: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Center mesh in XY around (0, 0) and drop z_min strictly to 0.000."""
    pts = tris.reshape(-1, 3)
    bmin = pts.min(axis=0)
    bmax = pts.max(axis=0)
    cx = 0.5 * (bmin[0] + bmax[0])
    cy = 0.5 * (bmin[1] + bmax[1])
    shifted = tris - np.array([cx, cy, bmin[2]], dtype=np.float64)
    # Clamp tiny floating noise on z=0
    z_min = float(shifted[:, :, 2].min())
    if z_min != 0.0:
        shifted[:, :, 2] -= z_min
    dims = bmax - bmin
    return shifted, dims


def load_and_orient_all_parts() -> dict[str, list[OrientedPart]]:
    """Load every STL in PRINT_DIR, split multi-body STLs, and apply optimal orientations."""
    by_stl: dict[str, list[OrientedPart]] = {}
    for stl_path in sorted(PRINT_DIR.glob("*.stl")):
        tris = load_stl_tris(stl_path)
        if stl_path.name in MULTI_BODY_STLS:
            comps = split_components(tris)
        else:
            comps = [tris]

        parts: list[OrientedPart] = []
        stem = stl_path.stem
        custom_names = COMPONENT_NAMES.get(stl_path.name)

        for idx, comp_tris in enumerate(comps):
            if custom_names and idx < len(custom_names):
                part_name = custom_names[idx]
            elif len(comps) > 1:
                part_name = f"{stem}_{idx + 1:02d}"
            else:
                part_name = stem

            _, _, ovh_before, _ = compute_metrics(comp_tris)
            orient_code, orient_note = PART_ORIENTATIONS.get(
                part_name, ("orig", "Flat upright (base at z=0)")
            )
            oriented = apply_rotation(comp_tris, orient_code)
            local_tris, dims = normalize_to_local(oriented)
            _, vol_cm3, ovh_after, bed_area = compute_metrics(local_tris)

            parts.append(
                OrientedPart(
                    name=part_name,
                    source_stl=stl_path.name,
                    orient_code=orient_code,
                    orient_note=orient_note,
                    tris_local=local_tris,
                    dims=dims,
                    vol_cm3=vol_cm3,
                    ovh_before=ovh_before,
                    ovh_after=ovh_after,
                    bed_area_mm2=bed_area,
                )
            )
        by_stl[stl_path.name] = parts
    return by_stl


def pack_plate(parts: list[OrientedPart], spacing: float) -> tuple[float, float, float]:
    """Shelf-pack parts into usable bed area and center on the 180 x 180 mm build plate.

    Returns (footprint_x, footprint_y, max_z).
    """
    usable_x = BED_X - 2.0 * MIN_BED_MARGIN
    usable_y = BED_Y - 2.0 * MIN_BED_MARGIN

    # Sort tallest-in-Y then widest-in-X for tightest shelf packing
    order = sorted(
        range(len(parts)),
        key=lambda i: (round(float(parts[i].dims[1]), 2), round(float(parts[i].dims[0]), 2)),
        reverse=True,
    )

    cur_x = 0.0
    cur_y = 0.0
    row_h = 0.0
    placements: dict[int, tuple[float, float]] = {}

    for idx in order:
        dx, dy = float(parts[idx].dims[0]), float(parts[idx].dims[1])
        if cur_x > 0.0 and cur_x + spacing + dx > usable_x + 1e-6:
            cur_x = 0.0
            cur_y += row_h + spacing
            row_h = 0.0
        px = cur_x + (spacing if cur_x > 0.0 else 0.0)
        py = cur_y
        placements[idx] = (px + dx / 2.0, py + dy / 2.0)
        cur_x = px + dx
        row_h = max(row_h, dy)

    total_w = max(placements[i][0] + float(parts[i].dims[0]) / 2.0 for i in range(len(parts)))
    total_h = max(placements[i][1] + float(parts[i].dims[1]) / 2.0 for i in range(len(parts)))

    if total_w > usable_x + 1e-6 or total_h > usable_y + 1e-6:
        raise RuntimeError(
            f"Packed footprint {total_w:.1f} x {total_h:.1f} mm exceeds usable "
            f"{usable_x:.1f} x {usable_y:.1f} mm!"
        )

    # Center the packed layout on the 180 x 180 mm bed
    off_x = 0.5 * (BED_X - total_w)
    off_y = 0.5 * (BED_Y - total_h)
    for i, p in enumerate(parts):
        cx, cy = placements[i]
        p.tx = round(off_x + cx, 4)
        p.ty = round(off_y + cy, 4)
        p.tz = 0.0

    max_z = max(float(p.dims[2]) for p in parts)
    return total_w, total_h, max_z


def verify_plate(spec: PlateSpec, parts: list[OrientedPart]) -> dict:
    """Mathematically verify z_min == 0, A1 mini bounds, bed margin, and XY spacing."""
    min_x = float("inf")
    min_y = float("inf")
    max_x = float("-inf")
    max_y = float("-inf")
    max_z = 0.0
    max_zmin_err = 0.0
    min_gap = float("inf")

    for p in parts:
        tris = p.tris_bed
        pts = tris.reshape(-1, 3)
        bmin = pts.min(axis=0)
        bmax = pts.max(axis=0)

        zmin_err = abs(float(bmin[2]))
        max_zmin_err = max(max_zmin_err, zmin_err)
        if zmin_err > 1e-5:
            raise AssertionError(f"{spec.slug} / {p.name}: z_min={bmin[2]:.6f} != 0.000")

        if bmin[0] < MIN_BED_MARGIN - 1e-5 or bmax[0] > BED_X - MIN_BED_MARGIN + 1e-5:
            raise AssertionError(
                f"{spec.slug} / {p.name}: X=[{bmin[0]:.2f}, {bmax[0]:.2f}] violates >= {MIN_BED_MARGIN} mm margin"
            )
        if bmin[1] < MIN_BED_MARGIN - 1e-5 or bmax[1] > BED_Y - MIN_BED_MARGIN + 1e-5:
            raise AssertionError(
                f"{spec.slug} / {p.name}: Y=[{bmin[1]:.2f}, {bmax[1]:.2f}] violates >= {MIN_BED_MARGIN} mm margin"
            )
        if bmax[2] > BED_Z + 1e-5:
            raise AssertionError(
                f"{spec.slug} / {p.name}: Z_max={bmax[2]:.2f} exceeds {BED_Z} mm"
            )

        min_x = min(min_x, float(bmin[0]))
        min_y = min(min_y, float(bmin[1]))
        max_x = max(max_x, float(bmax[0]))
        max_y = max(max_y, float(bmax[1]))
        max_z = max(max_z, float(bmax[2]))

    for i in range(len(parts)):
        a_min, a_max = parts[i].bed_min, parts[i].bed_max
        for j in range(i + 1, len(parts)):
            b_min, b_max = parts[j].bed_min, parts[j].bed_max
            gap_x = max(b_min[0] - a_max[0], a_min[0] - b_max[0])
            gap_y = max(b_min[1] - a_max[1], a_min[1] - b_max[1])
            sep = max(gap_x, gap_y)
            min_gap = min(min_gap, sep)
            if sep < MIN_PART_SPACING - 1e-4:
                raise AssertionError(
                    f"{spec.slug}: {parts[i].name} & {parts[j].name} XY gap={sep:.2f} mm < {MIN_PART_SPACING} mm"
                )

    margin_x = min(min_x, BED_X - max_x)
    margin_y = min(min_y, BED_Y - max_y)
    return {
        "footprint_x": max_x - min_x,
        "footprint_y": max_y - min_y,
        "max_z": max_z,
        "min_margin": min(margin_x, margin_y),
        "min_gap": min_gap if len(parts) > 1 else None,
        "max_zmin_err": max_zmin_err,
    }


def export_3mf(path: Path, title: str, parts: list[OrientedPart]) -> None:
    """Export a standard multi-object 3MF file where each part is independently selectable."""
    content_types = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        '  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        '  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
        "</Types>\n"
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        '  <Relationship Target="/3D/3dmodel.model" Id="rel0" '
        'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
        "</Relationships>\n"
    )

    lines: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<model unit="millimeter" xml:lang="en-US" '
        'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
        f'  <metadata name="Title">{escape(title)}</metadata>',
        '  <metadata name="Application">SYS-Town prepare_plates.py (Bambu Lab A1 mini)</metadata>',
        "  <resources>",
    ]

    build_items: list[str] = []
    for obj_id, p in enumerate(parts, start=1):
        tris = p.tris_local
        n = len(tris)
        # Deduplicate vertices per object for compact 3MF size
        flat = np.round(tris.reshape(-1, 3), 5)
        q = np.round(flat * 100000.0).astype(np.int64)
        q_view = (
            np.ascontiguousarray(q)
            .view([("x", np.int64), ("y", np.int64), ("z", np.int64)])
            .ravel()
        )
        _, first_idx, inv = np.unique(q_view, return_index=True, return_inverse=True)
        uniq_verts = flat[first_idx]
        tri_idx = inv.reshape(n, 3)

        lines.append(f'    <object id="{obj_id}" name="{escape(p.name)}" type="model">')
        lines.append("      <mesh>")
        lines.append("        <vertices>")
        lines.extend(
            f'          <vertex x="{v[0]:.5f}" y="{v[1]:.5f}" z="{v[2]:.5f}"/>'
            for v in uniq_verts
        )
        lines.append("        </vertices>")
        lines.append("        <triangles>")
        lines.extend(
            f'          <triangle v1="{int(t[0])}" v2="{int(t[1])}" v3="{int(t[2])}"/>'
            for t in tri_idx
        )
        lines.append("        </triangles>")
        lines.append("      </mesh>")
        lines.append("    </object>")

        build_items.append(
            f'    <item objectid="{obj_id}" transform="1 0 0 0 1 0 0 0 1 '
            f'{p.tx:.4f} {p.ty:.4f} {p.tz:.4f}"/>'
        )

    lines.append("  </resources>")
    lines.append("  <build>")
    lines.extend(build_items)
    lines.append("  </build>")
    lines.append("</model>")
    model_xml = "\n".join(lines) + "\n"

    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", rels)
        zf.writestr("3D/3dmodel.model", model_xml)


# Verified Bambu Studio v2.9 (A1 mini, Generic PLA, Textured PEI Plate) slicer measurements
BAMBU_SLICED_STATS: dict[int, tuple[float, int]] = {
    0: (0.77, 38),     # 0.2 mm nozzle, 0.08 mm HQ, 5 mm brim (150 layers)
    1: (2.56, 29),     # 0.4 mm nozzle, 0.12 mm HQ, 3 mm brim (93 layers)
    2: (7.67, 42),     # 0.4 mm nozzle, 0.16 mm HQ, 5 mm brim (87 layers)
    3: (97.00, 210),   # 0.4 mm nozzle, 0.20 mm Std, no brim (196 layers)
    4: (32.25, 528),   # 0.2 mm nozzle, 0.10 mm Std, Tree auto build plate only (139 layers)
    5: (6.84, 99),     # 0.2 mm nozzle, 0.10 mm Std, no brim (259 layers)
    6: (10.84, 225),   # 0.2 mm nozzle, 0.08 mm HQ, 3 mm brim (437 layers)
    7: (15.72, 399),   # 0.2 mm nozzle, 0.08 mm HQ, 3 mm brim (437 layers)
    8: (10.70, 262),   # 0.2 mm nozzle, 0.08 mm HQ, 3 mm brim (237 layers)
}
PLATE_0_BASELINE_04: tuple[float, int] = (0.86, 27)  # 0.4 mm nozzle, 0.08 mm HQ, 5 mm brim
STRUCTURAL_PLATES = (1, 2, 3)
VISIBLE_PLATES = (0, 4, 5, 6, 7, 8)
TESTING_TEMPLATE = Path(__file__).resolve().parent / "templates" / "TESTING.md"
PRINT_PLAN_PATH = PRINT_DIR / "print_plan.json"
TESTING_PATH = PRINT_DIR / "TESTING.md"
PRINT_README_PATH = PRINT_DIR / "README.md"
PROJECT_README_PATH = ROOT / "README.md"


def round_half_up(value: float, digits: int) -> float:
    """Round half away from zero so 184.35 g displays as 184.4 g."""
    factor = 10 ** digits
    return math.floor(value * factor + 0.5) / factor


def format_grams(grams: float, digits: int = 2) -> str:
    return f"{grams:.{digits}f}"


def format_grams_1(grams: float) -> str:
    return f"{round_half_up(grams, 1):.1f}"


def format_print_time(mins_int: int) -> str:
    if mins_int < 60:
        return f"~{mins_int} min"
    h, m = divmod(mins_int, 60)
    return f"~{h} h {m:02d} min"


def format_print_time_plain(mins_int: int) -> str:
    return format_print_time(mins_int).lstrip("~")


def estimate_filament_and_time(spec: PlateSpec, parts: list[OrientedPart]) -> tuple[float, str, int]:
    """Return Bambu Studio-verified PLA grams, formatted print time, and total minutes."""
    if spec.number in BAMBU_SLICED_STATS:
        grams, mins_int = BAMBU_SLICED_STATS[spec.number]
    else:
        total_vol = sum(p.vol_cm3 for p in parts)
        grams = round(total_vol * 1.12 + 1.0, 2)
        mins_int = int(round(10 + total_vol * 4.5))
    return grams, format_print_time(mins_int), mins_int


def testing_profile(spec: PlateSpec) -> str:
    layer = spec.layer_height.replace(" High Quality", " HQ").replace(" Standard", " Std")
    if spec.brim == "no brim":
        brim = "no brim"
    else:
        brim_txt = spec.brim.replace(" brim", "")
        brim = f"**`{brim_txt}` brim**" if spec.number == 2 else f"`{brim_txt}` brim"
    return f"`{layer}`, {brim}"


def testing_supports(spec: PlateSpec) -> str:
    if spec.supports.upper() == "NONE":
        return "None"
    return spec.supports


def build_print_plan(
    plate_results: list[dict],
    all_parts: list[tuple[int, OrientedPart]],
    source_stl_count: int,
) -> dict:
    """Build the shared print-plan payload used by docs and the live viewer."""
    plates = []
    stls: dict[str, dict] = {}
    for r in plate_results:
        spec: PlateSpec = r["spec"]
        parts: list[OrientedPart] = r["parts"]
        plates.append(
            {
                "number": spec.number,
                "slug": spec.slug,
                "nozzle": spec.nozzle,
                "nozzle_mm": float(spec.nozzle.split()[0]),
                "layer_height": spec.layer_height,
                "brim": spec.brim,
                "supports": spec.supports,
                "grams": r["grams"],
                "minutes": r["mins"],
                "time": r["time"],
                "oriented_parts": len(parts),
                "source_stls": list(spec.part_filter),
            }
        )
        vol_by_stl: dict[str, float] = defaultdict(float)
        for p in parts:
            vol_by_stl[p.source_stl] += p.vol_cm3
        total_vol = sum(vol_by_stl.values()) or 1.0
        allocated_grams = 0.0
        allocated_mins = 0.0
        stl_names = list(spec.part_filter)
        for i, stl_name in enumerate(stl_names):
            share = vol_by_stl[stl_name] / total_vol
            if i == len(stl_names) - 1:
                grams = round(r["grams"] - allocated_grams, 2)
                minutes = round(r["mins"] - allocated_mins, 2)
            else:
                grams = round(r["grams"] * share, 2)
                minutes = round(r["mins"] * share, 2)
                allocated_grams += grams
                allocated_mins += minutes
            stls[stl_name] = {
                "plate": spec.number,
                "nozzle": spec.nozzle,
                "nozzle_mm": float(spec.nozzle.split()[0]),
                "grams": grams,
                "minutes": minutes,
                "vol_cm3": round(vol_by_stl[stl_name], 4),
            }

    def group(plate_numbers: tuple[int, ...], nozzle_mm: float) -> dict:
        selected = [p for p in plates if p["number"] in plate_numbers]
        return {
            "nozzle_mm": nozzle_mm,
            "plates": list(plate_numbers),
            "grams": round(sum(p["grams"] for p in selected), 2),
            "minutes": sum(p["minutes"] for p in selected),
            "oriented_parts": sum(p["oriented_parts"] for p in selected),
        }

    structural = group(STRUCTURAL_PLATES, 0.4)
    visible = group(VISIBLE_PLATES, 0.2)
    total_grams = round(sum(p["grams"] for p in plates), 2)
    total_minutes = sum(p["minutes"] for p in plates)
    baseline_grams, baseline_mins = PLATE_0_BASELINE_04
    return {
        "generated_by": "cad/printable/prepare_plates.py",
        "printer": {
            "name": "Bambu Lab A1 mini",
            "build_volume_mm": [180, 180, 180],
            "nozzles_mm": [0.4, 0.2],
        },
        "source_stl_count": source_stl_count,
        "oriented_part_count": len(all_parts),
        "plate_count": len(plates),
        "total_grams": total_grams,
        "total_minutes": total_minutes,
        "groups": {"structural": structural, "visible": visible},
        "plate_0_baseline_04": {"grams": baseline_grams, "minutes": baseline_mins},
        "plates": plates,
        "stls": stls,
    }


def render_summary_table(plan: dict) -> str:
    rows = [
        "| Stage | Plate | Parts | Nozzle | Profile & Brim | Est. Filament | Est. Print Time | Supports |",
        "| :---: | --- | --- | :---: | --- | :---: | :---: | --- |",
    ]
    specs = {spec.number: spec for spec in PLATE_SPECS}
    for plate in plan["plates"]:
        spec = specs[plate["number"]]
        nozzle = f"**`{spec.nozzle}`**\\*" if spec.number == 0 else f"**`{spec.nozzle}`**"
        rows.append(
            f"| **{spec.number}** | [`{spec.slug}.3mf`](plates/{spec.slug}.3mf) | {spec.testing_parts} "
            f"| {nozzle} | {testing_profile(spec)} | **{format_grams(plate['grams'])} g** | "
            f"**{plate['time']}** | {testing_supports(spec)} |"
        )
    structural = plan["groups"]["structural"]
    visible = plan["groups"]["visible"]
    rows.extend(
        [
            f"| **Subtotal** | **Stages 1–3 ({structural['oriented_parts']} parts)** | Drivetrain, harness & plinth | "
            f"**`0.4 mm`** | 15% gyroid (`40%` Plate 1) | **{format_grams(structural['grams'])} g** | "
            f"**{format_print_time(structural['minutes'])}** | None |",
            f"| **Subtotal** | **Stages 0 & 4–8 ({visible['oriented_parts']} parts)** | Decks, buildings, arches & car | "
            f"**`0.2 mm`** | `0.08–0.10 mm`, 15% gyroid | **{format_grams(visible['grams'])} g** | "
            f"**{format_print_time(visible['minutes'])}** | Plate 4 only |",
            f"| **Total** | **{plan['plate_count']} plates ({plan['oriented_part_count']} parts)** | Full SYS-Town diorama | "
            f"**Hybrid** | 1 single hotend swap | **~{format_grams_1(plan['total_grams'])} g** | "
            f"**{format_print_time(plan['total_minutes'])}** | Plate 4 only |",
        ]
    )
    return "\n".join(rows)


def template_values(plan: dict) -> dict[str, str]:
    structural = plan["groups"]["structural"]
    visible = plan["groups"]["visible"]
    baseline = plan["plate_0_baseline_04"]
    values = {
        "plate_count": str(plan["plate_count"]),
        "source_stl_count": str(plan["source_stl_count"]),
        "oriented_part_count": str(plan["oriented_part_count"]),
        "structural_grams_1": format_grams_1(structural["grams"]),
        "structural_time": format_print_time(structural["minutes"]),
        "visible_grams_1": format_grams_1(visible["grams"]),
        "visible_time": format_print_time(visible["minutes"]),
        "total_grams_1": format_grams_1(plan["total_grams"]),
        "total_time": format_print_time(plan["total_minutes"]),
        "summary_table": render_summary_table(plan),
        "plate_0_baseline_grams": format_grams(baseline["grams"]),
        "plate_0_baseline_time": format_print_time(baseline["minutes"]),
        "plate_0_baseline_time_plain": format_print_time_plain(baseline["minutes"]),
    }
    specs = {spec.number: spec for spec in PLATE_SPECS}
    for plate in plan["plates"]:
        spec = specs[plate["number"]]
        values[f"stage_{plate['number']}_stats"] = (
            f"`{spec.nozzle}` nozzle, ~{format_grams(plate['grams'])} g PLA, {plate['time']}"
        )
    return values


def render_template(path: Path, values: dict[str, str]) -> str:
    text = path.read_text(encoding="utf-8")
    missing = sorted({m.group(1) for m in re.finditer(r"\{\{([a-z0-9_]+)\}\}", text)} - set(values))
    if missing:
        raise RuntimeError(f"{path.name} is missing template values: {missing}")
    for key, value in values.items():
        text = text.replace(f"{{{{{key}}}}}", value)
    leftover = re.findall(r"\{\{[^}]+\}\}", text)
    if leftover:
        raise RuntimeError(f"{path.name} still has unreplaced placeholders: {leftover}")
    return text


def write_print_plan_json(plan: dict) -> None:
    PRINT_PLAN_PATH.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")


def write_testing_md(plan: dict) -> None:
    TESTING_PATH.write_text(render_template(TESTING_TEMPLATE, template_values(plan)), encoding="utf-8")


def replace_marked_block(path: Path, marker: str, body: str) -> None:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"(<!-- {re.escape(marker)}:start -->\n).*?(<!-- {re.escape(marker)}:end -->)",
        re.DOTALL,
    )
    if not pattern.search(text):
        raise RuntimeError(f"{path} is missing <!-- {marker}:start/end --> markers")
    path.write_text(pattern.sub(rf"\1{body}\n\2", text), encoding="utf-8")


def sync_readme_totals(plan: dict) -> None:
    structural = plan["groups"]["structural"]
    visible = plan["groups"]["visible"]
    print_body = "\n".join(
        [
            f"- **`0.4 mm` nozzle** → internal & structural plates (**Stages 1–3**: drivetrain, `led_harness`, `plinth_base` — **~{format_grams_1(structural['grams'])} g / {format_print_time(structural['minutes'])}**).",
            f"- **`0.2 mm` nozzle** → all visible top surfaces (**Stages 0 & 4–8**: `city_deck_main`, `city_deck_apron`, all 20 buildings, arches, and `12 mm` car — **~{format_grams_1(visible['grams'])} g / {format_print_time(visible['minutes'])}**).",
            "",
            f"> **Ready to print?** Open the pre-oriented, zero-knife-edge **{plan['plate_count']} `.3mf` build plates** in **[`plates/README.md`](plates/README.md)** and follow the gradual bench-test guide in **[`TESTING.md`](TESTING.md)** (total **~{format_grams_1(plan['total_grams'])} g PLA**, **{format_print_time(plan['total_minutes'])}** with 1 quick-swap nozzle change)!",
        ]
    )
    project_body = (
        "  on a **Bambu Lab A1 mini** (`180 × 180 × 180 mm`) in single-color PLA using a\n"
        "  **hybrid `0.4 mm` + `0.2 mm` quick-swap nozzle workflow** (`0.4 mm` for the\n"
        "  plinth, LED harness & drivetrain; `0.2 mm` for both city decks, all 20\n"
        f"  buildings, arches & vintage car; ~{format_grams_1(plan['total_grams'])} g PLA / {format_print_time(plan['total_minutes'])} total), then\n"
        "  hand-painted with acrylics. See [docs/theme.md](docs/theme.md)."
    )
    replace_marked_block(PRINT_README_PATH, "print-plan-totals", print_body)
    replace_marked_block(PROJECT_README_PATH, "print-plan-totals", project_body)


def write_print_docs(plan: dict, plate_results: list[dict], all_parts: list[tuple[int, OrientedPart]]) -> None:
    write_print_plan_json(plan)
    write_testing_md(plan)
    write_plates_readme(plate_results, all_parts, plan)
    sync_readme_totals(plan)


def write_plates_readme(
    plate_results: list[dict],
    all_parts: list[tuple[int, OrientedPart]],
    plan: dict,
) -> None:
    """Write projects/system-diorama/print/plates/README.md with full plate & overhang tables."""
    structural = plan["groups"]["structural"]
    visible = plan["groups"]["visible"]
    lines: list[str] = [
        "# Ready-to-Slice Build Plates — SYS-Town (Bambu Lab A1 mini)",
        "",
        f"Generated parametrically from the {plan['source_stl_count']} assembled-coordinate STLs in [`print/`](../) by "
        "[`cad/printable/prepare_plates.py`](../../cad/printable/prepare_plates.py).",
        "",
        "- **Printer:** Bambu Lab A1 mini (`180 × 180 × 180 mm` build volume, **hybrid `0.4 mm` + `0.2 mm` quick-swap nozzles**, Generic PLA, Textured PEI Plate)",
        "- **Format:** Each plate is exported as both **`.3mf`** (recommended — every part is a separate, "
        "individually selectable object pre-positioned on the `180 × 180 mm` bed) and **`.stl`** (merged plate mesh).",
        "- **Verified invariants:** Every single part has `z_min == 0.000 mm`, `>= 6.0 mm` bed margin on all 4 sides, "
        "and `>= 5.0 mm` XY spacing between neighboring parts.",
        f"- **Bambu Studio verified totals:** **~{format_grams_1(plan['total_grams'])} g PLA** and **{format_print_time(plan['total_minutes'])}** across **{plan['plate_count']} plates** (**{plan['oriented_part_count']}** oriented parts): "
        f"`0.4 mm` internal/structural plates (1, 2, 3) = **~{format_grams_1(structural['grams'])} g / {format_print_time(structural['minutes'])}**; "
        f"`0.2 mm` visible deck & miniature plates (0, 4, 5, 6, 7, 8) = **~{format_grams_1(visible['grams'])} g / {format_print_time(visible['minutes'])}**.",
        "",
        "Rebuild all plates at any time with:",
        "",
        "```bash",
        "make plates",
        "```",
        "",
        "---",
        "",
        "## Build Plate Summary (Hybrid 0.4 mm + 0.2 mm Nozzle Plan)",
        "",
        "Aligned 1-to-1 with [`print/TESTING.md`](../TESTING.md) so you print all internal/structural plates on your **`0.4 mm` nozzle** "
        f"(Stages 1–3, {format_print_time(structural['minutes'])} total) "
        "and swap once to the **`0.2 mm` nozzle** for every visible top surface — both city decks, all 20 buildings, arches, and the vintage car "
        f"(Stages 0 & 4–8, {format_print_time(visible['minutes'])} total).",
        "",
        "| Plate | File (`.3mf` / `.stl`) | Included Parts | Nozzle | Footprint (`X × Y × Z mm`) | Est. Filament | Est. Print Time | Layer Height | Bambu Studio Supports |",
        "| :---: | --- | --- | :---: | :---: | :---: | :---: | :---: | --- |",
    ]

    for r in plate_results:
        spec: PlateSpec = r["spec"]
        parts: list[OrientedPart] = r["parts"]
        v = r["verify"]
        part_summary = f"{len(parts)} pcs: " + ", ".join(f"`{s}`" for s in spec.part_filter)
        if spec.number == 7:
            part_summary = (
                f"{len(parts)} pcs (Tall & Hero: Monument `M`, Tower `T`, Stops `1`–`4`, Apron `A1` & `A3`)"
            )
        elif spec.number == 8:
            part_summary = (
                f"{len(parts)} pcs (Low & Scenery: Stops `5`/`7`/`9`/`10`, Court `C`, Apron `A2`/`A4`/`A5`, West `W1`–`W2` & East `E1`–`E3`)"
            )
        fp = f"`{v['footprint_x']:.1f} × {v['footprint_y']:.1f} × {v['max_z']:.1f}`"
        lines.append(
            f"| **{spec.number}** | [`{spec.slug}.3mf`]({spec.slug}.3mf) / [`{spec.slug}.stl`]({spec.slug}.stl) "
            f"| {part_summary} | **`{spec.nozzle}`** | {fp} | `~{r['grams']:.2f} g` | {r['time']} | `{spec.layer_height}` | **{spec.supports}** |"
        )

    lines.extend(
        [
            "",
            "### Plate-by-Plate Slicer Notes",
            "",
        ]
    )
    for r in plate_results:
        spec = r["spec"]
        v = r["verify"]
        gap_str = f"`{v['min_gap']:.1f} mm` min XY gap" if v["min_gap"] is not None else "single object"
        lines.append(
            f"- **Plate {spec.number} (`{spec.slug}.3mf`) — {spec.stage}:** "
            f"{spec.walls_infill}. Margin `>= {v['min_margin']:.1f} mm`, {gap_str}. {spec.notes}"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"## Per-Part Orientation & Overhang Audit ({len(all_parts)} Oriented Parts)",
            "",
            "Steep overhang % measures downward-facing surface area (`nz < -0.85`, > 58° from vertical) "
            "above `z_min + 0.6 mm` before vs. after optimal bed orientation.",
            "",
            "| Plate | Part Name | Source STL | Orientation | Bed Dims (`X × Y × Z mm`) | `z_min` | Overhang Before → After | Bed Contact |",
            "| :---: | --- | --- | --- | :---: | :---: | :---: | :---: |",
        ]
    )

    for plate_num, p in all_parts:
        ovh_str = (
            f"**{p.ovh_before:.1f}% → {p.ovh_after:.1f}%**"
            if p.orient_code != "orig"
            else f"{p.ovh_after:.1f}%"
        )
        lines.append(
            f"| {plate_num} | `{p.name}` | `{p.source_stl}` | {p.orient_note} "
            f"| `{p.dims[0]:.1f} × {p.dims[1]:.1f} × {p.dims[2]:.1f}` "
            f"| `0.000` | {ovh_str} | `{p.bed_area_mm2:.1f} mm²` |"
        )

    (PLATES_DIR / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--docs-only",
        action="store_true",
        help="Rebuild print_plan.json, TESTING.md, and plate/print README totals without rewriting .3mf/.stl plates.",
    )
    args = parser.parse_args()

    PLATES_DIR.mkdir(parents=True, exist_ok=True)
    by_stl = load_and_orient_all_parts()

    # Verify 100% STL coverage across PLATE_SPECS
    all_stls = set(by_stl.keys())
    assigned_stls: list[str] = [s for spec in PLATE_SPECS for s in spec.part_filter]
    if len(assigned_stls) != len(set(assigned_stls)):
        raise RuntimeError("Duplicate STL found in PLATE_SPECS!")
    missing = all_stls - set(assigned_stls)
    extra = set(assigned_stls) - all_stls
    if missing or extra:
        raise RuntimeError(f"STL coverage mismatch! missing={missing}, extra={extra}")

    plate_results: list[dict] = []
    all_parts: list[tuple[int, OrientedPart]] = []

    print(
        f"Preparing {len(PLATE_SPECS)} Bambu Lab A1 mini build plates "
        f"from {len(all_stls)} STLs into {PLATES_DIR}:\n"
    )

    for spec in PLATE_SPECS:
        parts: list[OrientedPart] = []
        for stl_name in spec.part_filter:
            parts.extend(by_stl[stl_name])

        pack_plate(parts, spacing=spec.spacing)
        verify = verify_plate(spec, parts)
        grams, time_str, mins_int = estimate_filament_and_time(spec, parts)

        if not args.docs_only:
            out_3mf = PLATES_DIR / f"{spec.slug}.3mf"
            out_stl = PLATES_DIR / f"{spec.slug}.stl"
            export_3mf(out_3mf, spec.title, parts)
            merged_tris = np.concatenate([p.tris_bed for p in parts], axis=0)
            save_binary_stl(out_stl, merged_tris, f"SYS-Town {spec.slug} A1-mini plate")

        plate_results.append(
            {
                "spec": spec,
                "parts": parts,
                "verify": verify,
                "grams": grams,
                "time": time_str,
                "mins": mins_int,
            }
        )
        for p in parts:
            all_parts.append((spec.number, p))

        gap_txt = f"gap={verify['min_gap']:4.1f}mm" if verify["min_gap"] is not None else "single    "
        print(
            f"[PASS] Plate {spec.number} ({spec.slug:26s}) | {len(parts):2d} pcs | "
            f"{verify['footprint_x']:5.1f}x{verify['footprint_y']:5.1f}x{verify['max_z']:4.1f} mm | "
            f"margin={verify['min_margin']:4.1f}mm | {gap_txt} | "
            f"z_min_err={verify['max_zmin_err']:.6f} | ~{grams:4.1f}g | {time_str:10s} | {spec.supports}"
        )

    plan = build_print_plan(plate_results, all_parts, len(all_stls))
    write_print_docs(plan, plate_results, all_parts)
    if args.docs_only:
        print("\nWrote print_plan.json, TESTING.md, plates/README.md, and README print totals.")
    else:
        print(
            f"\nWrote {len(PLATE_SPECS)} .3mf plates, {len(PLATE_SPECS)} .stl plates, "
            "plates/README.md, print_plan.json, and TESTING.md."
        )
    print(
        f"Total: {len(all_stls)} source STLs -> {len(all_parts)} oriented parts, "
        f"~{format_grams_1(plan['total_grams'])} g PLA, {format_print_time(plan['total_minutes'])}, all verified PASS."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
