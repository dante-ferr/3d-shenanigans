// System Diorama - Charming 12 x 6 x 5 mm Vintage Car (2x 4.2x2.2 mm bottom pockets for 4x2 mm N35 magnets)
$fn = 32;

translate([90.5, 58.5, 40.3])
  difference() {
    color([0.880, 0.850, 0.760]) union() {
      // Sculpted lower body (5.5 mm wide, rounded vintage hood & trunk)
      translate([0, 2.75, 0])
        rotate([90, 0, 0])
          linear_extrude(height=5.50)
            polygon(points=[[-5.75, 0.45], [-5.75, 2.05], [-5.15, 2.55], [-2.4, 2.75], [4.15, 2.65], [5.45, 2.3], [5.75, 1.7], [5.75, 0.45]]);
      // Slightly narrower tapered vintage greenhouse cabin (4.5 mm wide, total height 5.0 mm!)
      translate([0, 2.25, 0])
        rotate([90, 0, 0])
          linear_extrude(height=4.50)
            polygon(points=[[-5.7, 0.55], [-5.7, 1.95], [-5.2, 2.45], [-2.5, 2.65], [-1.6, 4.55], [-0.8, 4.95], [1.6, 4.95], [2.8, 4.45], [4.2, 2.55], [5.4, 2.25], [5.7, 1.7], [5.7, 0.55]]);
      // Flat gliding under-belly pad (z = 0..0.65) so wheels & body print flat with zero supports
      translate([-5.5, -2.65, 0])
        cube([11.0, 5.30, 0.70]);
      // Sculpted front & rear fender arches (bringing outer width to exact 6.0 mm!)
      for (wx = [-3.35, 3.35]) {
        for (wy = [-2.55, 2.55]) {
          // Chunky fender flare
          translate([wx, wy, 1.35])
            rotate([90, 0, 0])
              cylinder(h=0.90, r=1.45, center=true, $fn=24);
          // Wheel tire (flat-trimmed at z=0 in cuts below)
          color([0.110, 0.110, 0.120])
          translate([wx, wy * 1.04, 1.05])
            rotate([90, 0, 0])
              cylinder(h=0.75, r=1.08, center=true, $fn=24);
        }
      }
      // Classic chrome-style front & rear bumpers (bringing total length to exact 12.0 mm!)
      color([0.62, 0.64, 0.68]) {
        translate([-6.0, -2.55, 0.65]) cube([0.60, 5.10, 0.65]);
        translate([5.40, -2.55, 0.65]) cube([0.60, 5.10, 0.65]);
      }
      // Charming round vintage headlights on front fenders (-X nose)
      color([0.92, 0.85, 0.52])
      for (hy = [-1.75, 1.75]) {
        translate([-5.70, hy, 1.90])
          rotate([0, 90, 0])
            cylinder(h=0.65, r=0.52, center=true, $fn=18);
      }
      // Subtle vintage radiator grille boss on front nose
      color([0.45, 0.47, 0.50])
      translate([-5.88, -0.85, 1.25]) cube([0.45, 1.70, 0.95]);
    }
    color([0.22, 0.25, 0.30]) union() {
      // Two 4.2 x 2.25 mm underside magnet pockets (6.0 mm center-to-center for 4x2 mm N35 magnets!)
      translate([-3, 0, -0.1])
        cylinder(h=2.15, r=2.1, $fn=36);
      translate([3, 0, -0.1])
        cylinder(h=2.15, r=2.1, $fn=36);
      // Recessed side cabin windows (0.45 mm deep -> crisp paintable window recesses!)
      for (wy = [-2.35, 1.85]) {
        translate([-1.35, wy, 2.95]) cube([1.45, 0.55, 1.40]);
        translate([0.45, wy, 2.95]) cube([1.45, 0.55, 1.40]);
      }
      // Recessed sloped front windshield & rear window (0.45 mm deep -> crisp paintable panes!)
      translate([-2.10, 0, 3.60])
        rotate([0, 26, 0])
          cube([0.90, 3.40, 1.45], center=true);
      translate([3.45, 0, 3.55])
        rotate([0, -37, 0])
          cube([0.90, 3.40, 1.50], center=true);
      // Clean flat bottom trim at z = 0 (wheels & belly glide silky-smooth on the road deck!)
      translate([-8.0, -5.0, -3.0]) cube([16.0, 10.0, 3.0]);
    }
  }
