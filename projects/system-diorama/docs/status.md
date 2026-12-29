# Current state

Start here, then read [../AGENTS.md](../AGENTS.md). Placement lives in
[../layout.toml](../layout.toml). Rules live in [rules.md](rules.md).
Concept files live in [concepts/](concepts/README.md).

Status of every item below: proposal, unless a rule is marked locked.

## What is current

- The city plinth is 150 × 80 × 40 mm. A lower apron, 150 × 20 × 16 mm, sits in front. The apron ends at the screen front. The apron opens under the screen. Triangular side walls follow the tilted screen. The right sidewalk stays clear and meets the frame. Land from F4 to the front stays at cycle height.
- The cycle is a rounded rectangle from x 50–132 and y 16–62.
- Ten workspace stops sit on that cycle. Two exits join it: left, and
  front-right.
- The display sits landscape, projecting from the plinth front, shifted left, tilted 30°, with a plain frame. The screen still touches the plinth wall.
- The front-right road ramps onto the apron toward the display, then turns to the apron front. The ramp reaches the lower section at P4's left boundary. The ramp is the road and sidewalk surfaces. The screen touches the apron sidewalk. Those corners use a 10 mm radius so the 2 mm sidewalk stays even. A few houses sit on the unused apron and touch the ramp and road sidewalks. Those houses sit on the land. The ramp raises only the road and sidewalks. P1 and P2 touch the plinth wall. P1 is 22 mm tall. P6 is gone; the gap stays. P8 starts on the lower section and keeps its previous top. P7 sits on the front of the lower section. F4 is a generic house on the high land.
- The load pair sits at the back-left: LW and LE. LE is 12 mm tall and
  centered on LW. Stop 10 keeps a 5 mm gap from LE.
- Stop 8 sits at x 61–73. Stop 7 is 9 mm tall. Stop 4 sits at x 141–149, with W4 between it and
  the road. Secondary houses E7 and S5 hug the south-east of stop 7 and the
  south of stop 5. E7 is 6 mm tall. Stop 1, stop 6, B, BR, and P4 are rotated
  in plan; P5 sits east of P4 with assembly code A5.
- The monument canopy carries a small clock on its front face.
- Each car-stop mark sits on the centerline of its road. Stop 9 and stop 10 marks sit at x 53.5. Stop 10's mark sits at y 44.
- Sidewalks are 2 mm wide. They stop at the road edge. They wrap both
  exit junctions. They do not cross a road.
- The monument is a rose identification color in the sketch model.
- Ground, including the court and apron land, is tan. Sidewalks are light gray.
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
| Hardware proposals | `docs/hardware.md` |
| Print plates, filament, and time | `cad/printable/prepare_plates.py` (`PLATE_SPECS`, `BAMBU_SLICED_STATS`) |
| Generated print plan | `print/print_plan.json`, `print/TESTING.md`, `print/plates/README.md` |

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
| `style/` | Previous sketches | Copied from `sketches/` on the last pipeline run |

The next artist restyle should use the current photographs. Keep each
mass height, shape, and location from the photograph. The artist defines
only the surface details.

## Commands

Run these from `projects/system-diorama`.

```bash
make build
make pipeline
make dev
```

`make env` creates the uv environment in the repository `.venv`. `make build`
syncs that environment, then rebuilds concept views, printable STLs, painted
previews, plates, `print_plan.json`, `TESTING.md`, and the print checks.
`make help` lists the smaller targets: `plan`, `photos`, `prompts`, `stl`,
`plates`, `check`, and `scene`. `make pipeline` rebuilds the drawings,
photographs, and prompts. It copies the current sketches into `style/` first.

The live server listens on `http://127.0.0.1:8765`. Stop it when you
finish. A server left running keeps rewriting the plan and reloading the
model.

## Open questions

- Building kit details beyond the stop footprints
- Sourcing bare 2.0 inch (22–30 pin 8-bit parallel) and 0.96 inch (SPI) IPS panels
- Dedicated 9–12 V connector type (e.g. DC barrel jack vs. second USB-C PD)
- Filament and paint colors
- Slicer settings
- Hardware proposals in [hardware.md](hardware.md): MCU, bare display glass, one-way magnetic car drive, motor size, and clock face
- Hollow plinth packing for the motor, belt, board, and cables

## Constraints

- Keep printer specs to the Bambu Lab A1 mini, 180 × 180 × 180 mm
  build volume, and 0.4 mm nozzle
- Keep sidewalks off every road
- Keep both exit junctions wrapped with sidewalk
- Treat sketch colors as identification labels
- Leave `docs/concepts/archive/` untracked
- Stop `make serve` when you finish
