// System Diorama - Single-Point Pivoted Tangent Bogie (2x 4.2x2.2 mm pockets for 4x2 mm N35 magnets)
$fn = 36;

color([0.240, 0.480, 0.580])
difference() {
  union() {
    // Rounded magnet-carrier sled centered under road centerline (y = 58.5, z = 34.9..38.5)
    hull() {
      translate([87.5, 58.5, 34.9]) cylinder(h=3.6, r=2.9, $fn=32);
      translate([93.5, 58.5, 34.9]) cylinder(h=3.6, r=2.9, $fn=32);
    }
    // Single-point pivot neck bridging horizontally from road centerline (y=58.5) to belt line (y=57.1859)
    hull() {
      translate([90.5, 58.5, 34.9]) cylinder(h=2.2, r=2.1, $fn=24);
      translate([90.5, 57.1859, 34.1]) cylinder(h=2.8, r=2.1, $fn=24);
    }
    // Vertical U-shaped belt-clasp fork gripping the 200 mm GT2 belt at y = 57.1859
    translate([88.2, 55.3359, 27.3])
      cube([4.6, 3.7, 8]);
  }
  union() {
    // Two 4.2 x 2.2 mm top magnet pockets (6.0 mm center-to-center, alternating N/S polarity)
    translate([87.5, 58.5, 36.3]) cylinder(h=2.7, r=2.1, $fn=36);
    translate([93.5, 58.5, 36.3]) cylinder(h=2.7, r=2.1, $fn=36);
    // Small 1.3 mm underside knockout holes (helpful if magnet polarity needs flipping)
    translate([87.5, 58.5, 34.4]) cylinder(h=2, r=0.65, $fn=16);
    translate([93.5, 58.5, 34.4]) cylinder(h=2, r=0.65, $fn=16);
    // Belt clasp slot (1.50 mm wide for 1.40 mm GT2 belt, with 0.35 mm tooth grip ribs kept via 2 grooves)
    translate([87.7, 56.4059, 26.8])
      cube([5.6, 1.56, 6.5]);
  }
}
