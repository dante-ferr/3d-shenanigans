// System Diorama - Modular Keyed Building Block: bldg_stop3 (stop-3)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.850, 0.820, 0.760]) {
union() {
  translate([109.4, 64.4, 40.7]) cube([15.2, 11.2, 28.4]);
  translate([109, 64, 40.7]) cube([16, 12, 1.35]);
  union() {
  translate([109.8, 64.8, 39.7]) cube([14.4, 10.4, 1.1]);
  translate([109.45, 65.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[115.3, 64.95, 39.87], [115.3, 64.8, 39.87], [115.3, 64.46, 40.15], [115.3, 64.8, 40.43], [115.3, 64.95, 40.43], [118.7, 64.95, 39.87], [118.7, 64.8, 39.87], [118.7, 64.46, 40.15], [118.7, 64.8, 40.43], [118.7, 64.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[115.3, 75.05, 39.87], [115.3, 75.2, 39.87], [115.3, 75.54, 40.15], [115.3, 75.2, 40.43], [115.3, 75.05, 40.43], [118.7, 75.05, 39.87], [118.7, 75.2, 39.87], [118.7, 75.54, 40.15], [118.7, 75.2, 40.43], [118.7, 75.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([109, 64, 40.7]) cube([1.15, 1.15, 28.4]);
  translate([109, 74.85, 40.7]) cube([1.15, 1.15, 28.4]);
  translate([123.85, 64, 40.7]) cube([1.15, 1.15, 28.4]);
  translate([123.85, 74.85, 40.7]) cube([1.15, 1.15, 28.4]);
  translate([109, 64, 46.61]) cube([16, 12, 0.55]);
  translate([109, 64, 57.33]) cube([16, 12, 0.55]);
  translate([115.45, 64, 44.1]) cube([3.1, 0.75, 0.65]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([120, 70, 39.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([113.56, 70, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, -1.175]) circle(r=0.31, $fn=10); translate([-0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.4512, 0]) circle(r=0.31, $fn=10); translate([0.752, 0]) circle(r=0.31, $fn=10); } }
  translate([110.45, 65.45, 40.75]) cube([13.1, 9.1, 27.55]);
  translate([112.4667, 66.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([117, 66.05, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([121.5333, 66.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 66.05, 47.46]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 66.05, 52.82]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 66.05, 58.18]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([112.4667, 66.05, 63.54]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([117, 66.05, 63.54]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([121.5333, 66.05, 63.54]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([112.4667, 76.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([117, 76.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 76.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([112.4667, 76.6, 47.46]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([117, 76.6, 47.46]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 76.6, 47.46]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([112.4667, 76.6, 52.82]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([117, 76.6, 52.82]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 76.6, 52.82]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([112.4667, 76.6, 58.18]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([117, 76.6, 58.18]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([121.5333, 76.6, 58.18]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([112.4667, 76.6, 63.54]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([117, 76.6, 63.54]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([121.5333, 76.6, 63.54]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([108.4, 67.6, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 72.4, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 67.6, 47.46]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 72.4, 47.46]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 67.6, 52.82]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 72.4, 52.82]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 67.6, 58.18]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 72.4, 58.18]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([108.4, 67.6, 63.54]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([108.4, 72.4, 63.54]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([122.95, 67.6, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 72.4, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 67.6, 47.46]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 72.4, 47.46]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 67.6, 52.82]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 72.4, 52.82]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 67.6, 58.18]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 72.4, 58.18]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([122.95, 67.6, 63.54]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([122.95, 72.4, 63.54]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([110.75, 63.6, 50.2]) cube([4.5, 1.8, 5]);
}
}
  }
  color([0.430, 0.490, 0.540]) {
union() {
  union() {
  translate([109, 64, 69.1]) cube([16, 12, 0.75]);
  translate([109, 64, 69.85]) cube([16, 12, 1.8]);
  translate([112.84, 64, 71.55]) cube([8.32, 1.3, 1.15]);
  translate([112.84, 74.7, 71.55]) cube([8.32, 1.3, 1.15]);
  translate([110.1, 65.1, 71.45]) cube([13.8, 9.8, 1.05]);
}
}
}
}
}
