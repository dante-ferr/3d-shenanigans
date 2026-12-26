# Current state

Start here, then read [../AGENTS.md](../AGENTS.md). Placement lives in
[../layout.toml](../layout.toml). Rules live in [rules.md](rules.md).
Concept files live in [concepts/](concepts/README.md).

Status of every item below: proposal, unless a rule is marked locked.

## What is current

- The plinth is 150 × 80 × 40 mm.
- The cycle is a rounded rectangle from x 50–132 and y 16–62.
- Ten workspace stops sit on that cycle. Two exits join it: left, and
  front-right.
- The display sits landscape, projecting from the front plinth wall, tilted 30°, with a plain frame.
- The load pair sits at the back-left: LW and LE. LE is 16 mm tall. Stop 10
  keeps a 4 mm gap from LE.
- Stop 8 sits at x 59–71. Stop 4 sits at x 141–149, with W4 between it and
  the road. Secondary houses B1, E7, and S5 sit behind stop 1, right of
  stop 7, and south of stop 5.
- The monument canopy carries a small clock on its front face.
- Stop 10's car mark sits at its right, at y 44.
- Sidewalks are 2 mm wide. They stop at the road edge. They wrap both
  exit junctions. They do not cross a road.
- The monument is a rose identification color in the sketch model.
- Concept files sit in `docs/concepts/current/drawings/`, `photos/`,
  `sketches/`, `style/`, and `prompts/`.
- `docs/concepts/archive/` is local only. Git ignores it.

## Sources of truth

| Need | File |
| --- | --- |
| Placement and sizes | `layout.toml` |
| 3D masses | `cad/model.py` |
| Plan and front drawings | `docs/concepts/pipeline/make_plan.py`, using poses from `cad/model.py` |
| Photographs | `docs/concepts/pipeline/photograph.py` |
| Artist prompts | `docs/concepts/pipeline/artist_prompt.py` |
| Live view | `docs/concepts/pipeline/serve.py` |

Do not keep a second hand-edited mesh or a second plan.

## How sidewalks are built

The plan draws sidewalk shapes first, then draws the roads on top. The
roads carve the openings. A road ring is drawn again after the court so
the inner sidewalk meets the cycle edge.

The 3D model builds the cycle sidewalks and the exit sidewalks, then
fills the two junction boxes. The fill adds sidewalk wherever a point is
within 2 mm of a road and is not on a road. The fill boxes follow the
exit rectangles in `layout.toml`.

If you move an exit or the cycle, rebuild the plan and the photographs.
Then check both junctions on the plan: left, and front-right.

## Concept files

| Folder | Contents | Freshness |
| --- | --- | --- |
| `drawings/` | `plan.svg`, `plan.png`, `front.svg`, `front.png` | Matches the current layout and sidewalks |
| `photos/` | Three color-coded OpenSCAD views | Matches the current 3D model |
| `prompts/` | One artist prompt per view | Matches the current photographs |
| `sketches/` | Last artist restyles | Older than the latest photographs |
| `style/` | Previous sketches, used as style references | Copied from `sketches/` on the last pipeline run |

The next artist restyle should use the current photographs and the
current style references. Keep the previous finish. Change the drawing
where the photograph changed.

## Commands

Run these from `projects/system-diorama`.

```bash
make plan
make pipeline
make serve
```

`make help` lists the other targets: `photos`, `prompts`, and `scene`.
`make pipeline` rebuilds the drawings, photographs, and prompts. It
copies the current sketches into `style/` first.

The live server listens on `http://127.0.0.1:8765`. Stop it when you
finish. A server left running keeps rewriting the plan and reloading the
model.

## Open questions

- Building kit details beyond the stop footprints
- Whether the 2.0 inch module is SPI-only or 8-bit parallel
- Dedicated 5 V connector type
- Filament and paint colors
- Slicer settings
- Whether the LW lantern becomes a small configurable display
- Lower front apron, left-shifted display, ramped front-right road, apron buildings, and the fourth apron feature

## Constraints

- Keep printer specs to the Bambu Lab A1 mini, 180 × 180 × 180 mm
  build volume, and 0.4 mm nozzle
- Keep sidewalks off every road
- Keep both exit junctions wrapped with sidewalk
- Treat sketch colors as identification labels
- Leave `docs/concepts/archive/` untracked
- Stop `make serve` when you finish
