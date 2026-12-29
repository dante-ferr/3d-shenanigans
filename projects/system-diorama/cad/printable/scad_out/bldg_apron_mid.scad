// System Diorama - Modular Keyed Building Block: bldg_apron_mid (P4, P5)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  translate([95, -14.5, 0]) rotate([0, 0, 20]) translate([-95, 14.5, 0]) { union() {
  difference() {
    color([0.740, 0.750, 0.740]) {
union() {
  translate([89.9, -17.6, 16.7]) cube([10.2, 6.2, 9.6]);
  translate([89.5, -18, 16.7]) cube([11, 7, 1.35]);
  union() {
  translate([90.3, -17.2, 15.7]) cube([9.4, 5.4, 1.1]);
  polyhedron(points=[[93.496, -17.05, 15.87], [93.496, -17.2, 15.87], [93.496, -17.5, 16.15], [93.496, -17.2, 16.43], [93.496, -17.05, 16.43], [96.504, -17.05, 15.87], [96.504, -17.2, 15.87], [96.504, -17.5, 16.15], [96.504, -17.2, 16.43], [96.504, -17.05, 16.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[93.496, -11.95, 15.87], [93.496, -11.8, 15.87], [93.496, -11.5, 16.15], [93.496, -11.8, 16.43], [93.496, -11.95, 16.43], [96.504, -11.95, 15.87], [96.504, -11.8, 15.87], [96.504, -11.5, 16.15], [96.504, -11.8, 16.43], [96.504, -11.95, 16.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([89.5, -18, 16.7]) cube([1.12, 1.12, 9.6]);
  translate([89.5, -12.12, 16.7]) cube([1.12, 1.12, 9.6]);
  translate([99.38, -18, 16.7]) cube([1.12, 1.12, 9.6]);
  translate([99.38, -12.12, 16.7]) cube([1.12, 1.12, 9.6]);
  translate([91.511, -18, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([91.511, -18, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([95.6, -18, 20.1]) cube([3.1, 0.75, 0.65]);
  translate([91.511, -11.7, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([91.511, -11.7, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([95.811, -11.7, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([95.811, -11.7, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([89.5, -15.9, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([89.5, -15.9, 20.65]) cube([0.7, 2.8, 0.45]);
  translate([99.8, -15.9, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([99.8, -15.9, 20.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([97.15, -14.5, 15.3]) cylinder(h=2.2, r=2.1, $fn=24);
  translate([92.56, -14.5, 15.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.6971, -1.12]) circle(r=0.31, $fn=10); translate([-0.9803, 1.12]) circle(r=0.31, $fn=10); } hull() { translate([-0.9803, 1.12]) circle(r=0.31, $fn=10); translate([-0.2635, -1.12]) circle(r=0.31, $fn=10); } hull() { translate([-1.4104, -0.336]) circle(r=0.31, $fn=10); translate([-0.5502, -0.336]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.784]) circle(r=0.31, $fn=10); translate([0.5502, 1.12]) circle(r=0.31, $fn=10); } hull() { translate([0.5502, 1.12]) circle(r=0.31, $fn=10); translate([1.4821, 1.12]) circle(r=0.31, $fn=10); } hull() { translate([1.4821, 1.12]) circle(r=0.31, $fn=10); translate([1.6971, 0.672]) circle(r=0.31, $fn=10); } hull() { translate([1.6971, 0.672]) circle(r=0.31, $fn=10); translate([0.2635, -1.12]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.12]) circle(r=0.31, $fn=10); translate([1.6971, -1.12]) circle(r=0.31, $fn=10); } }
  translate([90.95, -16.55, 16.75]) cube([8.1, 4.1, 8.75]);
  translate([92.85, -15.95, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([97.15, -15.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([92.85, -10.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([97.15, -10.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-0.989, 0]) square([1.978, 2.55]);
  translate([88.9, -14.5, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([98.45, -14.5, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.430, 0.490, 0.540]) {
union() {
  union() {
  translate([89.5, -18, 26.3]) cube([11, 7, 0.6]);
  polyhedron(points=[[89.5, -18, 26.9], [100.5, -18, 26.9], [100.5, -11, 26.9], [89.5, -11, 26.9], [89.5, -14.5, 28.7], [100.5, -14.5, 28.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([89.7, -14.85, 28.25]) cube([10.6, 0.7, 0.45]);
}
  translate([91.5, -13.71, 26.6]) cube([1.5, 1.5, 2]);
}
}
} }
  union() {
  difference() {
    color([0.480, 0.470, 0.460]) {
union() {
  translate([102.4, -16.6, 16.7]) cube([6.7, 7.2, 6.6]);
  translate([102, -17, 16.7]) cube([7.5, 8, 1.35]);
  union() {
  translate([102.8, -16.2, 15.7]) cube([5.9, 6.4, 1.1]);
  translate([102.45, -15.2, 15.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[102.95, -14.024, 15.87], [102.8, -14.024, 15.87], [102.5, -14.024, 16.15], [102.8, -14.024, 16.43], [102.95, -14.024, 16.43], [102.95, -11.976, 15.87], [102.8, -11.976, 15.87], [102.5, -11.976, 16.15], [102.8, -11.976, 16.43], [102.95, -11.976, 16.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[108.55, -14.024, 15.87], [108.7, -14.024, 15.87], [109, -14.024, 16.15], [108.7, -14.024, 16.43], [108.55, -14.024, 16.43], [108.55, -11.976, 15.87], [108.7, -11.976, 15.87], [109, -11.976, 16.15], [108.7, -11.976, 16.43], [108.55, -11.976, 16.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([102, -17, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([102, -10.15, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([108.35, -17, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([108.35, -10.15, 16.7]) cube([1.15, 1.15, 6.6]);
  translate([104.2, -17, 20.1]) cube([3.1, 0.75, 0.65]);
  translate([104.35, -9.7, 17.55]) cube([2.8, 0.7, 0.55]);
  translate([104.35, -9.7, 20.65]) cube([2.8, 0.7, 0.45]);
  translate([102, -14.4, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([102, -14.4, 20.65]) cube([0.7, 2.8, 0.45]);
  translate([108.8, -14.4, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([108.8, -14.4, 20.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([105.75, -11.9, 15.3]) cylinder(h=2.2, r=1.8, $fn=20);
  translate([105.75, -15.04, 15.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.8995, -0.55]) circle(r=0.23, $fn=10); translate([-0.5475, 0.55]) circle(r=0.23, $fn=10); } hull() { translate([-0.5475, 0.55]) circle(r=0.23, $fn=10); translate([-0.1955, -0.55]) circle(r=0.23, $fn=10); } hull() { translate([-0.7587, -0.165]) circle(r=0.23, $fn=10); translate([-0.3363, -0.165]) circle(r=0.23, $fn=10); } hull() { translate([0.8995, 0.55]) circle(r=0.23, $fn=10); translate([0.1955, 0.55]) circle(r=0.23, $fn=10); } hull() { translate([0.1955, 0.55]) circle(r=0.23, $fn=10); translate([0.1955, 0.022]) circle(r=0.23, $fn=10); } hull() { translate([0.1955, 0.022]) circle(r=0.23, $fn=10); translate([0.8995, 0.022]) circle(r=0.23, $fn=10); } hull() { translate([0.8995, 0.022]) circle(r=0.23, $fn=10); translate([0.8995, -0.55]) circle(r=0.23, $fn=10); } hull() { translate([0.8995, -0.55]) circle(r=0.23, $fn=10); translate([0.1955, -0.55]) circle(r=0.23, $fn=10); } }
  translate([103.45, -15.55, 16.75]) cube([4.6, 5.1, 5.75]);
  translate([105.75, -14.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([105.75, -8.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([101.4, -13, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([107.45, -13, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.180, 0.200, 0.240]) {
union() {
  union() {
  translate([102, -17, 23.3]) cube([7.5, 8, 0.6]);
  polyhedron(points=[[102, -17, 23.9], [109.5, -17, 23.9], [109.5, -9, 23.9], [102, -9, 23.9], [103.71, -15.29, 25.7], [107.79, -15.29, 25.7], [107.79, -10.71, 25.7], [103.71, -10.71, 25.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
}
}
}
