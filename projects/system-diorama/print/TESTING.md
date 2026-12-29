# Gradual Print & Test Guide — SYS-Town (Bambu Lab A1 mini)

Generated from [`cad/printable/templates/TESTING.md`](../cad/printable/templates/TESTING.md) and the Bambu Studio stats in [`cad/printable/prepare_plates.py`](../cad/printable/prepare_plates.py). Edit the template, then rebuild with `python3 cad/printable/prepare_plates.py --docs-only`. The live `/printable` viewer reads the same numbers from [`print_plan.json`](print_plan.json).

Printing everything at once is risky on a tight mechanical + electronic build. Print in **9 ready-to-slice `.3mf` plates** from [`print/plates/`](plates/README.md) using a **hybrid `0.4 mm` + `0.2 mm` quick-swap nozzle strategy** so all hidden/structural parts print fast on `0.4 mm` (Stages 1–3) while every visible top surface — both city decks, all 20 buildings, arches, and the `12 mm` car — gets razor-sharp `0.2 mm` detail (Stages 0 & 4–8).

### Hybrid Nozzle & Time-Optimization Plan (Bambu Studio Verified)

- **Keep your `0.4 mm` nozzle** for all internal & structural plates (**Stages 1, 2, 3** → **~107.2 g PLA**, **~4 h 41 min**). Zero visual compromise, maximum gear/rail strength, and saves 12+ hours on `plinth_base`.
- **Swap once to the `0.2 mm` nozzle** (15-second magnetic hotend swap on the A1 mini) for every visible top surface (**Stages 0, 4, 5, 6, 7, 8** → **~77.1 g PLA**, **~25 h 51 min**).

| Stage | Plate | Parts | Nozzle | Profile & Brim | Est. Filament | Est. Print Time | Supports |
| :---: | --- | --- | :---: | --- | :---: | :---: | --- |
| **0** | [`plate_00_quality_test.3mf`](plates/plate_00_quality_test.3mf) | `car` + `6` (`bldg_stop6`) **ONLY** | **`0.2 mm`**\* | `0.08 mm HQ`, `5 mm` brim | **0.77 g** | **~38 min** | None |
| **1** | [`plate_01_drive_test.3mf`](plates/plate_01_drive_test.3mf) | Pulley, bogie, 8× rollers | **`0.4 mm`** | `0.12 mm HQ`, `3 mm` brim | **2.56 g** | **~29 min** | None |
| **2** | [`plate_02_led_harness.3mf`](plates/plate_02_led_harness.3mf) | LED harness ×5 (wire frame + baffles + 3 apron cradles) | **`0.4 mm`** | `0.16 mm HQ`, **`5 mm` brim** | **7.67 g** | **~42 min** | None |
| **3** | [`plate_03_plinth_base.3mf`](plates/plate_03_plinth_base.3mf) | Hollow plinth base | **`0.4 mm`** | `0.20 mm Std`, no brim | **97.00 g** | **~3 h 30 min** | None |
| **4** | [`plate_04_city_deck_main.3mf`](plates/plate_04_city_deck_main.3mf) | Main city deck (plazas, benches, stairs, `SYS-TOWN`) | **`0.2 mm`** | `0.10 mm Std`, no brim | **32.25 g** | **~8 h 48 min** | Tree (auto), On build plate only |
| **5** | [`plate_05_city_deck_apron.3mf`](plates/plate_05_city_deck_apron.3mf) | Front apron deck ×2 (left & right ramp) | **`0.2 mm`** | `0.10 mm Std`, no brim | **6.84 g** | **~1 h 39 min** | None |
| **6** | [`plate_06_fit_coupon.3mf`](plates/plate_06_fit_coupon.3mf) | `LW+LE`, `stop8`, 2× arches | **`0.2 mm`** | `0.08 mm HQ`, `3 mm` brim | **10.84 g** | **~3 h 45 min** | None |
| **7** | [`plate_07_buildings_a.3mf`](plates/plate_07_buildings_a.3mf) | Tall & hero buildings (8 pcs: `M`, `T`, `1`–`4`, `A1`, `A3`) | **`0.2 mm`** | `0.08 mm HQ`, `3 mm` brim | **15.72 g** | **~6 h 39 min** | None |
| **8** | [`plate_08_buildings_b.3mf`](plates/plate_08_buildings_b.3mf) | Low buildings & scenery (13 pcs: `5`/`7`/`9`/`10`, `C`, `A2`/`A4`/`A5`, `W1`–`W2`, `E1`–`E3`) | **`0.2 mm`** | `0.08 mm HQ`, `3 mm` brim | **10.70 g** | **~4 h 22 min** | None |
| **Subtotal** | **Stages 1–3 (16 parts)** | Drivetrain, harness & plinth | **`0.4 mm`** | 15% gyroid (`40%` Plate 1) | **107.23 g** | **~4 h 41 min** | None |
| **Subtotal** | **Stages 0 & 4–8 (30 parts)** | Decks, buildings, arches & car | **`0.2 mm`** | `0.08–0.10 mm`, 15% gyroid | **77.12 g** | **~25 h 51 min** | Plate 4 only |
| **Total** | **9 plates (46 parts)** | Full SYS-Town diorama | **Hybrid** | 1 single hotend swap | **~184.4 g** | **~30 h 32 min** | Plate 4 only |

*\*Plate 0 also slices on a `0.4 mm` nozzle at `0.08 mm High Quality` + `5 mm` outer brim (**0.86 g PLA**, **~27 min**) as a fast pre-upgrade baseline.*

---

## Pre-Print Digital Checks (Before Touching Filament)

1. **Automated 0.4 mm printability, label clearance & 3D CSG hardware check:**
   ```bash
   python3 projects/system-diorama/cad/printable/validate_printability.py
   ```
   Confirm **29/29** STLs `[PASS]`, **24/24** `test_labels.py` `[PASS]`, and **49/49** 3D CSG checks `[PASS]` (`0.000 mm³`, including 200-pose swept bogie and `16.7 × 10.0 mm` WS2812B strip-fit checks).
2. **Slice in Bambu Studio / OrcaSlicer first (do NOT auto-slice raw `.3mf` via the `a1-printer` MCP server!):**
   All 9 plates in [`print/plates/`](plates/README.md) are already split, optimally rotated (flat-side-down, zero knife-edges), dropped to `z = 0.000 mm`, and packed inside `180 × 180 mm`.
   - **Important (`a1-printer` MCP server limit):** The `a1-printer` MCP server (`http://and-1.local:8733/mcp`) auto-slices raw `.stl`/`.3mf` files with hardcoded **`0.20 mm` layers, NO brim, and NO supports**. That is too coarse for `9–12 mm` miniatures, causes tiny parts like `car` (`12 × 6 mm`, `23 mm²` bed contact) to pop off the textured PEI plate into spaghetti, and will fail Plate 4 (`city_deck_main`).
   - **Correct workflow:** Slice each plate in **Bambu Studio** (or **OrcaSlicer**) using the exact nozzle, layer height, brim (`5 mm` on `car`, `3 mm` on small plates), and support settings listed below (only **Plate 4** needs **Tree (auto), On build plate only**), then export a **sliced `.gcode.3mf`** (`File → Export → Export plate sliced file`) and upload *that* file — `a1-printer` prints `.gcode.3mf` unchanged!

---

## Stage 0 — Plate 0: Print Quality Quick-Check (`0.2 mm` nozzle, ~0.77 g PLA, ~38 min)

**Open & Print:** [`print/plates/plate_00_quality_test.3mf`](plates/plate_00_quality_test.3mf)
- 2 pcs **ONLY**: `car` + `6` (`bldg_stop6`) — **`0.2 mm` nozzle**, `0.08 mm High Quality`, 3 walls, 15% gyroid, **no supports**, **`5 mm` outer brim** *(or `0.4 mm` nozzle @ `0.08 mm HQ` for ~27 min / 0.86 g)*

**Inspect print quality before committing to the full build:**
- [ ] **Fine detail & micro-bevels:** Check `car`'s curved fenders, windshield recess, headlights/grille, and `bldg_stop6`'s recessed windows, roof tiles, corner quoins, and underside code `6`.
- [ ] **Magnet pockets & snap dimples:** Verify `car`'s `2×` bottom pockets (`Ø 4.24 × 2.05 mm`) and `bldg_stop6`'s keyed base + Option A beveled side-dimple snap nubs came out crisp.

---

## Stage 1 — Plate 1: Drive Mechanism Micro-Test (`0.4 mm` nozzle, ~2.56 g PLA, ~29 min)

**Open & Print:** [`print/plates/plate_01_drive_test.3mf`](plates/plate_01_drive_test.3mf)
- 10 pcs: `pulley_20t`, `bogie` (flipped flat), `corner_rollers` ×8 — **`0.4 mm` nozzle**, `0.12 mm High Quality`, 4 walls, 40% gyroid (100% on `pulley_20t`), **no supports**, **`3 mm` outer brim**; reuse `car` from Stage 0

**Verify before printing anything larger:**
- [ ] **Pulley shaft fit:** `pulley_20t` slips cleanly over the `28BYJ-48` lower round shank (`Ø 5.2 mm` counterbore) and onto the `5 × 3 mm` double-flat shaft without splitting or wobbling.
- [ ] **Belt mesh:** Wrap the `200 mm` GT2 belt around `pulley_20t` and the rollers; confirm teeth mesh cleanly inside the `6.4 mm` grooves.
- [ ] **2-magnet heading lock:** Press **2× `4 × 2 mm` N35 magnets** flush into `bogie` (`2.05 mm` pockets) with **alternating polarity** (front = N up, rear = S up). Press the mating pair flush into `car` and test across a `1.0 mm` scrap sheet: confirm `car` snaps **nose-forward** and glides smoothly.

---

## Stage 2 — Plate 2: Interlocking LED Harness (`0.4 mm` nozzle, ~7.67 g PLA, ~42 min)

**Open & Print:** [`print/plates/plate_02_led_harness.3mf`](plates/plate_02_led_harness.3mf)
- 5 pcs: `led_harness` (widened `5.0 × 2.2 mm` open-top perimeter wire frame with 4 lid bumpers + `#2`/`#7` opaque light-baffle chimneys + `#17` courtyard pedestal with 2 lid bumpers laid 100% flat on its flush east wall/column + `#9`/`#10`/`#15` apron cradles) — **`0.4 mm` nozzle**, `0.16 mm High Quality`, 3 walls, 15% gyroid, **`5 mm` outer brim**, **no supports**

**Verify:**
- [ ] **Strip-segment seat check:** Test-drop a cut `16.7 × 10.0 mm` 5050 WS2812B LED strip piece into the `#2`, `#7`, `#9`, `#10`, `#15`, and `#17` chambers/cradles; confirm the widened `5.0 × 2.2 mm` open-top U-channel perimeter rails and wire notches are clean and unobstructed.

---

## Stage 3 — Plate 3: Hollow Plinth Base & Bench Run (`0.4 mm` nozzle, ~97.00 g PLA, ~3 h 30 min)

**Open & Print:** [`print/plates/plate_03_plinth_base.3mf`](plates/plate_03_plinth_base.3mf)
- 1 pc: `plinth_base` (**`0.4 mm` nozzle**, `0.20 mm Standard`, 3 walls, 15% gyroid, **no brim**, **no supports**) — *last `0.4 mm` plate!*

**Verify (open-top, before swapping to `0.2 mm`):**
- [ ] **Roller spin & harness drop-in:** Drop all 8 `corner_rollers` (Stage 1) onto the `3.0 mm` pins (free spin, zero rub). Drop the Stage 2 perimeter wire frame onto the **6 plinth inner wall ledges**, `#13` pedestal into its floor collar, and `#22`/`#23` cradles onto the apron floor.
- [ ] **Module cradles & rear-insert ST7789:**
  - Press **ESP32 DevKit V1** into its left cradle **PINS-UP** (RF shield down into the `3.6 mm` recess, all 30 header pins pointing up) and test your **Micro-USB data cable** through the sunken back-wall bay.
  - Press in **ULN2003**, **Hall KY-003** (remember `10 kΩ / 15 kΩ` voltage divider on `S → GPIO 14` so ESP32 never sees 5 V!), stick the **mini 170-pt breadboard** in the right pocket, bolt the **`28BYJ-48`** to its 2 ear bosses (M3×6/8 machine screws), and rear-insert the **front 2.0" ST7789 SPI** (`51 × 35 mm`) from inside the plinth into its tilted bezel pocket.
- [ ] **Live belt & homing test:** Loop the `200 mm` GT2 belt around `pulley_20t` + all 8 rollers and attach `bogie`'s flat outer saddle pad to the smooth outer rubber back of the belt (drop of flexible glue/superglue). Flash `firmware/diorama/diorama.ino` (`HALFSTEPS_PER_LOOP = 20379`), send `home` then `ws 1` → `ws 10` over USB serial, and confirm smooth, quiet motion with zero pulley/roller rub and `HOME: Stop 1` triggering cleanly.

---

> **Swap once to the `0.2 mm` nozzle now** (15-second magnetic quick-swap on the A1 mini) for Stages 4–8!

---

## Stage 4 — Plate 4: Main City Deck (`0.2 mm` nozzle, ~32.25 g PLA, ~8 h 48 min)

**Open & Print:** [`print/plates/plate_04_city_deck_main.3mf`](plates/plate_04_city_deck_main.3mf)
- 1 pc: `city_deck_main` (**`0.2 mm` nozzle**, `0.10 mm Standard`, 3 walls, 15% gyroid, **no brim**, **Tree (auto), On build plate only**)

**Verify:**
- [ ] **Lid snap-click:** Peel off the shallow `2.4 mm` underside tree supports and click `city_deck_main` onto `plinth_base` — confirm all **6 beveled snap nubs** lock cleanly.
- [ ] **Building Option A snap:** Click `bldg_stop6` from Stage 0 into socket `6`, flip gently, and confirm it stays put yet pulls out by hand.
- [ ] **Full-loop car drive test:** Stick a thin strip of clear packing/PTFE tape on the flat underside of the road track for whisper-quiet gliding, place `car` on top, and run `ws 1` → `ws 10` through all 4 rounded corners.

---

## Stage 5 — Plate 5: Front Apron Deck & 21-LED Chain (`0.2 mm` nozzle, ~6.84 g PLA, ~1 h 39 min)

**Open & Print:** [`print/plates/plate_05_city_deck_apron.3mf`](plates/plate_05_city_deck_apron.3mf)
- 2 pcs: `city_deck_apron` (left & right front apron decks; **`0.2 mm` nozzle**, `0.10 mm Standard`, 3 walls, 15% gyroid, **no brim**, **no supports**)

**Wire the 21-LED Chain (follow `/hardware` 2D Soldering View):**
- [ ] **21-LED WS2812B wiring (`0 → 20`, 1-pass spatial sweep):**
  - Mount the 15 deck LEDs over their numbered underside apertures (`0`–`20`) and seat the 6 group LEDs (`#2`, `#7`, `#9`, `#10`, `#15`, `#17`) inside their Stage 2 baffled chambers/cradles.
  - Tuck outer perimeter wires into the **widened `5.0 × 2.2 mm` open-top U-channel wire rails** (max 1 bundle on North/East/West!); route the **single belt underpass (`#16 → #17`)** down along the plinth floor (`z < 24 mm`, strictly below the belt/bogie!).
  - Test every LED over serial (`led <name> <r> <g> <b>` + `all 255 255 255` to verify the `250 mA` cap).
- [ ] **Apron snap-click:** Click both `city_deck_apron` halves onto the front plinth tie-plate snap nubs.

---

## Stage 6 — Plate 6: OLED Fit & Hero Arches Coupon (`0.2 mm` nozzle, ~10.84 g PLA, ~3 h 45 min)

**Open & Print:** [`print/plates/plate_06_fit_coupon.3mf`](plates/plate_06_fit_coupon.3mf)
- 4 pcs: `bldg_load_pair` (`LW + LE`), `bldg_stop8`, `arches` ×2 (laid flat on E/W side — **no supports**; **`0.2 mm` nozzle**, `0.08 mm High Quality`, 3 walls, 15% gyroid, **`3 mm` outer brim**)

**Verify:**
- [ ] **0.96" OLED fit:** Slide your `27 × 30 mm` portrait I2C OLED PCB up into `LW`'s internal slot from the bottom; verify the glass centers in the front window and the 4 rear pins clear the back wall.
- [ ] **Snap fit & detail check:** Click `LW+LE` and `8` into `city_deck_main` and test-fit the balustraded frontal arch (`8-to-9`).

---

## Stage 7 — Plate 7: Tall & Hero Modular Buildings (`0.2 mm` nozzle, ~15.72 g PLA, ~6 h 39 min)

**Open & Print:** [`print/plates/plate_07_buildings_a.3mf`](plates/plate_07_buildings_a.3mf)
- 8 pcs: `bldg_monument` (`M`), `bldg_tower` (`T`), `bldg_stop1_b1` (`1`, rotated `+30°`), `bldg_stop2_w2` (`2`), `bldg_stop3` (`3`), `bldg_stop4_w4` (`4`), `bldg_apron_w` (`A1`), `bldg_apron_p7p8` (`A3`) — **`0.2 mm` nozzle**, `0.08 mm High Quality`, 3 walls, 15% gyroid, **`3 mm` outer brim**, **no supports**

**Verify:**
- [ ] **Hero detail & snap fit:** Dry-fit the 4-column fluted monument (`M`), tower (`T`), and tall stops into `city_deck_main` & `city_deck_apron` and confirm Option A side-dimple snaps hold cleanly.

---

## Stage 8 — Plate 8: Remaining Low Buildings & Scenery (`0.2 mm` nozzle, ~10.70 g PLA, ~4 h 22 min)

**Open & Print:** [`print/plates/plate_08_buildings_b.3mf`](plates/plate_08_buildings_b.3mf)
- 13 pcs: `bldg_stop5_s5` (`5`), `bldg_stop7_e7` (`7`), `bldg_stop9` (`9`), `bldg_stop10` (`10`), `bldg_court_n9e9` (`C`), `bldg_apron_f4` (`A4`), `bldg_apron_mid` (`A2` rotated `+20°` & decoupled `A5`), `bldg_fillers_west` (`W1` rotated `-30°` & `W2`), `bldg_fillers_east` (`E1`, `E2` rotated `+45°`, `E3`) — **`0.2 mm` nozzle**, `0.08 mm High Quality`, 3 walls, 15% gyroid, **`3 mm` outer brim**, **no supports** (max height `19 mm`; reuse `6` from Stage 0)

**Final Assembly:**
1. Dry-fit all 20 blocks + `arches` into `city_deck_main` & `city_deck_apron` (every building's underside code matches its socket code and `plan.svg`).
2. Pop each building out to **prime & hand-paint individually** (use the `/printable` Painted Preview or `print/previews/blender_assembly_front.png` as your color guide).
3. Route `LW`'s 4 OLED I2C wires down into the plinth, snap `city_deck_main` + `city_deck_apron` onto `plinth_base`, click all painted buildings + `arches` into place, and set `car` on the road!
