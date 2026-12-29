// System Diorama - Modular Keyed Building Block: bldg_stop7_e7 (stop-7, E7)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

difference() {
  union() {
  union() {
  difference() {
    color([0.540, 0.500, 0.560]) {
union() {
  translate([78.4, 5.4, 40.7]) cube([16.6, 8.2, 6.12]);
  translate([78, 5, 40.7]) cube([17, 9, 1.35]);
  union() {
  translate([78.8, 5.8, 39.7]) cube([15.4, 7.4, 1.1]);
  translate([78.45, 6.8, 39.7]) cube([0.55, 1.8, 1.1]);
  polyhedron(points=[[84.8, 5.95, 39.87], [84.8, 5.8, 39.87], [84.8, 5.46, 40.15], [84.8, 5.8, 40.43], [84.8, 5.95, 40.43], [88.2, 5.95, 39.87], [88.2, 5.8, 39.87], [88.2, 5.46, 40.15], [88.2, 5.8, 40.43], [88.2, 5.95, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[84.8, 13.05, 39.87], [84.8, 13.2, 39.87], [84.8, 13.54, 40.15], [84.8, 13.2, 40.43], [84.8, 13.05, 40.43], [88.2, 13.05, 39.87], [88.2, 13.2, 39.87], [88.2, 13.54, 40.15], [88.2, 13.2, 40.43], [88.2, 13.05, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
  translate([78, 5, 40.7]) cube([1.15, 1.15, 6.12]);
  translate([78, 12.85, 40.7]) cube([1.15, 1.15, 6.12]);
  translate([93.85, 5, 40.7]) cube([1.15, 1.15, 6.12]);
  translate([93.85, 12.85, 40.7]) cube([1.15, 1.15, 6.12]);
  translate([79.8355, 5, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([79.8355, 5, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([83.4855, 5, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([83.4855, 5, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([87.1355, 5, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([87.1355, 5, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([90.7855, 5, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([90.7855, 5, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([79.8355, 13.3, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([79.8355, 13.3, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([83.4855, 13.3, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([83.4855, 13.3, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([86.9105, 13.25, 44.1]) cube([2.829, 0.75, 0.65]);
  translate([90.7855, 13.3, 41.55]) cube([2.379, 0.7, 0.55]);
  translate([90.7855, 13.3, 44.6312]) cube([2.379, 0.7, 0.45]);
  translate([78, 6.741, 41.55]) cube([0.7, 2.218, 0.55]);
  translate([78, 6.741, 44.6312]) cube([0.7, 2.218, 0.45]);
  translate([78, 10.041, 41.55]) cube([0.7, 2.218, 0.55]);
  translate([78, 10.041, 44.6312]) cube([0.7, 2.218, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([91.25, 10.25, 39.3]) cylinder(h=2.2, r=2.5, $fn=24);
  translate([83.685, 9.5, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.752, 1.175]) circle(r=0.31, $fn=10); translate([0.752, 1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.752, 1.175]) circle(r=0.31, $fn=10); translate([-0.2256, -1.175]) circle(r=0.31, $fn=10); } }
  translate([79.45, 6.45, 40.75]) cube([14.1, 6.1, 5.27]);
  translate([81.025, 7.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([84.675, 7.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([88.325, 7.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([91.975, 7.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([81.025, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([84.675, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([88.325, 14.6, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0145, 0]) square([2.029, 1.8855]); translate([0, 1.8855]) circle(r=1.0145, $fn=16); }
  translate([91.975, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-0.8395, 0]) square([1.679, 1.6917]); translate([0, 1.6917]) circle(r=0.8395, $fn=16); }
  translate([77.4, 7.85, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.759, 0]) square([1.518, 1.7722]); translate([0, 1.7722]) circle(r=0.759, $fn=16); }
  translate([77.4, 11.15, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-0.759, 0]) square([1.518, 1.7722]); translate([0, 1.7722]) circle(r=0.759, $fn=16); }
}
}
  }
  color([0.180, 0.200, 0.240]) {
union() {
  union() {
  translate([78, 5, 46.82]) cube([17, 9, 0.72]);
  polyhedron(points=[[78, 5, 47.54], [95, 5, 47.54], [95, 14, 47.54], [78, 14, 47.54], [78, 9.5, 49.7], [95, 9.5, 49.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([78.2, 9.15, 49.25]) cube([16.6, 0.7, 0.45]);
}
}
}
}
  union() {
  difference() {
    color([0.440, 0.580, 0.520]) {
union() {
  translate([95, 2.4, 40.7]) cube([6.6, 11.2, 3.72]);
  translate([95, 2, 40.7]) cube([7, 12, 1.35]);
  union() {
  translate([95.8, 2.8, 39.7]) cube([5.4, 10.4, 1.1]);
  polyhedron(points=[[95.95, 6.336, 39.87], [95.8, 6.336, 39.87], [95.5, 6.336, 40.15], [95.8, 6.336, 40.43], [95.95, 6.336, 40.43], [95.95, 9.664, 39.87], [95.8, 9.664, 39.87], [95.5, 9.664, 40.15], [95.8, 9.664, 40.43], [95.95, 9.664, 40.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[101.05, 6.336, 39.87], [101.2, 6.336, 39.87], [101.5, 6.336, 40.15], [101.2, 6.336, 40.43], [101.05, 6.336, 40.43], [101.05, 9.664, 39.87], [101.2, 9.664, 39.87], [101.5, 9.664, 40.15], [101.2, 9.664, 40.43], [101.05, 9.664, 40.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([95, 2, 40.7]) cube([1.12, 1.12, 3.72]);
  translate([95, 12.88, 40.7]) cube([1.12, 1.12, 3.72]);
  translate([100.88, 2, 40.7]) cube([1.12, 1.12, 3.72]);
  translate([100.88, 12.88, 40.7]) cube([1.12, 1.12, 3.72]);
  translate([97.1, 2, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([97.1, 2, 43.75]) cube([2.8, 0.7, 0.45]);
  translate([97.1, 13.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([97.1, 13.3, 43.75]) cube([2.8, 0.7, 0.45]);
  translate([101.3, 4.2, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([101.3, 4.2, 43.75]) cube([0.7, 2.8, 0.45]);
  translate([101.3, 9, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([101.3, 9, 43.75]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([98.5, 8, 39.3]) cylinder(h=2.2, r=2.05, $fn=20);
  translate([96.45, 3.45, 40.75]) cube([4.1, 9.1, 2.87]);
  translate([98.5, 4.05, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 1.65]);
  translate([98.5, 14.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 1.65]);
  translate([99.95, 5.6, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 1.65]);
  translate([99.95, 10.4, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 1.65]);
}
}
  }
  color([0.240, 0.480, 0.440]) {
union() {
  union() {
  translate([95, 2, 44.42]) cube([7, 12, 0.57]);
  polyhedron(points=[[95, 2, 44.99], [102, 2, 44.99], [102, 14, 44.99], [95, 14, 44.99], [98.5, 2, 46.7], [98.5, 14, 46.7]], faces=[[1, 2, 3, 0], [3, 5, 4, 0], [4, 5, 2, 1], [4, 1, 0], [5, 3, 2]], convexity=10);
  translate([98.15, 2.2, 46.25]) cube([0.7, 11.6, 0.45]);
}
  translate([96, 9.89, 44.72]) cube([1.5, 1.5, 1.88]);
}
}
}
}
  union() {
    translate([93, 6.45, 40.75]) cube([4.2, 6.1, 3.25]);
  }
}
