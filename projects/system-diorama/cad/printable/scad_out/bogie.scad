// System Diorama - Single-Point Pivoted Tangent Bogie (Outer-Only Belt Saddle, Zero Pulley/Roller Collision)
$fn = 36;

color([0.620, 0.320, 0.260])
difference() {
  union() {
    // Rounded magnet-carrier sled centered under road centerline (y = 58.5, z = 34.9..38.5)
    hull() {
      translate([87.5, 58.5, 34.9]) cylinder(h=3.6, r=2.9, $fn=32);
      translate([93.5, 58.5, 34.9]) cylinder(h=3.6, r=2.9, $fn=32);
    }
    // Outer-only vertical arm descending strictly outside pulley/roller flanges (y = 58.7659..60.2159)
    translate([88.2, 58.7659, 27.3])
      cube([4.6, 1.45, 8.4]);
    // Flat belt-backing saddle pad contacting smooth outer face of belt ONLY inside groove height (z = 27.3..32.2)
    translate([88.2, 57.9059, 27.3])
      cube([4.6, 1.16, 4.9]);
  }
  union() {
    // Two 4.2 x 2.05 mm flush top magnet pockets (6.0 mm center-to-center, alternating N/S polarity)
    translate([87.5, 58.5, 36.45]) cylinder(h=2.55, r=2.1, $fn=36);
    translate([93.5, 58.5, 36.45]) cylinder(h=2.55, r=2.1, $fn=36);
    // Small 1.3 mm underside knockout holes (helpful if magnet polarity needs flipping)
    translate([87.5, 58.5, 34.4]) cylinder(h=2, r=0.65, $fn=16);
    translate([93.5, 58.5, 34.4]) cylinder(h=2, r=0.65, $fn=16);
    // Horizontal thread/tie slot through outer arm for optional mechanical stitch to belt backing
    translate([87.5, 59.1159, 29.15])
      cube([6.0, 0.75, 1.2]);
  }
}
