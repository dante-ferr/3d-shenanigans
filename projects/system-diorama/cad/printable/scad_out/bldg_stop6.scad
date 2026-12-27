// System Diorama - Modular Keyed Building Block: bldg_stop6 (stop-6)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([108.4, 1.4, 40.7]) cube([11.2, 12.2, 6.84]);
  translate([108, 1, 40.7]) cube([12, 13, 1.35]);
  union() {
  translate([108.8, 1.8, 39.7]) cube([10.4, 11.4, 1.1]);
  translate([108.45, 2.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[108.95, 5.8, 39.87], [108.8, 5.8, 39.87], [108.46, 5.8, 40.15], [108.8, 5.8, 40.43], [108.95, 5.8, 40.43], [108.95, 9.2, 39.87], [108.8, 9.2, 39.87], [108.46, 9.2, 40.15], [108.8, 9.2, 40.43], [108.95, 9.2, 40.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[119.05, 5.8, 39.87], [119.2, 5.8, 39.87], [119.54, 5.8, 40.15], [119.2, 5.8, 40.43], [119.05, 5.8, 40.43], [119.05, 9.2, 39.87], [119.2, 9.2, 39.87], [119.54, 9.2, 40.15], [119.2, 9.2, 40.43], [119.05, 9.2, 40.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([108, 1, 40.7]) cube([1.15, 1.15, 6.84]);
  translate([108, 12.85, 40.7]) cube([1.15, 1.15, 6.84]);
  translate([118.85, 1, 40.7]) cube([1.15, 1.15, 6.84]);
  translate([118.85, 12.85, 40.7]) cube([1.15, 1.15, 6.84]);
  translate([110.2, 1, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([110.2, 1, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([115, 1, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([115, 1, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([110.2, 13.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([110.2, 13.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([114.85, 13.25, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([108, 3.45, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([108, 3.45, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([108, 8.75, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([108, 8.75, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([119.3, 3.45, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([119.3, 3.45, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([119.3, 8.75, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([119.3, 8.75, 44.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([114, 9.2, 39.3]) cylinder(h=2.2, r=2.9, $fn=24);
  translate([110.8, 9.2, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, -1.175]) circle(r=0.31, $fn=10); translate([0.752, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 0]) circle(r=0.31, $fn=10); translate([-0.752, 0]) circle(r=0.31, $fn=10); } }
  translate([109.45, 2.45, 40.75]) cube([9.1, 10.1, 5.99]);
  translate([111.6, 3.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([116.4, 3.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([111.6, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([116.4, 14.6, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([107.4, 4.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([107.4, 10.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([117.95, 4.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([117.95, 10.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.160, 0.350, 0.400]) {
union() {
  union() {
  translate([108, 1, 47.54]) cube([12, 13, 0.75]);
  polyhedron(points=[[108, 1, 48.29], [120, 1, 48.29], [120, 14, 48.29], [108, 14, 48.29], [108, 7.5, 51.7], [120, 7.5, 51.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([108.2, 7.15, 51.25]) cube([11.6, 0.7, 0.45]);
}
  translate([110.25, 9.61, 47.84]) cube([1.5, 1.5, 3.76]);
}
}
}
}
