# System diorama

Desk diorama of this machine (**SYS-Town**). It is a compact ornate modern city
fragment with a cyclic road of ten workspace stops, a small vintage coupe that
follows the focused workspace, a full-color 2.0 inch ST7789 display projecting
from the front plinth wall, a back-left load pair with an embedded 0.96 inch
OLED, and a classical four-column court monument.

## Intent

- Use an ornate modern city language with a darker hand-paint palette, printed
<!-- print-plan-totals:start -->
  on a **Bambu Lab A1 mini** (`180 × 180 × 180 mm`) in single-color PLA using a
  **hybrid `0.4 mm` + `0.2 mm` quick-swap nozzle workflow** (`0.4 mm` for the
  plinth, LED harness & drivetrain; `0.2 mm` for both city decks, all 20
  buildings, arches & vintage car; ~184.4 g PLA / ~30 h 32 min total), then
  hand-painted with acrylics. See [docs/theme.md](docs/theme.md).
<!-- print-plan-totals:end -->
- Keep workspace stops generic. All 20 building blocks snap into keyed,
  removable sockets on the city deck (`Option A` beveled side-dimple interlocks)
  and stay seated even if the diorama is turned upside down.
- Hide the drive, electronics, and LED wiring cleanly inside the plinth. Keep
  motion quiet.
- Run everything from a single 5 V USB cable entering the back wall.

## Accepted design

| Item | Decision |
| --- | --- |
| Footprint | `150 × 100 mm` (`150 × 80 × 40 mm` upper city plinth + `150 × 20 × 16 mm` lower front apron) |
| Structure | Modular snap-fit assembly: `plinth_base.stl`, split deck (`city_deck_main.stl` + `city_deck_apron.stl`), separate flat-printed `led_harness.stl` (perimeter wire frame + light-baffle chambers + apron cradles), 20 Blender-sculpted `bldg_*.stl` blocks, `arches.stl`, and `car.stl` |
| Front display | `2.0"` IPS ST7789 (`240 × 320`, SPI, `51 × 35 mm` module), landscape, tilted 30° back in a sealed-top rear-insert plinth bezel |
| Load pair (`LW` + `LE`) | Back-left civic pair (`LW` + `LE`). `LW` houses a portrait `0.96"` I2C OLED (`128 × 64`, `27 × 30 mm` PCB) via a top-drop slot |
| Monument (`M`) | Four fluted classical columns, dentil cornice, stepped terracotta hipped roof, and central courtyard uplight medallion (no clock face) |
| Vehicle & drive | Blender-sculpted `12 × 6 × 5 mm` vintage European coupe coupled by `2×` `4 × 2 mm` N35 magnets to a hidden `200 mm` GT2 belt driven by a 5 V `28BYJ-48` + `ULN2003` stepper, 3D-printed 20T pulley, 8× corner belt rollers, and an outer-saddle `bogie.stl` homed by a `KY-003` Hall sensor (`10 kΩ / 15 kΩ` voltage divider) |
| Lighting | 24 individually addressable `5050 WS2812B` strip segments (60 LED/m, cut to single-LED `16.7 × 10.0 mm` pieces) daisy-chained in one 1-wire chain (`0`–`23`) with dedicated `led_harness.stl` wire rails and opaque light-baffle chambers for multi-building zones |
| Controller & power | Standard 30-pin ESP32 DevKit V1 + 170-pt mini breadboard in plinth cradles, powered by a single 5 V USB cable |

## Quick links (build & print)

- **Start here — gradual print & bench-test guide:** [print/TESTING.md](print/TESTING.md)
- **Ready-to-slice Bambu Lab A1 mini `.3mf` plates:** [print/plates/README.md](print/plates/README.md)
- **Full STL inventory, assembly codes & 24-LED index:** [print/README.md](print/README.md)
- **BOM, ESP32 pinout & wiring guide:** [electronics/README.md](electronics/README.md)
- **ESP32 firmware:** [firmware/diorama/diorama.ino](firmware/diorama/diorama.ino)

## Layout

```text
cad/           editable CAD sources (diorama massing, printable OpenSCAD, Blender sculpt pipeline)
print/         validated STLs, 9 ready-to-slice .3mf plates, and build/test guides
firmware/      ESP32 microcontroller sketch (diorama.ino)
driver/        host software
electronics/   wiring, BOM, and board notes
web/           Next.js interactive 3D/2D Studio (/diorama, /printable, /simulator, /hardware)
docs/          decisions, measurements, theme, and concept art
```

Exact placement: [layout.toml](layout.toml) and [docs/dimensions.md](docs/dimensions.md).
Rules: [docs/rules.md](docs/rules.md).
Theme: [docs/theme.md](docs/theme.md).
Concept views: [docs/concepts](docs/concepts/README.md).
Display notes: [docs/display.md](docs/display.md).
Current state and handoff: [docs/status.md](docs/status.md).

Python CAD scripts need Python 3.11 or newer, NumPy, and [uv](https://docs.astral.sh/uv/).
`make env` creates the repository `.venv`. `make build` syncs that environment
first, then rebuilds concept views, printable STLs, painted previews, plates,
print docs, and the print checks. Run `make build` from this folder or from the
repository root.

Run `make dev` to open the interactive Studio (`http://127.0.0.1:3000/printable`
for the 3D printable viewer and filament/time estimates, `/hardware` for the live
2D LED **Soldering View** wire map and jumper checklist). Run `make help` for the
other targets.
