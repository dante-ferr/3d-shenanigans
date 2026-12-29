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
    // 28BYJ-48 5.0 x 3.0 mm double-flat bore (+0.15 mm clearance) + bottom 2.1 mm round counterbore for lower round shank!
    translate([0, 0, -0.5])
      cylinder(h=2.6, r={fmt(bore_r + 0.025)}, $fn=40);
    translate([0, 0, 1.9])
      intersection() {{
        cylinder(h={fmt(2 * flange_h + groove_h - 1.4)}, r={fmt(bore_r)}, $fn=40);
        translate([-{fmt(flat_w / 2.0)}, -4.0, 0])
          cube([{fmt(flat_w)}, 8.0, {fmt(2 * flange_h + groove_h - 1.4)}]);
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
    mag_depth = 2.05                                # 2.05 mm deep -> magnet sits flush at z=38.5 for max coupling!

    # Outer-only belt backing saddle: stays strictly OUTSIDE belt (y >= 57.88) and clears pulley flange (y <= 58.22 at z=32.7..33.5)
    # by a generous 0.55 mm radial margin and clears all 8 corner roller flanges across the entire 360-deg loop!
    clasp_z0 = hw.BELT_Z0 + 0.8                     # 27.3 (1.0 mm ABOVE bottom pulley flange z=25.5..26.3!)
    clasp_z1 = hw.BELT_Z0 + hw.BELT_H - 0.3         # 32.2 (0.5 mm BELOW top pulley/roller flanges z=32.7..33.5!)
    arm_y0 = belt_y + 1.58                          # 58.77 (0.55 mm radial clearance to pulley top flange y_max=58.22!)
    arm_t = 1.45                                    # 1.45 mm sturdy outer arm (y=58.77..60.22)
    pad_y0 = belt_y + 0.72                          # 57.91 (contacts smooth outer rubber back of 1.4 mm GT2 belt!)

    return f"""// System Diorama - Single-Point Pivoted Tangent Bogie (Outer-Only Belt Saddle, Zero Pulley/Roller Collision)
$fn = 36;

color([{BOGIE_RED[0]:.3f}, {BOGIE_RED[1]:.3f}, {BOGIE_RED[2]:.3f}])
difference() {{
  union() {{
    // Rounded magnet-carrier sled centered under road centerline (y = {fmt(by)}, z = {fmt(z_sled_bot)}..{fmt(z_sled_top)})
    hull() {{
      {scad_cyl(bx - mag_sep / 2.0, by, z_sled_bot, sled_r, sled_h, fn=32)}
      {scad_cyl(bx + mag_sep / 2.0, by, z_sled_bot, sled_r, sled_h, fn=32)}
    }}
    // Outer-only vertical arm descending strictly outside pulley/roller flanges (y = {fmt(arm_y0)}..{fmt(arm_y0 + arm_t)})
    translate([{fmt(bx - 2.3)}, {fmt(arm_y0)}, {fmt(clasp_z0)}])
      cube([4.6, {fmt(arm_t)}, {fmt(z_sled_bot - clasp_z0 + 0.8)}]);
    // Flat belt-backing saddle pad contacting smooth outer face of belt ONLY inside groove height (z = {fmt(clasp_z0)}..{fmt(clasp_z1)})
    translate([{fmt(bx - 2.3)}, {fmt(pad_y0)}, {fmt(clasp_z0)}])
      cube([4.6, {fmt(arm_y0 - pad_y0 + 0.3)}, {fmt(clasp_z1 - clasp_z0)}]);
  }}
  union() {{
    // Two 4.2 x 2.05 mm flush top magnet pockets (6.0 mm center-to-center, alternating N/S polarity)
    {scad_cyl(bx - mag_sep / 2.0, by, z_sled_top - mag_depth, mag_r, mag_depth + 0.5, fn=36)}
    {scad_cyl(bx + mag_sep / 2.0, by, z_sled_top - mag_depth, mag_r, mag_depth + 0.5, fn=36)}
    // Small 1.3 mm underside knockout holes (helpful if magnet polarity needs flipping)
    {scad_cyl(bx - mag_sep / 2.0, by, z_sled_bot - 0.5, 0.65, 2.0, fn=16)}
    {scad_cyl(bx + mag_sep / 2.0, by, z_sled_bot - 0.5, 0.65, 2.0, fn=16)}
    // Horizontal thread/tie slot through outer arm for optional mechanical stitch to belt backing
    translate([{fmt(bx - 3.0)}, {fmt(arm_y0 + 0.35)}, {fmt((clasp_z0 + clasp_z1) / 2.0 - 0.6)}])
      cube([6.0, 0.75, 1.2]);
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
    mag_depth = 2.05                                # 2.05 mm flush underside pocket for max magnetic coupling!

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


# Single source of truth for LED wire-routing rails & group-LED diffuser supports
# (consumed by BOTH _generate_led_harness_scad() AND led_wiring_topology() for the Hardware graph!)
# Rails sit at z=32.5..35.7 (below all 24 underside 5050 LED strips at z>=36.2 AND overlapping all 6 plinth ledges!)
# Outer edges stay at 4.6 / 145.4 / 75.4 (clear of deck snap skirt); inner channel widened to 5.0 mm (>= 6.2 mm clear of bogie!).
HARNESS_RAIL_W = 7.0
HARNESS_RAILS: list[dict] = [
    {"id": "west", "label": "West Rail", "axis": "y", "x": 4.6, "y": 4.6, "w": HARNESS_RAIL_W, "d": 70.8},
    {"id": "south", "label": "South Rail", "axis": "x", "x": 4.6, "y": 4.6, "w": 140.8, "d": HARNESS_RAIL_W},
    {"id": "east", "label": "East Rail", "axis": "y", "x": 138.4, "y": 4.6, "w": HARNESS_RAIL_W, "d": 70.8},
    {"id": "north-w", "label": "North-W Rail", "axis": "x", "x": 4.6, "y": 68.4, "w": 47.4, "d": HARNESS_RAIL_W},
    {"id": "north-e", "label": "North-E Rail", "axis": "x", "x": 77.5, "y": 68.4, "w": 67.9, "d": HARNESS_RAIL_W},
]

# Clean 5.5 mm side exit notches in the INNER 1.0 mm rail walls (cut down to the z=33.5 floor,
# keeping the outer rail wall and floor 100% solid so the perimeter frame stays stiff!).
HARNESS_RAIL_NOTCHES: list[dict] = [
    {"id": "esp32-north", "rail": "north-w", "center": 27.5, "width": 5.5, "label": "ESP32 drop-in (North-W)"},
    {"id": "esp32-west", "rail": "west", "center": 53.0, "width": 5.5, "label": "ESP32 drop-in (West)"},
    {"id": "courtyard-underpass", "rail": "west", "center": 44.0, "width": 5.5, "label": "#17->#18 courtyard underpass"},
    {"id": "apron-w-west", "rail": "west", "center": 15.8, "width": 5.5, "label": "APRON_W return entry (West)"},
    {"id": "apron-w-south", "rail": "south", "center": 15.8, "width": 5.5, "label": "APRON_W tunnel drop (South)"},
    {"id": "apron-e-south", "rail": "south", "center": 101.0, "width": 5.5, "label": "APRON_E1/E2 tunnel drop (South)"},
]

# All 6 group-LED diffuser shelves/cradles sized >= 17.2 x 10.4 mm clear interior (fits real 16.7 x 10.0 mm cut WS2812B strip!)
# Indices match the 1-pass spatial 22-LED LED_CHAIN_BY_BID order (0..21).
HARNESS_SUPPORTS: list[dict] = [
    {"idx": 3, "id": "sup-b1w2", "label": "LED #3 Shelf (Stop 2 + W2)", "kind": "tray", "cx": 87.3, "cy": 69.0, "w": 19.2, "d": 12.6, "along_x": True},
    {"idx": 8, "id": "sup-s5rf", "label": "LED #8 Shelf (S5 + RF)", "kind": "tray", "cx": 139.2, "cy": 19.3, "w": 12.6, "d": 19.2, "along_x": False},
    {"idx": 18, "id": "sup-n9e9", "label": "LED #18 Pedestal (N9 + E9)", "kind": "pedestal", "cx": 66.7, "cy": 40.2, "w": 13.6, "d": 19.2, "along_x": False, "col_x": 70.0, "col_y": 44.0, "col_w": 3.5, "col_d": 4.0},
    {"idx": 16, "id": "sup-apron-w", "label": "LED #16 Cradle (A1: P1-P3)", "kind": "cradle", "cx": 11.0, "cy": -10.5, "w": 17.4, "d": 12.4, "along_x": True},
    {"idx": 11, "id": "sup-apron-e1", "label": "LED #11 Cradle (A2/A5: P4+P5)", "kind": "cradle", "cx": 99.0, "cy": -11.0, "w": 18.0, "d": 12.6, "along_x": True},
    {"idx": 10, "id": "sup-apron-e2", "label": "LED #10 Cradle (A3: P7+P8)", "kind": "cradle", "cx": 121.5, "cy": -11.0, "w": 18.0, "d": 12.6, "along_x": True},
]

# Exact match to plinth.py's 6 inner wall ledges (wall=2.0, proj=6.5 -> x=2.0..8.5, x=141.5..148.0, y=71.5..78.0)
HARNESS_LEDGES: list[dict] = [
    {"x": 2.0, "y": 14.0, "w": 6.5, "d": 8.0},
    {"x": 2.0, "y": 54.0, "w": 6.5, "d": 8.0},
    {"x": 141.5, "y": 14.0, "w": 6.5, "d": 8.0},
    {"x": 141.5, "y": 54.0, "w": 6.5, "d": 8.0},
    {"x": 32.0, "y": 71.5, "w": 8.0, "d": 6.5},
    {"x": 104.0, "y": 71.5, "w": 8.0, "d": 6.5},
]


def led_wiring_topology() -> dict:
    """Return live 2D WS2812B chain topology, exact LED coordinates, rails, supports & buildings."""
    from .city import ASSEMBLY_CODES, DECK_STRIP_PLACEMENTS, LED_CHAIN_BY_BID, _city_building_specs, _led_collar_spec, rotate_xy

    L, hw, _drive = load_context()
    specs = _city_building_specs(L)
    support_by_idx = {s["idx"]: s for s in HARNESS_SUPPORTS}

    leds: list[dict] = []
    # LW LED #0 (left terrace underside pocket)
    lw_lx, lw_ly, _lw_lz, _lw_ax = DECK_STRIP_PLACEMENTS["LW"]
    leds.append({
        "idx": LED_CHAIN_BY_BID["LW"][0],
        "bid": "LW",
        "fwName": "LW",
        "code": "LW",
        "x": round(float(lw_lx), 2),
        "y": round(float(lw_ly), 2),
        "mount": "deck",
        "zone": "terrace",
    })
    # Monument LED #20 (courtyard)
    m = L.monument
    leds.append({
        "idx": LED_CHAIN_BY_BID["MON"][0],
        "bid": "MON",
        "fwName": "MON",
        "code": "M",
        "x": round(float(m["cx"]), 2),
        "y": round(float(m["cy"]), 2),
        "mount": "deck",
        "zone": "courtyard",
    })

    for b in specs:
        if b.bid not in LED_CHAIN_BY_BID:
            continue
        led = _led_collar_spec(b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot, rot_deg=b.rot_deg)
        if not led:
            continue
        idx, fw_name = LED_CHAIN_BY_BID[b.bid]
        sup = support_by_idx.get(idx)
        if sup:
            lx, ly = float(sup["cx"]), float(sup["cy"])
        else:
            lx, ly = rotate_xy(float(led["lx"]), float(led["ly"]), b.x + b.w / 2.0, b.y + b.d / 2.0, b.rot_deg)
        zone = "apron" if b.z_base < 25.0 else ("terrace" if b.z_base > 44.0 else ("courtyard" if b.bid in ("T", "N9") else "main"))
        leds.append({
            "idx": idx,
            "bid": b.bid,
            "fwName": fw_name,
            "code": ASSEMBLY_CODES.get(b.bid, fw_name),
            "x": round(lx, 2),
            "y": round(ly, 2),
            "mount": sup["kind"] if sup else "deck",
            "zone": zone,
        })

    leds.sort(key=lambda item: item["idx"])

    buildings = [
        {"bid": "MON", "code": "M", "x": round(float(m["cx"]) - float(m["platform_w"]) / 2, 2), "y": round(float(m["cy"]) - float(m["platform_d"]) / 2, 2), "w": round(float(m["platform_w"]), 2), "d": round(float(m["platform_d"]), 2)},
        {"bid": "LW", "code": "LW", "x": round(float(L.load_west["x"]), 2), "y": round(float(L.load_west["y"]), 2), "w": round(float(L.load_west["w"]), 2), "d": round(float(L.load_west["d"]), 2)},
    ]
    for b in specs:
        buildings.append({
            "bid": b.bid,
            "code": ASSEMBLY_CODES.get(b.bid, ""),
            "x": round(b.x, 2),
            "y": round(b.y, 2),
            "w": round(b.w, 2),
            "d": round(b.d, 2),
            "rot_deg": round(b.rot_deg, 2),
        })

    # Route realistic physical wire paths along the open-top perimeter rails (never cutting across the bogie!)
    # Perimeter rail centerlines derived directly from HARNESS_RAILS:
    #   W: x=9.2, S: y=9.2, E: x=140.8, N: y=70.8
    r_w = HARNESS_RAILS[0]["x"] + HARNESS_RAIL_W / 2.0
    r_s = HARNESS_RAILS[1]["y"] + HARNESS_RAIL_W / 2.0
    r_e = HARNESS_RAILS[2]["x"] + HARNESS_RAIL_W / 2.0
    r_n = HARNESS_RAILS[3]["y"] + HARNESS_RAIL_W / 2.0

    # Perimeter loop vertices in clockwise order (NW -> NE -> SE -> SW)
    loop_pts = [(r_w, r_n), (r_e, r_n), (r_e, r_s), (r_w, r_s)]

    def _project_to_perimeter(x: float, y: float) -> tuple[int, float, float, float]:
        """Return (edge_idx, px, py, perimeter_t) projecting (x,y) onto nearest perimeter rail edge."""
        candidates = [
            (0, min(max(x, r_w), r_e), r_n),  # North edge (0): W -> E
            (1, r_e, min(max(y, r_s), r_n)),  # East edge  (1): N -> S
            (2, min(max(x, r_w), r_e), r_s),  # South edge (2): E -> W
            (3, r_w, min(max(y, r_s), r_n)),  # West edge  (3): S -> N
        ]
        best = min(candidates, key=lambda c: (c[1] - x) ** 2 + (c[2] - y) ** 2)
        e_idx, px, py = best
        # Parameterize clockwise distance along loop [0 .. P)
        w_len = r_e - r_w
        h_len = r_n - r_s
        if e_idx == 0:
            t = px - r_w
        elif e_idx == 1:
            t = w_len + (r_n - py)
        elif e_idx == 2:
            t = w_len + h_len + (r_e - px)
        else:
            t = 2 * w_len + h_len + (py - r_s)
        return e_idx, round(px, 2), round(py, 2), t

    def _perimeter_path(ax: float, ay: float, bx: float, by: float) -> list[list[float]]:
        """Shortest path from A to B riding along the open-top perimeter wire rails."""
        ea, pax, pay, ta = _project_to_perimeter(ax, ay)
        eb, pbx, pby, tb = _project_to_perimeter(bx, by)
        w_len, h_len = r_e - r_w, r_n - r_s
        perim = 2.0 * (w_len + h_len)
        cw_dist = (tb - ta) % perim
        ccw_dist = (ta - tb) % perim
        go_cw = cw_dist <= ccw_dist

        pts: list[list[float]] = [[round(ax, 2), round(ay, 2)], [pax, pay]]
        cur = ea
        if go_cw:
            while cur != eb:
                nxt_corner = loop_pts[(cur + 1) % 4]
                pts.append([round(nxt_corner[0], 2), round(nxt_corner[1], 2)])
                cur = (cur + 1) % 4
        else:
            while cur != eb:
                corner = loop_pts[cur]
                pts.append([round(corner[0], 2), round(corner[1], 2)])
                cur = (cur - 1) % 4
        pts.append([pbx, pby])
        pts.append([round(bx, 2), round(by, 2)])
        # Deduplicate consecutive identical points
        clean: list[list[float]] = []
        for p in pts:
            if not clean or (abs(clean[-1][0] - p[0]) > 0.15 or abs(clean[-1][1] - p[1]) > 0.15):
                clean.append(p)
        return clean

    def _is_courtyard(led_item: dict) -> bool:
        return led_item["zone"] == "courtyard" or led_item["bid"] == "stop-9"

    def _route_edge(a: dict, b: dict) -> tuple[list[list[float]], str]:
        """Return (waypoints, route_kind) where route_kind is 'rail' | 'courtyard' | 'underpass' | 'apron'."""
        ax, ay = float(a["x"]), float(a["y"])
        bx, by = float(b["x"]), float(b["y"])
        a_cy, b_cy = _is_courtyard(a), _is_courtyard(b)
        a_ap, b_ap = (a["zone"] == "apron"), (b["zone"] == "apron")

        # Both inside courtyard island -> straight courtyard hop
        if a_cy and b_cy:
            return [[round(ax, 2), round(ay, 2)], [round(bx, 2), round(ay, 2)], [round(bx, 2), round(by, 2)]], "courtyard"
        # Crossing into or out of courtyard island -> single floor underpass strictly underneath the belt!
        if a_cy != b_cy:
            return [[round(ax, 2), round(ay, 2)], [round(ax, 2), round(by, 2)], [round(bx, 2), round(by, 2)]], "underpass"
        # Entering/routing inside front apron -> pass through South rail & front plinth wire tunnels!
        if a_ap or b_ap:
            if a_ap and b_ap:
                # Same east apron cavity (APRON_E2 -> APRON_E1): direct in-cavity hop!
                if ax > 75.0 and bx > 75.0:
                    return [[round(ax, 2), round(ay, 2)], [round(bx, 2), round(by, 2)]], "apron"
                # Across display bay: route up to South rail via tunnel and down opposite tunnel
                return [
                    [round(ax, 2), round(ay, 2)],
                    [round(ax, 2), round(r_s, 2)],
                    [round(bx, 2), round(r_s, 2)],
                    [round(bx, 2), round(by, 2)],
                ], "apron"
            # Outer perimeter -> apron via South rail
            pts = _perimeter_path(ax, ay, bx, r_s)
            pts.append([round(bx, 2), round(by, 2)])
            return pts, "apron"
        # Both on outer perimeter -> ride the open-top perimeter wire rails!
        return _perimeter_path(ax, ay, bx, by), "rail"

    esp_origin = {
        "x": round(float(hw.ESP_X), 2),
        "y": 14.0,
        "w": round(float(hw.ESP_W), 2),
        "d": round(float(hw.ESP_D), 2),
        "dinX": round(float(hw.ESP_X + hw.ESP_W - 2.0), 2),
        "dinY": 52.0,
    }
    edges: list[dict] = []
    if leds:
        w0 = _perimeter_path(esp_origin["dinX"], esp_origin["dinY"], leds[0]["x"], leds[0]["y"])
        edges.append({"from": -1, "to": leds[0]["idx"], "kind": "rail", "points": w0})
    for i in range(len(leds) - 1):
        pts, kind = _route_edge(leds[i], leds[i + 1])
        edges.append({"from": leds[i]["idx"], "to": leds[i + 1]["idx"], "kind": kind, "points": pts})

    return {
        "plinth": {"x": float(L.plinth["x"]), "y": float(L.plinth["y"]), "w": float(L.plinth["w"]), "d": float(L.plinth["d"])},
        "apron": {"x": float(L.apron["x"]), "y": float(L.apron["y"]), "w": float(L.apron["w"]), "d": float(L.apron["d"])},
        "road": dict(L.road),
        "esp32": esp_origin,
        "leds": leds,
        "edges": edges,
        "rails": HARNESS_RAILS,
        "supports": HARNESS_SUPPORTS,
        "ledges": HARNESS_LEDGES,
        "buildings": buildings,
    }


def _generate_led_harness_scad() -> str:
    """Drop-in right-side-up LED wire-routing tray + 5 group-LED diffuser standoffs (zero glue!).

    All wire troughs are OPEN-TOP (U-channel facing UP toward city_deck_main) so gravity holds
    the wires inside the trough and city_deck_main caps them cleanly when snapped on!
    Contains 4 interlocking/self-standing modules:
      1. Main perimeter open-top wire-routing tray (rests on 6x 45-deg plinth inner wall ledges
         at z=34.4 mm, sandwiched when city_deck_main snaps on -> zero glue, zero supports!)
         with integrated shelves for LED #16 (B1+W2) and LED #21 (S5+RF).
      2. Courtyard LED #13 (N9+E9) standing pedestal (drops into plinth floor locator collar
         at x=70..73.5, y=44..48, cleanly between ULN2003 and 28BYJ-48/pulley).
      3. Apron-West LED #22 (P1+P2+P3) floor-standing cradle (stands on apron floor z=3.2 mm).
      4. Apron-East LED #23 (P4+P5+P7+P8) floor-standing cradle (stands on apron floor z=3.2 mm).
    """
    z_bot = 32.5          # Rests solidly on the 6 plinth inner ledges (z=32.3, +0.20 mm clearance!)
    plate_t = 1.0         # 1.0 mm flat trough floor (z=32.5..33.5)
    rail_h = 2.2          # 2.2 mm upright U-channel walls (z=33.5..35.7, strictly below all underside 5050 LED strips at z>=36.2!)
    ch_w = 5.0            # 5.0 mm generous open-top wire channel width (easily fits 3–9 wires!)
    wall_t = 1.0          # 1.0 mm U-channel side walls (total rail width = 7.0 mm)
    rail_w = ch_w + 2.0 * wall_t  # 7.0 mm

    def _u_rail_x(x0: float, x1: float, y0: float) -> str:
        """Open-top U-channel along X (flat bottom at z_bot, walls rising UP)."""
        length = x1 - x0
        return "\n".join([
            scad_box(x0, y0, z_bot, length, rail_w, plate_t),
            scad_box(x0, y0, z_bot + plate_t - 0.1, length, wall_t, rail_h + 0.1),
            scad_box(x0, y0 + rail_w - wall_t, z_bot + plate_t - 0.1, length, wall_t, rail_h + 0.1),
        ])

    def _u_rail_y(x0: float, y0: float, y1: float) -> str:
        """Open-top U-channel along Y (flat bottom at z_bot, walls rising UP)."""
        length = y1 - y0
        return "\n".join([
            scad_box(x0, y0, z_bot, rail_w, length, plate_t),
            scad_box(x0, y0, z_bot + plate_t - 0.1, wall_t, length, rail_h + 0.1),
            scad_box(x0 + rail_w - wall_t, y0, z_bot + plate_t - 0.1, wall_t, length, rail_h + 0.1),
        ])

    def _tray_shelf(cx: float, cy: float, sw: float, sd: float, *, along_x: bool = True) -> str:
        """Flat group-LED diffuser shelf integrated at z_bot (3.6 mm below deck bosses, 4.7 mm below deck) with 0.8 mm alignment lips."""
        lip_h = 0.8
        lip_t = 1.0
        x0, y0 = cx - sw / 2.0, cy - sd / 2.0
        parts = [scad_box(x0, y0, z_bot, sw, sd, plate_t)]
        if along_x:
            parts.append(scad_box(x0, y0, z_bot + plate_t - 0.05, sw, lip_t, lip_h))
            parts.append(scad_box(x0, y0 + sd - lip_t, z_bot + plate_t - 0.05, sw, lip_t, lip_h))
        else:
            parts.append(scad_box(x0, y0, z_bot + plate_t - 0.05, lip_t, sd, lip_h))
            parts.append(scad_box(x0 + sw - lip_t, y0, z_bot + plate_t - 0.05, lip_t, sd, lip_h))
        return "union() {\n" + "\n".join(f"  {p}" for p in parts) + "\n}"

    def _light_baffle_shroud(
        x0: float,
        y0: float,
        sw: float,
        sd: float,
        z0: float,
        *,
        along_x: bool,
        inset_north: bool = False,
        inset_east: bool = False,
        notch_along: float | None = None,
    ) -> str:
        """1.0 mm opaque chimney walls around a group-LED shelf, topping at z=38.05.

        Walls rise straight up (0% extra overhang). 8.0 x 3.4 mm base notches (centered on
        the 16.7 x 10.0 mm WS2812B strip; 3 pads @ 3.0 mm pitch = 6.0 mm c/c, ~7.5 mm across
        3x 1.5 mm wires) pass the 3-wire ribbon cleanly while leaving 2.3 mm corner posts
        and an opaque upper light-blocking hood from z=35.9..38.05. North/east walls inset
        when the outer ring would hit the city_deck_main registration skirt.
        """
        t = 1.0
        z_top = 38.05
        h = z_top - z0
        notch_w = 8.0
        notch_h = 3.4
        west_x = x0 - t
        east_x = (x0 + sw - t) if inset_east else (x0 + sw)
        south_y = y0 - t
        north_y = (y0 + sd - t) if inset_north else (y0 + sd)
        east_outer = east_x + t
        north_outer = north_y + t
        walls = [
            scad_box(west_x, south_y, z0, t, north_outer - south_y, h),
            scad_box(east_x, south_y, z0, t, north_outer - south_y, h),
            scad_box(west_x, south_y, z0, east_outer - west_x, t, h),
            scad_box(west_x, north_y, z0, east_outer - west_x, t, h),
        ]
        cuts: list[str] = []
        if along_x:
            # Enter/exit along the rail axis (X): notches in the west and east walls.
            cy = (y0 + sd / 2.0) if notch_along is None else notch_along
            cuts.append(scad_box(west_x - 0.2, cy - notch_w / 2.0, z0 - 0.05, t + 0.4, notch_w, notch_h + 0.05))
            cuts.append(scad_box(east_x - 0.2, cy - notch_w / 2.0, z0 - 0.05, t + 0.4, notch_w, notch_h + 0.05))
        else:
            # Enter/exit along the rail axis (Y): notches in the south and north walls.
            cx = (x0 + sw / 2.0) if notch_along is None else notch_along
            cuts.append(scad_box(cx - notch_w / 2.0, south_y - 0.2, z0 - 0.05, notch_w, t + 0.4, notch_h + 0.05))
            cuts.append(scad_box(cx - notch_w / 2.0, north_y - 0.2, z0 - 0.05, notch_w, t + 0.4, notch_h + 0.05))
        return (
            "difference() {\n  union() {\n"
            + "\n".join(f"    {w}" for w in walls)
            + "\n  }\n  union() {\n"
            + "\n".join(f"    {c}" for c in cuts)
            + "\n  }\n}"
        )

    def _standing_cradle(
        cx: float, cy: float, sw: float, sd: float, z_floor: float, z_shelf: float, *, along_x: bool = True,
    ) -> str:
        """Floor-standing group-LED diffuser cradle (stands on apron floor -> zero glue!)."""
        leg_t = 1.6
        shelf_t = 1.4
        lip_h = 0.8
        lip_t = 1.0
        x0, y0 = cx - sw / 2.0, cy - sd / 2.0
        leg_h = z_shelf - z_floor
        parts = [
            scad_box(x0, y0, z_shelf, sw, sd, shelf_t),
        ]
        if along_x:
            parts.append(scad_box(x0, y0, z_floor, leg_t, sd, leg_h + 0.1))
            parts.append(scad_box(x0 + sw - leg_t, y0, z_floor, leg_t, sd, leg_h + 0.1))
            parts.append(scad_box(x0, y0, z_shelf + shelf_t - 0.05, sw, lip_t, lip_h))
            parts.append(scad_box(x0, y0 + sd - lip_t, z_shelf + shelf_t - 0.05, sw, lip_t, lip_h))
        else:
            parts.append(scad_box(x0, y0, z_floor, sw, leg_t, leg_h + 0.1))
            parts.append(scad_box(x0, y0 + sd - leg_t, z_floor, sw, leg_t, leg_h + 0.1))
            parts.append(scad_box(x0, y0, z_shelf + shelf_t - 0.05, lip_t, sd, lip_h))
            parts.append(scad_box(x0 + sw - lip_t, y0, z_shelf + shelf_t - 0.05, lip_t, sd, lip_h))
        return "union() {\n" + "\n".join(f"  {p}" for p in parts) + "\n}"

    # 1. Main perimeter OPEN-TOP wire-routing frame (solid rail bodies minus continuous open-top wire channel -> zero corner dams!)
    perimeter_solids: list[str] = []
    channel_cuts: list[str] = []
    for r in HARNESS_RAILS:
        perimeter_solids.append(scad_box(r["x"], r["y"], z_bot, r["w"], r["d"], plate_t + rail_h))
        if r["axis"] == "x":
            # Stop channel cut 1.0 mm short of outer end wall ONLY at dead ends (not at connected corners!)
            cx0 = r["x"] + (wall_t if r["id"] in ("south", "north-w") else 0.0)
            cx1 = r["x"] + r["w"] - (wall_t if r["id"] in ("south", "north-e") else 0.0)
            channel_cuts.append(scad_box(cx0, r["y"] + wall_t, z_bot + plate_t, cx1 - cx0, ch_w, rail_h + 0.6))
        else:
            cy0 = r["y"] + wall_t
            cy1 = r["y"] + r["d"] - wall_t
            channel_cuts.append(scad_box(r["x"] + wall_t, cy0, z_bot + plate_t, ch_w, cy1 - cy0, rail_h + 0.6))

    # Cut clean 5.5 mm side exit notches through the INNER 1.0 mm rail walls down to z_bot + plate_t (33.5)
    # so wires escape straight into the plinth cavity without climbing over the 2.2 mm inner wall.
    rail_by_id = {r["id"]: r for r in HARNESS_RAILS}
    for n in HARNESS_RAIL_NOTCHES:
        r = rail_by_id[n["rail"]]
        nw = float(n["width"])
        nc = float(n["center"])
        if r["id"] == "west":
            # Inner wall is +X face (x = r.x + rail_w - wall_t .. r.x + rail_w)
            channel_cuts.append(scad_box(r["x"] + rail_w - wall_t - 0.4, nc - nw / 2.0, z_bot + plate_t, wall_t + 0.8, nw, rail_h + 0.6))
        elif r["id"] == "east":
            # Inner wall is -X face (x = r.x .. r.x + wall_t)
            channel_cuts.append(scad_box(r["x"] - 0.4, nc - nw / 2.0, z_bot + plate_t, wall_t + 0.8, nw, rail_h + 0.6))
        elif r["id"] == "south":
            # Inner wall is +Y face (y = r.y + rail_w - wall_t .. r.y + rail_w)
            channel_cuts.append(scad_box(nc - nw / 2.0, r["y"] + rail_w - wall_t - 0.4, z_bot + plate_t, nw, wall_t + 0.8, rail_h + 0.6))
        else:
            # North-W / North-E inner wall is -Y face (y = r.y .. r.y + wall_t)
            channel_cuts.append(scad_box(nc - nw / 2.0, r["y"] - 0.4, z_bot + plate_t, nw, wall_t + 0.8, rail_h + 0.6))
    shroud_solids: list[str] = []
    for s in HARNESS_SUPPORTS:
        if s["kind"] == "tray":
            sx0, sy0 = s["cx"] - s["w"] / 2.0, s["cy"] - s["d"] / 2.0
            perimeter_solids.append(scad_box(sx0, sy0, z_bot, s["w"], s["d"], plate_t))
            # Clear the entire shelf interior above plate_t so adjacent wire-rail walls NEVER slice into the 16.7x10.0 mm strip!
            channel_cuts.append(scad_box(sx0 + 0.05, sy0 + 0.05, z_bot + plate_t, s["w"] - 0.10, s["d"] - 0.10, rail_h + 1.0))
            # Shrouds sit outside the rail-channel difference so the U-channel cannot punch the chimney.
            # Notches are centered on the shelf/strip (8.0 x 3.4 mm -> 2.3 mm corner posts + z=35.9..38.05 hood).
            shroud_solids.append(
                _light_baffle_shroud(
                    sx0, sy0, s["w"], s["d"], z_bot,
                    along_x=s["along_x"],
                    inset_north=(s["id"] == "sup-b1w2"),
                    inset_east=(s["id"] == "sup-s5rf"),
                )
            )

    # 4 slim zero-rattle bumper posts on the outer rail wall rising to 0.15 mm below city_deck_main's exact ceiling!
    # West/South/East sit under the z=39.30 flat deck underside (-> 39.15); North-E sits under a z=38.20 boss (-> 38.05).
    bumper_z0 = z_bot + plate_t + rail_h - 0.1
    for bx_p, by_p, bw_p, bd_p, z_top_b in [
        (4.6, 26.0, wall_t, 4.0, 39.15),              # West rail (0.15 mm below deck underside z=39.30)
        (54.0, 4.6, 4.0, wall_t, 39.15),              # South rail (0.15 mm below deck underside z=39.30)
        (145.4 - wall_t, 4.6, wall_t, 3.6, 39.15),    # East rail SE corner (0.15 mm below flat deck z=39.30, clear of stop-4 & S5RF!)
        (96.0, 75.4 - wall_t, 4.0, wall_t, 38.05),    # North-E rail (0.15 mm below socket boss z=38.20)
    ]:
        perimeter_solids.append(scad_box(bx_p, by_p, bumper_z0, bw_p, bd_p, z_top_b - bumper_z0))

    perimeter_frame = (
        "difference() {\n"
        "    union() {\n"
        + "\n".join(f"      {p}" for p in perimeter_solids)
        + "\n    }\n"
        "    union() {\n"
        + "\n".join(f"      {c}" for c in channel_cuts)
        + "\n    }\n"
        "  }"
    )

    # 2. Courtyard Group-LED #20 (N9+E9) Standing Pedestal (shelf at z=33.9 -> strictly ABOVE corner rollers z<=33.5!)
    #    Strip oriented along Y (11.6 x 17.2 mm clear interior -> fits 10.0 x 16.7 mm strip!).
    #    BOTH West (x=59.9) and East (x=73.5) walls stay 100% FLAT & VERTICAL, and East wall (x=73.5) is flush with
    #    the 30.8 mm column (col_x + col_w = 73.5) so laying on the East face (ry90) puts BOTH the box AND the
    #    entire 30.8 mm column 100% flat on the build plate (z=0) with ZERO floating leg!
    ped = next(s for s in HARNESS_SUPPORTS if s["kind"] == "pedestal")
    px0, py0 = ped["cx"] - ped["w"] / 2.0, ped["cy"] - ped["d"] / 2.0
    z_ped = 33.9
    z_top_shroud = 38.05
    flare = 1.0  # Gentle upward flare on N/S only (E & W walls stay 100% flat vertical!)
    t_w = 1.0
    ox0, oy0, ox1, oy1 = px0, py0, px0 + ped["w"], py0 + ped["d"]
    tx0, ty0, tx1, ty1 = ox0, oy0 - flare, ox1, oy1 + flare
    ix0, iy0, ix1, iy1 = ox0 + t_w, oy0 + t_w, ox1 - t_w, oy1 - t_w
    itx0, ity0, itx1, ity1 = tx0 + t_w, ty0 + t_w, tx1 - t_w, ty1 - t_w
    frustum_faces = [
        [0, 3, 2, 1], [4, 5, 6, 7],
        [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7],
    ]
    outer_frustum = scad_polyhedron(
        [
            [ox0, oy0, z_ped], [ox1, oy0, z_ped], [ox1, oy1, z_ped], [ox0, oy1, z_ped],
            [tx0, ty0, z_top_shroud], [tx1, ty0, z_top_shroud], [tx1, ty1, z_top_shroud], [tx0, ty1, z_top_shroud],
        ],
        frustum_faces,
    )
    inner_frustum = scad_polyhedron(
        [
            [ix0, iy0, z_ped + 1.2], [ix1, iy0, z_ped + 1.2], [ix1, iy1, z_ped + 1.2], [ix0, iy1, z_ped + 1.2],
            [itx0, ity0, z_top_shroud + 0.5], [itx1, ity0, z_top_shroud + 0.5], [itx1, ity1, z_top_shroud + 0.5], [itx0, ity1, z_top_shroud + 0.5],
        ],
        frustum_faces,
    )
    # Generous 6.0 x 3.4 mm wire entrances on West (y=37.2..43.2, clear of SW bumper y=31.0..33.6)
    # and East (y=31.6..37.6, clear of East bumper y=38.7..41.3 & flat x=73.5 ry90 print face intact).
    tapered_chimney = (
        f"difference() {{\n"
        f"    {outer_frustum}\n"
        f"    union() {{\n"
        f"      {inner_frustum}\n"
        f"      {scad_box(ox0 - 1.5, ped['cy'] - 3.0, z_ped + 1.2, 3.0, 6.0, 3.4)}\n"
        f"      {scad_box(ox1 - 1.5, 31.6, z_ped + 1.2, 3.0, 6.0, 3.4)}\n"
        f"    }}\n"
        f"  }}"
    )
    courtyard_pedestal = "union() {\n  " + "\n  ".join([
        scad_box(ped["col_x"], ped["col_y"], 3.15, ped["col_w"], ped["col_d"], z_ped - 3.15 + 0.1),
        scad_polyhedron(
            [
                [ped["col_x"], ped["col_y"], 26.5], [ped["col_x"], ped["col_y"] + ped["col_d"], 26.5],
                [ped["col_x"], ped["col_y"] + ped["col_d"], z_ped], [ped["col_x"], ped["col_y"], z_ped],
                [62.5, ped["col_y"], z_ped], [62.5, ped["col_y"] + ped["col_d"], z_ped],
            ],
            [[0, 1, 2, 3], [0, 3, 4], [1, 5, 2], [0, 4, 5, 1], [3, 2, 5, 4]],
        ),
        tapered_chimney,
        # 2 vertical lid bumper posts rising to z=39.15 in verified boss-free z=39.30 deck zones (0.15 mm snug clearance!):
        #   1) East rim center (x=72.5..73.5, y=38.7..41.3) — flush with East face x=73.5 for flat ry90 printing!
        #   2) South-West rim (x=59.9..60.9, y=31.0..33.6) — opposite corner for rock-solid anti-tilt lock!
        scad_box(ox1 - t_w, 38.7, z_top_shroud - 0.1, t_w, 2.6, 39.15 - (z_top_shroud - 0.1)),
        scad_box(ox0, 31.0, z_top_shroud - 0.1, t_w, 2.6, 39.15 - (z_top_shroud - 0.1)),
    ]) + "\n}"

    # 3-5. Apron-West & 2x Apron-East floor-standing cradles (z_floor=3.2 -> z_shelf=8.6..10.0)
    cradles = [s for s in HARNESS_SUPPORTS if s["kind"] == "cradle"]
    cradle_scads = [
        (
            c["label"],
            _standing_cradle(c["cx"], c["cy"], c["w"], c["d"], 3.2, 8.6, along_x=c["along_x"]),
        )
        for c in cradles
    ]

    col = (0.20, 0.62, 0.66)
    return "\n".join([
        "// System Diorama - Drop-In Right-Side-Up LED Wire Harness & Floor-Standing Group-LED Standoffs",
        "// Open-top U-channels hold wires by gravity; perimeter frame rests on 6 plinth ledges (zero glue!).",
        "$fn = 24;",
        "",
        f"color([{col[0]:.3f}, {col[1]:.3f}, {col[2]:.3f}]) union() {{",
        "  // 1. Main perimeter open-top wire-routing frame + LED #2 (Stop 2+W2) & LED #7 (S5+RF) shelves",
        f"  {perimeter_frame}",
        "  // Opaque group-LED light-baffle chimneys (z=38.05, 0.15 mm below socket bosses)",
        *[f"  {s}" for s in shroud_solids],
        "  // 2. Courtyard LED #17 (N9+E9) floor-standing pedestal (locks into plinth floor collar)",
        f"  {courtyard_pedestal}",
        *[line for lbl, scad in cradle_scads for line in (f"  // {lbl}", f"  {scad}")],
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
        "led_harness": _generate_led_harness_scad,
    }
    if name not in generators:
        raise ValueError(f"Unknown mechanical part: {name}")
    return generators[name]()
