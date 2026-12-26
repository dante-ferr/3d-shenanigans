# Hardware

Status: proposal. Nothing on this page is accepted until it is written into
[../README.md](../README.md) as a decision.

Locked limits that bound the hardware live in [rules.md](rules.md) and
[display.md](display.md): hide the motor, belt, board, and cables in the
plinth; keep motion quiet; use USB for data; allow a dedicated external supply;
drive the accepted 2.0 inch ST7789 panel.

The plinth in `cad/model.py` is still a solid mass. `electronics/` has no
BOM yet.

## Suggested parts

| Role | Suggestion | Why |
| --- | --- | --- |
| MCU | ESP32-S3-WROOM-1 or ESP32-S3-MINI-1 | Native USB data, ~26 GPIOs needed (including the 0.96 inch LW SPI display), LCD_CAM DMA for 8-bit parallel. Prototype solderlessly on a breadboard with pre-soldered headers; final build uses a factory-assembled PCB with plug-in connectors (no hand soldering) |
| Main display | Bare 2.0 inch ST7789 glass, about 51 × 36 × 2.5 mm, 22–30 pin FPC into the plinth | A breakout with pin headers is too thick for the tilted frame; 12-pin bare panels are SPI-only. Needs an on-board backlight driver |
| Display bus | 8-bit 8080 parallel, rendered locally on the ESP32-S3 | SPI on 240 × 320 often lands at 20–30 fps; parallel writes a frame in ~10 ms. Native USB (12 Mbps Full Speed) cannot stream raw 60 fps frames, so send lightweight telemetry over USB |
| Car motor | 36 mm NEMA 14 pancake stepper (20 mm body), shaft up | Fits the 40 mm plinth with isolation mounts, pulley, and bogie. NEMA 8 (24–28 mm body) overflows the vertical stack; NEMA 17 (42 mm) is too wide for a corner/court mount |
| Motor driver | TMC2209 in StealthChop, wired over UART | Keeps chopper noise down; UART lets firmware set `IHOLD = 0` / disable when parked for zero idle heat, power, and noise |
| Home | Hall sensor under the road triggered by the bogie's own drive magnet(s) | The car has no encoder; reusing the bogie magnet avoids a third magnet and belt-to-bogie offset |
| Load display | Bare 0.96 inch SPI IPS panel in LW (accepted), FPC down through LW into the plinth | Replaces the LED lantern for flexible live telemetry; 0.96 inch fits LW's 28 × 26 × 30 mm exterior cleanly (1.3 inch is too tight) |
| Lights | Individually addressable LEDs (2020 or 1515, ~20–30 total on one 1-wire chain) mounted directly on the factory-assembled base PCB under each building's hollow light shaft + 0.75–1.0 mm fiber-optic light pipes for lamps | Whole diorama glows subtly; active workspace stop brightens smoothly on the same 1-wire pin. PCB-mounted LEDs + light pipes eliminate all hand-soldered LED wiring. Car stays passive (no headlights) |
| Power | Two cables (accepted): USB for data + dedicated 9–12 V external supply with a 5 V buck and USB back-power protection | Gives TMC2209 safe `VM` headroom above its ~4.5 V UVLO, powers ~25–30 LEDs + display + motor cleanly, and keeps external power out of the host USB port |
| Assembly & tools | Solderless breadboard + pre-soldered headers/DuPont jumpers for desk testing; factory-assembled PCBA (e.g. JLCPCB) with plug-in connectors (FPC, JST, USB-C, DC barrel) for the final diorama | Zero hand soldering required. Validate circuits and 3D fit with KiCad (schematic + ERC/DRC + `.stl`/`.step` export), Wokwi (browser firmware simulation), and OpenSCAD cutaway views |

A thumb-size board such as the XIAO ESP32-S3 is 21 × 17.8 mm and fits the
box, but exposes too few pins for 8-bit parallel plus the drive, lights, and
0.96 inch LW display. Count ~26 GPIOs (2 USB, 13 main LCD, 5 LW SPI LCD,
4 TMC2209, 1 Hall, 1 LEDs).

## Clock

The canopy clock is 10 × 1.6 × 10 mm. A small quartz clock movement is
about 50 × 16 mm. A tiny watch caliber is about 15 mm across. A real
analog movement does not fit that face.

Until the clock size changes, use a painted analog face and show the time
on the main display.

## Car drive

The car stays on the cycle. All ten workspace stops sit on that loop. The
two exits are city streets. The loop is about 208 mm around. Adjacent
stops are 11–32 mm apart. The longest hop is about 104 mm, from stop 5 to
stop 10.

Proposed drive:

1. A closed-loop **208 mm GT2 belt** (104 teeth, matching the ~208.3 mm loop)
   tracks the `R = 11.5 mm` corners around small flanged idler bearings
   (e.g. 6 mm OD MR63ZZ bearings arranged along each arc, since four single
   23 mm corner pulleys would overlap across the 16 mm Y straights), with one
   slotted tensioner idler.
2. A vertical 36 mm NEMA 14 pancake stepper drives a **20T GT2 pulley**
   (12.7 mm pitch diameter) engaging the inside of the back straight belt run
   (at `x ≈ 91`, `y ≈ 52.1`), with rubber isolation mounts. Firmware disables
   the driver between hops.
3. A small bogie rides a centerline guide channel on two guide pins so it stays
   tangent to the path.
4. The bogie couples to the belt via a **single-point pivot** on a carrier tab
   on the outside/top of the belt (clearing the inner drive pulley and corner
   bearings), with ~0.5 mm of radial play to absorb the ~0.4 mm chord offset on
   the 11.5 mm centerline corners.
5. Two magnets on the bogie sit just under a thin road deck.
6. Two matching magnets in the car lock both position and heading. Add tiny
   PTFE tape pads under the car to prevent stick-slip chatter on the road.
7. Firmware ramps speed up and down, then stops at the workspace mark.

The car has no motor, battery, or wires (and no active headlights). Heading
comes from the two-magnet pair. A single round magnet can drag the car and
leaves the nose free to spin.

At 80–100 mm/s, a hop to the next stop takes a fraction of a second. The
longest hop takes about 1–1.5 s.

Keep the road deck thin, about 0.8–1.0 mm, so the magnets hold cleanly through
the corners without needing excessive downward pull.

## Heading

The two-magnet pair holds heading only while the belt runs forward. If
the belt backs up, the car keeps the same nose and rolls backward.

To keep the nose pointing the way the car is going, circulate one way
around the loop. Take the longer path when that is needed.

Stop 4 sits on the northeast curve. The parked car there needs a turned
heading. The current sketch draws the car as a box aligned with x on the
back road. A later model should rotate the car to the road tangent at
every stop.

## Fit

With a 2 mm shell, the plinth cavity is about 146 × 76 × 36 mm. That can
hold the belt loop, a motor under the court, a small MCU, and a driver.

| Piece | Size that matters | Fit |
| --- | --- | --- |
| Cycle under the road | 82 × 46 mm outer, 15 mm corner radius | 208 mm GT2 belt follows this ring around small flanged corner idler bearings (6 mm OD) + one 20T drive pulley on the back straight |
| Court under the monument | about 68 × 32 mm | Open cavity; 36 mm pancake motor sits centered near `(91, 52.1)` driving the back straight belt |
| Bare 2.0 inch glass | about 51 × 36 × 2.5 mm | Hangs on the front; FPC exits a short edge and folds into the plinth. `layout.toml` frame is 4.0 mm thick |
| Bare 0.96 inch glass | about 13.5 × 24 × 1.6 mm (portrait) | Sits flush in LW (`28 × 26 × 30 mm`), FPC routes straight down through LW into the plinth |
| 36 mm NEMA 14 pancake | about 36 mm diameter, 20 mm body | Fits 40 mm height (~35.5 mm total stack with isolation, 20T pulley, bogie, and road deck) |
| Base PCB (factory PCBA) | custom flat board in the plinth floor/pockets | Holds ESP32-S3, TMC2209, 5 V buck, backlight drivers, FPC/JST sockets, and building-underlight LEDs with zero hand soldering |
| Apron | 16 mm tall | Keep electronics in the 40 mm plinth |

The display already uses the front wall from x 22 to x 77. Put the USB
jack and the external power jack on the back or a short side.

## Corners

The road outer corner radius is 15 mm (centerline radius 11.5 mm). A rigid
12 × 6 mm car on that curve swings its outer corners about 0.69 mm past the
outer road edge—well inside the 2 mm sidewalk (1.31 mm margin). Because the
Y straights between front and back corners are 16 mm long, single 23 mm corner
pulleys would overlap; small flanged idler bearings (6 mm OD) arranged along
each 11.5 mm arc guide the belt cleanly instead.

A quarter turn is about 18 mm of travel. At 80 mm/s the car yaws 90° in about
0.23 s—much gentler than the old 6.5 mm radius. The magnets hold easily if the
deck stays thin (~0.8–1.0 mm), the car rides on low-friction pads, and the
bogie stays close under the street.

## Validation & build workflow

1. **3D fit mockup (`make hardware-fit`):** Render the hollow plinth, 36 mm
   pancake motor, 20T drive pulley, corner idler bearings, 208 mm belt, bogie,
   base PCB envelope, and both bare displays inside `cad/model.py` to verify
   clearances before buying parts.
2. **Browser simulation (Wokwi):** Test ESP32-S3 firmware with virtual ST7789
   displays, stepper control, and addressable LEDs.
3. **Desk prototype (solderless):** Wire pre-soldered dev boards on a
   breadboard with DuPont jumpers and test a 3D-printed corner coupon.
4. **KiCad + factory PCBA:** Lay out the final board in KiCad, run ERC/DRC,
   export 3D `.stl`/`.step` into OpenSCAD for final clearance verification,
   and order factory-assembled boards (e.g. JLCPCB PCBA) so final assembly is
   plug-and-play.

## Checks before acceptance

- Verify the hollow plinth 3D fit mockup (`make hardware-fit`) for motor,
  20T drive pulley, corner idler bearings, 208 mm belt, PCB, and cable paths
- Source a bare 2.0 inch ST7789 panel with a 22–30 pin FPC exposing 8-bit 8080
  parallel, plus a bare 0.96 inch SPI IPS panel for LW
- Choose the dedicated 9–12 V connector (barrel jack vs. USB-C PD) and include
  USB back-power protection
- Print a corner test coupon with the 12 mm car, PTFE pads, magnets, single-
  point pivoted bogie, and corner idler bearings
