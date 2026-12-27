// System Diorama - Modular Keyed Building Block: bldg_court_n9e9 (N9, E9)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.460, 0.520, 0.590]) {
union() {
  translate([59.4, 40.4, 40.7]) cube([10.6, 6.2, 8.6]);
  translate([59, 40, 40.7]) cube([11, 7, 1.35]);
  union() {
  translate([59.8, 40.8, 39.7]) cube([9.4, 5.4, 1.1]);
}
  translate([59, 40, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([59, 45.88, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([68.88, 40, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([68.88, 45.88, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([61.011, 40, 41.55]) cube([2.678, 0.7, 0.55]);
  translate([61.011, 40, 44.65]) cube([2.678, 0.7, 0.45]);
  translate([65.1, 40, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([61.011, 46.3, 41.55]) cube([2.678, 0.7, 0.55]);
  translate([61.011, 46.3, 44.65]) cube([2.678, 0.7, 0.45]);
  translate([65.311, 46.3, 41.55]) cube([2.678, 0.7, 0.55]);
  translate([65.311, 46.3, 44.65]) cube([2.678, 0.7, 0.45]);
  translate([59, 42.1, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([59, 42.1, 44.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([66, 43.5, 39.3]) cylinder(h=2.2, r=2.15, $fn=24);
  translate([61.4, 43.5, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([0.704, 1.1]) circle(r=0.31, $fn=10); translate([-0.704, 1.1]) circle(r=0.31, $fn=10); } hull() { translate([-0.704, 1.1]) circle(r=0.31, $fn=10); translate([-0.704, -1.1]) circle(r=0.31, $fn=10); } hull() { translate([-0.704, -1.1]) circle(r=0.31, $fn=10); translate([0.704, -1.1]) circle(r=0.31, $fn=10); } }
  translate([60.45, 41.45, 40.75]) cube([8.1, 4.1, 7.75]);
  translate([62.35, 42.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([66.65, 42.05, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([62.35, 47.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([66.65, 47.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([58.4, 43.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([59, 40, 49.3]) cube([11, 7, 0.6]);
  polyhedron(points=[[59, 40, 49.9], [70, 40, 49.9], [70, 47, 49.9], [59, 47, 49.9], [59, 43.5, 51.7], [70, 43.5, 51.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([59.2, 43.15, 51.25]) cube([10.6, 0.7, 0.45]);
}
  translate([61, 44.29, 49.6]) cube([1.5, 1.5, 2]);
}
}
}
  union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([70, 43.4, 40.7]) cube([6.6, 9.2, 7.6]);
  translate([70, 43, 40.7]) cube([7, 10, 1.35]);
  union() {
  translate([70.8, 43.8, 39.7]) cube([5.4, 8.4, 1.1]);
}
  translate([70, 43, 40.7]) cube([1.12, 1.12, 7.6]);
  translate([70, 51.88, 40.7]) cube([1.12, 1.12, 7.6]);
  translate([75.88, 43, 40.7]) cube([1.12, 1.12, 7.6]);
  translate([75.88, 51.88, 40.7]) cube([1.12, 1.12, 7.6]);
  translate([72.1, 43, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([72.1, 43, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([72.1, 52.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([72.1, 52.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([76.3, 44.876, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([76.3, 44.876, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([76.25, 48.451, 44.1]) cube([0.75, 2.898, 0.65]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([73.5, 48, 39.3]) cylinder(h=2.2, r=1.95, $fn=20);
  translate([71.45, 44.45, 40.75]) cube([4.1, 7.1, 6.75]);
  translate([73.5, 45.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([73.5, 53.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([74.95, 46.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([74.95, 49.9, 41.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.049, 0]) square([2.098, 1.851]); translate([0, 1.851]) circle(r=1.049, $fn=16); }
}
}
  }
  color([0.240, 0.290, 0.360]) {
union() {
  union() {
  translate([70, 43, 48.3]) cube([7, 10, 0.6]);
  polyhedron(points=[[70, 43, 48.9], [77, 43, 48.9], [77, 53, 48.9], [70, 53, 48.9], [71.71, 44.71, 50.7], [75.29, 44.71, 50.7], [75.29, 51.29, 50.7], [71.71, 51.29, 50.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
}
}
}
