# Hardware

Status: proposal. Nothing on this page is accepted until it is written into
[../README.md](../README.md) as a decision.

Locked limits that bound the hardware live in [rules.md](rules.md) and
[display.md](display.md): hide the motor, belt, board, and cables in the
plinth; keep motion quiet; use USB for data; allow a dedicated 5 V supply;
drive the accepted 2.0 inch ST7789 panel.

The plinth in `cad/model.py` is still a solid mass. `electronics/` has no
BOM yet.

## Suggested parts

| Role | Suggestion | Why |
| --- | --- | --- |
| MCU | ESP32-S3 module on a small custom board | USB data, and enough GPIO for 8-bit parallel, the motor, a home sensor, and LEDs |
| Main display | Bare 2.0 inch ST7789 glass, about 51 × 36 mm, FPC into the plinth | A breakout with pin headers is too thick for the tilted frame |
| Display bus | 8-bit 8080 parallel | SPI on 240 × 320 often lands at 20–30 fps. Parallel can write a frame in about 10 ms |
| Car motor | NEMA 8 stepper, or a 20 mm pancake | Fits the 40 mm plinth. A NEMA 17 face is 42 mm and does not fit |
| Motor driver | Silent stepper driver, such as TMC2209 in StealthChop | Keeps chopper noise down |
| Home | Hall sensor and a magnet on the belt | The car has no encoder |
| Load | LED or LED bar in the LW lantern | Shows memory or smoothed load |
| Lights | A few dim addressable LEDs, 2020 or 1515 size | Windows, lamps, and optional headlights |
| Power | USB for data. Dedicated 5 V if the measured peak needs it | Backlight, MCU, motor, lantern, clock, and LEDs together can exceed a USB port budget |

A thumb-size board such as the XIAO ESP32-S3 is 21 × 17.8 mm and fits the
box. It exposes too few pins for 8-bit parallel plus the drive and lights.
Choose the MCU after counting those pins.

The optional small load display stays a separate proposal in the README.
If it is accepted, it adds a second SPI panel and a cable down through LW.

## Clock

The canopy clock is 10 × 1.6 × 10 mm. A small quartz clock movement is
about 50 × 16 mm. A tiny watch caliber is about 15 mm across. A real
analog movement does not fit that face.

Until the clock size changes, use a painted analog face and show the time
on the main display.

## Car drive

The car stays on the cycle. All ten workspace stops sit on that loop. The
two exits are city streets. The loop is about 217 mm around. Adjacent
stops are 11–32 mm apart. The longest hop is about 108 mm, from stop 5 to
stop 10.

Proposed drive:

1. A belt or chain runs in a channel under the road, on the same rounded
   rectangle as the car.
2. A small bogie rides that channel and stays tangent to the path.
3. Two magnets on the bogie sit just under a thin road deck.
4. Two matching magnets in the car lock both position and heading.
5. A stepper in the plinth turns a pulley. Rubber mounts isolate the motor.
6. Firmware ramps speed up and down, then stops at the workspace mark.

The car has no motor, battery, or wires. Heading comes from the two-magnet
pair. A single round magnet can drag the car and leaves the nose free to
spin.

At 80–100 mm/s, a hop to the next stop takes a fraction of a second. The
longest hop takes about 1–1.5 s.

Keep the road deck thin, about 1.0–1.6 mm, so the magnets hold through
the corners.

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
| Cycle under the road | 82 × 46 mm outer | Belt follows this ring |
| Court under the monument | about 68 × 32 mm | Room for a vertical motor |
| Bare 2.0 inch glass | about 51 × 36 × 2.5 mm | Hangs on the front. The FPC enters the plinth |
| NEMA 8 stepper | 20 × 20 mm face, 24–28 mm body | Fits height with the shaft up |
| 20 mm pancake | about 36 mm diameter, 20 mm tall | Fits height. Needs court floor space |
| MCU and driver | each about 20–40 mm | Fit in leftover pockets: back-right, under the left terrace, beside the court |
| Apron | 16 mm tall | Keep electronics in the 40 mm plinth |

The display already uses the front wall from x 22 to x 77. Put the USB
jack and the optional 5 V jack on the back or a short side.

## Corners

The road centerline radius is 6.5 mm. A rigid 12 × 6 mm car on that curve
swings its outer corners about 1.2 mm past the outer road edge. The same
radius needs pulleys about 13 mm in diameter.

A quarter turn is about 10 mm of travel. At 80 mm/s the car must yaw 90°
in about 0.13 s. The magnets can do that if the deck stays thin and the
bogie stays close under the street.

Before this drive is accepted, choose one corner rule: grow the corners,
shorten the car, or allow a small overhang onto the 2 mm sidewalk.

## Checks before acceptance

- Hollow the plinth in CAD and place the motor, pulleys, board, and cable
  paths
- Confirm the chosen 2.0 inch module exposes 8-bit parallel
- Count MCU pins against the display, driver, home sensor, lantern, clock,
  and LEDs
- Measure peak current before choosing USB-only power
- Print a corner coupon with the 12 mm car and the proposed magnets
