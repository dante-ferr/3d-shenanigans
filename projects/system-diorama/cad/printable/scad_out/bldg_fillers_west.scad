// System Diorama - Modular Keyed Building Block: bldg_fillers_west (B, W8)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.370, 0.520, 0.570]) {
union() {
  translate([3.4, 3.4, 46.7]) cube([15.2, 8.2, 9.12]);
  translate([3, 3, 46.7]) cube([16, 9, 1.35]);
  union() {
  translate([3.8, 3.8, 45.7]) cube([14.4, 7.4, 1.1]);
  translate([3.45, 4.8, 45.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[9.3, 3.95, 45.87], [9.3, 3.8, 45.87], [9.3, 3.46, 46.15], [9.3, 3.8, 46.43], [9.3, 3.95, 46.43], [12.7, 3.95, 45.87], [12.7, 3.8, 45.87], [12.7, 3.46, 46.15], [12.7, 3.8, 46.43], [12.7, 3.95, 46.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[9.3, 11.05, 45.87], [9.3, 11.2, 45.87], [9.3, 11.54, 46.15], [9.3, 11.2, 46.43], [9.3, 11.05, 46.43], [12.7, 11.05, 45.87], [12.7, 11.2, 45.87], [12.7, 11.54, 46.15], [12.7, 11.2, 46.43], [12.7, 11.05, 46.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([3, 3, 46.7]) cube([1.15, 1.15, 9.12]);
  translate([3, 10.85, 46.7]) cube([1.15, 1.15, 9.12]);
  translate([17.85, 3, 46.7]) cube([1.15, 1.15, 9.12]);
  translate([17.85, 10.85, 46.7]) cube([1.15, 1.15, 9.12]);
  translate([5.074, 3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([5.074, 3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([9.6073, 3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([9.6073, 3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([14.1407, 3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([14.1407, 3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([5.074, 11.3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([5.074, 11.3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([9.45, 11.25, 50.1]) cube([3.1, 0.75, 0.65]);
  translate([14.1407, 11.3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([14.1407, 11.3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([3, 4.741, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([3, 4.741, 50.65]) cube([0.7, 2.218, 0.45]);
  translate([3, 8.041, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([3, 8.041, 50.65]) cube([0.7, 2.218, 0.45]);
  translate([18.3, 4.741, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([18.3, 4.741, 50.65]) cube([0.7, 2.218, 0.45]);
  translate([18.3, 8.041, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([18.3, 8.041, 50.65]) cube([0.7, 2.218, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([15.25, 7.5, 45.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([8.185, 7.5, 45.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, 1.175]) circle(r=0.31, $fn=10); translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); } hull() { translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); translate([-0.2635, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.5643, 0.752]) circle(r=0.31, $fn=10); translate([1.0907, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.0907, 1.175]) circle(r=0.31, $fn=10); translate([1.0907, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.4891, -1.175]) circle(r=0.31, $fn=10); translate([1.6923, -1.175]) circle(r=0.31, $fn=10); } }
  translate([4.45, 4.45, 46.75]) cube([13.1, 6.1, 8.27]);
  translate([6.4667, 5.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([11, 5.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([15.5333, 5.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([6.4667, 12.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([11, 12.6, 47.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([15.5333, 12.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.0427, 0]) square([2.0853, 2.55]);
  translate([2.4, 5.85, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([2.4, 9.15, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([16.95, 5.85, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([16.95, 9.15, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([3, 3, 55.82]) cube([16, 9, 0.72]);
  polyhedron(points=[[3, 3, 56.54], [19, 3, 56.54], [19, 12, 56.54], [3, 12, 56.54], [3, 7.5, 58.7], [19, 7.5, 58.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([3.2, 7.15, 58.25]) cube([15.6, 0.7, 0.45]);
}
  translate([6.25, 8.73, 56.12]) cube([1.5, 1.5, 2.48]);
}
}
}
  union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([36.4, 2.4, 46.7]) cube([9.2, 8.2, 8.3]);
  translate([36, 2, 46.7]) cube([10, 9, 1.35]);
  union() {
  translate([36.8, 2.8, 45.7]) cube([8.4, 7.4, 1.1]);
  translate([36.45, 3.8, 45.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[39.656, 2.95, 45.87], [39.656, 2.8, 45.87], [39.656, 2.46, 46.15], [39.656, 2.8, 46.43], [39.656, 2.95, 46.43], [42.344, 2.95, 45.87], [42.344, 2.8, 45.87], [42.344, 2.46, 46.15], [42.344, 2.8, 46.43], [42.344, 2.95, 46.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[39.656, 10.05, 45.87], [39.656, 10.2, 45.87], [39.656, 10.54, 46.15], [39.656, 10.2, 46.43], [39.656, 10.05, 46.43], [42.344, 10.05, 45.87], [42.344, 10.2, 45.87], [42.344, 10.54, 46.15], [42.344, 10.2, 46.43], [42.344, 10.05, 46.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([36, 2, 46.7]) cube([1.15, 1.15, 8.3]);
  translate([36, 9.85, 46.7]) cube([1.15, 1.15, 8.3]);
  translate([44.85, 2, 46.7]) cube([1.15, 1.15, 8.3]);
  translate([44.85, 9.85, 46.7]) cube([1.15, 1.15, 8.3]);
  translate([37.876, 2, 47.55]) cube([2.448, 0.7, 0.55]);
  translate([37.876, 2, 50.65]) cube([2.448, 0.7, 0.45]);
  translate([41.676, 2, 47.55]) cube([2.448, 0.7, 0.55]);
  translate([41.676, 2, 50.65]) cube([2.448, 0.7, 0.45]);
  translate([37.876, 10.3, 47.55]) cube([2.448, 0.7, 0.55]);
  translate([37.876, 10.3, 50.65]) cube([2.448, 0.7, 0.45]);
  translate([41.451, 10.25, 50.1]) cube([2.898, 0.75, 0.65]);
  translate([36, 3.741, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([36, 3.741, 50.65]) cube([0.7, 2.218, 0.45]);
  translate([36, 7.041, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([36, 7.041, 50.65]) cube([0.7, 2.218, 0.45]);
  translate([45.3, 3.741, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([45.3, 3.741, 50.65]) cube([0.7, 2.218, 0.45]);
  translate([45.3, 7.041, 47.55]) cube([0.7, 2.218, 0.55]);
  translate([45.3, 7.041, 50.65]) cube([0.7, 2.218, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([43.55, 6.5, 45.3]) cylinder(h=2.2, r=1.2, $fn=24);
  translate([39.485, 6.5, 45.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, 1.175]) circle(r=0.31, $fn=10); translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); } hull() { translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); translate([-0.2635, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.8225]) circle(r=0.31, $fn=10); translate([0.5643, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.5643, 1.175]) circle(r=0.31, $fn=10); translate([1.5419, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.5419, 1.175]) circle(r=0.31, $fn=10); translate([1.7675, 0.705]) circle(r=0.31, $fn=10); } hull() { translate([1.7675, 0.705]) circle(r=0.31, $fn=10); translate([0.2635, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.175]) circle(r=0.31, $fn=10); translate([1.7675, -1.175]) circle(r=0.31, $fn=10); } }
  translate([37.45, 3.45, 46.75]) cube([7.1, 6.1, 7.45]);
  translate([39.1, 4.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([42.9, 4.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([39.1, 11.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([42.9, 11.6, 47.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.049, 0]) square([2.098, 1.851]); translate([0, 1.851]) circle(r=1.049, $fn=16); }
  translate([35.4, 4.85, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([35.4, 8.15, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([43.95, 4.85, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([43.95, 8.15, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
}
}
  }
  color([0.170, 0.250, 0.380]) {
union() {
  union() {
  translate([36, 2, 55]) cube([10, 9, 0.675]);
  polyhedron(points=[[36, 2, 55.675], [46, 2, 55.675], [46, 11, 55.675], [36, 11, 55.675], [37.9237, 3.9238, 57.7], [44.0763, 3.9238, 57.7], [44.0763, 9.0762, 57.7], [37.9237, 9.0762, 57.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
  translate([37.75, 7.73, 55.3]) cube([1.5, 1.5, 2.3]);
}
}
}
}
