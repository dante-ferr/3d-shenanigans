# Gradual Print & Test Guide — SYS-Town (Bambu Lab A1 mini)

Printing everything at once is risky on a tight mechanical + electronic build. Print in **5 small stages** (starting with ~2.5 g of mechanical test parts) so you catch any printer-specific tolerance tweaks before committing to the large plinth and deck prints.

---

## Pre-Print Digital Checks (Before Touching Filament)

1. **Automated 0.4 mm printability & 3D CSG hardware check:**
   ```bash
   python3 projects/system-diorama/cad/printable/validate_printability.py
   ```
   Confirm `27/27` STLs `[PASS]` and `17/17` 3D CSG hardware checks `[PASS]` (`0.000 mm³`).
2. **Bambu Studio slice preview:**
   Open `plinth_base.stl`, `city_deck.stl`, and `bldg_stop8.stl` in Bambu Studio and scrub the sliced layers to verify:
   - `plinth_base.stl` and `bldg_*.stl` have **zero supports** and clean 3-wall perimeters.
   - `city_deck.stl` Tree Supports (`Auto`, `On build plate only`) touch **only** the hidden underside (`z = 39.3`).
   - Check Bambu Studio's exact gram estimate against the live studio (`Printable 3D (Live)`).

---

## Stage 1 — Drive Mechanism Micro-Test (~2.5 g PLA, ~25 min)

**Print:**
- `pulley_20t.stl` (`0.12 mm`, 4 walls, 100% infill, no supports)
- **2×** rollers from `corner_rollers.stl` (*Split to Objects*, print just 2 first; `0.12 mm`, 3 walls, no supports)
- `bogie.stl` (`0.12 mm`, 3 walls, 40% infill, minimal build-plate tree support)
- `car.stl` (`0.08–0.12 mm`, 3 walls, `3 mm` outer brim, no supports)

**Verify before printing anything larger:**
- [ ] **Pulley shaft fit:** `pulley_20t.stl` slips snugly onto the `28BYJ-48` `5 × 3 mm` double-flat shaft without splitting or wobbling. *(If too tight/loose, adjust `bore_r` / `flat_w` in `cad/printable/mechanical.py` by `±0.05 mm`.)*
- [ ] **Belt mesh:** Wrap the `200 mm` GT2 belt around `pulley_20t.stl` and the 2 rollers; confirm teeth engage cleanly and belt rides smoothly inside the `6.4 mm` grooves.
- [ ] **2-magnet heading lock:** Press **2× `4 × 2 mm` N35 magnets** into `bogie.stl` with **alternating polarity** (front = N up, rear = S up). Test attracting the mating pair into `car.stl` across a `1.0 mm` scrap sheet of PLA/cardboard: confirm `car.stl` snaps **nose-forward**, rotates smoothly through tight curves, and glides quietly (add tiny strips of smooth PTFE or clear tape under `car.stl`'s base).

---

## Stage 2 — Tight-Fit Hardware & Detail Coupon (~13 g PLA, ~1 h)

**Print:**
- `bldg_load_pair.stl` (`LW + LE` — tightest electronics fit in the whole project; `0.12 mm`, no supports)
- `bldg_stop8.stl` (small representative modular building; `0.12 mm`, no supports)
- `arches.stl` (*Split to Objects*, lay each flat on E/W side; `0.12 mm`, no supports)

**Verify:**
- [ ] **0.96" OLED fit:** Slide your `27 × 30 mm` portrait I2C OLED PCB up into `LW`'s internal slot from the bottom; verify the glass centers in the front window and the 4 rear pins clear the back wall.
- [ ] **0.4 mm nozzle visual check:** Inspect the Blender micro-bevels, corner quoins, roof tiles, open window recesses, and Option A side-dimple snap nubs on `bldg_stop8.stl` and `arches.stl`.

---

## Stage 3 — Hollow Plinth Base & Full Electronics Bench Run (~95 g PLA, ~3.5 h)

**Print:**
- `plinth_base.stl` (`0.16 mm`, flat upright `Z = 0`, 3 walls, 15% gyroid, **no supports**)
- Remaining **6×** `corner_rollers.stl`

**Verify (open-top, before printing `city_deck.stl`):**
- [ ] **Roller spin:** Drop all 8 `corner_rollers.stl` onto the `3.0 mm` pins; every roller should spin freely with zero rubbing.
- [ ] **Module cradles & sunken USB bay:**
  - Press **ESP32 DevKit V1** into its left cradle and plug in your **Micro-USB data cable** through the sunken back-wall bay — verify the plug & cable bend stay flush inside the back silhouette.
  - Press in **ULN2003** (check edge-grip ribs), **Hall KY-003** behind Stop 1, stick the **rotated mini 170-pt breadboard** in the right pocket, bolt the **`28BYJ-48`** to its 2 ear bosses, and slide the **front 2.0" ST7789 SPI** (`51 × 35 mm`) into the tilted front bezel (verify its 8-pin rear header clears the ESP32).
- [ ] **Live belt & homing test:** Loop the `200 mm` GT2 belt around `pulley_20t.stl` + all 8 rollers + `bogie.stl`. Flash `firmware/diorama/diorama.ino`, send `ws 1` → `ws 10` over USB serial, and confirm:
  - Smooth, whisper-quiet motion with zero skipping.
  - Hall KY-003 prints `HOME: Stop 1` when the bogie passes Stop 1.
  - Motor coils power off (`0 mA`, dead silent) as soon as the car parks.

---

## Stage 4 — City Deck, Snap-Fits, Corner Drive & 24-LED Chain (~45 g PLA, ~2.5 h)

**Print:**
- `city_deck.stl` (`0.12–0.16 mm`, upright, 3 walls, 15% gyroid, **Tree supports (auto), build-plate only**)

**Verify:**
- [ ] **Lid snap-click:** Peel off underside tree supports and click `city_deck.stl` onto `plinth_base.stl` — confirm all **6 beveled snap nubs** engage and hold the lid when tilted/flipped.
- [ ] **Building Option A side-dimple snap:** Click `bldg_stop8.stl` and `bldg_load_pair.stl` into their sockets (`8` and `LW`), flip the deck gently, and confirm they stay put yet pull out by hand.
- [ ] **Full-loop car drive test:** Place `car.stl` on the road deck and run `ws 1` → `ws 10` through all 4 rounded corners; confirm smooth corner yaw and zero snagging against any street prop or archway.
- [ ] **24-LED WS2812B strip wiring (open-air):**
  - Flip `city_deck.stl` upside down. Only mount LEDs on the **24 SQUARE numbered holes (`0`–`23`)** with alignment rails (leave smaller round unnumbered annex holes empty).
  - Tape/glue each `10 × 16.7 mm` strip segment LED-side UP, solder `0 → 1 → … → 23` (`DOUT → DIN`, `5V`, `GND`), and test every zone over serial (`led <name> <r> <g> <b>` + `all 255 255 255` to verify the `250 mA` firmware current cap).

---

## Stage 5 — Remaining 18 Modular Buildings & Hand-Painting (~40 g PLA, ~2.5 h)

**Print:**
- Batch the remaining **18 `bldg_*.stl`** blocks onto 1–2 A1 mini plates (`0.12 mm`, flat on keyed bases, **no supports**).

**Final assembly:**
1. Dry-fit all 20 blocks + `arches.stl` into `city_deck.stl` (each block's underside code matches its socket code).
2. Pop each building out to **prime & hand-paint individually** (use `print/previews/blender_assembly_front.png` as your color guide).
3. Route LW's 4 OLED I2C wires down into the plinth, snap `city_deck.stl` onto `plinth_base.stl`, click all 20 painted buildings + `arches.stl` into place, and set `car.stl` on the road!
