// System Diorama - Modular Keyed Building Block: bldg_apron_p7p8 (P7, P8)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

difference() {
  union() {
  union() {
  difference() {
    color([0.280, 0.420, 0.560]) {
union() {
  translate([116, -19.6, 16.7]) cube([6.6, 7.2, 5.44]);
  translate([115.6, -20, 16.7]) cube([7, 8, 1.35]);
  union() {
  translate([116.4, -19.2, 15.7]) cube([5.4, 6.4, 1.1]);
  polyhedron(points=[[116.55, -17.024, 15.87], [116.4, -17.024, 15.87], [116.1, -17.024, 16.15], [116.4, -17.024, 16.43], [116.55, -17.024, 16.43], [116.55, -14.976, 15.87], [116.4, -14.976, 15.87], [116.1, -14.976, 16.15], [116.4, -14.976, 16.43], [116.55, -14.976, 16.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[121.65, -17.024, 15.87], [121.8, -17.024, 15.87], [122.1, -17.024, 16.15], [121.8, -17.024, 16.43], [121.65, -17.024, 16.43], [121.65, -14.976, 15.87], [121.8, -14.976, 15.87], [122.1, -14.976, 16.15], [121.8, -14.976, 16.43], [121.65, -14.976, 16.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([115.6, -20, 16.7]) cube([1.12, 1.12, 5.44]);
  translate([115.6, -13.12, 16.7]) cube([1.12, 1.12, 5.44]);
  translate([121.48, -20, 16.7]) cube([1.12, 1.12, 5.44]);
  translate([121.48, -13.12, 16.7]) cube([1.12, 1.12, 5.44]);
  translate([117.55, -20, 19.9648]) cube([3.1, 0.75, 0.65]);
  translate([117.7, -12.7, 17.55]) cube([2.8, 0.7, 0.55]);
  translate([117.7, -12.7, 20.2504]) cube([2.8, 0.7, 0.45]);
  translate([115.6, -17.4, 17.55]) cube([0.7, 2.8, 0.55]);
  translate([115.6, -17.4, 20.2504]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([119.1, -16, 15.3]) cylinder(h=2.2, r=2.05, $fn=20);
  translate([117.05, -18.55, 16.75]) cube([4.1, 5.1, 4.59]);
  translate([119.1, -17.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.6148]); translate([0, 1.6148]) circle(r=1.15, $fn=16); }
  translate([119.1, -11.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.1504]);
  translate([115, -16, 18.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.1504]);
}
}
  }
  color([0.240, 0.290, 0.360]) {
union() {
  union() {
  translate([115.6, -20, 22.14]) cube([7, 8, 0.64]);
  polyhedron(points=[[115.6, -20, 22.78], [122.6, -20, 22.78], [122.6, -12, 22.78], [115.6, -12, 22.78], [115.6, -16, 24.7], [122.6, -16, 24.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([115.8, -16.35, 24.25]) cube([6.6, 0.7, 0.45]);
}
  translate([116.6, -14.99, 22.44]) cube([1.5, 1.5, 2.16]);
}
}
}
  union() {
  difference() {
    color([0.290, 0.360, 0.520]) {
union() {
  translate([122.6, -15.6, 16.7]) cube([11, 6.2, 24.4]);
  translate([122.6, -16, 16.7]) cube([11, 7, 1.35]);
  union() {
  translate([123.4, -15.2, 15.7]) cube([9.4, 5.4, 1.1]);
  polyhedron(points=[[126.596, -15.05, 15.87], [126.596, -15.2, 15.87], [126.596, -15.5, 16.15], [126.596, -15.2, 16.43], [126.596, -15.05, 16.43], [129.604, -15.05, 15.87], [129.604, -15.2, 15.87], [129.604, -15.5, 16.15], [129.604, -15.2, 16.43], [129.604, -15.05, 16.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[126.596, -9.95, 15.87], [126.596, -9.8, 15.87], [126.596, -9.5, 16.15], [126.596, -9.8, 16.43], [126.596, -9.95, 16.43], [129.604, -9.95, 15.87], [129.604, -9.8, 15.87], [129.604, -9.5, 16.15], [129.604, -9.8, 16.43], [129.604, -9.95, 16.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([122.6, -16, 16.7]) cube([1.12, 1.12, 24.4]);
  translate([122.6, -10.12, 16.7]) cube([1.12, 1.12, 24.4]);
  translate([132.48, -16, 16.7]) cube([1.12, 1.12, 24.4]);
  translate([132.48, -10.12, 16.7]) cube([1.12, 1.12, 24.4]);
  translate([122.6, -16, 21.81]) cube([11, 7, 0.55]);
  translate([122.6, -16, 30.93]) cube([11, 7, 0.55]);
  translate([124.611, -16, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -16, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([128.7, -16, 20.1]) cube([3.1, 0.75, 0.65]);
  translate([124.611, -16, 22.11]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -16, 25.21]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -16, 22.11]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -16, 25.21]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -16, 26.67]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -16, 29.77]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -16, 26.67]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -16, 29.77]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -16, 31.23]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -16, 34.33]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -16, 31.23]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -16, 34.33]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -16, 35.79]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -16, 38.89]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -16, 35.79]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -16, 38.89]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -9.7, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -9.7, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -9.7, 17.55]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -9.7, 20.65]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -9.7, 22.11]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -9.7, 25.21]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -9.7, 22.11]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -9.7, 25.21]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -9.7, 26.67]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -9.7, 29.77]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -9.7, 26.67]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -9.7, 29.77]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -9.7, 31.23]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -9.7, 34.33]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -9.7, 31.23]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -9.7, 34.33]) cube([2.678, 0.7, 0.45]);
  translate([124.611, -9.7, 35.79]) cube([2.678, 0.7, 0.55]);
  translate([124.611, -9.7, 38.89]) cube([2.678, 0.7, 0.45]);
  translate([128.911, -9.7, 35.79]) cube([2.678, 0.7, 0.55]);
  translate([128.911, -9.7, 38.89]) cube([2.678, 0.7, 0.45]);
  translate([122.6, -13.9, 26.67]) cube([0.7, 2.8, 0.55]);
  translate([122.6, -13.9, 29.77]) cube([0.7, 2.8, 0.45]);
  translate([122.6, -13.9, 31.23]) cube([0.7, 2.8, 0.55]);
  translate([122.6, -13.9, 34.33]) cube([0.7, 2.8, 0.45]);
  translate([122.6, -13.9, 35.79]) cube([0.7, 2.8, 0.55]);
  translate([122.6, -13.9, 38.89]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([128.9, -12.5, 15.3]) cylinder(h=2.2, r=2.1, $fn=24);
  translate([124.985, -12.5, 15.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.9571, -0.595]) circle(r=0.23, $fn=10); translate([-0.5763, 0.595]) circle(r=0.23, $fn=10); } hull() { translate([-0.5763, 0.595]) circle(r=0.23, $fn=10); translate([-0.1955, -0.595]) circle(r=0.23, $fn=10); } hull() { translate([-0.8048, -0.1785]) circle(r=0.23, $fn=10); translate([-0.3478, -0.1785]) circle(r=0.23, $fn=10); } hull() { translate([0.1955, 0.595]) circle(r=0.23, $fn=10); translate([0.9571, 0.595]) circle(r=0.23, $fn=10); } hull() { translate([0.9571, 0.595]) circle(r=0.23, $fn=10); translate([0.9571, -0.595]) circle(r=0.23, $fn=10); } hull() { translate([0.9571, -0.595]) circle(r=0.23, $fn=10); translate([0.1955, -0.595]) circle(r=0.23, $fn=10); } hull() { translate([0.3478, 0]) circle(r=0.23, $fn=10); translate([0.9571, 0]) circle(r=0.23, $fn=10); } }
  translate([124.05, -14.55, 16.75]) cube([8.1, 4.1, 23.55]);
  translate([125.95, -13.95, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -13.95, 17.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([125.95, -13.95, 22.66]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -13.95, 22.66]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -13.95, 27.22]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -13.95, 27.22]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -13.95, 31.78]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -13.95, 31.78]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -13.95, 36.34]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -13.95, 36.34]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -8.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -8.4, 18.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -8.4, 22.66]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -8.4, 22.66]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -8.4, 27.22]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -8.4, 27.22]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -8.4, 31.78]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -8.4, 31.78]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([125.95, -8.4, 36.34]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([130.25, -8.4, 36.34]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.989, 0]) square([1.978, 1.561]); translate([0, 1.561]) circle(r=0.989, $fn=16); }
  translate([122, -12.5, 27.22]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([122, -12.5, 31.78]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([122, -12.5, 36.34]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([122.6, -16, 41.1]) cube([11, 7, 0.75]);
  polyhedron(points=[[122.6, -16, 41.85], [133.6, -16, 41.85], [133.6, -9, 41.85], [122.6, -9, 41.85], [123.72, -14.88, 45.536], [132.48, -14.88, 45.536], [132.48, -10.12, 45.536], [123.72, -10.12, 45.536]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([123.52, -15.08, 45.336]) cube([9.16, 5.16, 0.55]);
  polyhedron(points=[[123.72, -14.88, 45.736], [132.48, -14.88, 45.736], [132.48, -10.12, 45.736], [123.72, -10.12, 45.736], [124.28, -14.32, 46.7], [131.92, -14.32, 46.7], [131.92, -10.68, 46.7], [124.28, -10.68, 46.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([124.1675, -15.85, 42.05]) cube([2.365, 1.92, 2.5]);
  translate([124.0175, -15.95, 44.2]) cube([2.665, 2.02, 0.45]);
  translate([124.1675, -11.07, 42.05]) cube([2.365, 1.92, 2.5]);
  translate([129.6675, -15.85, 42.05]) cube([2.365, 1.92, 2.5]);
  translate([129.5175, -15.95, 44.2]) cube([2.665, 2.02, 0.45]);
  translate([129.6675, -11.07, 42.05]) cube([2.365, 1.92, 2.5]);
}
}
}
}
}
  union() {
    translate([120.6, -15, 16.75]) cube([4, 2, 4.35]);
  }
}
