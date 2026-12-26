# System diorama

Desk diorama of this machine. It is a compact ornate modern city fragment with a cyclic
road of ten workspace stops, a small vintage car that follows the focused
workspace, a full-color display projecting from the front plinth wall, a load
pair, and a clock on the court monument.

## Intent

- Use an ornate modern city language with a darker hand-paint palette.
  Keep detail within a 0.4 mm nozzle. See [docs/theme.md](docs/theme.md).
  The artist chooses colors and surface detail. Height, shape, and building
  locations stay as they appear in the photograph.
- Keep workspace stops generic. Buildings come from a shared kit. You move
  work between workspaces freely.
- Hide the drive in the plinth. Keep motion quiet.
- Power and data can split: USB for data, dedicated 5 V if the display,
  lighting, and motor need it.

## Accepted

| Item | Decision |
| --- | --- |
| Footprint | 150 × 100 mm |
| Plinth | 150 × 80 × 40 mm city, plus a 150 × 20 × 16 mm lower apron |
| Display | 2.0 inch IPS, 240 × 320, ST7789, landscape, projecting from the plinth front, shifted left, tilted 30° back from vertical, with a plain frame |
| Lower apron | 20 mm deep and 16 mm tall, ending at the screen front. The apron opens under the screen. Triangular side walls follow the tilted screen. The screen touches the sidewalk. The road ramps from the exit to P4's left boundary, then turns to the apron front on a 10 mm radius. Land from F4 to the front stays at cycle height. A few houses sit on the unused apron. P1 and P2 touch the plinth wall. P1 is taller than P2. P8 starts on the lower section and keeps its previous top. P7 sits on the front of the lower section. F4 is a generic house on the high land |
| Load pair | Back-left civic pair: LW 28 × 26 × 30 mm and LE 16 × 20 × 12 mm, centered on LW. LW keeps the lantern until a small display is accepted |
| Clock | Analog face about 10 mm on the front of the monument canopy |
| Vehicle | Small vintage car, about 12 mm long, follows the focused workspace |

## Current proposals

These are proposals until they are written down as accepted.

| Item | Proposal |
| --- | --- |
| Road | Rounded rectangle, 80 × 48 mm outer, ten stops, two exits |
| Lighting | A few dim addressable LEDs in windows, lamps, and optional headlights |
| Hosts | Notebook over USB-C; desktop Gigabyte B550M AORUS ELITE over USB Type-A |
| Display bus | 8-bit parallel for 60 fps |
| Display module | Bare 2.0 inch glass with an FPC into the plinth. A header breakout is too thick for the tilted frame |
| MCU | ESP32-S3 module on a small custom board, with enough GPIO for 8-bit parallel, the drive, and the lights |
| Car drive | Hidden belt or chain, tangent bogie, and two-magnet coupling. The car circulates one way so the nose stays forward |
| Car motor | NEMA 8 or a 20 mm pancake, with a silent stepper driver |
| Clock mechanism | Painted analog face. Show the time on the main display. A real movement does not fit the 10 mm face |
| Small load display | Replace the LW lantern with a small SPI IPS panel. Bare 0.96 inch or 1.3 inch glass can fit LW if the PCB stays inside the mass |

## Open questions

- Building kit details beyond the stop footprints
- Whether the 2.0 inch module is SPI-only or 8-bit parallel
- Dedicated 5 V connector type
- Filament and paint colors
- Corner rule for the 12 mm car on the 6.5 mm centerline radius
- Hollow plinth packing for the motor, belt, board, and cables

## Layout

```text
cad/           editable sources
print/         meshes and print notes
firmware/      microcontroller code
driver/        host software
electronics/   wiring, BOM, board notes
docs/          decisions, measurements, concept art
docs/concepts/ current views, pipeline scripts, and archive
```

Exact placement: [layout.toml](layout.toml) and [docs/dimensions.md](docs/dimensions.md).
Rules: [docs/rules.md](docs/rules.md).
Theme: [docs/theme.md](docs/theme.md).
Concept views: [docs/concepts](docs/concepts/README.md).
Display notes: [docs/display.md](docs/display.md).
Hardware proposals: [docs/hardware.md](docs/hardware.md).
Current state and handoff: [docs/status.md](docs/status.md).

`cad/model.py` is the only 3D source. From this folder, rebuild photographs
and artist prompts with `make pipeline`. Open the live model with
`make serve`. That server keeps the plan drawing matched to `layout.toml`.
Stop the server when you finish. Run `make help` for the other targets.

