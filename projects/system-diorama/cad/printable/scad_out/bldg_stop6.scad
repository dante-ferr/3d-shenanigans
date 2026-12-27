// System Diorama - Modular Keyed Building Block: bldg_stop6 (stop-6)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([109.9, 3.65, 40.7]) cube([8.2, 7.7, 8.28]);
  translate([109.5, 3.25, 40.7]) cube([9, 8.5, 1.35]);
  union() {
  translate([110.3, 4.05, 39.7]) cube([7.4, 6.9, 1.1]);
  translate([109.95, 5.05, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[112.816, 4.2, 39.87], [112.816, 4.05, 39.87], [112.816, 3.75, 40.15], [112.816, 4.05, 40.43], [112.816, 4.2, 40.43], [115.184, 4.2, 39.87], [115.184, 4.05, 39.87], [115.184, 3.75, 40.15], [115.184, 4.05, 40.43], [115.184, 4.2, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[112.816, 10.8, 39.87], [112.816, 10.95, 39.87], [112.816, 11.25, 40.15], [112.816, 10.95, 40.43], [112.816, 10.8, 40.43], [115.184, 10.8, 39.87], [115.184, 10.95, 39.87], [115.184, 11.25, 40.15], [115.184, 10.95, 40.43], [115.184, 10.8, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([109.5, 3.25, 40.7]) cube([1.15, 1.15, 8.28]);
  translate([109.5, 10.6, 40.7]) cube([1.15, 1.15, 8.28]);
  translate([117.35, 3.25, 40.7]) cube([1.15, 1.15, 8.28]);
  translate([117.35, 10.6, 40.7]) cube([1.15, 1.15, 8.28]);
  translate([111.241, 3.25, 41.55]) cube([2.218, 0.7, 0.55]);
  translate([111.241, 3.25, 44.65]) cube([2.218, 0.7, 0.45]);
  translate([114.541, 3.25, 41.55]) cube([2.218, 0.7, 0.55]);
  translate([114.541, 3.25, 44.65]) cube([2.218, 0.7, 0.45]);
  translate([111.241, 11.05, 41.55]) cube([2.218, 0.7, 0.55]);
  translate([111.241, 11.05, 44.65]) cube([2.218, 0.7, 0.45]);
  translate([114.316, 11, 44.1]) cube([2.668, 0.75, 0.65]);
  translate([109.5, 6.1, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([109.5, 6.1, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([117.8, 6.1, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([117.8, 6.1, 44.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([115.85, 7.5, 39.3]) cylinder(h=2.2, r=1.4, $fn=24);
  translate([112.285, 7.5, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 0]) circle(r=0.31, $fn=10); translate([-0.752, 0]) circle(r=0.31, $fn=10); } }
  translate([110.95, 4.7, 40.75]) cube([6.1, 5.6, 7.43]);
  translate([112.35, 5.3, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([115.65, 5.3, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([112.35, 12.35, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([115.65, 12.35, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.934, 0]) square([1.868, 1.966]); translate([0, 1.966]) circle(r=0.934, $fn=16); }
  translate([108.9, 7.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([116.45, 7.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.160, 0.350, 0.400]) {
union() {
  union() {
  translate([109.5, 3.25, 48.98]) cube([9, 8.5, 0.68]);
  polyhedron(points=[[109.5, 3.25, 49.66], [118.5, 3.25, 49.66], [118.5, 11.75, 49.66], [109.5, 11.75, 49.66], [109.5, 7.5, 51.7], [118.5, 7.5, 51.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([109.7, 7.15, 51.25]) cube([8.6, 0.7, 0.45]);
}
  translate([111, 8.62, 49.28]) cube([1.5, 1.5, 2.32]);
}
}
} }
}
