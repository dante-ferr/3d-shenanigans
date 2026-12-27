// System Diorama - Modular Keyed Building Block: bldg_apron_mid (P4, P5)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([89.4, -17.6, 16.7]) cube([10.6, 8.2, 9.12]);
  translate([89, -18, 16.7]) cube([11, 9, 1.35]);
  union() {
  translate([89.8, -17.2, 15.7]) cube([9.4, 7.4, 1.1]);
  translate([89.45, -16.2, 15.7]) cube([0.55, 1.8, 1.1]);
}
  translate([89, -18, 16.7]) cube([1.15, 1.15, 9.12]);
  translate([89, -10.15, 16.7]) cube([1.15, 1.15, 9.12]);
  translate([98.85, -18, 16.7]) cube([1.15, 1.15, 9.12]);
  translate([98.85, -10.15, 16.7]) cube([1.15, 1.15, 9.12]);
  translate([91.011, -18, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([91.011, -18, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([95.1, -18, 20.1]) cube([3.1, 0.75, 0.65]);
  translate([91.011, -9.7, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([91.011, -9.7, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([95.311, -9.7, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([95.311, -9.7, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([89, -16.259, 17.55]) cube([0.7, 2.218, 0.55]);
  translate([89, -16.259, 20.65]) cube([0.7, 2.218, 0.45]);
  translate([89, -12.959, 17.55]) cube([0.7, 2.218, 0.55]);
  translate([89, -12.959, 20.65]) cube([0.7, 2.218, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([94.5, -13.2, 15.3]) cylinder(h=2.2, r=2.9, $fn=24);
  translate([94.5, -15.6, 15.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.5755, -1.025]) circle(r=0.31, $fn=10); translate([-0.9195, 1.025]) circle(r=0.31, $fn=10); } hull() { translate([-0.9195, 1.025]) circle(r=0.31, $fn=10); translate([-0.2635, -1.025]) circle(r=0.31, $fn=10); } hull() { translate([-1.3131, -0.3075]) circle(r=0.31, $fn=10); translate([-0.5259, -0.3075]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.7175]) circle(r=0.31, $fn=10); translate([0.5259, 1.025]) circle(r=0.31, $fn=10); } hull() { translate([0.5259, 1.025]) circle(r=0.31, $fn=10); translate([1.3787, 1.025]) circle(r=0.31, $fn=10); } hull() { translate([1.3787, 1.025]) circle(r=0.31, $fn=10); translate([1.5755, 0.615]) circle(r=0.31, $fn=10); } hull() { translate([1.5755, 0.615]) circle(r=0.31, $fn=10); translate([0.2635, -1.025]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.025]) circle(r=0.31, $fn=10); translate([1.5755, -1.025]) circle(r=0.31, $fn=10); } }
  translate([90.45, -16.55, 16.75]) cube([8.1, 6.1, 8.27]);
  translate([92.35, -15.95, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([96.65, -15.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([92.35, -8.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([96.65, -8.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([88.4, -15.15, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
  translate([88.4, -11.85, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.759, 0]) square([1.518, 2.55]);
}
}
  }
  color([0.170, 0.250, 0.380]) {
union() {
  union() {
  translate([89, -18, 25.82]) cube([11, 9, 0.72]);
  polyhedron(points=[[89, -18, 26.54], [100, -18, 26.54], [100, -9, 26.54], [89, -9, 26.54], [89, -13.5, 28.7], [100, -13.5, 28.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([89.2, -13.85, 28.25]) cube([10.6, 0.7, 0.45]);
}
  translate([91, -12.27, 26.12]) cube([1.5, 1.5, 2.48]);
}
}
}
  union() {
  difference() {
    color([0.460, 0.520, 0.590]) {
union() {
  translate([100, -16.6, 16.7]) cube([7.6, 7.2, 6.6]);
  translate([100, -17, 16.7]) cube([8, 8, 1.35]);
  union() {
  translate([100.8, -16.2, 15.7]) cube([6.4, 6.4, 1.1]);
}
  translate([100, -17, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([100, -10.15, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([106.85, -17, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([106.85, -10.15, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([102.45, -17, 20.1]) cube([3.1, 0.75, 0.65]);
  translate([102.6, -9.7, 17.55]) cube([2.8, 0.7, 0.55]);
  translate([102.6, -9.7, 20.65]) cube([2.8, 0.7, 0.45]);
  translate([107.3, -14.4, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([107.3, -14.4, 20.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([104, -13, 15.3]) cylinder(h=2.2, r=2.2, $fn=20);
  translate([101.45, -15.55, 16.75]) cube([5.1, 5.1, 5.75]);
  translate([104, -14.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([104, -8.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([105.95, -13, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([100, -17, 23.3]) cube([8, 8, 0.6]);
  polyhedron(points=[[100, -17, 23.9], [108, -17, 23.9], [108, -9, 23.9], [100, -9, 23.9], [101.71, -15.29, 25.7], [106.29, -15.29, 25.7], [106.29, -10.71, 25.7], [101.71, -10.71, 25.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
}
}
}
