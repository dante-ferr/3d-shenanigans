// System Diorama - Modular Keyed Building Block: bldg_tower (T)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.440, 0.580, 0.520]) {
union() {
  translate([109.4, 45.4, 40.7]) cube([7.2, 7.2, 24.08]);
  translate([109, 45, 40.7]) cube([8, 8, 1.35]);
  union() {
  translate([109.8, 45.8, 39.7]) cube([6.4, 6.4, 1.1]);
  translate([109.45, 46.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[111.976, 45.95, 39.87], [111.976, 45.8, 39.87], [111.976, 45.5, 40.15], [111.976, 45.8, 40.43], [111.976, 45.95, 40.43], [114.024, 45.95, 39.87], [114.024, 45.8, 39.87], [114.024, 45.5, 40.15], [114.024, 45.8, 40.43], [114.024, 45.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[111.976, 52.05, 39.87], [111.976, 52.2, 39.87], [111.976, 52.5, 40.15], [111.976, 52.2, 40.43], [111.976, 52.05, 40.43], [114.024, 52.05, 39.87], [114.024, 52.2, 39.87], [114.024, 52.5, 40.15], [114.024, 52.2, 40.43], [114.024, 52.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([109, 45, 40.7]) cube([1.15, 1.15, 24.08]);
  translate([109, 51.85, 40.7]) cube([1.15, 1.15, 24.08]);
  translate([115.85, 45, 40.7]) cube([1.15, 1.15, 24.08]);
  translate([115.85, 51.85, 40.7]) cube([1.15, 1.15, 24.08]);
  translate([109, 45, 46.87]) cube([8, 8, 0.55]);
  translate([109, 45, 52.49]) cube([8, 8, 0.55]);
  translate([109, 45, 58.11]) cube([8, 8, 0.55]);
  translate([111.6, 45, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([111.6, 45, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([111.6, 45, 47.17]) cube([2.8, 0.7, 0.55]);
  translate([111.6, 45, 50.27]) cube([2.8, 0.7, 0.45]);
  translate([111.6, 45, 52.79]) cube([2.8, 0.7, 0.55]);
  translate([111.6, 45, 55.89]) cube([2.8, 0.7, 0.45]);
  translate([111.6, 45, 58.41]) cube([2.8, 0.7, 0.55]);
  translate([111.6, 45, 61.969]) cube([2.8, 0.7, 0.45]);
  translate([111.6, 52.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([111.6, 52.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([111.6, 52.3, 58.41]) cube([2.8, 0.7, 0.55]);
  translate([111.6, 52.3, 61.969]) cube([2.8, 0.7, 0.45]);
  translate([109, 47.6, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([109, 47.6, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([109, 47.6, 47.17]) cube([0.7, 2.8, 0.55]);
  translate([109, 47.6, 50.27]) cube([0.7, 2.8, 0.45]);
  translate([109, 47.6, 52.79]) cube([0.7, 2.8, 0.55]);
  translate([109, 47.6, 55.89]) cube([0.7, 2.8, 0.45]);
  translate([109, 47.6, 58.41]) cube([0.7, 2.8, 0.55]);
  translate([109, 47.6, 61.969]) cube([0.7, 2.8, 0.45]);
  translate([116.3, 47.6, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([116.3, 47.6, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([116.3, 47.6, 47.17]) cube([0.7, 2.8, 0.55]);
  translate([116.3, 47.6, 50.27]) cube([0.7, 2.8, 0.45]);
  translate([116.3, 47.6, 52.79]) cube([0.7, 2.8, 0.55]);
  translate([116.3, 47.6, 55.89]) cube([0.7, 2.8, 0.45]);
  translate([116.3, 47.6, 58.41]) cube([0.7, 2.8, 0.55]);
  translate([116.3, 47.6, 61.969]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([112, 49.2, 39.3]) cylinder(h=2.2, r=1.4, $fn=24);
  translate([114.89, 49, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.7008, 1.095]) circle(r=0.31, $fn=10); translate([0.7008, 1.095]) circle(r=0.31, $fn=10); } hull() { translate([0, 1.095]) circle(r=0.31, $fn=10); translate([0, -1.095]) circle(r=0.31, $fn=10); } }
  translate([110.45, 46.45, 40.75]) cube([5.1, 5.1, 23.23]);
  translate([113, 47.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([113, 47.05, 47.72]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([113, 47.05, 53.34]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([113, 47.05, 58.96]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.959]); translate([0, 1.959]) circle(r=1.05, $fn=16); }
  translate([113, 53.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([113, 53.6, 58.96]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.959]); translate([0, 1.959]) circle(r=1.05, $fn=16); }
  translate([108.4, 49, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([108.4, 49, 47.72]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([108.4, 49, 53.34]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([108.4, 49, 58.96]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.959]); translate([0, 1.959]) circle(r=1.05, $fn=16); }
  translate([114.95, 49, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([114.95, 49, 47.72]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([114.95, 49, 53.34]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([114.95, 49, 58.96]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.959]); translate([0, 1.959]) circle(r=1.05, $fn=16); }
  translate([110.75, 51.6, 50.2]) cube([4.5, 1.8, 5]);
  translate([0, 45.28, 0]) rotate([90, 0, 0]) linear_extrude(height=0.40) union() { union() {
  hull() { translate([109.62, 43.3]) circle(r=0.225, $fn=12); translate([109.62, 61.98]) circle(r=0.225, $fn=12); }
  translate([109.62, 43.3]) circle(r=0.42, $fn=16);
  translate([109.62, 61.98]) circle(r=0.42, $fn=16);
}
union() {
  hull() { translate([116.38, 43.3]) circle(r=0.225, $fn=12); translate([116.38, 61.98]) circle(r=0.225, $fn=12); }
  translate([116.38, 43.3]) circle(r=0.42, $fn=16);
  translate([116.38, 61.98]) circle(r=0.42, $fn=16);
} }
  translate([108.88, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.40) union() { union() {
  hull() { translate([45.62, 45.1]) circle(r=0.225, $fn=12); translate([45.62, 60.18]) circle(r=0.225, $fn=12); }
  translate([45.62, 45.1]) circle(r=0.42, $fn=16);
  translate([45.62, 60.18]) circle(r=0.42, $fn=16);
}
union() {
  hull() { translate([52.38, 45.1]) circle(r=0.225, $fn=12); translate([52.38, 60.18]) circle(r=0.225, $fn=12); }
  translate([52.38, 45.1]) circle(r=0.42, $fn=16);
  translate([52.38, 60.18]) circle(r=0.42, $fn=16);
} }
  translate([116.72, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.40) union() { union() {
  hull() { translate([45.62, 45.1]) circle(r=0.225, $fn=12); translate([45.62, 60.18]) circle(r=0.225, $fn=12); }
  translate([45.62, 45.1]) circle(r=0.42, $fn=16);
  translate([45.62, 60.18]) circle(r=0.42, $fn=16);
}
union() {
  hull() { translate([52.38, 45.1]) circle(r=0.225, $fn=12); translate([52.38, 60.18]) circle(r=0.225, $fn=12); }
  translate([52.38, 45.1]) circle(r=0.42, $fn=16);
  translate([52.38, 60.18]) circle(r=0.42, $fn=16);
} }
}
}
  }
  color([0.240, 0.480, 0.440]) {
union() {
  union() {
  translate([109, 45, 64.78]) cube([8, 8, 0.75]);
  polyhedron(points=[[109, 45, 65.53], [117, 45, 65.53], [117, 53, 65.53], [109, 53, 65.53], [111.6945, 47.6945, 68.7], [114.3055, 47.6945, 68.7], [114.3055, 50.3055, 68.7], [111.6945, 50.3055, 68.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([111.4945, 47.4945, 68.1]) cube([3.011, 3.011, 0.6]);
}
}
}
}
}
