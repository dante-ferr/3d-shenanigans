// System Diorama - Modular Keyed Building Block: bldg_apron_w (P1, P2, P3)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

difference() {
  union() {
  union() {
  difference() {
    color([0.230, 0.450, 0.490]) {
union() {
  translate([3.4, -11, 16.7]) cube([9.6, 10.6, 17.6]);
  translate([3, -11, 16.7]) cube([10, 11, 1.35]);
  union() {
  translate([3.8, -10.2, 15.7]) cube([8.4, 9.4, 1.1]);
  translate([3.45, -9.2, 15.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[3.95, -7.004, 15.87], [3.8, -7.004, 15.87], [3.46, -7.004, 16.15], [3.8, -7.004, 16.43], [3.95, -7.004, 16.43], [3.95, -3.996, 15.87], [3.8, -3.996, 15.87], [3.46, -3.996, 16.15], [3.8, -3.996, 16.43], [3.95, -3.996, 16.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[12.05, -7.004, 15.87], [12.2, -7.004, 15.87], [12.54, -7.004, 16.15], [12.2, -7.004, 16.43], [12.05, -7.004, 16.43], [12.05, -3.996, 15.87], [12.2, -3.996, 15.87], [12.54, -3.996, 16.15], [12.2, -3.996, 16.43], [12.05, -3.996, 16.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([3, -11, 16.7]) cube([1.15, 1.15, 17.6]);
  translate([3, -1.15, 16.7]) cube([1.15, 1.15, 17.6]);
  translate([11.85, -11, 16.7]) cube([1.15, 1.15, 17.6]);
  translate([11.85, -1.15, 16.7]) cube([1.15, 1.15, 17.6]);
  translate([3, -11, 22.5833]) cube([10, 11, 0.55]);
  translate([4.876, -11, 28.2167]) cube([2.448, 0.7, 0.55]);
  translate([4.876, -11, 31.3167]) cube([2.448, 0.7, 0.45]);
  translate([8.676, -11, 28.2167]) cube([2.448, 0.7, 0.55]);
  translate([8.676, -11, 31.3167]) cube([2.448, 0.7, 0.45]);
  translate([4.876, -0.7, 17.55]) cube([2.448, 0.7, 0.55]);
  translate([4.876, -0.7, 20.65]) cube([2.448, 0.7, 0.45]);
  translate([8.676, -0.7, 17.55]) cube([2.448, 0.7, 0.55]);
  translate([8.676, -0.7, 20.65]) cube([2.448, 0.7, 0.45]);
  translate([4.876, -0.7, 22.8833]) cube([2.448, 0.7, 0.55]);
  translate([4.876, -0.7, 25.9833]) cube([2.448, 0.7, 0.45]);
  translate([8.676, -0.7, 22.8833]) cube([2.448, 0.7, 0.55]);
  translate([8.676, -0.7, 25.9833]) cube([2.448, 0.7, 0.45]);
  translate([4.876, -0.7, 28.2167]) cube([2.448, 0.7, 0.55]);
  translate([4.876, -0.7, 31.3167]) cube([2.448, 0.7, 0.45]);
  translate([8.676, -0.7, 28.2167]) cube([2.448, 0.7, 0.55]);
  translate([8.676, -0.7, 31.3167]) cube([2.448, 0.7, 0.45]);
  translate([3, -8.989, 17.55]) cube([0.7, 2.678, 0.55]);
  translate([3, -8.989, 20.65]) cube([0.7, 2.678, 0.45]);
  translate([3, -4.689, 17.55]) cube([0.7, 2.678, 0.55]);
  translate([3, -4.689, 20.65]) cube([0.7, 2.678, 0.45]);
  translate([3, -8.989, 22.8833]) cube([0.7, 2.678, 0.55]);
  translate([3, -8.989, 25.9833]) cube([0.7, 2.678, 0.45]);
  translate([3, -4.689, 22.8833]) cube([0.7, 2.678, 0.55]);
  translate([3, -4.689, 25.9833]) cube([0.7, 2.678, 0.45]);
  translate([3, -8.989, 28.2167]) cube([0.7, 2.678, 0.55]);
  translate([3, -8.989, 31.3167]) cube([0.7, 2.678, 0.45]);
  translate([3, -4.689, 28.2167]) cube([0.7, 2.678, 0.55]);
  translate([3, -4.689, 31.3167]) cube([0.7, 2.678, 0.45]);
  translate([12.3, -8.989, 28.2167]) cube([0.7, 2.678, 0.55]);
  translate([12.3, -8.989, 31.3167]) cube([0.7, 2.678, 0.45]);
  translate([12.3, -4.689, 28.2167]) cube([0.7, 2.678, 0.55]);
  translate([12.3, -4.689, 31.3167]) cube([0.7, 2.678, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([8, -6, 15.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([8, -2.06, 15.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.0955, -0.65]) circle(r=0.31, $fn=10); translate([-0.6795, 0.65]) circle(r=0.31, $fn=10); } hull() { translate([-0.6795, 0.65]) circle(r=0.31, $fn=10); translate([-0.2635, -0.65]) circle(r=0.31, $fn=10); } hull() { translate([-0.9291, -0.195]) circle(r=0.31, $fn=10); translate([-0.4299, -0.195]) circle(r=0.31, $fn=10); } hull() { translate([0.4299, 0.416]) circle(r=0.31, $fn=10); translate([0.7211, 0.65]) circle(r=0.31, $fn=10); } hull() { translate([0.7211, 0.65]) circle(r=0.31, $fn=10); translate([0.7211, -0.65]) circle(r=0.31, $fn=10); } hull() { translate([0.3883, -0.65]) circle(r=0.31, $fn=10); translate([1.0539, -0.65]) circle(r=0.31, $fn=10); } }
  translate([4.45, -9.55, 16.75]) cube([7.1, 8.1, 16.75]);
  translate([6.1, -8.95, 28.7667]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([9.9, -8.95, 28.7667]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([6.1, 0.6, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([9.9, 0.6, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([6.1, 0.6, 23.4333]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([9.9, 0.6, 23.4333]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([6.1, 0.6, 28.7667]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([9.9, 0.6, 28.7667]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.874, 0]) square([1.748, 1.676]); translate([0, 1.676]) circle(r=0.874, $fn=16); }
  translate([2.4, -7.65, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([2.4, -3.35, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([2.4, -7.65, 23.4333]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([2.4, -3.35, 23.4333]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([2.4, -7.65, 28.7667]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([2.4, -3.35, 28.7667]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([10.95, -7.65, 28.7667]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([10.95, -3.35, 28.7667]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
}
}
  }
  color([0.170, 0.250, 0.380]) {
union() {
  union() {
  translate([3, -11, 34.3]) cube([10, 11, 0.75]);
  polyhedron(points=[[3, -11, 35.05], [13, -11, 35.05], [13, 0, 35.05], [3, 0, 35.05], [4.6, -9.4, 37.824], [11.4, -9.4, 37.824], [11.4, -1.6, 37.824], [4.6, -1.6, 37.824]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([4.4, -9.6, 37.624]) cube([7.2, 8.2, 0.55]);
  polyhedron(points=[[4.6, -9.4, 38.024], [11.4, -9.4, 38.024], [11.4, -1.6, 38.024], [4.6, -1.6, 38.024], [5.4, -8.6, 38.7], [10.6, -8.6, 38.7], [10.6, -2.4, 38.7], [5.4, -2.4, 38.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([4.455, -10.85, 35.25]) cube([2.09, 2.4, 1.9973]);
  translate([4.305, -10.95, 36.8973]) cube([2.39, 2.5, 0.45]);
  translate([4.455, -2.55, 35.25]) cube([2.09, 2.4, 1.9973]);
  translate([9.455, -10.85, 35.25]) cube([2.09, 2.4, 1.9973]);
  translate([9.305, -10.95, 36.8973]) cube([2.39, 2.5, 0.45]);
  translate([9.455, -2.55, 35.25]) cube([2.09, 2.4, 1.9973]);
}
}
}
}
  union() {
  difference() {
    color([0.480, 0.580, 0.680]) {
union() {
  translate([13, -9.6, 16.7]) cube([6.6, 9.2, 5.6]);
  translate([13, -10, 16.7]) cube([7, 10, 1.35]);
  union() {
  translate([13.8, -9.2, 15.7]) cube([5.4, 8.4, 1.1]);
  polyhedron(points=[[13.95, -6.344, 15.87], [13.8, -6.344, 15.87], [13.5, -6.344, 16.15], [13.8, -6.344, 16.43], [13.95, -6.344, 16.43], [13.95, -3.656, 15.87], [13.8, -3.656, 15.87], [13.5, -3.656, 16.15], [13.8, -3.656, 16.43], [13.95, -3.656, 16.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[19.05, -6.344, 15.87], [19.2, -6.344, 15.87], [19.5, -6.344, 16.15], [19.2, -6.344, 16.43], [19.05, -6.344, 16.43], [19.05, -3.656, 15.87], [19.2, -3.656, 15.87], [19.5, -3.656, 16.15], [19.2, -3.656, 16.43], [19.05, -3.656, 16.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([13, -10, 16.7]) cube([1.12, 1.12, 5.6]);
  translate([13, -1.12, 16.7]) cube([1.12, 1.12, 5.6]);
  translate([18.88, -10, 16.7]) cube([1.12, 1.12, 5.6]);
  translate([18.88, -1.12, 16.7]) cube([1.12, 1.12, 5.6]);
  translate([14.95, -10, 20.08]) cube([3.1, 0.75, 0.65]);
  translate([15.1, -0.7, 17.55]) cube([2.8, 0.7, 0.55]);
  translate([15.1, -0.7, 20.34]) cube([2.8, 0.7, 0.45]);
  translate([19.3, -8.124, 17.55]) cube([0.7, 2.448, 0.55]);
  translate([19.3, -8.124, 20.34]) cube([0.7, 2.448, 0.45]);
  translate([19.3, -4.324, 17.55]) cube([0.7, 2.448, 0.55]);
  translate([19.3, -4.324, 20.34]) cube([0.7, 2.448, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([16.5, -5, 15.3]) cylinder(h=2.2, r=2.05, $fn=20);
  translate([14.45, -8.55, 16.75]) cube([4.1, 7.1, 4.75]);
  translate([16.5, -7.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.73]); translate([0, 1.73]) circle(r=1.15, $fn=16); }
  translate([16.5, 0.6, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.24]);
  translate([17.95, -6.9, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.24]);
  translate([17.95, -3.1, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-0.874, 0]) square([1.748, 2.24]);
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([13, -10, 22.3]) cube([7, 10, 0.6]);
  polyhedron(points=[[13, -10, 22.9], [20, -10, 22.9], [20, 0, 22.9], [13, 0, 22.9], [16.5, -10, 24.7], [16.5, 0, 24.7]], faces=[[1, 2, 3, 0], [3, 5, 4, 0], [4, 5, 2, 1], [4, 1, 0], [5, 3, 2]], convexity=10);
  translate([16.15, -9.8, 24.25]) cube([0.7, 9.6, 0.45]);
}
  translate([14, -3.55, 22.6]) cube([1.5, 1.5, 2]);
}
}
}
  union() {
  difference() {
    color([0.280, 0.420, 0.560]) {
union() {
  translate([4.4, -18.6, 16.7]) cube([11.2, 7.6, 7.44]);
  translate([4, -19, 16.7]) cube([12, 8, 1.35]);
  union() {
  translate([4.8, -18.2, 15.7]) cube([10.4, 6.4, 1.1]);
  translate([4.45, -17.2, 15.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[8.336, -18.05, 15.87], [8.336, -18.2, 15.87], [8.336, -18.5, 16.15], [8.336, -18.2, 16.43], [8.336, -18.05, 16.43], [11.664, -18.05, 15.87], [11.664, -18.2, 15.87], [11.664, -18.5, 16.15], [11.664, -18.2, 16.43], [11.664, -18.05, 16.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[8.336, -11.95, 15.87], [8.336, -11.8, 15.87], [8.336, -11.5, 16.15], [8.336, -11.8, 16.43], [8.336, -11.95, 16.43], [11.664, -11.95, 15.87], [11.664, -11.8, 15.87], [11.664, -11.5, 16.15], [11.664, -11.8, 16.43], [11.664, -11.95, 16.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([4, -19, 16.7]) cube([1.15, 1.15, 7.44]);
  translate([4, -12.15, 16.7]) cube([1.15, 1.15, 7.44]);
  translate([14.85, -19, 16.7]) cube([1.15, 1.15, 7.44]);
  translate([14.85, -12.15, 16.7]) cube([1.15, 1.15, 7.44]);
  translate([6.2, -19, 17.55]) cube([2.8, 0.7, 0.55]);
  translate([6.2, -19, 20.65]) cube([2.8, 0.7, 0.45]);
  translate([10.85, -19, 20.1]) cube([3.1, 0.75, 0.65]);
  translate([4, -16.4, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([4, -16.4, 20.65]) cube([0.7, 2.8, 0.45]);
  translate([15.3, -16.4, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([15.3, -16.4, 20.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([12.95, -15, 15.3]) cylinder(h=2.2, r=1.8, $fn=20);
  translate([7.885, -15, 15.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, -1.175]) circle(r=0.31, $fn=10); translate([-1.0155, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.0155, 1.175]) circle(r=0.31, $fn=10); translate([-0.2635, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.4667, -0.3525]) circle(r=0.31, $fn=10); translate([-0.5643, -0.3525]) circle(r=0.31, $fn=10); } hull() { translate([0.5643, 0.752]) circle(r=0.31, $fn=10); translate([1.0907, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.0907, 1.175]) circle(r=0.31, $fn=10); translate([1.0907, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.4891, -1.175]) circle(r=0.31, $fn=10); translate([1.6923, -1.175]) circle(r=0.31, $fn=10); } }
  translate([5.45, -17.55, 16.75]) cube([9.1, 5.1, 6.59]);
  translate([7.6, -16.95, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([12.4, -16.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([3.4, -15, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([13.95, -15, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.240, 0.290, 0.360]) {
union() {
  union() {
  translate([4, -19, 24.14]) cube([12, 8, 0.64]);
  polyhedron(points=[[4, -19, 24.78], [16, -19, 24.78], [16, -11, 24.78], [4, -11, 24.78], [4, -15, 26.7], [16, -15, 26.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([4.2, -15.35, 26.25]) cube([11.6, 0.7, 0.45]);
}
  translate([6.25, -13.99, 24.44]) cube([1.5, 1.5, 2.16]);
}
}
}
}
  union() {
    translate([11, -8.5, 16.75]) cube([4, 7, 4.55]);
    translate([5.5, -13, 16.75]) cube([6, 4, 6.35]);
  }
}
