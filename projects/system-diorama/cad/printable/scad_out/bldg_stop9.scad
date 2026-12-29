// System Diorama - Modular Keyed Building Block: bldg_stop9 (stop-9)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.440, 0.580, 0.520]) {
union() {
  translate([65.4, 25.4, 40.7]) cube([11.2, 11.2, 12.8]);
  translate([65, 25, 40.7]) cube([12, 12, 1.35]);
  union() {
  translate([65.8, 25.8, 39.7]) cube([10.4, 10.4, 1.1]);
  translate([65.45, 26.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[69.336, 25.95, 39.87], [69.336, 25.8, 39.87], [69.336, 25.46, 40.15], [69.336, 25.8, 40.43], [69.336, 25.95, 40.43], [72.664, 25.95, 39.87], [72.664, 25.8, 39.87], [72.664, 25.46, 40.15], [72.664, 25.8, 40.43], [72.664, 25.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[69.336, 36.05, 39.87], [69.336, 36.2, 39.87], [69.336, 36.54, 40.15], [69.336, 36.2, 40.43], [69.336, 36.05, 40.43], [72.664, 36.05, 39.87], [72.664, 36.2, 39.87], [72.664, 36.54, 40.15], [72.664, 36.2, 40.43], [72.664, 36.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([65, 25, 40.7]) cube([1.15, 1.15, 12.8]);
  translate([65, 35.85, 40.7]) cube([1.15, 1.15, 12.8]);
  translate([75.85, 25, 40.7]) cube([1.15, 1.15, 12.8]);
  translate([75.85, 35.85, 40.7]) cube([1.15, 1.15, 12.8]);
  translate([65, 25, 46.85]) cube([12, 12, 0.55]);
  translate([67.2, 25, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([67.2, 25, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([72, 25, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([72, 25, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([67.2, 36.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([67.2, 36.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([72, 36.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([72, 36.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([67.2, 36.3, 47.15]) cube([2.8, 0.7, 0.55]);
  translate([67.2, 36.3, 50.25]) cube([2.8, 0.7, 0.45]);
  translate([72, 36.3, 47.15]) cube([2.8, 0.7, 0.55]);
  translate([72, 36.3, 50.25]) cube([2.8, 0.7, 0.45]);
  translate([65, 27.2, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([65, 27.2, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([65, 31.85, 44.1]) cube([0.75, 3.1, 0.65]);
  translate([65, 27.2, 47.15]) cube([0.7, 2.8, 0.55]);
  translate([65, 27.2, 50.25]) cube([0.7, 2.8, 0.45]);
  translate([65, 32, 47.15]) cube([0.7, 2.8, 0.55]);
  translate([65, 32, 50.25]) cube([0.7, 2.8, 0.45]);
  translate([76.3, 27.2, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([76.3, 27.2, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([76.3, 32, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([76.3, 32, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([76.3, 27.2, 47.15]) cube([0.7, 2.8, 0.55]);
  translate([76.3, 27.2, 50.25]) cube([0.7, 2.8, 0.45]);
  translate([76.3, 32, 47.15]) cube([0.7, 2.8, 0.55]);
  translate([76.3, 32, 50.25]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([73.25, 31.5, 39.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([68.185, 31, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 0]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 0]) circle(r=0.31, $fn=10); translate([0.752, 0]) circle(r=0.31, $fn=10); } }
  translate([66.45, 26.45, 40.75]) cube([9.1, 9.1, 11.95]);
  translate([68.6, 27.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([73.4, 27.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([68.6, 37.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([73.4, 37.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([68.6, 37.6, 47.7]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([73.4, 37.6, 47.7]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([64.4, 28.6, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([64.4, 33.4, 41.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([64.4, 28.6, 47.7]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([64.4, 33.4, 47.7]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([74.95, 28.6, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([74.95, 33.4, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([74.95, 28.6, 47.7]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([74.95, 33.4, 47.7]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([67.75, 24.6, 49.35]) cube([4.5, 1.8, 2.7]);
}
}
  }
  color([0.210, 0.260, 0.350]) {
union() {
  union() {
  translate([65, 25, 53.5]) cube([12, 12, 0.75]);
  polyhedron(points=[[65, 25, 54.25], [77, 25, 54.25], [77, 37, 54.25], [65, 37, 54.25], [66.92, 26.92, 56.112], [75.08, 26.92, 56.112], [75.08, 35.08, 56.112], [66.92, 35.08, 56.112]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([66.72, 26.72, 55.912]) cube([8.56, 8.56, 0.55]);
  polyhedron(points=[[66.92, 26.92, 56.312], [75.08, 26.92, 56.312], [75.08, 35.08, 56.312], [66.92, 35.08, 56.312], [67.88, 27.88, 56.7], [74.12, 27.88, 56.7], [74.12, 34.12, 56.7], [67.88, 34.12, 56.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([66.8, 25.15, 54.45]) cube([2.4, 2.72, 1.3406]);
  translate([66.65, 25.05, 55.4406]) cube([2.7, 2.82, 0.45]);
  translate([66.8, 34.13, 54.45]) cube([2.4, 2.72, 1.3406]);
  translate([72.8, 25.15, 54.45]) cube([2.4, 2.72, 1.3406]);
  translate([72.65, 25.05, 55.4406]) cube([2.7, 2.82, 0.45]);
  translate([72.8, 34.13, 54.45]) cube([2.4, 2.72, 1.3406]);
}
}
}
}
}
