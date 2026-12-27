// System Diorama - Modular Keyed Building Block: bldg_stop10 (stop-10)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.280, 0.420, 0.560]) {
union() {
  translate([34.4, 38.4, 46.7]) cube([13.2, 11.2, 11]);
  translate([34, 38, 46.7]) cube([14, 12, 1.35]);
  union() {
  translate([34.8, 38.8, 45.7]) cube([12.4, 10.4, 1.1]);
  translate([34.45, 39.8, 45.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[39.3, 38.95, 45.87], [39.3, 38.8, 45.87], [39.3, 38.46, 46.15], [39.3, 38.8, 46.43], [39.3, 38.95, 46.43], [42.7, 38.95, 45.87], [42.7, 38.8, 45.87], [42.7, 38.46, 46.15], [42.7, 38.8, 46.43], [42.7, 38.95, 46.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[39.3, 49.05, 45.87], [39.3, 49.2, 45.87], [39.3, 49.54, 46.15], [39.3, 49.2, 46.43], [39.3, 49.05, 46.43], [42.7, 49.05, 45.87], [42.7, 49.2, 45.87], [42.7, 49.54, 46.15], [42.7, 49.2, 46.43], [42.7, 49.05, 46.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([34, 38, 46.7]) cube([1.15, 1.15, 11]);
  translate([34, 48.85, 46.7]) cube([1.15, 1.15, 11]);
  translate([46.85, 38, 46.7]) cube([1.15, 1.15, 11]);
  translate([46.85, 48.85, 46.7]) cube([1.15, 1.15, 11]);
  translate([34, 38, 51.95]) cube([14, 12, 0.55]);
  translate([36.7, 38, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([36.7, 38, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([42.5, 38, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([42.5, 38, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([36.7, 38, 52.25]) cube([2.8, 0.7, 0.55]);
  translate([36.7, 38, 55.35]) cube([2.8, 0.7, 0.45]);
  translate([42.5, 38, 52.25]) cube([2.8, 0.7, 0.55]);
  translate([42.5, 38, 55.35]) cube([2.8, 0.7, 0.45]);
  translate([36.7, 49.3, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([36.7, 49.3, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([42.5, 49.3, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([42.5, 49.3, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([36.7, 49.3, 52.25]) cube([2.8, 0.7, 0.55]);
  translate([36.7, 49.3, 55.35]) cube([2.8, 0.7, 0.45]);
  translate([42.5, 49.3, 52.25]) cube([2.8, 0.7, 0.55]);
  translate([42.5, 49.3, 55.35]) cube([2.8, 0.7, 0.45]);
  translate([34, 40.2, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([34, 40.2, 50.65]) cube([0.7, 2.8, 0.45]);
  translate([34, 44.85, 50.1]) cube([0.75, 3.1, 0.65]);
  translate([34, 40.2, 52.25]) cube([0.7, 2.8, 0.55]);
  translate([34, 40.2, 55.35]) cube([0.7, 2.8, 0.45]);
  translate([34, 45, 52.25]) cube([0.7, 2.8, 0.55]);
  translate([34, 45, 55.35]) cube([0.7, 2.8, 0.45]);
  translate([47.3, 40.2, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 40.2, 50.65]) cube([0.7, 2.8, 0.45]);
  translate([47.3, 45, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 45, 50.65]) cube([0.7, 2.8, 0.45]);
  translate([47.3, 40.2, 52.25]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 40.2, 55.35]) cube([0.7, 2.8, 0.45]);
  translate([47.3, 45, 52.25]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 45, 55.35]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([44.25, 44, 45.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([38.185, 44, 45.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.4667, 0.752]) circle(r=0.31, $fn=10); translate([-0.9403, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.9403, 1.175]) circle(r=0.31, $fn=10); translate([-0.9403, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.5419, -1.175]) circle(r=0.31, $fn=10); translate([-0.3387, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.175]) circle(r=0.31, $fn=10); translate([1.7675, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.7675, -1.175]) circle(r=0.31, $fn=10); translate([1.7675, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.7675, 1.175]) circle(r=0.31, $fn=10); translate([0.2635, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.175]) circle(r=0.31, $fn=10); translate([0.2635, -1.175]) circle(r=0.31, $fn=10); } }
  translate([35.45, 39.45, 46.75]) cube([11.1, 9.1, 10.15]);
  translate([38.1, 40.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([43.9, 40.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([38.1, 40.05, 52.8]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([43.9, 40.05, 52.8]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([38.1, 50.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([43.9, 50.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([38.1, 50.6, 52.8]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([43.9, 50.6, 52.8]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([33.4, 41.6, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([33.4, 46.4, 47.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([33.4, 41.6, 52.8]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([33.4, 46.4, 52.8]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([45.95, 41.6, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([45.95, 46.4, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([45.95, 41.6, 52.8]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([45.95, 46.4, 52.8]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([34, 38, 57.7]) cube([14, 12, 0.75]);
  polyhedron(points=[[34, 38, 58.45], [48, 38, 58.45], [48, 50, 58.45], [34, 50, 58.45], [35.92, 39.92, 60.16], [46.08, 39.92, 60.16], [46.08, 48.08, 60.16], [35.92, 48.08, 60.16]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([35.72, 39.72, 59.96]) cube([10.56, 8.56, 0.55]);
  polyhedron(points=[[35.92, 39.92, 60.36], [46.08, 39.92, 60.36], [46.08, 48.08, 60.36], [35.92, 48.08, 60.36], [36.88, 40.88, 60.7], [45.12, 40.88, 60.7], [45.12, 47.12, 60.7], [36.88, 47.12, 60.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([36.3, 38.15, 58.65]) cube([2.4, 2.72, 1.2312]);
  translate([36.15, 38.05, 59.5312]) cube([2.7, 2.82, 0.45]);
  translate([36.3, 47.13, 58.65]) cube([2.4, 2.72, 1.2312]);
  translate([43.3, 38.15, 58.65]) cube([2.4, 2.72, 1.2312]);
  translate([43.15, 38.05, 59.5312]) cube([2.7, 2.82, 0.45]);
  translate([43.3, 47.13, 58.65]) cube([2.4, 2.72, 1.2312]);
}
}
}
}
}
