// System Diorama - Modular Keyed Building Block: bldg_stop8 (stop-8)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.630, 0.680, 0.740]) {
union() {
  translate([64.4, 1.4, 40.7]) cube([11.2, 12.2, 11.4]);
  translate([64, 1, 40.7]) cube([12, 13, 1.35]);
  union() {
  translate([64.8, 1.8, 39.7]) cube([10.4, 11.4, 1.1]);
  translate([64.45, 2.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[64.95, 5.8, 39.87], [64.8, 5.8, 39.87], [64.46, 5.8, 40.15], [64.8, 5.8, 40.43], [64.95, 5.8, 40.43], [64.95, 9.2, 39.87], [64.8, 9.2, 39.87], [64.46, 9.2, 40.15], [64.8, 9.2, 40.43], [64.95, 9.2, 40.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[75.05, 5.8, 39.87], [75.2, 5.8, 39.87], [75.54, 5.8, 40.15], [75.2, 5.8, 40.43], [75.05, 5.8, 40.43], [75.05, 9.2, 39.87], [75.2, 9.2, 39.87], [75.54, 9.2, 40.15], [75.2, 9.2, 40.43], [75.05, 9.2, 40.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([64, 1, 40.7]) cube([1.15, 1.15, 11.4]);
  translate([64, 12.85, 40.7]) cube([1.15, 1.15, 11.4]);
  translate([74.85, 1, 40.7]) cube([1.15, 1.15, 11.4]);
  translate([74.85, 12.85, 40.7]) cube([1.15, 1.15, 11.4]);
  translate([64, 1, 46.15]) cube([12, 13, 0.55]);
  translate([66.2, 1, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([66.2, 1, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([70.85, 1, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([66.2, 1, 46.45]) cube([2.8, 0.7, 0.55]);
  translate([66.2, 1, 49.55]) cube([2.8, 0.7, 0.45]);
  translate([71, 1, 46.45]) cube([2.8, 0.7, 0.55]);
  translate([71, 1, 49.55]) cube([2.8, 0.7, 0.45]);
  translate([66.2, 13.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([66.2, 13.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([71, 13.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([71, 13.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([64, 3.45, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([64, 3.45, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([64, 8.75, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([64, 8.75, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([64, 3.45, 46.45]) cube([0.7, 2.8, 0.55]);
  translate([64, 3.45, 49.55]) cube([0.7, 2.8, 0.45]);
  translate([64, 8.75, 46.45]) cube([0.7, 2.8, 0.55]);
  translate([64, 8.75, 49.55]) cube([0.7, 2.8, 0.45]);
  translate([75.3, 3.45, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([75.3, 3.45, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([75.3, 8.75, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([75.3, 8.75, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([75.3, 3.45, 46.45]) cube([0.7, 2.8, 0.55]);
  translate([75.3, 3.45, 49.55]) cube([0.7, 2.8, 0.45]);
  translate([75.3, 8.75, 46.45]) cube([0.7, 2.8, 0.55]);
  translate([75.3, 8.75, 49.55]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([70, 9.2, 39.3]) cylinder(h=2.2, r=2.9, $fn=24);
  translate([66.8, 9.2, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 0]) circle(r=0.31, $fn=10); translate([0.752, 0]) circle(r=0.31, $fn=10); } }
  translate([65.45, 2.45, 40.75]) cube([9.1, 10.1, 10.55]);
  translate([67.6, 3.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([72.4, 3.05, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([67.6, 3.05, 47]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([72.4, 3.05, 47]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.6, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([72.4, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([63.4, 4.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([63.4, 10.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([63.4, 4.85, 47]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([63.4, 10.15, 47]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([73.95, 4.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([73.95, 10.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([73.95, 4.85, 47]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([73.95, 10.15, 47]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.75, 12.6, 49.35]) cube([4.5, 1.8, 2.7]);
}
}
  }
  color([0.160, 0.350, 0.400]) {
union() {
  union() {
  translate([64, 1, 52.1]) cube([12, 13, 0.75]);
  polyhedron(points=[[64, 1, 52.85], [76, 1, 52.85], [76, 14, 52.85], [64, 14, 52.85], [66.7075, 3.7075, 55.7], [73.2925, 3.7075, 55.7], [73.2925, 11.2925, 55.7], [66.7075, 11.2925, 55.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
  translate([66.25, 9.61, 52.4]) cube([1.5, 1.5, 3.2]);
}
}
}
}
