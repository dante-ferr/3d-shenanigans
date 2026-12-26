#!/usr/bin/env python3
"""Write artist prompts that restyle from the previous sketches."""

from __future__ import annotations

import tomllib
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
CONCEPTS = PIPELINE.parent
ROOT = CONCEPTS.parents[1]
CURRENT = CONCEPTS / "current"
PHOTOS = CURRENT / "photos"
STYLE = CURRENT / "style"
PROMPTS = CURRENT / "prompts"
LAYOUT = ROOT / "layout.toml"

COLOR_KEY = """
Identification colors in the photograph. These are labels, not the finished palette:
- dark charcoal: plinth
- tan: ground, including the court and apron land
- light gray: sidewalks
- dark blue-gray: roads
- purple: parking lot
- warm brown: load pair
- cyan: load lantern
- blue: blank screen
- dark gray: screen frame
- rust: apron marker
- sand: numbered workspace stops
- pale green: secondary houses
- teal: tower
- gold: arch lintels
- rose: monument
- cream: clock
- off-white: car
- yellow: lamps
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
            "- Load pair at the back-left: LW and LE, two touching masses of different size. LW has a cyan lantern on the long front face. Keep the gap between stop 10 and the pair.",
            "- Blank blue screen projecting from the front plinth wall, landscape, tilted toward the viewer, shifted left. A plain frame surrounds the screen. The artist decides the finished trim. Triangular side walls follow the tilt. The right sidewalk stays clear and meets the frame.",
            "- Lower apron in front of the city, as deep as the screen and clearly lower than the city. The apron opens under the screen. The screen touches the apron sidewalk. The front-right road ramps down toward the display, then turns to the apron front. The ramp reaches the lower section at P4's left boundary. The ramp is the road and sidewalk surfaces. Land from F4 to the front stays at cycle height. Sidewalks stay 2 mm wide on the ramp and the curves. A few mixed-size houses sit on the unused apron and touch the ramp and road sidewalks. P1 and P2 touch the plinth wall. P1 is taller than P2 and P3. P8 starts on the lower section. P7 sits on the front of the lower section. A rust marker sits on the right of the apron.",
            f"- Numbered workspace stops: {stops}. Keep each footprint and height. Stop 7 is shorter than stop 6.",
            f"- Secondary masses: {fillers}.",
            "- Tower: the teal square mass. It is slightly thicker than its arch.",
            "- Arch 8-to-9: gold lintel connecting stop 8 and stop 9. The road and both sidewalks pass under it. Draw no piers on the sidewalks.",
            "- Arch 3-to-tower: gold lintel connecting stop 3 and the tower. Same rule: sidewalks stay clear.",
            f"- Parking: one purple row of {parking['stalls']} stalls west of stop 10, on the raised terrace.",
            f"- Lamps: {lamps} yellow posts on sidewalks, never on buildings.",
            "- Monument: the rose platform, four columns, and canopy in the court. A cream clock sits on the front of the canopy.",
            "- Car: one small vintage car on the back road.",
            "- Roads stay lower than the sidewalks. Keep the rounded cycle and both city exits. Sidewalks wrap both exit junctions and stop at the road edge.",
        ]
    )


def prompt_for(view: str, layout: dict) -> str:
    style = STYLE / f"style-{view}.png"
    photo = PHOTOS / f"photo-{view}.png"
    style_line = (
        f"Use style/{style.name} as the style reference. Keep that palette, lighting, and finish."
        if style.exists()
        else "No previous sketch is available. Use a clean dark baroque finish."
    )
    return "\n".join(
        [
            f"# Artist prompt: {view}",
            "",
            f"Restyle photos/{photo.name}. {style_line}",
            "Keep the camera, masses, and placement from the photograph.",
            "Match the photograph layout exactly. Do not add extra buildings,",
            "extra cars, extra arches, or extra towers.",
            "The photograph is color-coded so each part is identifiable.",
            "",
            COLOR_KEY,
            "",
            "## Draw these elements",
            "",
            element_list(layout),
            "",
            "## Artist decides",
            "",
            "- Finished colors",
            "- Roofs, windows, doors, cornices, and other fine detail",
            "- Subtle cyber grooves and dim lights",
            "",
            "Give the restyle character. Keep the layout.",
            "",
            "## Style",
            "",
            "Use a diorama art direction with hierarchical scale. Keep the car, screen,",
            "clock, load lantern, and lamps large enough to read at desk distance.",
            "Compress secondary footprints. Exaggerate doors, windows, rooflines, and",
            "trim. Prefer bold silhouettes, clear massing, and readable surface rhythm",
            "over literal metric micro-detail. Keep the city compact and scannable.",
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
