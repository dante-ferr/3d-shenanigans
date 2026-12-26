# Rules

Status: proposals unless marked locked. Placement lives in
[../layout.toml](../layout.toml). Theme lives in [theme.md](theme.md).

## Locked workshop limits

- Printer: Bambu Lab A1 mini, 0.4 mm nozzle
- Build volume: 180 × 180 × 180 mm
- Related host configs stay outside this repository

## Object

- Desk diorama of this machine
- Footprint 150 × 80 mm
- Sculpture first. Hide motor, belt, board, and cables in the plinth
- Visible live parts: display, vintage car, lighting
- Motion as quiet as the design allows

## City

- Ten generic workspace stops on a rounded rectangular cycle
- Two city exits that join the cycle: left, and front-right
- Small vintage car, about 12 × 6 mm, follows the focused workspace
- 2 mm sidewalk gap between the road and every building
- Lamps stand on sidewalks, never on buildings
- Only two arches: stop 8 to stop 9, and stop 3 to the tower
- Each arch connects the two buildings it joins. The road passes under it
- The tower is square and slightly thicker than its arch
- Stop 9 sits at the inner bottom-left of the court
- Stop 10 is short and sits in front of the display, with a clear gap
- The left column, including the display, stop 10, parking, and the other
  left masses, sits on a raised terrace
- The left city road and its sidewalks ramp from that terrace down to the cycle
- The climb begins at the line of stop 10's right side. The cycle stays clear
- One parking row sits west of stop 10
- Stops 8, 7, and 6 stay short so the front view stays open
- Stop 8 is a little taller than stop 6
- Stop 5 is shorter than stops 2 and 3, and taller than the front stops
- Stop 7 is shallower than stops 6 and 8. Its front edge sits back from theirs.
  Its back edge still meets the sidewalk
- Stops 2 and 3 are the tall back buildings
- Stop 7 is wider than stops 6 and 8
- Stops 2 and 5 are larger than the neighboring stops
- Buildings use simple roofs, doors, cornices, and windows. They stay
  printable masses, not bare boxes
- A scenery house sits left of stop 8
- Two scenery houses sit near the back inner road, above stop 9
- The court center is a monument whose four classical columns carry one
  ornamented canopy
- Stop 8 and its arch sit far enough right that the arch left edge clears
  stop 9's left edge

## Display and power

- 2.0 inch IPS, ST7789, 240 × 320, full color, 60 Hz
- Prefer 8-bit parallel for 60 fps
- Display building at the back-left. Screen faces the long front side
- USB for data. Dedicated 5 V is allowed
- Desktop port: USB Type-A on the Gigabyte B550M AORUS ELITE
- Notebook: USB-C

## Images

- `layout.toml` is the placement source
- `cad/model.py` is the only 3D source
- The pipeline photographs three angles, then the artist restyles those photos
- Live view: `python3 docs/concepts/pipeline/serve.py`
