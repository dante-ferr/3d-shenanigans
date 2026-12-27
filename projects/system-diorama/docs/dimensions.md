# Dimensions and placement

Status: proposal. The source of truth is [../layout.toml](../layout.toml).
Concept images and later CAD must follow that file.

Printer: Bambu Lab A1 mini, 0.4 mm nozzle. Walls at least 0.8 mm.

## Coordinates

Origin: front-left corner of the plinth.
X grows to the right. Y grows toward the back. Z grows up from the desk.
On the plan, the front is at the bottom, so the top-left of the drawing is the
back-left corner of the object.

## Main sizes

| Part | Size |
| --- | --- |
| Plinth | 150 × 80 × 40 mm |
| Apron | 150 × 20 × 16 mm at y −20–0. The bay under the screen is the screen footprint. 2 mm triangular side walls follow the screen. The right sidewalk stays clear. Land from F4 to the front is 40 mm |
| Apron road | Crosses at y −7–0, then turns to the front at x 79–86. The display touches the sidewalk at x 77. The road ramps from x 125 to x 89, P4's left boundary. Corners use a 10 mm radius |
| Apron houses | A few mixed-size houses sit on the unused apron. Houses beside the road or ramp touch the sidewalk and sit on the land. P6 is omitted and the gap stays. P7 sits on the front of the lower section |
| P1 | 10 × 11 × 22 mm at x 3–13, y −11–0. It touches the plinth wall |
| P2 | 7 × 10 × 8 mm at x 13–20, y −10–0. It touches P1 and the plinth wall |
| P8 | 11 × 7 × 30 mm at x 122.6–133.6, y −16–−9. It starts on the lower section. The top stays at 46.7 mm |
| F4 | Generic house, 10 × 6 × 7 mm at x 133.6–143.6, y −6–0, on the high land |
| Left terrace | x 0–48, rise 6 mm, ramp x 40–48 |
| Curb | sidewalks and building pads 0.7 mm above the road bed |
| Sidewalk | 2 mm around every road, including both exit junctions |
| Display | Landscape 2.0 inch module, about 51 × 36 mm, projecting from the plinth front, frame at x 22, tilted 30°, with a 2 mm frame border and 4.0 mm frame thickness (2.5 mm glass + backlight) |
| Screen active area | 40.80 × 30.60 mm |
| Load west | 31 × 26 × 34 mm at x 1–32, y 52–78 (houses the 27 × 30 mm portrait 0.96" OLED PCB with 2 mm walls) |
| Load east | 16 × 20 × 12 mm at x 32–48, y 55–75, centered on LW |
| Stop 10 | 14 × 12 × 14 mm at x 34–48, y 38–50, 5 mm short of LE. Car mark at x 53.5, y 44 |
| Stop 9 | 12 × 12 × 16 mm at x 65–77, y 25–37. Car mark at x 53.5, y 31 |
| Stop 1 | 14 × 9 × 20 mm at x 58–72, y 67–76, rotated 30° CCW about (65.0, 71.5) |
| B | 13.0 × 7.5 × 12 mm at x 3.7–16.7, y 3.45–10.95, rotated −30° about (10.2, 7.2) |
| Stop 4 | 8 × 16 × 20 mm at x 141–149, y 40–56 |
| W4 | 7 × 8 × 11 mm at x 134–141, y 44–52, between stop 4 and the road |
| Stop 8 | 12 × 13 × 15 mm at x 64–76, y 1–14 |
| E7 | 7 × 12 × 6 mm at x 95–102, y 2–14, hugging the south-east of stop 7 |
| Stop 7 | 17 × 9 × 9 mm at x 78–95, y 5–14 |
| Stop 6 | 9.0 × 8.5 × 11 mm at x 109.5–118.5, y 3.25–11.75, rotated 45° CCW about (114.0, 7.5) |
| Stop 5 | 14 × 14 × 18 mm at x 134–148, y 24–38 |
| S5 | 8 × 10 × 11 mm at x 140–148, y 14–24, touching the south of stop 5 |
| Parking row | 28 × 11 mm at x 4–32, y 27–38 |
| Stop 2 | 16 × 14 × 34 mm at x 84–100, y 64–78 |
| W2 | 9 × 7 × 14 mm at x 75–84, y 66–73, touching stop 2 |
| N9 | 11 × 7 × 11 mm at x 59–70, y 40–47 |
| E9 | 7 × 10 × 10 mm at x 70–77, y 43–53, touching N9 |
| Stop 3 | 16 × 12 × 32 mm at x 109–125, y 64–76 |
| Arch 8 to 9 | 6 × 11 mm at x 67–73, y 14–25 |
| Monument platform | 28 × 18 mm, center x 94, y 39 |
| Columns | Four, radius 1.7 mm, height 14 mm, under one canopy |
| Canopy | Entablature and roof, 4.2 mm above the columns |
| Clock | 10 × 1.6 × 10 mm on the front of the canopy |
| Tower | 8 × 8 × 28 mm at x 109–117, y 45–53 |

The screen faces the long front side from the plinth.
