# Printable 3D Parts — System Diorama (Bambu Lab A1 mini)

All `.stl` files in this folder are exported in **assembled world coordinates** (matching `layout.toml`, origin `(0, 0, 0)` at the front-left corner of the main plinth) so they render both assembled and exploded in the live Next.js studio (`Printable 3D (Live)`), together with [`preview_colors.json`](preview_colors.json) for the **Painted / Clay** toggle.

Parametric CAD source: [`cad/printable/`](../cad/printable/) (reads `layout.toml` and `cad/diorama/hardware.py` directly). Rebuild every generated artifact with `make build`. Rebuild only the STLs and painted previews with:

```bash
python3 cad/printable/build.py --previews
```

---

## Modular Architecture & Bambu Studio Slicer Settings (Hybrid 0.4 mm + 0.2 mm Nozzles, PLA)

Use **single-color matte PLA** (light gray, bone, or warm clay-white makes primer & acrylic hand-painting effortless). Every part fits comfortably inside the **180 × 180 × 180 mm** Bambu Lab A1 mini build plate.

<!-- print-plan-totals:start -->
- **`0.4 mm` nozzle** → internal & structural plates (**Stages 1–3**: drivetrain, `led_harness`, `plinth_base` — **~107.2 g / ~4 h 41 min**).
- **`0.2 mm` nozzle** → all visible top surfaces (**Stages 0 & 4–8**: `city_deck_main`, `city_deck_apron`, all 20 buildings, arches, and `12 mm` car — **~77.1 g / ~25 h 51 min**).

> **Ready to print?** Open the pre-oriented, zero-knife-edge **9 `.3mf` build plates** in **[`plates/README.md`](plates/README.md)** and follow the gradual bench-test guide in **[`TESTING.md`](TESTING.md)** (total **~184.4 g PLA**, **~30 h 32 min** with 1 quick-swap nozzle change)!
<!-- print-plan-totals:end -->

| File(s) | Bed Orientation in Bambu Studio | Layer Height | Walls / Infill | Supports | Notes |
| --- | --- | --- | --- | --- | --- |
| [`plinth_base.stl`](plinth_base.stl) | **Flat upright (`Z = 0` on bed)** | `0.16–0.20 mm` | 3 walls, 15% gyroid | **None** | Self-supporting `30°` sealed-top display bezel (rear-insert), `45°` roller-pin corbels, pins-up ESP32 cradle, lowered/recessed Hall gusset, `6×` `45°` harness ledges, `45°` USB bay roof, and peaked wire tunnels. |
| [`city_deck_main.stl`](city_deck_main.stl) | **Flat upright (`Z = 36.9` skirt on bed)** (Plate 4) | `0.10 mm` (**`0.2 mm` nozzle**) | 3 walls, 15% gyroid | **Tree (auto), build-plate only** | Shallow `2.4 mm` hidden underside support only — zero supports touch roads, `10–LE` stone staircase, street props, cybernetic plaza traces, keyed sockets, or `SYS-TOWN` sign! |
| [`city_deck_apron.stl`](city_deck_apron.stl) | **Split to Objects**, flat bottom (`Z = 14.8` on bed) (Plate 5) | `0.10 mm` (**`0.2 mm` nozzle**) | 3 walls, 15% gyroid | **None** | Left & right front apron decks with tie-plate snap pockets (`0.6%` overhang). |
| [`led_harness.stl`](led_harness.stl) | **Split to Objects** (pre-oriented on Plate 2!) | `0.16 mm` (`0.4 mm` nozzle) | 3 walls, 15% gyroid | **None** | Open-top perimeter wire-routing frame (rests on 6 plinth ledges + 4 bumper posts), `#2`/`#7`/`#17` opaque light-baffle chimneys (`#17` lies flat on vertical east wall), and `#9`/`#10`/`#15` apron cradles. |
| `bldg_*.stl` (**20 modular blocks**) | **Flat upright on each block's keyed base** (pre-packed on Plates 0, 6, 7 & 8!) | `0.08 mm` (**`0.2 mm` nozzle**) | 3 walls, 15% gyroid (`3 mm` brim) | **None** | Blender-sculpted exteriors on `1.0 mm` keyed bases with removable Option A 45°-beveled snap dimples, hollow LED shafts, and matching underside/socket codes (`A5` decoupled from `A2`). |
| [`pulley_20t.stl`](pulley_20t.stl) | **Flat on bottom flange** | `0.12 mm` (`0.4 mm` nozzle) | 4 walls, 100% infill | **None** | `Ø 5.2 mm` lower round counterbore + `5.0 × 3.0 mm` double-flat upper bore (`+0.15 mm` slip fit onto `28BYJ-48` shaft). |
| [`corner_rollers.stl`](corner_rollers.stl) | **Split to Objects**, flat on bottom flange | `0.12 mm` (`0.4 mm` nozzle) | 4 walls, 40% gyroid | **None** | 8× `5.0 mm` OD free-spinning rollers (`3.70 mm` ID → `0.35 mm` radial clearance on `3.0 mm` pins). |
| [`bogie.stl`](bogie.stl) | **Flipped flat on top sled face** (pre-oriented on Plate 1!) | `0.12 mm` (`0.4 mm` nozzle) | 4 walls, 40% gyroid (`3 mm` brim) | **None** | Outer-only belt saddle (`0.55 mm` radial clearance to pulley flange) with two flush `4.2 × 2.05 mm` pockets for **`4 × 2 mm` N35 magnets**. |
| [`car.stl`](car.stl) | **Flat on tires / bottom** (pre-oriented on Plate 0!) | `0.08 mm` (**`0.2 mm` nozzle**) | 3 walls, 15% gyroid (`5 mm` brim) | **None** | Add `5 mm` outer brim. Blender-sculpted vintage coupe with two flush `4.24 × 2.05 mm` pockets for **`4 × 2 mm` N35 magnets**. |
| [`arches.stl`](arches.stl) | **Split to Objects**, laid **flat on E/W side** (pre-oriented on Plate 2!) | `0.08 mm` (**`0.2 mm` nozzle**) | 3 walls, 15% gyroid (`3 mm` brim) | **None** | Zero-support printing for both arched soffits, balustraded parapet, and recessed skybridge windows. |

### Modular Building Blocks & Engraved Assembly Codes (`bldg_*.stl`)
Every block has a short assembly code engraved **`0.45 mm` deep** on BOTH its flat underside (readable when flipped) AND the matching recessed socket floor on `city_deck.stl`:

| Code | STL Block | Buildings |
| --- | --- | --- |
| **`LW`** | [`bldg_load_pair.stl`](bldg_load_pair.stl) | `LW + LE` (`LW` has bottom drop-in rails for `27 × 30 mm` `0.96"` OLED) |
| **`M`** | [`bldg_monument.stl`](bldg_monument.stl) | 4-column classical pavilion canopy |
| **`1`–`10`** | `bldg_stop1_b1.stl` … `bldg_stop10.stl` | Workspace Stops 1–10 (grouped with touching annexes `B1`, `W2`, `W4`, `S5`, `E7`) |
| **`T`** | [`bldg_tower.stl`](bldg_tower.stl) | Square civic tower |
| **`C`** | [`bldg_court_n9e9.stl`](bldg_court_n9e9.stl) | Inner court pair (`N9 + E9`) |
| **`W1`**, **`W2`** | [`bldg_fillers_west.stl`](bldg_fillers_west.stl) | Left terrace houses (`B = W1`, `W8 = W2`) |
| **`E1`**, **`E2`**, **`E3`** | [`bldg_fillers_east.stl`](bldg_fillers_east.stl) | East scenery houses (`BM = E1`, `BR = E2`, `RF = E3`) |
| **`A1`** | [`bldg_apron_w.stl`](bldg_apron_w.stl) | Apron west cluster (`P1 + P2 + P3`) |
| **`A2`**, **`A5`** | [`bldg_apron_mid.stl`](bldg_apron_mid.stl) | Apron mid buildings (`P4 = A2` rotated `+20°`, `P5 = A5` decoupled) |
| **`A3`** | [`bldg_apron_p7p8.stl`](bldg_apron_p7p8.stl) | Apron ramp pair (`P7 + P8`) |
| **`A4`** | [`bldg_apron_f4.stl`](bldg_apron_f4.stl) | Apron east high terrace house (`F4`) |

### Built-In 21-LED 5050 WS2812B Strip-Segment Mounts & Daisy-Chain Guide (`0`–`20`)
`city_deck.stl` integrates **21 flat 5050 WS2812B LED strip-segment mounts** (`60 LEDs/m`: `10.0 × 16.7 mm` PCB segment, `5.0 × 5.0 mm` square uplight aperture, underside parallel alignment rails on main/apron decks and full-size `17.5 × 10.5 mm` strip pockets on the thick left terrace, plus central `MON` uplight) with the exact daisy-chain index (**`0`–`20`**, matching `LED_NAMES[21]` in [`firmware/diorama/diorama.ino`](../firmware/diorama/diorama.ino)) engraved **`0.40 mm` deep** right beside every aperture on the **underside of `city_deck.stl`**:

- **`0`–`4` (North sweep):** `0`: `LE` · `1`: Stop `1` · `2`: `B1W2` (shared tray lighting **Stop `2` + `W2`**) · `3`: Stop `3` · `4`: `BR` (`E1`/`BM` unlit)
- **`5`–`7` (East sweep):** `5`: Stop `4` (shared internal passage lighting **Stop `4` + `W4`**) · `6`: Stop `5` · `7`: `S5RF`
- **`8`–`15` (South sweep & aprons):** `8`: Stop `6` · `9`: `APRON_E2` (`A3`: `P7+P8`) · `10`: `APRON_E1` (`A2/A5`: `P4+P5`) · `11`: Stop `7` (shared internal passage lighting **Stop `7` + `E7`**) · `12`: Stop `8` · `13`: `W8` · `14`: `B` · `15`: `APRON_W` (`A1`: `P1-P3`)
- **`16`–`20` (West & single courtyard underpass):** `16`: Stop `10` · `17`: `N9E9` (`C`) · `18`: Stop `9` · `19`: `MON` (`M`) · `20`: Tower (`T`) (`LW` houses the OLED only—no LED)

Flip `city_deck.stl` upside down, seat each cut 1-LED 5050 WS2812B strip segment face-up into its engraved alignment rails / pocket centered over the `5 × 5 mm` uplight hole, and wire `DOUT → DIN` following the engraved **`0 → 1 → … → 20`** numbers!

---

## Hardware Fit & Assembly Order

> For the recommended **9-plate gradual print → bench-test workflow** using the ready-to-slice `.3mf` plates in [`plates/`](plates/README.md), see **[TESTING.md](TESTING.md)**.

1. **Dry-fit & deburr**:
   - Verify all 8 `corner_rollers.stl` spin freely on the `3.0 mm` pins in `plinth_base.stl` and `pulley_20t.stl` slips snugly onto the `28BYJ-48` double-flat shaft.
   - Dry-fit each `bldg_*.stl` into its keyed `1.2 mm` recessed pocket on `city_deck.stl` (every block has `0.25 mm` clearance and an asymmetric SW keying lug).
2. **Install magnets (check polarity!)**:
   - Press two **`4 × 2 mm` N35 disc magnets** into `bogie.stl` with **alternating polarity** (front = N up, rear = S up) so the car self-aligns forward.
   - Verify attraction through a sheet of paper, then glue the mating pair into `car.stl`'s bottom pockets.
3. **Populate `plinth_base.stl`**:
   - Slide the **2.0" ST7789 SPI** (`51 × 35 mm` PCB) into the tilted front bezel pocket from inside the plinth; route its 8-pin jumpers through the front slot.
   - Snap in the **ESP32 DevKit V1** (Micro-USB aligned with the `9 mm` sunken back-wall cable bay), **ULN2003**, **rotated mini 170-pt breadboard**, **Hall KY-003** (sensor tip pointing forward under Stop 1), and **28BYJ-48** stepper + `pulley_20t.stl` + 8× `corner_rollers.stl` + **200 mm GT2 belt** + `bogie.stl`.
   - Route the 21-zone **WS2812B 5050 LED strip segments** (60 LEDs/m, `10 × 16.7 mm` cut pieces): stick each segment face-up onto the underside of `city_deck.stl` inside its engraved `10.5 × 17.5 mm` alignment rails / terrace pockets (numbered `0`–`20`) with the `5 × 5 mm` LED centered in the square light hole, routing `APRON_E2`, `APRON_E1`, and `APRON_W` leads through the peaked wire tunnels.
4. **Paint & Plug In**:
   - Prime and hand-paint `plinth_base.stl`, `city_deck.stl` (roads, flat painted crosswalk, stop bars, and centerline, parked mini-cars, benches, planters, hedges, bollards, café kiosk, and brass `SYS-TOWN` lettering), `arches.stl`, `car.stl`, and each `bldg_*.stl` individually!
   - Slide the **0.96" portrait OLED** (`27 × 30 mm` PCB) up into `bldg_load_pair.stl` (`LW`), route its 4 I2C wires down through `city_deck.stl`, snap `city_deck.stl` onto `plinth_base.stl`, plug all 20 `bldg_*.stl` blocks into their keyed sockets, snap in `arches.stl`, and set `car.stl` on the back straight!
