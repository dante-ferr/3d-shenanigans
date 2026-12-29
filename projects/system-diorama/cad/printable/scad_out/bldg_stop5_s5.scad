// System Diorama - Modular Keyed Building Block: bldg_stop5_s5 (stop-5, S5)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

difference() {
  union() {
  union() {
  difference() {
    color([0.780, 0.730, 0.640]) {
union() {
  translate([134.4, 24, 40.7]) cube([13.2, 13.6, 13.8]);
  translate([134, 24, 40.7]) cube([14, 14, 1.35]);
  union() {
  translate([134.8, 24.8, 39.7]) cube([12.4, 12.4, 1.1]);
  translate([134.45, 25.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[139.3, 24.95, 39.87], [139.3, 24.8, 39.87], [139.3, 24.46, 40.15], [139.3, 24.8, 40.43], [139.3, 24.95, 40.43], [142.7, 24.95, 39.87], [142.7, 24.8, 39.87], [142.7, 24.46, 40.15], [142.7, 24.8, 40.43], [142.7, 24.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[139.3, 37.05, 39.87], [139.3, 37.2, 39.87], [139.3, 37.54, 40.15], [139.3, 37.2, 40.43], [139.3, 37.05, 40.43], [142.7, 37.05, 39.87], [142.7, 37.2, 39.87], [142.7, 37.54, 40.15], [142.7, 37.2, 40.43], [142.7, 37.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([134, 24, 40.7]) cube([1.15, 1.15, 13.8]);
  translate([134, 36.85, 40.7]) cube([1.15, 1.15, 13.8]);
  translate([146.85, 24, 40.7]) cube([1.15, 1.15, 13.8]);
  translate([146.85, 36.85, 40.7]) cube([1.15, 1.15, 13.8]);
  translate([134, 24, 47.35]) cube([14, 14, 0.55]);
  translate([136.7, 37.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([136.7, 37.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([142.5, 37.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([142.5, 37.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([136.7, 37.3, 47.65]) cube([2.8, 0.7, 0.55]);
  translate([136.7, 37.3, 50.75]) cube([2.8, 0.7, 0.45]);
  translate([142.5, 37.3, 47.65]) cube([2.8, 0.7, 0.55]);
  translate([142.5, 37.3, 50.75]) cube([2.8, 0.7, 0.45]);
  translate([134, 26.7, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([134, 26.7, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([134, 32.35, 44.1]) cube([0.75, 3.1, 0.65]);
  translate([134, 26.7, 47.65]) cube([0.7, 2.8, 0.55]);
  translate([134, 26.7, 50.75]) cube([0.7, 2.8, 0.45]);
  translate([134, 32.5, 47.65]) cube([0.7, 2.8, 0.55]);
  translate([134, 32.5, 50.75]) cube([0.7, 2.8, 0.45]);
  translate([147.3, 26.7, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([147.3, 26.7, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([147.3, 32.5, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([147.3, 32.5, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([147.3, 26.7, 47.65]) cube([0.7, 2.8, 0.55]);
  translate([147.3, 26.7, 50.75]) cube([0.7, 2.8, 0.45]);
  translate([147.3, 32.5, 47.65]) cube([0.7, 2.8, 0.55]);
  translate([147.3, 32.5, 50.75]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([140.8, 34.05, 39.3]) cylinder(h=2.2, r=2.7, $fn=24);
  translate([136.36, 31, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.752, 0.047]) circle(r=0.31, $fn=10); } hull() { translate([-0.752, 0.047]) circle(r=0.31, $fn=10); translate([0.752, 0.047]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 0.047]) circle(r=0.31, $fn=10); translate([0.752, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, -1.175]) circle(r=0.31, $fn=10); translate([-0.752, -1.175]) circle(r=0.31, $fn=10); } }
  translate([135.45, 25.45, 40.75]) cube([11.1, 11.1, 12.95]);
  translate([138.1, 38.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([143.9, 38.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([138.1, 38.6, 48.2]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([143.9, 38.6, 48.2]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([133.4, 28.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([133.4, 33.9, 41.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([133.4, 28.1, 48.2]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([133.4, 33.9, 48.2]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([145.95, 28.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([145.95, 33.9, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([145.95, 28.1, 48.2]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([145.95, 33.9, 48.2]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
}
}
  }
  color([0.430, 0.490, 0.540]) {
union() {
  union() {
  translate([134, 24, 54.5]) cube([14, 14, 0.75]);
  polyhedron(points=[[134, 24, 55.25], [148, 24, 55.25], [148, 38, 55.25], [134, 38, 55.25], [137.2775, 27.2775, 58.7], [144.7225, 27.2775, 58.7], [144.7225, 34.7225, 58.7], [137.2775, 34.7225, 58.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
  translate([136.75, 33.33, 54.8]) cube([1.5, 1.5, 3.8]);
}
}
}
  union() {
  difference() {
    color([0.740, 0.750, 0.740]) {
union() {
  translate([140.4, 14.4, 40.7]) cube([7.2, 9.6, 8.6]);
  translate([140, 14, 40.7]) cube([8, 10, 1.35]);
  union() {
  translate([140.8, 14.8, 39.7]) cube([6.4, 8.4, 1.1]);
  translate([140.45, 15.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[140.95, 17.656, 39.87], [140.8, 17.656, 39.87], [140.5, 17.656, 40.15], [140.8, 17.656, 40.43], [140.95, 17.656, 40.43], [140.95, 20.344, 39.87], [140.8, 20.344, 39.87], [140.5, 20.344, 40.15], [140.8, 20.344, 40.43], [140.95, 20.344, 40.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[147.05, 17.656, 39.87], [147.2, 17.656, 39.87], [147.5, 17.656, 40.15], [147.2, 17.656, 40.43], [147.05, 17.656, 40.43], [147.05, 20.344, 39.87], [147.2, 20.344, 39.87], [147.5, 20.344, 40.15], [147.2, 20.344, 40.43], [147.05, 20.344, 40.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([140, 14, 40.7]) cube([1.15, 1.15, 8.6]);
  translate([140, 22.85, 40.7]) cube([1.15, 1.15, 8.6]);
  translate([146.85, 14, 40.7]) cube([1.15, 1.15, 8.6]);
  translate([146.85, 22.85, 40.7]) cube([1.15, 1.15, 8.6]);
  translate([142.6, 14, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([142.6, 14, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([140, 15.876, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([140, 15.876, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([140, 19.451, 44.1]) cube([0.75, 2.898, 0.65]);
  translate([147.3, 15.876, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([147.3, 15.876, 44.65]) cube([0.7, 2.448, 0.45]);
  translate([147.3, 19.676, 41.55]) cube([0.7, 2.448, 0.55]);
  translate([147.3, 19.676, 44.65]) cube([0.7, 2.448, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([143.1, 19, 39.3]) cylinder(h=2.2, r=2.4, $fn=24);
  translate([141.45, 15.45, 40.75]) cube([5.1, 7.1, 7.75]);
  translate([144, 16.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([139.4, 17.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([139.4, 20.9, 41.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.049, 0]) square([2.098, 1.851]); translate([0, 1.851]) circle(r=1.049, $fn=16); }
  translate([145.95, 17.1, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
  translate([145.95, 20.9, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.55]);
}
}
  }
  color([0.280, 0.410, 0.400]) {
union() {
  union() {
  translate([140, 14, 49.3]) cube([8, 10, 0.6]);
  polyhedron(points=[[140, 14, 49.9], [148, 14, 49.9], [148, 24, 49.9], [140, 24, 49.9], [141.71, 15.71, 51.7], [146.29, 15.71, 51.7], [146.29, 22.29, 51.7], [141.71, 22.29, 51.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
  translate([141.25, 20.45, 49.6]) cube([1.5, 1.5, 2]);
}
}
}
}
  union() {
    translate([141.5, 22, 40.75]) cube([5, 4, 7.45]);
  }
}
