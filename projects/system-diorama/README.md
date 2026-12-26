# System diorama

Desk diorama of this machine. It is a cyber-baroque city fragment with a cyclic
road of ten workspace stops, a small vintage car that follows the focused
workspace, a full-color display projecting from the front plinth wall, a load
pair, and a clock on the court monument.

## Intent

- Use a clean baroque language with subtle cyber elements.
  Keep detail within a 0.4 mm nozzle. See [docs/theme.md](docs/theme.md).
  The artist chooses colors.
- Keep workspace stops generic. Buildings come from a shared kit. You move
  work between workspaces freely.
- Hide the drive in the plinth. Keep motion quiet.
- Power and data can split: USB for data, dedicated 5 V if the display,
  lighting, and motor need it.

## Accepted

| Item | Decision |
| --- | --- |
| Footprint | 150 × 80 mm |
| Plinth | 150 × 80 × 40 mm |
| Display | 2.0 inch IPS, 240 × 320, ST7789, landscape, projecting from the front plinth wall, tilted 30° back from vertical, with a plain frame |
| Load pair | Back-left civic pair: LW 28 × 26 × 30 mm and LE 16 × 24 × 16 mm. LW keeps the lantern until a small display is accepted |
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
| Small load display | Replace the LW lantern with a small SPI IPS panel. Bare 0.96 inch or 1.3 inch glass can fit LW if the PCB stays inside the mass |
| Lower front section | Add a lower apron in front of the city, aligned with a left-shifted main display. Ramp the front-right road toward the display, then turn it to the front. Put mixed-size buildings on the apron. Leave a fourth small feature on the right of the apron |

## Open questions

- Building kit details beyond the stop footprints
- Whether the 2.0 inch module is SPI-only or 8-bit parallel
- Dedicated 5 V connector type
- Filament and paint colors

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
Current state and handoff: [docs/status.md](docs/status.md).

`cad/model.py` is the only 3D source. From this folder, rebuild photographs
and artist prompts with `make pipeline`. That pipeline keeps the previous
sketches as style references. Open the live model with `make serve`. That
server keeps the plan drawing matched to `layout.toml`. Stop the server when
you finish. Run `make help` for the other targets.

