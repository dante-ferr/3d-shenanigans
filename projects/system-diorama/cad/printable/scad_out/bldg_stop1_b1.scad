// System Diorama - Modular Keyed Building Block: bldg_stop1_b1 (stop-1, B1)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([57.4, 64.4, 40.7]) cube([15.2, 9.6, 16.8]);
  translate([57, 64, 40.7]) cube([16, 10, 1.35]);
  union() {
  translate([57.8, 64.8, 39.7]) cube([14.4, 8.4, 1.1]);
  translate([57.45, 65.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[63.3, 64.95, 39.87], [63.3, 64.8, 39.87], [63.3, 64.46, 40.15], [63.3, 64.8, 40.43], [63.3, 64.95, 40.43], [66.7, 64.95, 39.87], [66.7, 64.8, 39.87], [66.7, 64.46, 40.15], [66.7, 64.8, 40.43], [66.7, 64.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[63.3, 73.05, 39.87], [63.3, 73.2, 39.87], [63.3, 73.54, 40.15], [63.3, 73.2, 40.43], [63.3, 73.05, 40.43], [66.7, 73.05, 39.87], [66.7, 73.2, 39.87], [66.7, 73.54, 40.15], [66.7, 73.2, 40.43], [66.7, 73.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([57, 64, 40.7]) cube([1.15, 1.15, 16.8]);
  translate([57, 72.85, 40.7]) cube([1.15, 1.15, 16.8]);
  translate([71.85, 64, 40.7]) cube([1.15, 1.15, 16.8]);
  translate([71.85, 72.85, 40.7]) cube([1.15, 1.15, 16.8]);
  translate([57, 64, 46.3167]) cube([16, 10, 0.55]);
  translate([59.074, 64, 41.55]) cube([2.7853, 0.7, 0.55]);
  translate([59.074, 64, 44.65]) cube([2.7853, 0.7, 0.45]);
  translate([63.45, 64, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([68.1407, 64, 41.55]) cube([2.7853, 0.7, 0.55]);
  translate([68.1407, 64, 44.65]) cube([2.7853, 0.7, 0.45]);
  translate([59.074, 64, 46.6167]) cube([2.7853, 0.7, 0.55]);
  translate([59.074, 64, 49.7167]) cube([2.7853, 0.7, 0.45]);
  translate([63.6073, 64, 46.6167]) cube([2.7853, 0.7, 0.55]);
  translate([63.6073, 64, 49.7167]) cube([2.7853, 0.7, 0.45]);
  translate([68.1407, 64, 46.6167]) cube([2.7853, 0.7, 0.55]);
  translate([68.1407, 64, 49.7167]) cube([2.7853, 0.7, 0.45]);
  translate([59.074, 64, 51.6833]) cube([2.7853, 0.7, 0.55]);
  translate([59.074, 64, 54.7833]) cube([2.7853, 0.7, 0.45]);
  translate([63.6073, 64, 51.6833]) cube([2.7853, 0.7, 0.55]);
  translate([63.6073, 64, 54.7833]) cube([2.7853, 0.7, 0.45]);
  translate([68.1407, 64, 51.6833]) cube([2.7853, 0.7, 0.55]);
  translate([68.1407, 64, 54.7833]) cube([2.7853, 0.7, 0.45]);
  translate([57, 65.876, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([57, 65.876, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([57, 69.676, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([57, 69.676, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([57, 65.876, 46.6167]) cube([0.7, 2.448, 0.55]);
  translate([57, 65.876, 49.7167]) cube([0.7, 2.448, 0.45]);
  translate([57, 69.676, 46.6167]) cube([0.7, 2.448, 0.55]);
  translate([57, 69.676, 49.7167]) cube([0.7, 2.448, 0.45]);
  translate([57, 65.876, 51.6833]) cube([0.7, 2.448, 0.55]);
  translate([57, 65.876, 54.7833]) cube([0.7, 2.448, 0.45]);
  translate([57, 69.676, 51.6833]) cube([0.7, 2.448, 0.55]);
  translate([57, 69.676, 54.7833]) cube([0.7, 2.448, 0.45]);
  translate([72.3, 65.876, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([72.3, 65.876, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([72.3, 69.676, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([72.3, 69.676, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([72.3, 65.876, 46.6167]) cube([0.7, 2.448, 0.55]);
  translate([72.3, 65.876, 49.7167]) cube([0.7, 2.448, 0.45]);
  translate([72.3, 69.676, 46.6167]) cube([0.7, 2.448, 0.55]);
  translate([72.3, 69.676, 49.7167]) cube([0.7, 2.448, 0.45]);
  translate([72.3, 65.876, 51.6833]) cube([0.7, 2.448, 0.55]);
  translate([72.3, 65.876, 54.7833]) cube([0.7, 2.448, 0.45]);
  translate([72.3, 69.676, 51.6833]) cube([0.7, 2.448, 0.55]);
  translate([72.3, 69.676, 54.7833]) cube([0.7, 2.448, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([69.25, 69, 39.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([62.185, 69, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.4512, 0.752]) circle(r=0.31, $fn=10); translate([0.0752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.0752, 1.175]) circle(r=0.31, $fn=10); translate([0.0752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.5264, -1.175]) circle(r=0.31, $fn=10); translate([0.6768, -1.175]) circle(r=0.31, $fn=10); } }
  translate([58.45, 65.45, 40.75]) cube([13.1, 7.1, 15.95]);
  translate([60.4667, 66.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([65, 66.05, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([69.5333, 66.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([60.4667, 66.05, 47.1667]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([65, 66.05, 47.1667]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([69.5333, 66.05, 47.1667]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([60.4667, 66.05, 52.2333]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([65, 66.05, 52.2333]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([69.5333, 66.05, 52.2333]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([56.4, 67.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([56.4, 70.9, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([56.4, 67.1, 47.1667]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([56.4, 70.9, 47.1667]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([56.4, 67.1, 52.2333]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([56.4, 70.9, 52.2333]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([70.95, 67.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([70.95, 70.9, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([70.95, 67.1, 47.1667]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([70.95, 70.9, 47.1667]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([70.95, 67.1, 52.2333]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([70.95, 70.9, 52.2333]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
}
}
  }
  color([0.170, 0.250, 0.380]) {
union() {
  union() {
  translate([57, 64, 57.5]) cube([16, 10, 0.75]);
  polyhedron(points=[[57, 64, 58.25], [73, 64, 58.25], [73, 74, 58.25], [57, 74, 58.25], [57, 69, 60.7], [73, 69, 60.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([57.2, 68.65, 60.25]) cube([15.6, 0.7, 0.45]);
}
  translate([60.25, 70.45, 57.8]) cube([1.5, 1.5, 2.8]);
}
}
}
  union() {
  difference() {
    color([0.280, 0.420, 0.560]) {
union() {
  translate([63.4, 74, 40.7]) cube([9.2, 4.6, 9.6]);
  translate([63, 74, 40.7]) cube([10, 5, 1.35]);
  union() {
  translate([63.7, 74.7, 39.7]) cube([8.6, 3.6, 1.1]);
  polyhedron(points=[[66.624, 74.85, 39.87], [66.624, 74.7, 39.87], [66.624, 74.4, 40.15], [66.624, 74.7, 40.43], [66.624, 74.85, 40.43], [69.376, 74.85, 39.87], [69.376, 74.7, 39.87], [69.376, 74.4, 40.15], [69.376, 74.7, 40.43], [69.376, 74.85, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[66.624, 78.15, 39.87], [66.624, 78.3, 39.87], [66.624, 78.6, 40.15], [66.624, 78.3, 40.43], [66.624, 78.15, 40.43], [69.376, 78.15, 39.87], [69.376, 78.3, 39.87], [69.376, 78.6, 40.15], [69.376, 78.3, 40.43], [69.376, 78.15, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([63, 74, 40.7]) cube([0.8, 0.8, 9.6]);
  translate([63, 78.2, 40.7]) cube([0.8, 0.8, 9.6]);
  translate([72.2, 74, 40.7]) cube([0.8, 0.8, 9.6]);
  translate([72.2, 78.2, 40.7]) cube([0.8, 0.8, 9.6]);
  translate([64.876, 78.3, 41.55]) cube([2.448, 0.7, 0.55]);
  translate([64.876, 78.3, 44.65]) cube([2.448, 0.7, 0.45]);
  translate([68.676, 78.3, 41.55]) cube([2.448, 0.7, 0.55]);
  translate([68.676, 78.3, 44.65]) cube([2.448, 0.7, 0.45]);
  translate([63, 75.475, 41.55]) cube([0.7, 2.05, 0.55]);
  translate([63, 75.475, 44.65]) cube([0.7, 2.05, 0.45]);
  translate([72.3, 75.475, 41.55]) cube([0.7, 2.05, 0.55]);
  translate([72.3, 75.475, 44.65]) cube([0.7, 2.05, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([68, 76.5, 39.3]) cylinder(h=2.2, r=1.15, $fn=20);
  translate([64.25, 75.25, 40.75]) cube([7.5, 2.5, 8.75]);
  translate([66.1, 79.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.45) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([69.9, 79.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.45) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([62.4, 76.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.45) translate([-0.675, 0]) square([1.35, 2.55]);
  translate([71.15, 76.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.45) translate([-0.675, 0]) square([1.35, 2.55]);
}
}
  }
  color([0.240, 0.290, 0.360]) {
union() {
  union() {
  translate([63, 74, 50.3]) cube([10, 5, 0.6]);
  polyhedron(points=[[63, 74, 50.9], [73, 74, 50.9], [73, 79, 50.9], [63, 79, 50.9], [63, 76.5, 52.7], [73, 76.5, 52.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([63.2, 76.15, 52.25]) cube([9.6, 0.7, 0.45]);
}
}
}
}
}
