# Rules

Status: proposals unless marked locked. Placement lives in
[../layout.toml](../layout.toml). Theme lives in [theme.md](theme.md).

## Locked workshop limits

- Printer: Bambu Lab A1 mini, 0.4 mm nozzle
- Build volume: 180 × 180 × 180 mm
- Related host configs stay outside this repository

## Object

- Desk diorama of this machine
- Footprint 150 × 100 mm
- The city stays on the 150 × 80 × 40 mm plinth. A lower 150 × 20 × 16 mm apron sits in front. The apron ends at the screen front
- The apron opens under the screen so the panel can hang from the plinth wall. Triangular side walls follow the tilted screen and close the left and right of that bay
- Sculpture first. Hide motor, belt, board, and cables in the plinth
- Visible live parts: display, load lantern, clock, vintage car, lighting
- Motion as quiet as the design allows

## City

- Ten generic workspace stops on a rounded rectangular cycle
- Two city exits that join the cycle: left, and front-right
- The front-right road continues onto the apron, ramps toward the display, then turns to the apron front
- The ramp is the road and sidewalk surfaces themselves. It reaches the lower section at P4's left boundary
- Land from F4 to the front of the diorama stays at cycle height. Land left of F4's left boundary is the lower section
- The screen's right edge touches the apron sidewalk. The road sits beyond that sidewalk. The right triangular wall stays on the screen and leaves that sidewalk clear
- Apron road corners use a 10 mm radius so the 2 mm sidewalk fits inside each turn
- Apron houses beside the road or ramp touch the sidewalk and sit on the land. The ramp raises only the road and sidewalks
- Small vintage car, about 12 × 6 mm, follows the focused workspace
- The plan marks the road point where the car stops for each workspace
- Each car-stop mark sits on the centerline of its road
- Each stop is centered on its road: the building center along the road matches the car-stop mark
- Plan and model rebuilds fail if a stop breaks either centering rule
- 2 mm sidewalks run around every road
- Sidewalks stop at the road edge. They do not cross a road
- Sidewalks wrap both exit junctions. Do not leave a gap where an exit
  meets the cycle
- Roads sit lower than the sidewalks and the surfaces that carry buildings
- Lamps stand on sidewalks, never on buildings
- Only two arches: stop 8 to stop 9, and stop 3 to the tower
- Each arch is one straight lintel connecting the two buildings it joins.
  The road and both sidewalks pass under it. The lintel does not stand on the
  sidewalks
- The tower is square and slightly thicker than its arch
- Stop 9 sits at the inner bottom-left of the court
- Stop 10 keeps a 2 mm gap from the load pair, so a roof can sit on stop 10
- The back-left civic mass is two touching parallelepipeds, LW and LE
- LE is shorter than LW and centered on LW
- The left column, including the load pair, stop 10, parking, and the other
  left masses, sits on a raised terrace
- The left city road and its sidewalks ramp from that terrace down to the cycle
- The ramp is the road and sidewalk surfaces themselves
- The climb begins at the line of stop 10's right side. The cycle stays clear
- One parking row sits west of stop 10
- Stops 8, 7, and 6 stay short so the front view stays open
- Stop 8 is a little taller than stop 6
- Stop 7 is shorter than stop 6
- Stop 5 is shorter than stops 2 and 3, and taller than the front stops
- Stop 7 is shallower than stops 6 and 8. Its front edge sits back from theirs.
  Its back edge still meets the sidewalk
- Stops 2 and 3 are the tall back buildings
- Stop 1 is a horizontal rectangle
- Stop 4 is a 1:2 rectangle, deeper than it is wide
- Stop 7 is wider than stops 6 and 8
- Stops 2 and 5 are larger than the neighboring stops
- The sketch 3D model shows only the position and size of the large masses
- A scenery house sits left of stop 8
- A small scenery house sits behind stop 1 and touches its back wall
- A lower scenery wing hugs the south-east corner of stop 7
- Stop 4 sits farther right, with a scenery house between it and the road
- A scenery house touches the south face of stop 5
- A horizontal scenery mass touches the left wall of stop 2
- Two scenery masses sit near the back inner road, above stop 9. They touch
  each other and have different shapes
- Secondary buildings carry short plan labels
- The court center is a monument whose four classical columns carry one
  simple canopy
- A small analog clock sits on the front of that canopy
- Stop 8 and its arch sit far enough right that the arch left edge clears
  stop 9's left edge

## Display, load, clock, and power

- Plinth height 40 mm
- 2.0 inch IPS, ST7789, 240 × 320, full color, 60 Hz
- Prefer 8-bit parallel for 60 fps
- Screen sits landscape, projecting from the plinth front, shifted left, tilted 30° back from vertical. The screen still touches the plinth wall
- A few mixed-size houses sit on the unused apron. P1 and P2 touch the plinth wall. P1 is taller than P2 and P3. F4 is a generic house on the high land
- A plain frame surrounds the screen. The artist decides the finished trim
- Load pair at the back-left. The lantern on LW shows memory or smoothed load
- Clock on the monument canopy faces the long front side
- USB for data. Dedicated external power is allowed
- Desktop port: USB Type-A on the Gigabyte B550M AORUS ELITE
- Notebook: USB-C
- Hardware suggestions stay proposals in [hardware.md](hardware.md) until
  they are accepted

## Images

- `layout.toml` is the placement source
- `cad/model.py` is the only 3D source
- Plan and front drawings read `layout.toml` and the poses in `cad/model.py`
- The pipeline photographs three color-coded angles, then the artist restyles
  those photos
- Height, shape, and building locations stay strictly as they appear in the
  photograph. The artist defines only the surface details
- The artist chooses colors, roofs, windows, doors, and other fine detail
- The photograph colors are labels for the artist, not the finished palette
- Ground, including the court and apron land, uses one identification color. Sidewalks use a different identification color. Roads and parking lots keep their own colors
- Live view: `make serve` from `projects/system-diorama`
- The live server keeps `plan.svg` and `front.svg` matched to `layout.toml`
- Stop the live server when you finish
- After a layout or sidewalk change, rebuild the plan and photographs,
  then check both exit junctions
