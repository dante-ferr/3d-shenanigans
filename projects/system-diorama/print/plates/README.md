# Ready-to-Slice Build Plates — SYS-Town (Bambu Lab A1 mini)

Generated parametrically from the 31 assembled-coordinate STLs in [`print/`](../) by [`cad/printable/prepare_plates.py`](../../cad/printable/prepare_plates.py).

- **Printer:** Bambu Lab A1 mini (`180 × 180 × 180 mm` build volume, **hybrid `0.4 mm` + `0.2 mm` quick-swap nozzles**, Generic PLA, Textured PEI Plate)
- **Format:** Each plate is exported as both **`.3mf`** (recommended — every part is a separate, individually selectable object pre-positioned on the `180 × 180 mm` bed) and **`.stl`** (merged plate mesh).
- **Verified invariants:** Every single part has `z_min == 0.000 mm`, `>= 6.0 mm` bed margin on all 4 sides, and `>= 5.0 mm` XY spacing between neighboring parts.
- **Bambu Studio verified totals:** **~184.4 g PLA** and **~30 h 32 min** across **9 plates** (**48** oriented parts): `0.4 mm` internal/structural plates (1, 2, 3) = **~107.2 g / ~4 h 41 min**; `0.2 mm` visible deck & miniature plates (0, 4, 5, 6, 7, 8) = **~77.1 g / ~25 h 51 min**.

Rebuild all plates at any time with:

```bash
make plates
```

---

## Build Plate Summary (Hybrid 0.4 mm + 0.2 mm Nozzle Plan)

Aligned 1-to-1 with [`print/TESTING.md`](../TESTING.md) so you print all internal/structural plates on your **`0.4 mm` nozzle** (Stages 1–3, ~4 h 41 min total) and swap once to the **`0.2 mm` nozzle** for every visible top surface — both city decks, all 20 buildings, arches, and the vintage car (Stages 0 & 4–8, ~25 h 51 min total).

| Plate | File (`.3mf` / `.stl`) | Included Parts | Nozzle | Footprint (`X × Y × Z mm`) | Est. Filament | Est. Print Time | Layer Height | Bambu Studio Supports |
| :---: | --- | --- | :---: | :---: | :---: | :---: | :---: | --- |
| **0** | [`plate_00_quality_test.3mf`](plate_00_quality_test.3mf) / [`plate_00_quality_test.stl`](plate_00_quality_test.stl) | 2 pcs: `car.stl`, `bldg_stop6.stl` | **`0.2 mm`** | `32.3 × 12.4 × 12.0` | `~0.77 g` | ~38 min | `0.08 mm High Quality` | **NONE** |
| **1** | [`plate_01_drive_test.3mf`](plate_01_drive_test.3mf) / [`plate_01_drive_test.stl`](plate_01_drive_test.stl) | 10 pcs: `pulley_20t.stl`, `bogie.stl`, `corner_rollers.stl` | **`0.4 mm`** | `148.2 × 14.8 × 11.2` | `~2.56 g` | ~29 min | `0.12 mm High Quality` | **NONE** |
| **2** | [`plate_02_led_harness.3mf`](plate_02_led_harness.3mf) / [`plate_02_led_harness.stl`](plate_02_led_harness.stl) | 5 pcs: `led_harness.stl` | **`0.4 mm`** | `140.9 × 98.0 × 13.6` | `~7.67 g` | ~42 min | `0.16 mm High Quality` | **NONE** |
| **3** | [`plate_03_plinth_base.3mf`](plate_03_plinth_base.3mf) / [`plate_03_plinth_base.stl`](plate_03_plinth_base.stl) | 1 pcs: `plinth_base.stl` | **`0.4 mm`** | `150.0 × 103.8 × 39.3` | `~97.00 g` | ~3 h 30 min | `0.20 mm Standard` | **NONE** |
| **4** | [`plate_04_city_deck_main.3mf`](plate_04_city_deck_main.3mf) / [`plate_04_city_deck_main.stl`](plate_04_city_deck_main.stl) | 1 pcs: `city_deck_main.stl` | **`0.2 mm`** | `150.0 × 100.0 × 13.9` | `~32.25 g` | ~8 h 48 min | `0.10 mm Standard` | **Tree (auto), On build plate only** |
| **5** | [`plate_05_city_deck_apron.3mf`](plate_05_city_deck_apron.3mf) / [`plate_05_city_deck_apron.stl`](plate_05_city_deck_apron.stl) | 3 pcs: `city_deck_apron.stl`, `se_cellar.stl` | **`0.2 mm`** | `103.3 × 21.5 × 39.3` | `~6.84 g` | ~1 h 39 min | `0.10 mm Standard` | **NONE** |
| **6** | [`plate_06_fit_coupon.3mf`](plate_06_fit_coupon.3mf) / [`plate_06_fit_coupon.stl`](plate_06_fit_coupon.stl) | 5 pcs: `bldg_load_pair.stl`, `bldg_stop8.stl`, `arches.stl`, `display_frame.stl` | **`0.2 mm`** | `158.1 × 50.6 × 35.0` | `~10.84 g` | ~3 h 45 min | `0.08 mm High Quality` | **NONE** |
| **7** | [`plate_07_buildings_a.3mf`](plate_07_buildings_a.3mf) / [`plate_07_buildings_a.stl`](plate_07_buildings_a.stl) | 8 pcs (Tall & Hero: Monument `M`, Tower `T`, Stops `1`–`4`, Apron `A1` & `A3`) | **`0.2 mm`** | `147.6 × 36.0 × 35.0` | `~15.72 g` | ~6 h 39 min | `0.08 mm High Quality` | **NONE** |
| **8** | [`plate_08_buildings_b.3mf`](plate_08_buildings_b.3mf) / [`plate_08_buildings_b.stl`](plate_08_buildings_b.stl) | 13 pcs (Low & Scenery: Stops `5`/`7`/`9`/`10`, Court `C`, Apron `A2`/`A4`/`A5`, West `W1`–`W2` & East `E1`–`E3`) | **`0.2 mm`** | `163.6 × 40.3 × 19.0` | `~10.70 g` | ~4 h 22 min | `0.08 mm High Quality` | **NONE** |

### Plate-by-Plate Slicer Notes

- **Plate 0 (`plate_00_quality_test.3mf`) — Stage 0 (Quality Quick-Check):** 3 walls, 15% gyroid. Margin `>= 73.8 mm`, `8.0 mm` min XY gap. Ultra-fast detail check of the sculpted coupe (`car`) and rotated building `6`. Add a 5 mm outer brim. (Also slices on 0.4 mm @ 0.08 mm in ~27 min / 0.86 g.)
- **Plate 1 (`plate_01_drive_test.3mf`) — Stage 1 (Drive Micro-Test):** 4 walls, 40% gyroid (100% on pulley_20t). Margin `>= 15.9 mm`, `8.0 mm` min XY gap. Keep 0.4 mm nozzle for stronger gear teeth & rollers. Add 3 mm outer brim. Reuse `car` from Plate 0.
- **Plate 2 (`plate_02_led_harness.3mf`) — Stage 2 (LED Harness — 0.4 mm):** 3 walls, 15% gyroid. Margin `>= 19.5 mm`, `6.0 mm` min XY gap. 100% hidden inside plinth — print on 0.4 mm nozzle with 5 mm outer brim. All 4 pieces (including flush-column riser) lie 100% flat with zero floating legs.
- **Plate 3 (`plate_03_plinth_base.3mf`) — Stage 3 (Plinth & Bench Run — 0.4 mm):** 3 walls, 15% gyroid. Margin `>= 15.0 mm`, single object. Last 0.4 mm plate! 30° display bezel, 45° pin corbels, Hall gusset, and USB bay roof are self-supporting.
- **Plate 4 (`plate_04_city_deck_main.3mf`) — Stage 4 (City Deck Main — 0.2 mm):** 3 walls, 15% gyroid. Margin `>= 15.0 mm`, single object. ONLY plate requiring supports. 0.2 mm nozzle makes benches, planters, café kiosk, bollards, 0.72 mm plaza circuit traces, stairs, and SYS-TOWN lettering crisp.
- **Plate 5 (`plate_05_city_deck_apron.3mf`) — Stage 5 (Front Apron Deck & SE Cellar — 0.2 mm):** 3 walls, 15% gyroid. Margin `>= 38.3 mm`, `6.0 mm` min XY gap. 0.2 mm nozzle makes the lower apron ramp, A1–A5 sockets, and SE cellar tavern (barrels, doors, lantern, stone voussoirs) razor-sharp. Zero supports.
- **Plate 6 (`plate_06_fit_coupon.3mf`) — Stage 6 (OLED, Arches & Display Frame — 0.2 mm):** 3 walls, 15% gyroid. Margin `>= 10.9 mm`, `8.0 mm` min XY gap. 0.2 mm nozzle makes LW/LE louvers, stop8 windows, balustraded arches, and stepped-sunburst display frame ultra-crisp. Add 3 mm outer brim.
- **Plate 7 (`plate_07_buildings_a.3mf`) — Stage 7 (Buildings Part 1 — Tall & Hero):** 3 walls, 15% gyroid. Margin `>= 16.2 mm`, `6.0 mm` min XY gap. 0.2 mm nozzle for the 8 tallest/hero blocks (`M`, `T`, `1`–`4`, `A1`, `A3`). Add 3 mm outer brim.
- **Plate 8 (`plate_08_buildings_b.3mf`) — Stage 8 (Buildings Part 2 — Low & Scenery):** 3 walls, 15% gyroid. Margin `>= 8.2 mm`, `6.0 mm` min XY gap. 0.2 mm nozzle for the 13 shorter blocks (`5`, `7`, `9`, `10`, `C`, `A2`, `A4`, `A5`, `W1`–`W2`, `E1`–`E3`; max Z = 19 mm). Add 3 mm outer brim for small filler bases.

---

## Per-Part Orientation & Overhang Audit (48 Oriented Parts)

Steep overhang % measures downward-facing surface area (`nz < -0.85`, > 58° from vertical) above `z_min + 0.6 mm` before vs. after optimal bed orientation.

| Plate | Part Name | Source STL | Orientation | Bed Dims (`X × Y × Z mm`) | `z_min` | Overhang Before → After | Bed Contact |
| :---: | --- | --- | --- | :---: | :---: | :---: | :---: |
| 0 | `car` | `car.stl` | Flat upright (base at z=0) | `12.0 × 6.0 × 5.0` | `0.000` | 11.1% | `23.0 mm²` |
| 0 | `bldg_stop6` | `bldg_stop6.stl` | Flat upright (base at z=0) | `12.4 × 12.4 × 12.0` | `0.000` | 9.6% | `40.9 mm²` |
| 1 | `pulley_20t` | `pulley_20t.stl` | Flat upright (base at z=0) | `14.8 × 14.8 × 8.0` | `0.000` | 8.2% | `150.4 mm²` |
| 1 | `bogie` | `bogie.stl` | 180° flat on top sled face | `11.8 × 5.8 × 11.2` | `0.000` | **13.7% → 8.3%** | `33.5 mm²` |
| 1 | `corner_rollers_01` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_02` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_03` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_04` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_05` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_06` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_07` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 1 | `corner_rollers_08` | `corner_rollers.stl` | Flat upright (base at z=0) | `6.2 × 6.2 × 8.0` | `0.000` | 0.1% | `19.3 mm²` |
| 2 | `led_harness_apron_cradle_w` | `led_harness.stl` | 90° flat side down | `17.4 × 7.6 × 12.4` | `0.000` | **20.2% → 1.5%** | `54.7 mm²` |
| 2 | `led_harness_main_tray` | `led_harness.stl` | Flat upright (0% overhang) | `140.9 × 70.8 × 6.7` | `0.000` | 0.3% | `2842.9 mm²` |
| 2 | `led_harness_riser` | `led_harness.stl` | 90° flat on vertical east wall + flush column (zero floating leg!) | `36.0 × 21.2 × 13.6` | `0.000` | **15.0% → 2.7%** | `192.0 mm²` |
| 2 | `led_harness_apron_cradle_e1` | `led_harness.stl` | 90° flat side down | `18.0 × 7.6 × 12.6` | `0.000` | **20.7% → 1.5%** | `56.0 mm²` |
| 2 | `led_harness_apron_cradle_e2` | `led_harness.stl` | 90° flat side down | `18.0 × 7.6 × 12.6` | `0.000` | **20.7% → 1.5%** | `56.0 mm²` |
| 3 | `plinth_base` | `plinth_base.stl` | Flat upright (base at z=0) | `150.0 × 103.8 × 39.3` | `0.000` | 1.5% | `14684.7 mm²` |
| 4 | `city_deck_main` | `city_deck_main.stl` | Flat upright (base at z=0) | `150.0 × 100.0 × 13.9` | `0.000` | 34.3% | `365.0 mm²` |
| 5 | `city_deck_apron_west` | `city_deck_apron.stl` | Flat upright (base at z=0) | `19.8 × 21.5 × 24.4` | `0.000` | 0.2% | `374.1 mm²` |
| 5 | `city_deck_apron_east` | `city_deck_apron.stl` | Flat upright (base at z=0) | `56.1 × 21.5 × 25.9` | `0.000` | 0.7% | `1149.9 mm²` |
| 5 | `se_cellar` | `se_cellar.stl` | Flat upright (base at z=0) | `15.5 × 16.9 × 39.3` | `0.000` | 3.8% | `244.4 mm²` |
| 6 | `bldg_load_pair` | `bldg_load_pair.stl` | Flat upright (base at z=0) | `47.1 × 27.0 × 35.0` | `0.000` | 11.6% | `346.2 mm²` |
| 6 | `bldg_stop8` | `bldg_stop8.stl` | Flat upright (base at z=0) | `12.0 × 13.0 × 16.0` | `0.000` | 10.7% | `94.7 mm²` |
| 6 | `arch_south` | `arches.stl` | 90° flat on E/W side (0-support arch) | `4.9 × 13.4 × 6.0` | `0.000` | **18.5% → 3.6%** | `22.7 mm²` |
| 6 | `arch_north` | `arches.stl` | 90° flat on E/W side (0-support arch) | `9.0 × 13.4 × 6.0` | `0.000` | **14.7% → 3.9%** | `33.2 mm²` |
| 6 | `display_frame` | `display_frame.stl` | -60° flat face-up (0-support sunburst relief) | `53.2 × 50.6 × 2.3` | `0.000` | **8.7% → 0.0%** | `823.0 mm²` |
| 7 | `bldg_monument` | `bldg_monument.stl` | Flat upright (base at z=0) | `28.0 × 18.0 × 20.4` | `0.000` | 16.9% | `368.3 mm²` |
| 7 | `bldg_stop2_w2` | `bldg_stop2_w2.stl` | Flat upright (base at z=0) | `25.0 × 14.0 × 35.0` | `0.000` | 7.5% | `190.4 mm²` |
| 7 | `bldg_stop3` | `bldg_stop3.stl` | Flat upright (base at z=0) | `16.0 × 12.0 × 33.0` | `0.000` | 7.4% | `126.8 mm²` |
| 7 | `bldg_apron_p7p8` | `bldg_apron_p7p8.stl` | Flat upright (base at z=0) | `18.0 × 11.0 × 31.0` | `0.000` | 6.5% | `55.9 mm²` |
| 7 | `bldg_tower` | `bldg_tower.stl` | Flat upright (base at z=0) | `8.0 × 8.0 × 29.0` | `0.000` | 10.3% | `33.1 mm²` |
| 7 | `bldg_apron_w` | `bldg_apron_w.stl` | Flat upright (base at z=0) | `17.0 × 19.0 × 23.0` | `0.000` | 9.9% | `140.4 mm²` |
| 7 | `bldg_stop1_b1` | `bldg_stop1_b1.stl` | Flat upright (base at z=0) | `16.6 × 14.8 × 21.0` | `0.000` | 8.2% | `70.3 mm²` |
| 7 | `bldg_stop4_w4` | `bldg_stop4_w4.stl` | Flat upright (base at z=0) | `15.0 × 16.0 × 21.0` | `0.000` | 8.9% | `95.0 mm²` |
| 8 | `bldg_stop5_s5` | `bldg_stop5_s5.stl` | Flat upright (base at z=0) | `14.0 × 24.0 × 19.0` | `0.000` | 10.1% | `164.0 mm²` |
| 8 | `bldg_stop9` | `bldg_stop9.stl` | Flat upright (base at z=0) | `12.0 × 12.0 × 17.0` | `0.000` | 9.5% | `84.7 mm²` |
| 8 | `bldg_stop10` | `bldg_stop10.stl` | Flat upright (base at z=0) | `14.0 × 12.0 × 15.0` | `0.000` | 11.0% | `102.9 mm²` |
| 8 | `bldg_apron_f4` | `bldg_apron_f4.stl` | Flat upright (base at z=0) | `14.0 × 14.0 × 13.0` | `0.000` | 11.6% | `137.2 mm²` |
| 8 | `bldg_apron_mid_P4_A2` | `bldg_apron_mid.stl` | Flat upright (base at z=0) | `12.7 × 10.3 × 13.0` | `0.000` | 9.1% | `30.4 mm²` |
| 8 | `bldg_apron_mid_P5_A5` | `bldg_apron_mid.stl` | Flat upright (base at z=0) | `7.5 × 8.0 × 10.0` | `0.000` | 10.5% | `25.8 mm²` |
| 8 | `bldg_filler_west_B_W1` | `bldg_fillers_west.stl` | Flat upright (base at z=0) | `15.0 × 13.0 × 13.0` | `0.000` | 9.4% | `43.9 mm²` |
| 8 | `bldg_filler_west_W8_W2` | `bldg_fillers_west.stl` | Flat upright (base at z=0) | `10.0 × 9.0 × 12.0` | `0.000` | 9.9% | `50.4 mm²` |
| 8 | `bldg_court_n9e9` | `bldg_court_n9e9.stl` | Flat upright (base at z=0) | `18.0 × 13.0 × 12.0` | `0.000` | 10.0% | `66.0 mm²` |
| 8 | `bldg_filler_east_E1` | `bldg_fillers_east.stl` | Flat upright (base at z=0) | `6.0 × 6.0 × 11.0` | `0.000` | 8.8% | `15.7 mm²` |
| 8 | `bldg_filler_east_E2` | `bldg_fillers_east.stl` | Flat upright (base at z=0) | `10.6 × 10.6 × 12.0` | `0.000` | 8.9% | `25.3 mm²` |
| 8 | `bldg_filler_east_E3` | `bldg_fillers_east.stl` | Flat upright (base at z=0) | `7.0 × 6.0 × 10.0` | `0.000` | 9.6% | `19.8 mm²` |
| 8 | `bldg_stop7_e7` | `bldg_stop7_e7.stl` | Flat upright (base at z=0) | `24.0 × 12.0 × 10.0` | `0.000` | 14.3% | `135.7 mm²` |
