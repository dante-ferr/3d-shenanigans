#!/usr/bin/env python3
"""Write artist prompts that restyle photographs without changing masses."""

from __future__ import annotations

import tomllib
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
CONCEPTS = PIPELINE.parent
ROOT = CONCEPTS.parents[1]
CURRENT = CONCEPTS / "current"
PHOTOS = CURRENT / "photos"
PROMPTS = CURRENT / "prompts"
LAYOUT = ROOT / "layout.toml"

COLOR_KEY = """
The photograph is color-coded so each part can be identified. Those colors are
labels for this prompt only. They are not the finished palette.

After you identify a part, discard its photograph color. Paint every building,
tower, arch, monument, parking lot, and roof in the finished city palette.
The tower is a detailed building with windows and a roof, not a blank teal
shaft. The arches are built lintels in the city palette, not yellow bars.
The parking lot is pavement with stall lines, not a purple slab.

The only photograph colors that may stay close to the finished look are the
blank blue front screen, the portrait blue 0.96 inch load display on LW, the cream clock face, the lamps, and the
car body if that helps the car read.
""".strip()

MASS_RULES = """
## Masses

The photograph is the only authority for camera, height, shape, footprint, and
location. Copy every visible mass exactly.

- Keep each building's height, width, depth, and silhouette as shown.
- The photograph tops are massing lids. The artist may add a roof on that
  lid, but the roof must stay inside the photograph height and silhouette.
- Keep each building where it stands. Do not move, merge, split, rotate, or
  resize a mass.
- Draw every building that appears in the photograph, including the small
  houses. Do not omit a mass because it is small or partly hidden.
- Do not add buildings, cars, arches, towers, clocks, or lamps.
- Do not raise a roof above the photograph height. Do not grow a mass past
  its photograph silhouette.
- Do not compress, inflate, or restyle the footprints. Hierarchical scale
  exaggeration is forbidden.
- A previous sketch is not a layout reference. If a previous sketch disagrees
  with the photograph, follow the photograph.
""".strip()

DETAIL_RULES = """
## Artist decides

Only the surface detail is free:

- Finished colors, as large hand-paintable muted color fields
- Cute, varied roofs that stay inside the photograph height and silhouette
- Windows, doors, awnings, cornices, string courses, and other fine detail
- Charming ornate modern trim that a 0.4 mm nozzle can print and a small brush can paint

Give neighboring buildings CLEARLY different wall colors, roof shapes, roof
colors, window counts, and door positions so the city feels alive and charming,
never like a row of matching gray boxes. Keep that variety on the surface. Do
not change the masses to create variety.

Use cute roofs, especially on shorter buildings and apron houses: pitched
gables, hipped roofs, mansards with tiny chunky dormers, stepped parapets, or
raised caps. Taller stops and the tower should still wear refined mansard caps,
shallow hipped crowns, or dressed cornices rather than bare flat slabs. Every
roof stays inside the photograph height and silhouette.
""".strip()

STYLE_RULES = """
## Style

Use a warm, charming, ornate modern miniature-city language — NOT brutalism.
Think dressed European/storybook civic architecture rendered in chunky,
0.4 mm-printable shapes: painted plaster and masonry facades, balanced window
rhythms (including arched or framed windows), recessed doorways with small
awnings or stoops, crisp cornices, string courses, and playful varied roofs.
Avoid harsh raw concrete, austere bunker walls, or flat monochrome boxes.
The court monument keeps its four columns, canopy, and single cream analog
clock. Other buildings do not need temple facades.

Keep the live parts readable: blank blue front screen, portrait blue 0.96 inch
load display on LW, cream canopy clock, single off-white vintage car, and warm
glowing sidewalk lamps. LW must show a real flush portrait display panel on the
long front face, not a blank wall.

Paint with a cohesive **muted multi-color palette** (for the finished model and
artist sketches, distinct from the 3D sketch's identification labels). Vary
wall colors across neighboring buildings so adjacent blocks contrast gently:

- Wall colors (mix across neighbors): muted dusty sage green, muted slate blue,
  warm muted ochre / cream-mustard, faded brick / dusty rose, warm taupe /
  plum-gray, and soft limestone greige
- Roof colors (cute and varied): muted weathered terracotta / rust-clay, muted
  oxidized copper / verdigris green, muted slate blue-gray, and dark warm
  charcoal-brown
- Trim: warm cream / soft stone-ivory for cornices, window surrounds, string
  courses, and roof fascia
- Windows: dark charcoal recesses with cozy warm amber lit windows scattered
  through the city
- Sidewalks & parking lot: muted warm light gray (with painted stall lines)
- Roads: dark matte asphalt gray (darker than sidewalks)
- Plinth: deep matte charcoal so the muted colorful city stands out cleanly

Ornament stays chunky enough to print on a 0.4 mm nozzle and paint with a small
brush: framed windows, cornices, awnings, simple panels, dormers, and clean
roof edges. Strictly skip brutalism, raw concrete slabs, monotonous all-gray
walls, flat bunker tops everywhere, tiny roman temples on small buildings,
fortress walls, unprintable filigree, gold leaf, circuit grooves, and heavy
grime/weathering.
""".strip()


def load_layout() -> dict:
    with LAYOUT.open("rb") as fh:
        return tomllib.load(fh)


def element_list(layout: dict) -> str:
    stops = ", ".join(str(stop["id"]) for stop in layout["stop"])
    fillers = ", ".join(
        f"{item.get('label', item['name'])} ({item['name']})"
        for item in list(layout["filler"]) + list(layout.get("apron_filler", []))
    )
    lamps = len(layout.get("lamp", []))
    parking = layout["parking"][0]
    return "\n".join(
        [
            "- Load pair at the back-left: LW and LE, two touching masses of different size. LW has a flush portrait 0.96 inch load display on the long front face. Keep that display readable. Do not replace it with a blank wall. Keep the gap between stop 10 and the pair. Do not turn this pair into a tall display tower.",
            "- Blank screen projecting from the front plinth wall, landscape, tilted toward the viewer, shifted left. A plain frame surrounds the screen. The artist decides the finished trim. Triangular side walls follow the tilt. The right sidewalk stays clear and meets the frame.",
            "- Lower apron in front of the city, as deep as the screen and clearly lower than the city. The apron opens under the screen. The screen touches the apron sidewalk. The front-right road ramps down toward the display, then turns to the apron front. The ramp reaches the lower section at P4's left boundary. The ramp is the road and sidewalk surfaces. Land from F4 to the front stays at cycle height. Sidewalks stay 2 mm wide on the ramp and the curves. A few mixed-size houses sit on the unused apron and touch the ramp and road sidewalks. P1 and P2 touch the plinth wall. P1 is taller than P2 and P3. P8 starts on the lower section. P7 sits on the front of the lower section. F4 is a generic house on the high land.",
            f"- Numbered workspace stops: {stops}. Keep each footprint and height from the photograph. Stop 7 is shorter than stop 6.",
            f"- Secondary masses: {fillers}. Draw every one of these that is visible in this view.",
            "- Tower: the square shaft. It is slightly thicker than its arch. Give it windows, trim, and a roof. Paint it as a building in the city palette, not as a blank teal shaft.",
            "- Arch 8-to-9: lintel connecting stop 8 and stop 9. The road and both sidewalks pass under it. Draw no piers on the sidewalks. Paint the lintel as a built span in the city palette, not as a yellow bar.",
            "- Arch 3-to-tower: lintel connecting stop 3 and the tower. Same rule: sidewalks stay clear. Same finished treatment as the other arch.",
            f"- Parking: one row of {parking['stalls']} stalls west of stop 10, on the raised terrace. Paint it as pavement with stall lines, not as a purple slab.",
            f"- Lamps: {lamps} posts on sidewalks, never on buildings.",
            "- Monument: platform, four columns, and canopy in the court. A clock sits on the front of the canopy. Do not add a second clock.",
            "- Car: one small vintage car on the back road.",
            "- Roads stay lower than the sidewalks. Keep the rounded cycle and both city exits. Sidewalks wrap both exit junctions and stop at the road edge.",
        ]
    )


def prompt_for(view: str, layout: dict) -> str:
    photo = PHOTOS / f"photo-{view}.png"
    return "\n".join(
        [
            f"# Artist prompt: {view}",
            "",
            f"Restyle photos/{photo.name}.",
            "Keep the camera from the photograph.",
            "Match the photograph masses exactly. Height, shape, and building",
            "locations come from the photograph. The artist defines only the details.",
            "",
            COLOR_KEY,
            "",
            MASS_RULES,
            "",
            "## Draw these elements",
            "",
            element_list(layout),
            "",
            DETAIL_RULES,
            "",
            STYLE_RULES,
            "",
        ]
    )


def main() -> None:
    PROMPTS.mkdir(parents=True, exist_ok=True)
    layout = load_layout()
    for view in ("front-right", "front-left", "front"):
        path = PROMPTS / f"artist-{view}.md"
        path.write_text(prompt_for(view, layout))
        print(path)


if __name__ == "__main__":
    main()
