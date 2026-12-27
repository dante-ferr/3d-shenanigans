"""Printable small mechanical & fragile parts generators.

Exports 6 separate STLs in assembled world coordinates (matching layout.toml):
- pulley_20t.stl      20-tooth GT2 drive pulley for 28BYJ-48 5x3 mm double-flat shaft
- corner_rollers.stl  8x free-spinning 5.0 mm OD flanged rollers for 3.0 mm pins
- bogie.stl           Single-point pivoted tangent sled with 2x 4.2x2.2 mm magnet pockets
- car.stl             12x6x5 mm charming vintage car with 2x 4.2x2.2 mm magnet pockets
- arches.stl          2x ornamented snap-in arch lintels (8-to-9 and 3-to-tower)
"""

from __future__ import annotations

import math

from .common import (
    fmt,
    load_context,
    scad_box,
    scad_cone,
    scad_cyl,
    scad_poly2d,
    scad_polyhedron,
)
from .palette import (
    ARCH_ROOF,
    ARCH_STONE,
    BOGIE_RED,
    CAR_IVORY,
    CAR_TIRES,
    PULLEY_BRASS,
    ROLLER_STEEL,
    scad_color,
)


def _gt2_20t_profile_points(
    teeth: int = 20,
    r_outer: float = 6.11,
    r_root: float = 5.36,
    samples_per_tooth: int = 10,
) -> list[tuple[float, float]]:
    """Generate a smooth 2D polygon for a 20-tooth GT2 pulley (pitch 2.0 mm, pitch R = 6.366 mm)."""
    pts: list[tuple[float, float]] = []
    total = teeth * samples_per_tooth
    for i in range(total):
        theta = 2.0 * math.pi * i / total
        # Phase within one tooth period [0, 1)
        u = (i % samples_per_tooth) / samples_per_tooth
        # Rounded GT2 tooth valley (u in [0.15, 0.85] is tooth crown, smooth cosine blend)
        # Standard GT2 tooth gap is ~45% of pitch with rounded profile
        wave = 0.5 - 0.5 * math.cos(2.0 * math.pi * u)
        # Sharpen slightly toward flat tooth crown and round root valley
        shape = wave ** 0.72
        r = r_root + (r_outer - r_root) * shape
        pts.append((r * math.cos(theta), r * math.sin(theta)))
    return pts


def _generate_pulley_scad() -> str:
    """20T GT2 drive pulley with 6.4 mm belt groove, 45 deg flanges, and 5x3 mm double-flat bore."""
    _L, hw, drive = load_context()
    sx, sy = drive["shaft_x"], drive["shaft_y"]     # (83.0, 50.82)
    z_bot = hw.BELT_Z0 - 1.0                        # 25.5
    groove_h = 6.4                                  # 6.0 mm belt + 0.4 mm axial play
    flange_h = 0.8
    r_flange = 7.40
    r_outer = 6.11
    r_root = 5.36
    # 28BYJ-48 double-flat shaft: 5.0 mm dia x 3.0 mm flats + 0.15 mm tight fit clearance
    bore_r = (5.0 + 0.15) / 2.0                     # 2.575 mm
    flat_w = 3.0 + 0.15                             # 3.15 mm

    gear_pts = _gt2_20t_profile_points(20, r_outer, r_root, samples_per_tooth=10)
    gear_poly = scad_poly2d(gear_pts)

    return f"""// System Diorama - 20T GT2 Drive Pulley (28BYJ-48 5x3 mm double-flat shaft, 0.15 mm clearance)
$fn = 48;

translate([{fmt(sx)}, {fmt(sy)}, {fmt(z_bot)}])
  color([{PULLEY_BRASS[0]:.3f}, {PULLEY_BRASS[1]:.3f}, {PULLEY_BRASS[2]:.3f}])
  difference() {{
    union() {{
      // Bottom flange + 45 deg inner bevel
      cylinder(h={fmt(flange_h + 0.05)}, r={fmt(r_flange)});
      translate([0, 0, {fmt(flange_h)}])
        cylinder(h=0.55, r1={fmt(r_flange)}, r2={fmt(r_root + 0.25)});
      // 20-tooth GT2 toothed barrel (6.4 mm groove, cleanly embedded into flanges)
      translate([0, 0, {fmt(flange_h - 0.30)}])
        linear_extrude(height={fmt(groove_h + 0.60)})
          {gear_poly}
      // Top 45 deg inner bevel + top flange (zero supports!)
      translate([0, 0, {fmt(flange_h + groove_h - 0.55)}])
        cylinder(h=0.55, r1={fmt(r_root + 0.25)}, r2={fmt(r_flange)});
      translate([0, 0, {fmt(flange_h + groove_h - 0.05)}])
        cylinder(h={fmt(flange_h + 0.05)}, r={fmt(r_flange)});
    }}
    // 28BYJ-48 5.0 x 3.0 mm double-flat bore (+0.15 mm clearance)
    translate([0, 0, -0.5])
      intersection() {{
        cylinder(h={fmt(2 * flange_h + groove_h + 1.0)}, r={fmt(bore_r)}, $fn=40);
        translate([-{fmt(flat_w / 2.0)}, -4.0, 0])
          cube([{fmt(flat_w)}, 8.0, {fmt(2 * flange_h + groove_h + 1.0)}]);
      }}
  }}
"""


def _generate_corner_rollers_scad() -> str:
    """8x free-spinning 5.0 mm OD flanged belt rollers (3.70 mm ID for 3.0 mm pins -> 0.35 mm radial clearance)."""
    _L, hw, drive = load_context()
    z_bot = hw.BELT_Z0 - 1.0        # 25.5
    groove_h = 6.4
    flange_h = 0.8
    r_barrel = 2.50                 # 5.0 mm OD
    r_flange = 3.10                 # 0.78 mm clear gap between neighboring corner roller flanges
    bore_r = 1.50 + 0.35            # 1.85 mm radius -> 3.70 mm ID (0.35 mm radial clearance)

    roller_mod = f"""module corner_roller() {{
  difference() {{
    union() {{
      cylinder(h={fmt(flange_h)}, r={fmt(r_flange)});
      translate([0, 0, {fmt(flange_h - 0.01)}])
        cylinder(h=0.45, r1={fmt(r_flange)}, r2={fmt(r_barrel)});
      translate([0, 0, {fmt(flange_h - 0.1)}])
        cylinder(h={fmt(groove_h + 0.2)}, r={fmt(r_barrel)});
      translate([0, 0, {fmt(flange_h + groove_h - 0.44)}])
        cylinder(h=0.45, r1={fmt(r_barrel)}, r2={fmt(r_flange)});
      translate([0, 0, {fmt(flange_h + groove_h)}])
        cylinder(h={fmt(flange_h)}, r={fmt(r_flange)});
    }}
    translate([0, 0, -0.5])
      cylinder(h={fmt(2 * flange_h + groove_h + 1.0)}, r={fmt(bore_r)});
  }}
}}"""

    instances = [
        f"translate([{fmt(gx)}, {fmt(gy)}, {fmt(z_bot)}]) corner_roller();"
        for gx, gy in drive["guides"]
    ]
    return "\n".join([
        "// System Diorama - 8x Free-Spinning Corner Belt Rollers (5.0 mm OD, 3.70 mm ID)",
        "$fn = 36;",
        "",
        roller_mod,
        "",
        f"color([{ROLLER_STEEL[0]:.3f}, {ROLLER_STEEL[1]:.3f}, {ROLLER_STEEL[2]:.3f}]) union() {{",
        *[f"  {inst}" for inst in instances],
        "}",
        "",
    ])


def _generate_bogie_scad() -> str:
    """Single-point pivoted tangent bogie sled with 2x 4.2x2.2 mm N35 magnet pockets & GT2 belt clasp."""
    L, hw, drive = load_context()
    car = L.car
    bx, by = float(car["cx"]), float(car["cy"])     # (90.5, 58.5)
    belt_y = drive["belt_y_b"]                      # 57.186
    z_sled_bot = 34.9
    z_sled_top = 38.5                               # 0.8 mm clearance below z=39.3 road deck
    sled_h = z_sled_top - z_sled_bot                # 3.6 mm
    sled_w = 5.8                                    # 0.8 mm walls around 4.2 mm Ø pockets
    sled_r = sled_w / 2.0                           # 2.9 mm rounded ends (total length 11.8 mm)
    mag_sep = 6.0                                   # 6.0 mm center-to-center (bx - 3, bx + 3)
    mag_r = 2.10                                    # 4.2 mm Ø pocket for 4x2 mm N35 magnet
    mag_depth = 2.20                                # 2.2 mm deep

    # Belt clasp descends to grip the 6.0 mm tall x 1.4 mm thick GT2 belt at y = belt_y, z = 26.5..32.5
    belt_z_mid = hw.BELT_Z0 + hw.BELT_H / 2.0       # 29.5
    clasp_z0 = hw.BELT_Z0 + 0.8                     # 27.3
    clasp_h = z_sled_bot - clasp_z0 + 0.4

    return f"""// System Diorama - Single-Point Pivoted Tangent Bogie (2x 4.2x2.2 mm pockets for 4x2 mm N35 magnets)
$fn = 36;

color([{BOGIE_RED[0]:.3f}, {BOGIE_RED[1]:.3f}, {BOGIE_RED[2]:.3f}])
difference() {{
  union() {{
    // Rounded magnet-carrier sled centered under road centerline (y = {fmt(by)}, z = {fmt(z_sled_bot)}..{fmt(z_sled_top)})
    hull() {{
      {scad_cyl(bx - mag_sep / 2.0, by, z_sled_bot, sled_r, sled_h, fn=32)}
      {scad_cyl(bx + mag_sep / 2.0, by, z_sled_bot, sled_r, sled_h, fn=32)}
    }}
    // Single-point pivot neck bridging horizontally from road centerline (y={fmt(by)}) to belt line (y={fmt(belt_y)})
    hull() {{
      {scad_cyl(bx, by, z_sled_bot, 2.1, 2.2, fn=24)}
      {scad_cyl(bx, belt_y, z_sled_bot - 0.8, 2.1, 2.8, fn=24)}
    }}
    // Vertical U-shaped belt-clasp fork gripping the 200 mm GT2 belt at y = {fmt(belt_y)}
    translate([{fmt(bx - 2.3)}, {fmt(belt_y - 1.85)}, {fmt(clasp_z0)}])
      cube([4.6, 3.7, {fmt(clasp_h)}]);
  }}
  union() {{
    // Two 4.2 x 2.2 mm top magnet pockets (6.0 mm center-to-center, alternating N/S polarity)
    {scad_cyl(bx - mag_sep / 2.0, by, z_sled_top - mag_depth, mag_r, mag_depth + 0.5, fn=36)}
    {scad_cyl(bx + mag_sep / 2.0, by, z_sled_top - mag_depth, mag_r, mag_depth + 0.5, fn=36)}
    // Small 1.3 mm underside knockout holes (helpful if magnet polarity needs flipping)
    {scad_cyl(bx - mag_sep / 2.0, by, z_sled_bot - 0.5, 0.65, 2.0, fn=16)}
    {scad_cyl(bx + mag_sep / 2.0, by, z_sled_bot - 0.5, 0.65, 2.0, fn=16)}
    // Belt clasp slot (1.50 mm wide for 1.40 mm GT2 belt, with 0.35 mm tooth grip ribs kept via 2 grooves)
    translate([{fmt(bx - 2.8)}, {fmt(belt_y - 0.78)}, {fmt(clasp_z0 - 0.5)}])
      cube([5.6, 1.56, {fmt(hw.BELT_H + 0.5)}]);
  }}
}}
"""


def _generate_car_scad() -> str:
    """Charming 12 x 6 x 5 mm vintage European miniature car with 2x 4.2x2.2 mm underside magnet pockets."""
    L, _hw, _drive = load_context()
    car = L.car
    bx, by = float(car["cx"]), float(car["cy"])     # (90.5, 58.5)
    z0 = float(L.plinth["h"]) + L.road_h            # 40.3 (exact road top surface!)
    # Local car coordinates: X in [-6, +6] (nose at -6, tail at +6), Y in [-3, +3], Z in [0, 5.0]
    mag_sep = 6.0
    mag_r = 2.10                                    # 4.2 mm Ø pocket for 4x2 mm N35 magnets
    mag_depth = 2.25                                # 2.25 mm deep from underside

    # 2D side silhouette (X, Z) extruded across main body width (5.4 mm)
    # Charming rounded vintage European coupe/sedan (hood -X, cabin center, sloped fastback +X)
    body_profile = [
        (-5.7, 0.55),
        (-5.7, 1.95),
        (-5.2, 2.45),
        (-2.5, 2.65),
        (-1.6, 4.55),
        (-0.8, 4.95),
        (1.6, 4.95),
        (2.8, 4.45),
        (4.2, 2.55),
        (5.4, 2.25),
        (5.7, 1.70),
        (5.7, 0.55),
    ]
    body_poly = scad_poly2d(body_profile)

    # Lower body chassis width 5.4 mm; greenhouse cabin narrows gently to 4.4 mm via 2-step silhouette
    lower_profile = [
        (-5.75, 0.45),
        (-5.75, 2.05),
        (-5.15, 2.55),
        (-2.40, 2.75),
        (4.15, 2.65),
        (5.45, 2.30),
        (5.75, 1.70),
        (5.75, 0.45),
    ]
    lower_poly = scad_poly2d(lower_profile)

    return f"""// System Diorama - Charming 12 x 6 x 5 mm Vintage Car (2x 4.2x2.2 mm bottom pockets for 4x2 mm N35 magnets)
$fn = 32;

translate([{fmt(bx)}, {fmt(by)}, {fmt(z0)}])
  difference() {{
    color([{CAR_IVORY[0]:.3f}, {CAR_IVORY[1]:.3f}, {CAR_IVORY[2]:.3f}]) union() {{
      // Sculpted lower body (5.5 mm wide, rounded vintage hood & trunk)
      translate([0, 2.75, 0])
        rotate([90, 0, 0])
          linear_extrude(height=5.50)
            {lower_poly}
      // Slightly narrower tapered vintage greenhouse cabin (4.5 mm wide, total height 5.0 mm!)
      translate([0, 2.25, 0])
        rotate([90, 0, 0])
          linear_extrude(height=4.50)
            {body_poly}
      // Flat gliding under-belly pad (z = 0..0.65) so wheels & body print flat with zero supports
      translate([-5.5, -2.65, 0])
        cube([11.0, 5.30, 0.70]);
      // Sculpted front & rear fender arches (bringing outer width to exact 6.0 mm!)
      for (wx = [-3.35, 3.35]) {{
        for (wy = [-2.55, 2.55]) {{
          // Chunky fender flare
          translate([wx, wy, 1.35])
            rotate([90, 0, 0])
              cylinder(h=0.90, r=1.45, center=true, $fn=24);
          // Wheel tire (flat-trimmed at z=0 in cuts below)
          color([{CAR_TIRES[0]:.3f}, {CAR_TIRES[1]:.3f}, {CAR_TIRES[2]:.3f}])
          translate([wx, wy * 1.04, 1.05])
            rotate([90, 0, 0])
              cylinder(h=0.75, r=1.08, center=true, $fn=24);
        }}
      }}
      // Classic chrome-style front & rear bumpers (bringing total length to exact 12.0 mm!)
      color([0.62, 0.64, 0.68]) {{
        translate([-6.0, -2.55, 0.65]) cube([0.60, 5.10, 0.65]);
        translate([5.40, -2.55, 0.65]) cube([0.60, 5.10, 0.65]);
      }}
      // Charming round vintage headlights on front fenders (-X nose)
      color([0.92, 0.85, 0.52])
      for (hy = [-1.75, 1.75]) {{
        translate([-5.70, hy, 1.90])
          rotate([0, 90, 0])
            cylinder(h=0.65, r=0.52, center=true, $fn=18);
      }}
      // Subtle vintage radiator grille boss on front nose
      color([0.45, 0.47, 0.50])
      translate([-5.88, -0.85, 1.25]) cube([0.45, 1.70, 0.95]);
    }}
    color([0.22, 0.25, 0.30]) union() {{
      // Two 4.2 x 2.25 mm underside magnet pockets (6.0 mm center-to-center for 4x2 mm N35 magnets!)
      translate([-{fmt(mag_sep / 2.0)}, 0, -0.1])
        cylinder(h={fmt(mag_depth + 0.1)}, r={fmt(mag_r)}, $fn=36);
      translate([{fmt(mag_sep / 2.0)}, 0, -0.1])
        cylinder(h={fmt(mag_depth + 0.1)}, r={fmt(mag_r)}, $fn=36);
      // Recessed side cabin windows (0.45 mm deep -> crisp paintable window recesses!)
      for (wy = [-2.35, 1.85]) {{
        translate([-1.35, wy, 2.95]) cube([1.45, 0.55, 1.40]);
        translate([0.45, wy, 2.95]) cube([1.45, 0.55, 1.40]);
      }}
      // Recessed sloped front windshield & rear window (0.45 mm deep -> crisp paintable panes!)
      translate([-2.10, 0, 3.60])
        rotate([0, 26, 0])
          cube([0.90, 3.40, 1.45], center=true);
      translate([3.45, 0, 3.55])
        rotate([0, -37, 0])
          cube([0.90, 3.40, 1.50], center=true);
      // Clean flat bottom trim at z = 0 (wheels & belly glide silky-smooth on the road deck!)
      translate([-8.0, -5.0, -3.0]) cube([16.0, 10.0, 3.0]);
    }}
  }}
"""


def _generate_arches_scad() -> str:
    """Two ornamented snap-in arch lintels (8-to-9 and 3-to-tower) with 0.25 mm clearance tenons."""
    L, _hw, _drive = load_context()
    z0 = float(L.plinth["h"]) + L.curb   # 40.7

    # 1) Arch 8-to-9: x=67..73 (w=6), y=14..25 (d=11), z_clear=48.7, z_top=52.7 (h_span=4.0)
    #    Socket pockets in city_lid: x=67.75..72.25 (4.50), z=49.35..52.05 (2.70), 1.4 mm deep
    #    Tenons: 4.00 x 2.20 x 1.20 mm (0.25 mm clearance all around!)
    a1_x, a1_y, a1_w, a1_d = 67.0, 14.0, 6.0, 11.0
    a1_zb, a1_zt = z0 + 8.0, z0 + 12.0   # 48.7..52.7
    a1_cy = a1_y + a1_d / 2.0            # 19.5

    arch1 = f"""// Arch 8-to-9 (classic dressed stone bridge lintel)
difference() {{
  union() {{
    // Main lintel body (inset 0.25 mm on E/W so cornice & keystone pop!)
    {scad_box(a1_x + 0.25, a1_y, a1_zb - 0.8, a1_w - 0.50, a1_d, (a1_zt - a1_zb) + 0.4)}
    // Top projecting cornice & parapet cap (full 6.0 mm width, strictly <= z_top=52.7)
    {scad_box(a1_x, a1_y, a1_zt - 0.85, a1_w, a1_d, 0.85)}
    // Center keystone ornament on both E and W faces
    {scad_box(a1_x, a1_cy - 1.1, a1_zb + 0.3, a1_w, 2.2, 2.4)}
    // Snap-in end tenons (4.0 x 2.2 x 1.2 mm, 0.25 mm clearance)
    {scad_box(a1_x + 1.0, a1_y - 1.2, a1_zb + 0.90, 4.0, 1.4, 2.20)}
    {scad_box(a1_x + 1.0, a1_y + a1_d - 0.2, a1_zb + 0.90, 4.0, 1.4, 2.20)}
  }}
  union() {{
    // Graceful segmental arch soffit (clears full 7 mm road + 2 mm sidewalks at >= 48.7 mm!)
    translate([{fmt(a1_x - 1.0)}, {fmt(a1_cy)}, {fmt(a1_zb - 9.2)}])
      rotate([0, 90, 0])
        cylinder(h={fmt(a1_w + 2.0)}, r=9.75, $fn=48);
    // Crisp recessed decorative side panels on E & W faces (0.50 mm deep)
    for (py = [{fmt(a1_y + 1.2)}, {fmt(a1_cy + 1.7)}]) {{
      {scad_box(a1_x - 0.2, 0.0, a1_zb + 1.0, 0.85, 2.6, 1.6).replace('0.0', 'py')}
      {scad_box(a1_x + a1_w - 0.65, 0.0, a1_zb + 1.0, 0.85, 2.6, 1.6).replace('0.0', 'py')}
    }}
  }}
}}"""

    # 2) Arch 3-to-tower: x=110..116 (w=6), y=53..64 (d=11), z_clear=48.7, z_top=56.7 (h_span=8.0)
    #    Socket pockets in city_lid: x=110.75..115.25 (4.50), z=50.20..55.20 (5.00), 1.4 mm deep
    #    Tenons: 4.00 x 4.50 x 1.20 mm (0.25 mm clearance all around!)
    a2_x, a2_y, a2_w, a2_d = 110.0, 53.0, 6.0, 11.0
    a2_zb, a2_zt = z0 + 8.0, z0 + 16.0   # 48.7..56.7
    a2_cy = a2_y + a2_d / 2.0            # 58.5
    # Shallow pitched skybridge roof cap (z = 55.2..56.7, ridge along Y!)
    r_verts = [
        [a2_x, a2_y, a2_zt - 1.5],
        [a2_x + a2_w, a2_y, a2_zt - 1.5],
        [a2_x + a2_w, a2_y + a2_d, a2_zt - 1.5],
        [a2_x, a2_y + a2_d, a2_zt - 1.5],
        [a2_x + a2_w / 2.0, a2_y, a2_zt],
        [a2_x + a2_w / 2.0, a2_y + a2_d, a2_zt],
    ]
    r_faces = [[0, 3, 2, 1], [0, 4, 5, 3], [1, 2, 5, 4], [0, 1, 4], [2, 3, 5]]
    sky_roof = scad_color(ARCH_ROOF, scad_polyhedron(r_verts, r_faces))

    arch2 = f"""// Arch 3-to-tower (ornate 2-story European skybridge with recessed arched windows)
difference() {{
  union() {{
    // Main skybridge gallery body (inset 0.30 mm on E/W)
    {scad_box(a2_x + 0.30, a2_y, a2_zb - 1.0, a2_w - 0.60, a2_d, (a2_zt - 1.4) - (a2_zb - 1.0))}
    // Mid string course & upper eave cornice
    {scad_box(a2_x, a2_y, a2_zb + 2.3, a2_w, a2_d, 0.60)}
    {scad_box(a2_x, a2_y, a2_zt - 2.0, a2_w, a2_d, 0.60)}
    // Center keystone under string course
    {scad_box(a2_x, a2_cy - 1.0, a2_zb + 0.3, a2_w, 2.0, 2.1)}
    // Shallow pitched skybridge roof staying inside z_top=56.7
    {sky_roof}
    // Snap-in end tenons (4.0 x 4.5 x 1.2 mm, 0.25 mm clearance)
    {scad_box(a2_x + 1.0, a2_y - 1.2, a2_zb + 1.75, 4.0, 1.4, 4.50)}
    {scad_box(a2_x + 1.0, a2_y + a2_d - 0.2, a2_zb + 1.75, 4.0, 1.4, 4.50)}
  }}
  union() {{
    // Graceful segmental arch soffit (clears road & sidewalks at >= 48.7 mm!)
    translate([{fmt(a2_x - 1.0)}, {fmt(a2_cy)}, {fmt(a2_zb - 9.0)}])
      rotate([0, 90, 0])
        cylinder(h={fmt(a2_w + 2.0)}, r=9.55, $fn=48);
    // 2 recessed arched gallery windows on each side (W & E faces, 0.70 mm deep)
    for (wy = [{fmt(a2_y + 3.1)}, {fmt(a2_y + a2_d - 3.1)}]) {{
      for (wx = [{fmt(a2_x - 0.1)}, {fmt(a2_x + a2_w - 0.90)}]) {{
        translate([wx, wy, {fmt(a2_zb + 3.2)}])
          rotate([90, 0, 90])
            linear_extrude(height=1.0)
              union() {{
                translate([-0.85, 0]) square([1.70, 1.35]);
                translate([0, 1.35]) circle(r=0.85, $fn=16);
              }}
      }}
    }}
  }}
}}"""

    return "\n".join([
        "// System Diorama - 2x Ornamented Snap-In Arch Lintels (0.25 mm tenon clearance)",
        "$fn = 36;",
        "",
        f"color([{ARCH_STONE[0]:.3f}, {ARCH_STONE[1]:.3f}, {ARCH_STONE[2]:.3f}]) union() {{",
        arch1,
        "",
        arch2,
        "}",
        "",
    ])


def generate_mechanical_scad(name: str) -> str:
    generators = {
        "pulley_20t": _generate_pulley_scad,
        "corner_rollers": _generate_corner_rollers_scad,
        "bogie": _generate_bogie_scad,
        "car": _generate_car_scad,
        "arches": _generate_arches_scad,
    }
    if name not in generators:
        raise ValueError(f"Unknown mechanical part: {name}")
    return generators[name]()
