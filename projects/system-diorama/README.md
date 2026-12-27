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
- Power and data can split: USB for data, dedicated external supply if the
  display, lighting, and motor need it.

## Accepted

| Item | Decision |
| --- | --- |
| Footprint | 150 × 100 mm |
| Plinth | 150 × 80 × 40 mm city, plus a 150 × 20 × 16 mm lower apron |
| Display | 2.0 inch IPS, 240 × 320, ST7789, landscape, projecting from the plinth front, shifted left, tilted 30° back from vertical, with a plain frame |
| Lower apron | 20 mm deep and 16 mm tall, ending at the screen front. The apron opens under the screen. Triangular side walls follow the tilted screen. The screen touches the sidewalk. The road ramps from the exit to P4's left boundary, then turns to the apron front on a 10 mm radius. Land from F4 to the front stays at cycle height. A few houses sit on the unused apron. P1 and P2 touch the plinth wall. P1 is taller than P2. P8 starts on the lower section and keeps its previous top. P7 sits on the front of the lower section. F4 is a generic house on the high land |
| Load pair | Back-left civic pair: LW 31 × 26 × 34 mm and LE 16 × 20 × 12 mm, centered on LW. LW houses a portrait 0.96 inch I2C OLED (`128 × 64`, `27 × 30 mm` PCB with 2 mm walls, replaces the lantern) |
| Clock | Analog face about 10 mm on the front of the monument canopy |
| Vehicle | Small vintage car, about 12 mm long, follows the focused workspace |
| Power | Single USB 5 V cable entering from the back wall (powers the ESP32, 5 V `28BYJ-48` stepper, displays, and dim LEDs—no 12 V supply or buck needed) |
| Lighting | Subtle ambient lighting across the entire diorama; the active workspace stop building brightens to highlight the focused workspace |
| Electronics | Budget 5 V off-the-shelf pre-soldered modules (standard ESP32 DevKit V1, `28BYJ-48` + `ULN2003`, 3D-printed 20T pulley & 8× free-spinning corner belt rollers, `200 mm` GT2 belt, mini 170-pt breadboard, 5 mm diffused WS2812B LEDs) held neatly in a 3D-printed snap-in tray inside the plinth |

## Current proposals

These are proposals until they are written down as accepted.

| Item | Proposal |
| --- | --- |
| Road | Rounded rectangle, 82 × 46 mm outer, ten stops, two exits |
| Lighting | Pre-wired individually addressable 5 V LEDs (one 1-wire chain) under each building's hollow light shaft (10 workspace stops + scenery) for subtle ambient glow and active-workspace brightening, plus fiber-optic light pipes for lampposts. Passive car has no headlights |
| Hosts | Notebook over USB-C; desktop Gigabyte B550M AORUS ELITE over USB Type-A |
| Display bus | 8-bit parallel for 60 fps, rendered locally on the ESP32-S3 from lightweight USB telemetry |
| Display module | Bare 2.0 inch glass (22–30 pin FPC) into a pre-soldered FPC breakout inside the plinth. A header breakout is too thick for the tilted frame |
| MCU | ESP32-S3 DevKitC-1 (pre-soldered headers, ~26 GPIOs needed with the 0.96 inch LW display) in a 3D-printed plinth tray. Digitally simulated locally via `make serve` ([web/](web/)) |
| Car drive | Hidden 208 mm GT2 belt around small flanged corner idler bearings (6 mm OD) with tensioner, 20T drive pulley on the back straight, single-point pivoted tangent bogie, two-magnet coupling, and Hall homing off the bogie magnet. The car circulates one way so the nose stays forward |
| Car motor | 36 mm NEMA 14 pancake (20 mm body), shaft up under the back straight, with TMC2209 over UART (disabled when parked) |
| Clock mechanism | Painted analog face. Show the time on the main display. A real movement does not fit the 10 mm face |

## Open questions

- Building kit details beyond the stop footprints
- Sourcing a bare 2.0 inch ST7789 panel that exposes 8-bit parallel (22–30 pin FPC)
- Dedicated 9–12 V connector type (e.g. DC barrel jack vs. second USB-C PD)
- Board strategy (custom PCB vs. modular carrier/breakouts)
- Filament and paint colors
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

