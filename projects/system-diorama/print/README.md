# Printable 3D Parts — System Diorama (Bambu Lab A1 mini)

All `.stl` files in this folder are exported in **assembled world coordinates** (matching `layout.toml`, origin `(0, 0, 0)` at the front-left corner of the main plinth) so they render both assembled and exploded in the live Next.js studio (`Printable 3D (Live)`), together with [`preview_colors.json`](preview_colors.json) for the **Painted / Clay** toggle.

Parametric CAD source: [`cad/printable/`](../cad/printable/) (reads `layout.toml` and `cad/diorama/hardware.py` directly). Rebuild all parts and painted previews with:

```bash
python3 cad/printable/build.py --previews
```

---

## Modular Architecture & Bambu Studio Slicer Settings (0.4 mm Nozzle, PLA)

Use **single-color matte PLA** (light gray, bone, or warm clay-white makes primer & acrylic hand-painting effortless). Every part fits comfortably inside the **180 × 180 × 180 mm** Bambu Lab A1 mini build plate.

| File(s) | Bed Orientation in Bambu Studio | Layer Height | Walls / Infill | Supports | Notes |
| --- | --- | --- | --- | --- | --- |
| [`plinth_base.stl`](plinth_base.stl) | **Flat upright (`Z = 0` on bed)** | `0.16 mm` | 3 walls, 15% gyroid | **None** | `30°` display bezel, `45°` roller-pin corbels, `45°` Hall gusset, `45°` USB bay roof, and peaked wire tunnels are all self-supporting. |
| [`city_deck.stl`](city_deck.stl) | **Upright (`Z = 14.8` apron deck on bed)** | `0.12 mm` (or `0.16 mm` variable) | 3 walls, 15% gyroid | **Tree (auto), build-plate only** | Tree supports touch only the hidden underside (`z = 39.3`) of the main deck—zero supports touch the roads, crosswalk, street props, cybernetic plaza traces, keyed sockets, or `Oxanium Bold` `SYS-TOWN` sign! |
| `bldg_*.stl` (**20 modular blocks**) | **Flat upright on each block's keyed base** (*Lay on Face* / drop to bed; multi-house plates like `bldg_fillers_west.stl` share one exact flat base `Z`!) | `0.12 mm` | 2–3 walls, 15% gyroid | **None** | Every block has a `1.0 mm` keyed bottom skirt (`0.25 mm` radial clearance + SW keying lug), hollow LED shaft, and internal light-baffle walls between touching stops/annexes. Prime & hand-paint individually before plugging in! |
| [`pulley_20t.stl`](pulley_20t.stl) | **Flat on bottom flange** | `0.12 mm` | 4 walls, 100% infill | **None** | `5.0 × 3.0 mm` double-flat bore (`+0.15 mm` tight slip fit onto `28BYJ-48` shaft). |
| [`corner_rollers.stl`](corner_rollers.stl) | **Split to Objects → Auto-Arrange**, flat on bottom flange | `0.12 mm` | 3 walls, 25% infill | **None** | 8× `5.0 mm` OD free-spinning rollers (`3.70 mm` ID → `0.35 mm` radial clearance on `3.0 mm` pins). |
| [`bogie.stl`](bogie.stl) | **Flat on top sled face (`Z = 38.5` on bed)** or upright with brim | `0.12 mm` | 3 walls, 40% infill | Minimal tree (build-plate only) | Houses two **`4 × 2 mm` N35 magnets** (`6.0 mm` center-to-center, `4.2 × 2.2 mm` pockets). |
| [`car.stl`](car.stl) | **Flat on tires / bottom (`Z = 40.3` on bed)** | `0.08–0.12 mm` | 3 walls, 25% infill | **None** | Add `3 mm` outer brim. Underside has two `4.2 × 2.2 mm` pockets for **`4 × 2 mm` N35 magnets**. |
| [`arches.stl`](arches.stl) | **Split to Objects**, lay each lintel **flat on its side face (E or W)** | `0.12 mm` | 3 walls, 20% infill | **None** | Zero-support printing for both arched soffits and recessed skybridge windows. |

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
| **`A2`** | [`bldg_apron_mid.stl`](bldg_apron_mid.stl) | Apron mid pair (`P4 + P5`) |
| **`A3`** | [`bldg_apron_p7p8.stl`](bldg_apron_p7p8.stl) | Apron ramp pair (`P7 + P8`) |
| **`A4`** | [`bldg_apron_f4.stl`](bldg_apron_f4.stl) | Apron east high terrace house (`F4`) |

### Built-In 24-LED 5050 WS2812B Strip-Segment Mounts & Daisy-Chain Guide (`0`–`23`)
`city_deck.stl` integrates **24 flat 5050 WS2812B LED strip-segment mounts** (`60 LEDs/m`: `10.0 × 16.7 mm` PCB segment, `5.0 × 5.0 mm` square uplight aperture, underside parallel alignment rails on main/apron decks and `3.2 mm`-deep strip pockets on the thick left terrace, plus central `MON` uplight) with the exact daisy-chain index (**`0`–`23`**, matching `LED_NAMES[24]` in [`firmware/diorama/diorama.ino`](../firmware/diorama/diorama.ino)) engraved **`0.40 mm` deep** right beside every aperture on the **underside of `city_deck.stl`**:

- **`0`–`9`**: Stops `1`–`10` · **`10`**: `LE` (`LW` houses the OLED only—no LED) · **`11`**: Monument (`MON`)
- **`12`**: Tower (`T`) · **`13`**: Court (`N9E9`) · **`14`**: `B` · **`15`**: `W8` · **`16`**: `W2` (`B1W2`) · **`17`**: `E7`
- **`18`**: `BM` · **`19`**: `BR` · **`20`**: `W4` · **`21`**: `S5` (`S5RF`) · **`22`**: `P1` (`APRON_W`) · **`23`**: `P4` (`APRON_E`)

Flip `city_deck.stl` upside down, seat each cut 1-LED 5050 WS2812B strip segment face-up into its engraved alignment rails / pocket centered over the `5 × 5 mm` uplight hole, and wire `DOUT → DIN` following the engraved **`0 → 1 → … → 23`** numbers!

---

## Hardware Fit & Assembly Order

> For the recommended **5-stage gradual print → bench-test workflow** (starting with ~2.5 g of mechanical test parts before printing the large plinth/deck), see **[TESTING.md](TESTING.md)**.

1. **Dry-fit & deburr**:
   - Verify all 8 `corner_rollers.stl` spin freely on the `3.0 mm` pins in `plinth_base.stl` and `pulley_20t.stl` slips snugly onto the `28BYJ-48` double-flat shaft.
   - Dry-fit each `bldg_*.stl` into its keyed `1.2 mm` recessed pocket on `city_deck.stl` (every block has `0.25 mm` clearance and an asymmetric SW keying lug).
2. **Install magnets (check polarity!)**:
   - Press two **`4 × 2 mm` N35 disc magnets** into `bogie.stl` with **alternating polarity** (front = N up, rear = S up) so the car self-aligns forward.
   - Verify attraction through a sheet of paper, then glue the mating pair into `car.stl`'s bottom pockets.
3. **Populate `plinth_base.stl`**:
   - Slide the **2.0" ST7789 SPI** (`51 × 35 mm` PCB) into the tilted front bezel pocket from inside the plinth; route its 8-pin jumpers through the front slot.
   - Snap in the **ESP32 DevKit V1** (Micro-USB aligned with the `9 mm` sunken back-wall cable bay), **ULN2003**, **rotated mini 170-pt breadboard**, **Hall KY-003** (sensor tip pointing forward under Stop 1), and **28BYJ-48** stepper + `pulley_20t.stl` + 8× `corner_rollers.stl` + **200 mm GT2 belt** + `bogie.stl`.
   - Route the 24-zone **WS2812B 5050 LED strip segments** (60 LEDs/m, `10 × 16.7 mm` cut pieces): stick each segment face-up onto the underside of `city_deck.stl` inside its engraved `10.5 × 17.5 mm` alignment rails (numbered `0`–`23`) with the `5 × 5 mm` LED centered in the square light hole, routing `APRON_W`, `APRON_E`, and `F4` leads through the peaked wire tunnels.
4. **Paint & Plug In**:
   - Prime and hand-paint `plinth_base.stl`, `city_deck.stl` (roads, recessed crosswalk & stop bars, parked mini-cars, benches, planters, hedges, bollards, café kiosk, and brass `SYS-TOWN` lettering), `arches.stl`, `car.stl`, and each `bldg_*.stl` individually!
   - Slide the **0.96" portrait OLED** (`27 × 30 mm` PCB) up into `bldg_load_pair.stl` (`LW`), route its 4 I2C wires down through `city_deck.stl`, snap `city_deck.stl` onto `plinth_base.stl`, plug all 20 `bldg_*.stl` blocks into their keyed sockets, snap in `arches.stl`, and set `car.stl` on the back straight!
