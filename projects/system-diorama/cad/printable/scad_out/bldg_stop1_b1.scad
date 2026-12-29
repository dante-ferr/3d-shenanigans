// System Diorama - Modular Keyed Building Block: bldg_stop1_b1 (stop-1)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { union() {
  difference() {
    color([0.550, 0.670, 0.740]) {
union() {
  translate([58.4, 67.4, 40.7]) cube([13.2, 8.2, 17.12]);
  translate([58, 67, 40.7]) cube([14, 9, 1.35]);
  union() {
  translate([58.8, 67.8, 39.7]) cube([12.4, 7.4, 1.1]);
  translate([58.45, 68.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[63.3, 67.95, 39.87], [63.3, 67.8, 39.87], [63.3, 67.46, 40.15], [63.3, 67.8, 40.43], [63.3, 67.95, 40.43], [66.7, 67.95, 39.87], [66.7, 67.8, 39.87], [66.7, 67.46, 40.15], [66.7, 67.8, 40.43], [66.7, 67.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[63.3, 75.05, 39.87], [63.3, 75.2, 39.87], [63.3, 75.54, 40.15], [63.3, 75.2, 40.43], [63.3, 75.05, 40.43], [66.7, 75.05, 39.87], [66.7, 75.2, 39.87], [66.7, 75.54, 40.15], [66.7, 75.2, 40.43], [66.7, 75.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([58, 67, 40.7]) cube([1.15, 1.15, 17.12]);
  translate([58, 74.85, 40.7]) cube([1.15, 1.15, 17.12]);
  translate([70.85, 67, 40.7]) cube([1.15, 1.15, 17.12]);
  translate([70.85, 74.85, 40.7]) cube([1.15, 1.15, 17.12]);
  translate([58, 67, 46.4233]) cube([14, 9, 0.55]);
  translate([60.7, 67, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([60.7, 67, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([66.35, 67, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([60.7, 67, 46.7233]) cube([2.8, 0.7, 0.55]);
  translate([60.7, 67, 49.8233]) cube([2.8, 0.7, 0.45]);
  translate([66.5, 67, 46.7233]) cube([2.8, 0.7, 0.55]);
  translate([66.5, 67, 49.8233]) cube([2.8, 0.7, 0.45]);
  translate([60.7, 67, 51.8967]) cube([2.8, 0.7, 0.55]);
  translate([60.7, 67, 54.9967]) cube([2.8, 0.7, 0.45]);
  translate([66.5, 67, 51.8967]) cube([2.8, 0.7, 0.55]);
  translate([66.5, 67, 54.9967]) cube([2.8, 0.7, 0.45]);
  translate([60.7, 75.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([60.7, 75.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([66.5, 75.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([66.5, 75.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([60.7, 75.3, 46.7233]) cube([2.8, 0.7, 0.55]);
  translate([60.7, 75.3, 49.8233]) cube([2.8, 0.7, 0.45]);
  translate([66.5, 75.3, 46.7233]) cube([2.8, 0.7, 0.55]);
  translate([66.5, 75.3, 49.8233]) cube([2.8, 0.7, 0.45]);
  translate([60.7, 75.3, 51.8967]) cube([2.8, 0.7, 0.55]);
  translate([60.7, 75.3, 54.9967]) cube([2.8, 0.7, 0.45]);
  translate([66.5, 75.3, 51.8967]) cube([2.8, 0.7, 0.55]);
  translate([66.5, 75.3, 54.9967]) cube([2.8, 0.7, 0.45]);
  translate([58, 68.741, 41.55]) cube([0.7, 2.218, 0.55]);
  translate([58, 68.741, 44.65]) cube([0.7, 2.218, 0.45]);
  translate([58, 72.041, 41.55]) cube([0.7, 2.218, 0.55]);
  translate([58, 72.041, 44.65]) cube([0.7, 2.218, 0.45]);
  translate([58, 68.741, 46.7233]) cube([0.7, 2.218, 0.55]);
  translate([58, 68.741, 49.8233]) cube([0.7, 2.218, 0.45]);
  translate([58, 72.041, 46.7233]) cube([0.7, 2.218, 0.55]);
  translate([58, 72.041, 49.8233]) cube([0.7, 2.218, 0.45]);
  translate([58, 68.741, 51.8967]) cube([0.7, 2.218, 0.55]);
  translate([58, 68.741, 54.9967]) cube([0.7, 2.218, 0.45]);
  translate([58, 72.041, 51.8967]) cube([0.7, 2.218, 0.55]);
  translate([58, 72.041, 54.9967]) cube([0.7, 2.218, 0.45]);
  translate([71.3, 68.741, 41.55]) cube([0.7, 2.218, 0.55]);
  translate([71.3, 68.741, 44.65]) cube([0.7, 2.218, 0.45]);
  translate([71.3, 72.041, 41.55]) cube([0.7, 2.218, 0.55]);
  translate([71.3, 72.041, 44.65]) cube([0.7, 2.218, 0.45]);
  translate([71.3, 68.741, 46.7233]) cube([0.7, 2.218, 0.55]);
  translate([71.3, 68.741, 49.8233]) cube([0.7, 2.218, 0.45]);
  translate([71.3, 72.041, 46.7233]) cube([0.7, 2.218, 0.55]);
  translate([71.3, 72.041, 49.8233]) cube([0.7, 2.218, 0.45]);
  translate([71.3, 68.741, 51.8967]) cube([0.7, 2.218, 0.55]);
  translate([71.3, 68.741, 54.9967]) cube([0.7, 2.218, 0.45]);
  translate([71.3, 72.041, 51.8967]) cube([0.7, 2.218, 0.55]);
  translate([71.3, 72.041, 54.9967]) cube([0.7, 2.218, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([67.9249, 70.966, 39.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([62.0224, 71.5, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.4512, 0.752]) circle(r=0.31, $fn=10); translate([0.0752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.0752, 1.175]) circle(r=0.31, $fn=10); translate([0.0752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.5264, -1.175]) circle(r=0.31, $fn=10); translate([0.6768, -1.175]) circle(r=0.31, $fn=10); } }
  translate([59.45, 68.45, 40.75]) cube([11.1, 6.1, 16.27]);
  translate([62.1, 69.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.9, 69.05, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([62.1, 69.05, 47.2733]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.9, 69.05, 47.2733]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([62.1, 69.05, 52.4467]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.9, 69.05, 52.4467]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([62.1, 76.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.9, 76.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([62.1, 76.6, 47.2733]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.9, 76.6, 47.2733]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([62.1, 76.6, 52.4467]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([67.9, 76.6, 52.4467]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([57.4, 69.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([57.4, 73.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([57.4, 69.85, 47.2733]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([57.4, 73.15, 47.2733]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([57.4, 69.85, 52.4467]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([57.4, 73.15, 52.4467]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([69.95, 69.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([69.95, 73.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([69.95, 69.85, 47.2733]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([69.95, 73.15, 47.2733]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([69.95, 69.85, 52.4467]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([69.95, 73.15, 52.4467]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
}
}
  }
  color([0.210, 0.260, 0.350]) {
union() {
  union() {
  translate([58, 67, 57.82]) cube([14, 9, 0.72]);
  polyhedron(points=[[58, 67, 58.54], [72, 67, 58.54], [72, 76, 58.54], [58, 76, 58.54], [58, 71.5, 60.7], [72, 71.5, 60.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([58.2, 71.15, 60.25]) cube([13.6, 0.7, 0.45]);
}
  translate([60.75, 72.73, 58.12]) cube([1.5, 1.5, 2.48]);
}
}
} }
}
