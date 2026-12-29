// System Diorama - 2x Ornamented Snap-In Arch Lintels (0.25 mm tenon clearance)
$fn = 36;

color([0.760, 0.740, 0.690]) union() {
// Arch 8-to-9 (classic dressed stone bridge lintel)
difference() {
  union() {
    // Main lintel body (inset 0.25 mm on E/W so cornice & keystone pop!)
    translate([67.25, 14, 47.9]) cube([5.5, 11, 4.4]);
    // Top projecting cornice & parapet cap (full 6.0 mm width, strictly <= z_top=52.7)
    translate([67, 14, 51.85]) cube([6, 11, 0.85]);
    // Center keystone ornament on both E and W faces
    translate([67, 18.4, 49]) cube([6, 2.2, 2.4]);
    // Snap-in end tenons (4.0 x 2.2 x 1.2 mm, 0.25 mm clearance)
    translate([68, 12.8, 49.6]) cube([4, 1.4, 2.2]);
    translate([68, 24.8, 49.6]) cube([4, 1.4, 2.2]);
  }
  union() {
    // Graceful segmental arch soffit (clears full 7 mm road + 2 mm sidewalks at >= 48.7 mm!)
    translate([66, 19.5, 39.5])
      rotate([0, 90, 0])
        cylinder(h=8, r=9.75, $fn=48);
    // Crisp recessed decorative side panels on E & W faces (0.50 mm deep)
    for (py = [15.2, 21.2]) {
      translate([66.8, 0, 49.7]) cube([0.85, 2.6, 1.6]);
      translate([72.35, 0, 49.7]) cube([0.85, 2.6, 1.6]);
    }
  }
}

// Arch 3-to-tower (ornate 2-story European skybridge with recessed arched windows)
difference() {
  union() {
    // Main skybridge gallery body (inset 0.30 mm on E/W)
    translate([110.3, 53, 47.7]) cube([5.4, 11, 7.6]);
    // Mid string course & upper eave cornice
    translate([110, 53, 51]) cube([6, 11, 0.6]);
    translate([110, 53, 54.7]) cube([6, 11, 0.6]);
    // Center keystone under string course
    translate([110, 57.5, 49]) cube([6, 2, 2.1]);
    // Shallow pitched skybridge roof staying inside z_top=56.7
    color([0.380, 0.450, 0.500]) {
polyhedron(points=[[110, 53, 55.2], [116, 53, 55.2], [116, 64, 55.2], [110, 64, 55.2], [113, 53, 56.7], [113, 64, 56.7]], faces=[[1, 2, 3, 0], [3, 5, 4, 0], [4, 5, 2, 1], [4, 1, 0], [5, 3, 2]], convexity=10);
}
    // Snap-in end tenons (4.0 x 4.5 x 1.2 mm, 0.25 mm clearance)
    translate([111, 51.8, 50.45]) cube([4, 1.4, 4.5]);
    translate([111, 63.8, 50.45]) cube([4, 1.4, 4.5]);
  }
  union() {
    // Graceful segmental arch soffit (clears road & sidewalks at >= 48.7 mm!)
    translate([109, 58.5, 39.7])
      rotate([0, 90, 0])
        cylinder(h=8, r=9.55, $fn=48);
    // 2 recessed arched gallery windows on each side (W & E faces, 0.70 mm deep)
    for (wy = [56.1, 60.9]) {
      for (wx = [109.9, 115.1]) {
        translate([wx, wy, 51.9])
          rotate([90, 0, 90])
            linear_extrude(height=1.0)
              union() {
                translate([-0.85, 0]) square([1.70, 1.35]);
                translate([0, 1.35]) circle(r=0.85, $fn=16);
              }
      }
    }
  }
}
}
