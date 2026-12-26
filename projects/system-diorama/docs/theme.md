# Theme

Status: proposal.

The diorama uses an ornate modern city language for a compact medium-size
city. The finish uses a darker palette and simple textures that a person can
hand-paint.

## Form

- Large masses first: buildings, roads, sidewalks, arches, and the monument
- The sketch 3D model is the authority for position, size, and shape
- The artist places roofs, windows, doors, and other fine detail on those
  masses. Detail does not change height, shape, or location
- Contemporary dressed buildings: dark stone or painted masonry, window
  rhythm, cornices, and readable roofs
- Thinner buildings may take a shaped roof. Wider blocks may stay flatter
- Four columns carrying one simple canopy
- A small clock on the front of that canopy
- No tiny roman temples on small buildings
- No filigree. Detail must print on a 0.4 mm nozzle and remain paintable by
  hand

## Color

The artist chooses the finished colors. Prefer a darker palette in large
paint fields: two or three wall colors, one or two roof colors, one lighter
trim band, dark window recesses, one pavement color, and one road color.
The sketch model uses identification colors so the artist can tell the
ground, sidewalks, parking lot, arches, lamps, buildings, tower, and
monument apart. Those colors are labels, not the sculpture palette. The
tower and arches are finished as buildings, not as teal or yellow masses.

## Painted road markings

Proposal (paint reference shown in [plan.svg](concepts/current/drawings/plan.svg)):

Paint these lines flat in muted warm off-white/cream (for example ivory or
light warm gray) over the dark road color so they stay readable at desk
scale without overpowering the architecture.

- **Dashed cycle centerline**: A single continuous dashed line following the
  cycle centerline (1.75 mm dashes, 1.25 mm gaps, ~0.15 mm stroke weight),
  including smooth dashed curves through **both junctions** (left exit and
  front-right exit) so the closed loop reads continuously.
- **Monument crosswalk**: A 5-bar zebra crosswalk on the front straight
  segment directly in front of the clock monument (`cx = 94`), bars ~5.2 mm
  long across the 7 mm road, ~0.65 mm wide with ~0.65 mm gaps.
- **Exit stop / yield bars**: Solid transverse bars (~0.3–0.4 mm thick,
  inset ~0.9 mm from each curb) just before each exit joins the cycle:
  - Left exit at `x = 49` (between the terrace ramp end and the cycle edge).
  - Front-right exit at `y = 8` (where the straight exit flares into the
    bottom-to-left fillet).
- **Optional extras when painting**:
  - Subtle curb highlights along the sidewalk edges (dry-brush lighter gray).
  - Parking stall stripes in the lot west of stop 10 (already marked in
    `plan.svg`).
  - Optional second crosswalk aligned with the left exit ramp or the apron
    footbridge/road bend if it stays uncluttered.

## Live parts

Keep the display, load lantern, clock, car, and lamps readable. The load
mass shows a real meter light. Subtle cyber marks, if any, stay in the
lighting. The object should still read as a small city fragment.
