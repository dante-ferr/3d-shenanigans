# CAD

`layout.toml` holds placement. `model.py` is the only 3D source. It builds a
massing sketch: position and size of the large parts only. The colors are
identification labels for the artist, not the sculpture palette. Each arch is
one straight lintel. The sidewalks stay clear.

`display_pose()` and `monument_pose()` turn the layout sizes into the tilted
plinth screen and the canopy clock. The plan and front drawings call those
same functions.

Cycle sidewalks and exit sidewalks are built first. A junction fill then
closes both exit corners. The fill adds sidewalk within 2 mm of a road and
never on a road. The fill boxes follow the exit rectangles in `layout.toml`.

Photographs and the live viewer both call `model.py`. Do not keep a second
hand-edited 3D file. After a sidewalk or layout change, rebuild the
photographs and check both junctions.
