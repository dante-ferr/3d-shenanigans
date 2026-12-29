// System Diorama - Modular Keyed Building Block: bldg_fillers_west (B, W8)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { union() {
  difference() {
    color([0.800, 0.650, 0.360]) {
union() {
  translate([4.1, 3.85, 46.7]) cube([12.2, 6.7, 9.6]);
  translate([3.7, 3.45, 46.7]) cube([13, 7.5, 1.35]);
  union() {
  translate([4.5, 4.25, 45.7]) cube([11.4, 5.9, 1.1]);
  translate([4.15, 5.25, 45.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[8.5, 4.4, 45.87], [8.5, 4.25, 45.87], [8.5, 3.95, 46.15], [8.5, 4.25, 46.43], [8.5, 4.4, 46.43], [11.9, 4.4, 45.87], [11.9, 4.25, 45.87], [11.9, 3.95, 46.15], [11.9, 4.25, 46.43], [11.9, 4.4, 46.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[8.5, 10, 45.87], [8.5, 10.15, 45.87], [8.5, 10.45, 46.15], [8.5, 10.15, 46.43], [8.5, 10, 46.43], [11.9, 10, 45.87], [11.9, 10.15, 45.87], [11.9, 10.45, 46.15], [11.9, 10.15, 46.43], [11.9, 10, 46.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([3.7, 3.45, 46.7]) cube([1.15, 1.15, 9.6]);
  translate([3.7, 9.8, 46.7]) cube([1.15, 1.15, 9.6]);
  translate([15.55, 3.45, 46.7]) cube([1.15, 1.15, 9.6]);
  translate([15.55, 9.8, 46.7]) cube([1.15, 1.15, 9.6]);
  translate([6.15, 3.45, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([6.15, 3.45, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([11.45, 3.45, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([11.45, 3.45, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([6.15, 10.25, 47.55]) cube([2.8, 0.7, 0.55]);
  translate([6.15, 10.25, 50.65]) cube([2.8, 0.7, 0.45]);
  translate([11.3, 10.2, 50.1]) cube([3.1, 0.75, 0.65]);
  translate([3.7, 5.8, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([3.7, 5.8, 50.65]) cube([0.7, 2.8, 0.45]);
  translate([16, 5.8, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([16, 5.8, 50.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([12.3981, 7.45, 45.3]) cylinder(h=2.2, r=2.35, $fn=24);
  translate([7.184, 7.2, 45.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, 1.175]) circle(r=0.31, $fn=10); translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); } hull() { translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); translate([-0.2635, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.5643, 0.752]) circle(r=0.31, $fn=10); translate([1.0907, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.0907, 1.175]) circle(r=0.31, $fn=10); translate([1.0907, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.4891, -1.175]) circle(r=0.31, $fn=10); translate([1.6923, -1.175]) circle(r=0.31, $fn=10); } }
  translate([5.15, 4.9, 46.75]) cube([10.1, 4.6, 8.75]);
  translate([7.55, 5.5, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([12.85, 5.5, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([7.55, 11.55, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([12.85, 11.55, 47.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([3.1, 7.2, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([14.65, 7.2, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.180, 0.200, 0.240]) {
union() {
  union() {
  translate([3.7, 3.45, 56.3]) cube([13, 7.5, 0.6]);
  polyhedron(points=[[3.7, 3.45, 56.9], [16.7, 3.45, 56.9], [16.7, 10.95, 56.9], [3.7, 10.95, 56.9], [3.7, 7.2, 58.7], [16.7, 7.2, 58.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([3.9, 6.85, 58.25]) cube([12.6, 0.7, 0.45]);
}
  translate([6.2, 8.1, 56.6]) cube([1.5, 1.5, 2]);
}
}
} }
  union() {
  difference() {
    color([0.550, 0.670, 0.740]) {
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
  translate([38.45, 8, 45.3]) cylinder(h=2.2, r=1.2, $fn=24);
  translate([42.515, 6.5, 45.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, 1.175]) circle(r=0.31, $fn=10); translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.4366, -1.175]) circle(r=0.31, $fn=10); translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); } hull() { translate([-1.0155, 0.188]) circle(r=0.31, $fn=10); translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.5944, -1.175]) circle(r=0.31, $fn=10); translate([-0.2635, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.8225]) circle(r=0.31, $fn=10); translate([0.5643, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.5643, 1.175]) circle(r=0.31, $fn=10); translate([1.5419, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.5419, 1.175]) circle(r=0.31, $fn=10); translate([1.7675, 0.705]) circle(r=0.31, $fn=10); } hull() { translate([1.7675, 0.705]) circle(r=0.31, $fn=10); translate([0.2635, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.175]) circle(r=0.31, $fn=10); translate([1.7675, -1.175]) circle(r=0.31, $fn=10); } }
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
  color([0.210, 0.260, 0.350]) {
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
