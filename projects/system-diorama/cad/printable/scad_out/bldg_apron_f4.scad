// System Diorama - Modular Keyed Building Block: bldg_apron_f4 (F4)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.370, 0.520, 0.570]) {
union() {
  translate([133.6, -13.6, 40.7]) cube([13.6, 13.2, 7.8]);
  translate([133.6, -14, 40.7]) cube([14, 14, 1.35]);
  union() {
  translate([134.4, -13.2, 39.7]) cube([12.4, 12.4, 1.1]);
  polyhedron(points=[[138.9, -13.05, 39.87], [138.9, -13.2, 39.87], [138.9, -13.54, 40.15], [138.9, -13.2, 40.43], [138.9, -13.05, 40.43], [142.3, -13.05, 39.87], [142.3, -13.2, 39.87], [142.3, -13.54, 40.15], [142.3, -13.2, 40.43], [142.3, -13.05, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[138.9, -0.95, 39.87], [138.9, -0.8, 39.87], [138.9, -0.46, 40.15], [138.9, -0.8, 40.43], [138.9, -0.95, 40.43], [142.3, -0.95, 39.87], [142.3, -0.8, 39.87], [142.3, -0.46, 40.15], [142.3, -0.8, 40.43], [142.3, -0.95, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([133.6, -14, 40.7]) cube([1.15, 1.15, 7.8]);
  translate([133.6, -1.15, 40.7]) cube([1.15, 1.15, 7.8]);
  translate([146.45, -14, 40.7]) cube([1.15, 1.15, 7.8]);
  translate([146.45, -1.15, 40.7]) cube([1.15, 1.15, 7.8]);
  translate([136.3, -14, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([136.3, -14, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([141.95, -14, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([136.3, -0.7, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([136.3, -0.7, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([142.1, -0.7, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([142.1, -0.7, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([146.9, -11.3, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([146.9, -11.3, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([146.9, -5.5, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([146.9, -5.5, 44.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([140.6, -2.9, 39.3]) cylinder(h=2.2, r=1.8, $fn=20);
  translate([140.6, -9.04, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, -1.175]) circle(r=0.31, $fn=10); translate([-1.0155, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.0155, 1.175]) circle(r=0.31, $fn=10); translate([-0.2635, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.4667, -0.3525]) circle(r=0.31, $fn=10); translate([-0.5643, -0.3525]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.175]) circle(r=0.31, $fn=10); translate([0.2635, -0.1175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -0.1175]) circle(r=0.31, $fn=10); translate([1.7675, -0.1175]) circle(r=0.31, $fn=10); } hull() { translate([1.4667, 1.175]) circle(r=0.31, $fn=10); translate([1.4667, -1.175]) circle(r=0.31, $fn=10); } }
  translate([135.05, -12.55, 40.75]) cube([11.1, 11.1, 6.95]);
  translate([137.7, -11.95, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([143.5, -11.95, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([137.7, 0.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([143.5, 0.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([145.55, -9.9, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([145.55, -4.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
}
}
  }
  color([0.160, 0.350, 0.400]) {
union() {
  union() {
  translate([133.6, -14, 48.5]) cube([14, 14, 0.75]);
  polyhedron(points=[[133.6, -14, 49.25], [147.6, -14, 49.25], [147.6, 0, 49.25], [133.6, 0, 49.25], [136.8775, -10.7225, 52.7], [144.3225, -10.7225, 52.7], [144.3225, -3.2775, 52.7], [136.8775, -3.2775, 52.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
  translate([136.35, -4.67, 48.8]) cube([1.5, 1.5, 3.8]);
}
}
}
}
