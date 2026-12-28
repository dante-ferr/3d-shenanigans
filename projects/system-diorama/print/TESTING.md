# Gradual Print & Test Guide — SYS-Town (Bambu Lab A1 mini)

Printing everything at once is risky on a tight mechanical + electronic build. Print in **7 ready-to-slice `.3mf` plates** from [`print/plates/`](plates/README.md) (starting with **Stage 0: ~0.9 g / ~12 min** for just `car` + `6` to inspect print quality) so you verify detail, tolerances, and electronics at each stage before committing to the next plate.

| Stage | Plate | Parts | Est. Filament | Est. Print Time | Supports |
| :---: | --- | --- | :---: | :---: | --- |
| **0** | [`plate_00_quality_test.3mf`](plates/plate_00_quality_test.3mf) | `car` + `6` (`bldg_stop6`) **ONLY** | ~0.9 g | ~12 min | None |
| **1** | [`plate_01_drive_test.3mf`](plates/plate_01_drive_test.3mf) | Pulley, bogie, 8× rollers | ~2.5 g | ~27 min | None |
| **2** | [`plate_02_fit_coupon.3mf`](plates/plate_02_fit_coupon.3mf) | `LW+LE`, `stop8`, 2× arches | ~15.1 g | ~1 h 00 min | None |
| **3** | [`plate_03_plinth_base.3mf`](plates/plate_03_plinth_base.3mf) | Hollow plinth base | ~94.8 g | ~3 h 25 min | None |
| **4** | [`plate_04_city_deck_main.3mf`](plates/plate_04_city_deck_main.3mf) | Main city deck | ~41.6 g | ~2 h 27 min | Tree (auto), build plate only |
| **5** | [`plate_05_apron_and_harness.3mf`](plates/plate_05_apron_and_harness.3mf) | Front apron ×2, LED harness ×4 | ~19.6 g | ~1 h 07 min | None |
| **6** | [`plate_06_buildings.3mf`](plates/plate_06_buildings.3mf) | Remaining 21 building pieces | ~30.3 g | ~2 h 13 min | None |
| **Total** | **7 plates (45 parts)** | Full SYS-Town diorama | **~204.8 g** | **~10 h 51 min** | Plate 4 only |

---

## Pre-Print Digital Checks (Before Touching Filament)

1. **Automated 0.4 mm printability, label clearance & 3D CSG hardware check:**
   ```bash
   python3 projects/system-diorama/cad/printable/validate_printability.py
   ```
   Confirm **29/29** STLs `[PASS]`, **24/24** `test_labels.py` `[PASS]`, and **49/49** 3D CSG checks `[PASS]` (`0.000 mm³`, including 200-pose swept bogie and `16.7 × 10.0 mm` WS2812B strip-fit checks).
2. **Slice in Bambu Studio / OrcaSlicer first (do NOT auto-slice raw `.3mf` via the `a1-printer` MCP server!):**
   All 7 plates in [`print/plates/`](plates/README.md) are already split, optimally rotated (flat-side-down, zero knife-edges), dropped to `z = 0.000 mm`, and packed inside `180 × 180 mm`.
   - **Important (`a1-printer` MCP server limit):** The `a1-printer` MCP server (`http://and-1.local:8733/mcp`) auto-slices raw `.stl`/`.3mf` files with hardcoded **`0.20 mm` layers, NO brim, and NO supports**. That is too coarse for `9–12 mm` miniatures, causes tiny parts like `car` (`12 × 6 mm`, `23 mm²` bed contact) to pop off the textured PEI plate into spaghetti, and will fail Plate 4 (`city_deck_main`).
   - **Correct workflow:** Slice each plate in **Bambu Studio** (or **OrcaSlicer**) using the exact layer height, brim (`5 mm` outer brim on `car` and `bogie`), and support settings listed below (only **Plate 4** needs **Tree (auto), On build plate only**), then export a **sliced `.gcode.3mf`** (`File → Export → Export plate sliced file`) and upload *that* file — `a1-printer` prints `.gcode.3mf` unchanged!

---

## Stage 0 — Plate 0: Print Quality Quick-Check (~0.9 g PLA, ~12 min)

**Open & Print:** [`print/plates/plate_00_quality_test.3mf`](plates/plate_00_quality_test.3mf)
- 2 pcs **ONLY**: `car` + `6` (`bldg_stop6`) (`0.12 mm`, 3 walls, 15% gyroid, **no supports**, add a `3 mm` outer brim on `car`)

**Inspect print quality before committing to the full build:**
- [ ] **Fine detail & micro-bevels:** Check `car`'s curved fenders, windshield recess, headlights/grille, and `bldg_stop6`'s recessed windows, roof tiles, corner quoins, and underside code `6`.
- [ ] **Magnet pockets & snap dimples:** Verify `car`'s `2×` bottom pockets (`Ø 4.24 × 2.05 mm`) and `bldg_stop6`'s keyed base + Option A beveled side-dimple snap nubs came out crisp on your `0.4 mm` nozzle.

---

## Stage 1 — Plate 1: Drive Mechanism Micro-Test (~2.5 g PLA, ~27 min)

**Open & Print:** [`print/plates/plate_01_drive_test.3mf`](plates/plate_01_drive_test.3mf)
- 10 pcs: `pulley_20t`, `bogie` (flipped flat), `corner_rollers` ×8 (`0.12 mm`, 3–4 walls, **no supports**, optional `3 mm` outer brim on `bogie`; reuse `car` from Stage 0)

**Verify before printing anything larger:**
- [ ] **Pulley shaft fit:** `pulley_20t` slips cleanly over the `28BYJ-48` lower round shank (`Ø 5.2 mm` counterbore) and onto the `5 × 3 mm` double-flat shaft without splitting or wobbling.
- [ ] **Belt mesh:** Wrap the `200 mm` GT2 belt around `pulley_20t` and the rollers; confirm teeth mesh cleanly inside the `6.4 mm` grooves.
- [ ] **2-magnet heading lock:** Press **2× `4 × 2 mm` N35 magnets** flush into `bogie` (`2.05 mm` pockets) with **alternating polarity** (front = N up, rear = S up). Press the mating pair flush into `car` and test across a `1.0 mm` scrap sheet: confirm `car` snaps **nose-forward** and glides smoothly.

---

## Stage 2 — Plate 2: Tight-Fit Hardware & Detail Coupon (~15.1 g PLA, ~1 h)

**Open & Print:** [`print/plates/plate_02_fit_coupon.3mf`](plates/plate_02_fit_coupon.3mf)
- 4 pcs: `bldg_load_pair` (`LW + LE`), `bldg_stop8`, `arches` ×2 (laid flat on E/W side — **no supports**; `0.16 mm` or `0.12 mm`)

**Verify:**
- [ ] **0.96" OLED fit:** Slide your `27 × 30 mm` portrait I2C OLED PCB up into `LW`'s internal slot from the bottom; verify the glass centers in the front window and the 4 rear pins clear the back wall.
- [ ] **0.4 mm nozzle visual check:** Inspect the Blender micro-bevels, corner quoins, roof tiles, open window recesses, underside gold-coded labels (`LW`, `8`), and Option A side-dimple snap nubs.

---

## Stage 3 — Plate 3: Hollow Plinth Base & Bench Run (~94.8 g PLA, ~3 h 25 min)

**Open & Print:** [`print/plates/plate_03_plinth_base.3mf`](plates/plate_03_plinth_base.3mf)
- 1 pc: `plinth_base` (`0.20 mm` or `0.16 mm`, 3 walls, 15% gyroid, **no supports**)

**Verify (open-top, before printing the decks):**
- [ ] **Roller spin:** Drop all 8 `corner_rollers` from Plate 1 onto the `3.0 mm` pins; every roller should spin freely with zero rubbing.
- [ ] **Module cradles & rear-insert ST7789:**
  - Press **ESP32 DevKit V1** into its left cradle **PINS-UP** (RF shield down into the `3.6 mm` recess, all 30 header pins pointing up) and test your **Micro-USB data cable** through the sunken back-wall bay.
  - Press in **ULN2003**, **Hall KY-003** (remember `10 kΩ / 15 kΩ` voltage divider on `S → GPIO 14` so ESP32 never sees 5 V!), stick the **mini 170-pt breadboard** in the right pocket, bolt the **`28BYJ-48`** to its 2 ear bosses, and rear-insert the **front 2.0" ST7789 SPI** (`51 × 35 mm`) from inside the plinth into its tilted bezel pocket.
- [ ] **Live belt & homing test:** Loop the `200 mm` GT2 belt around `pulley_20t` + all 8 rollers and attach `bogie`'s flat outer saddle pad to the smooth outer rubber back of the belt (drop of flexible glue/superglue). Flash `firmware/diorama/diorama.ino` (`HALFSTEPS_PER_LOOP = 20379`), send `home` then `ws 1` → `ws 10` over USB serial, and confirm smooth, quiet motion with zero pulley/roller rub and `HOME: Stop 1` triggering cleanly.

---

## Stage 4 — Plate 4: Main City Deck (~41.6 g PLA, ~2 h 27 min)

**Open & Print:** [`print/plates/plate_04_city_deck_main.3mf`](plates/plate_04_city_deck_main.3mf)
- 1 pc: `city_deck_main` (`0.16 mm`, 3 walls, 15% gyroid, **Tree (auto), On build plate only**)

**Verify:**
- [ ] **Lid snap-click:** Peel off the shallow `2.4 mm` underside tree supports and click `city_deck_main` onto `plinth_base` — confirm all **6 beveled snap nubs** lock cleanly.
- [ ] **Building Option A side-dimple snap:** Click `bldg_stop8` and `bldg_load_pair` from Plate 2 into sockets `8` and `LW`, flip gently, and confirm they stay put yet pull out by hand.
- [ ] **Full-loop car drive test:** Stick a thin strip of clear packing/PTFE tape on the flat underside of the road track for whisper-quiet gliding, place `car` on top, and run `ws 1` → `ws 10` through all 4 rounded corners.

---

## Stage 5 — Plate 5: Front Apron Deck & Interlocking LED Harness (~19.6 g PLA, ~1 h 07 min)

**Open & Print:** [`print/plates/plate_05_apron_and_harness.3mf`](plates/plate_05_apron_and_harness.3mf)
- 6 pcs: `city_deck_apron` ×2 (left & right), `led_harness` ×4 (main perimeter open-top wire frame with `#16`/`#21` baffles + `#13` courtyard tapered pedestal laid flat on west wall + `#22`/`#23` apron cradles; `0.16 mm`, **no supports**)

**Verify & Wire the 24-LED Chain (follow `/hardware` 2D Soldering View):**
- [ ] **Harness dry-fit:** Drop the perimeter wire frame onto the **6 plinth inner wall ledges**, drop the `#13` courtyard pedestal into its floor collar, and stand `#22`/`#23` cradles on the apron floor.
- [ ] **24-LED WS2812B wiring (`0 → 23`):**
  - Mount the 19 deck LEDs over their numbered underside apertures (`0`–`23`) and seat the 5 group LEDs (`#13`, `#16`, `#21`, `#22`, `#23`) inside their baffled chambers.
  - Tuck outer perimeter wires into the **open-top U-channel wire rails**; route the **4 dashed-violet underpass hops (`#7→#8`, `#8→#9`, `#10→#11`, `#13→#14`)** down along the plinth floor (`z < 24 mm`, strictly below the belt/bogie!).
  - Test every LED over serial (`led <name> <r> <g> <b>` + `all 255 255 255` to verify the `250 mA` cap).
- [ ] **Apron snap-click:** Click both `city_deck_apron` halves onto the front plinth tie-plate snap nubs.

---

## Stage 6 — Plate 6: Remaining Modular Buildings (~30.3 g PLA, ~2 h 13 min)

**Open & Print:** [`print/plates/plate_06_buildings.3mf`](plates/plate_06_buildings.3mf)
- 21 pcs: all remaining modular building pieces (including rotated `1`, `W1`, `E2`, `A2` and decoupled `A5`; `0.16 mm` or `0.12 mm`, **no supports**; reuse `6` from Stage 0)

**Final Assembly:**
1. Dry-fit all 20 blocks + `arches` into `city_deck_main` & `city_deck_apron` (every building's underside code matches its socket code and `plan.svg`).
2. Pop each building out to **prime & hand-paint individually** (use the `/printable` Painted Preview or `print/previews/blender_assembly_front.png` as your color guide).
3. Route `LW`'s 4 OLED I2C wires down into the plinth, snap `city_deck_main` + `city_deck_apron` onto `plinth_base`, click all painted buildings + `arches` into place, and set `car` on the road!
