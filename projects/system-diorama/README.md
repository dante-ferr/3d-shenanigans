# System diorama

Desk diorama of this machine. It is a cyber-baroque city fragment with a cyclic
road of ten workspace stops, a small vintage car that follows the focused
workspace, and a full-color display set into a building wall.

## Intent

- Use a clean baroque language with subtle cyber elements.
  Keep detail within a 0.4 mm nozzle. See [docs/theme.md](docs/theme.md).
  The artist chooses colors.
- Keep workspace stops generic. Buildings come from a shared kit. You move
  work between workspaces freely.
- Hide the drive in the plinth. Keep motion quiet.
- Power and data can split: USB for data, dedicated 5 V if the display,
  lighting, and motor need it.

## Current proposals

These are proposals until they are written down as accepted.

| Item | Proposal |
| --- | --- |
| Footprint | 150 × 80 mm |
| Road | Rounded rectangle, 80 × 48 mm outer, ten stops, two exits |
| Display building | Back-left corner; screen faces the long front side |
| Display | 2.0 inch IPS, 240 × 320, ST7789, 262K color, 8-bit parallel for 60 fps |
| Vehicle | Small vintage car, about 12 mm long, 0.4 mm nozzle |
| Lighting | A few dim addressable LEDs in windows, lamps, and optional headlights |
| Hosts | Notebook over USB-C; desktop Gigabyte B550M AORUS ELITE over USB Type-A |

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

`cad/model.py` is the only 3D source. Rebuild photographs and artist prompts
with `python3 docs/concepts/pipeline/run_pipeline.py`. That pipeline keeps the
previous sketches as style references. Open the live model with
`python3 docs/concepts/pipeline/serve.py`. That server keeps the plan drawing
matched to `layout.toml`. Stop the server when you finish.

