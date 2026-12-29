// System Diorama - Modular Keyed Building Block: bldg_load_pair (LW, LE)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

difference() {
  union() {
  union() {
  difference() {
    color([0.580, 0.610, 0.650]) {
union() {
  translate([1.4, 52.4, 46.7]) cube([30.6, 25.2, 28.5]);
  translate([1, 52, 46.7]) cube([31, 26, 1.6]);
  translate([1, 52, 55.9]) cube([31, 26, 0.75]);
  translate([1, 52, 65.1]) cube([31, 26, 0.75]);
  translate([1, 52, 74.4]) cube([31, 26, 0.75]);
  translate([1, 52, 46.7]) cube([1.8, 1.8, 28.5]);
  translate([1, 76.2, 46.7]) cube([1.8, 1.8, 28.5]);
  translate([30.2, 52, 46.7]) cube([1.8, 1.8, 28.5]);
  translate([30.2, 76.2, 46.7]) cube([1.8, 1.8, 28.5]);
  translate([1.8, 52.8, 45.7]) cube([29.4, 24.4, 1.15]);
  translate([1.45, 55, 45.7]) cube([0.55, 2.4, 1.1]);
  polyhedron(points=[[14.8, 52.95, 45.87], [14.8, 52.8, 45.87], [14.8, 52.46, 46.15], [14.8, 52.8, 46.43], [14.8, 52.95, 46.43], [18.2, 52.95, 45.87], [18.2, 52.8, 45.87], [18.2, 52.46, 46.15], [18.2, 52.8, 46.43], [18.2, 52.95, 46.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[14.8, 77.05, 45.87], [14.8, 77.2, 45.87], [14.8, 77.54, 46.15], [14.8, 77.2, 46.43], [14.8, 77.05, 46.43], [18.2, 77.05, 45.87], [18.2, 77.2, 45.87], [18.2, 77.54, 46.15], [18.2, 77.2, 46.43], [18.2, 77.05, 46.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([7.3, 52, 47.4]) cube([18.4, 2.2, 28.2]);
  translate([3.85, 52, 49.55]) cube([2.7, 0.7, 0.55]);
  translate([3.85, 52, 53.3]) cube([2.7, 0.7, 0.45]);
  translate([3.85, 52, 57.35]) cube([2.7, 0.7, 0.55]);
  translate([3.85, 52, 61.1]) cube([2.7, 0.7, 0.45]);
  translate([3.85, 52, 66.55]) cube([2.7, 0.7, 0.55]);
  translate([3.85, 52, 70.3]) cube([2.7, 0.7, 0.45]);
  translate([26.45, 52, 49.55]) cube([2.7, 0.7, 0.55]);
  translate([26.45, 52, 53.3]) cube([2.7, 0.7, 0.45]);
  translate([26.45, 52, 57.35]) cube([2.7, 0.7, 0.55]);
  translate([26.45, 52, 61.1]) cube([2.7, 0.7, 0.45]);
  translate([26.45, 52, 66.55]) cube([2.7, 0.7, 0.55]);
  translate([26.45, 52, 70.3]) cube([2.7, 0.7, 0.45]);
  translate([1, 56.45, 49.55]) cube([0.7, 2.7, 0.55]);
  translate([1, 56.45, 53.1]) cube([0.7, 2.7, 0.45]);
  translate([1, 63.65, 49.55]) cube([0.7, 2.7, 0.55]);
  translate([1, 63.65, 53.1]) cube([0.7, 2.7, 0.45]);
  translate([1, 70.85, 49.55]) cube([0.7, 2.7, 0.55]);
  translate([1, 70.85, 53.1]) cube([0.7, 2.7, 0.45]);
  translate([1, 56.45, 57.35]) cube([0.7, 2.7, 0.55]);
  translate([1, 56.45, 60.9]) cube([0.7, 2.7, 0.45]);
  translate([1, 63.65, 57.35]) cube([0.7, 2.7, 0.55]);
  translate([1, 63.65, 60.9]) cube([0.7, 2.7, 0.45]);
  translate([1, 70.85, 57.35]) cube([0.7, 2.7, 0.55]);
  translate([1, 70.85, 60.9]) cube([0.7, 2.7, 0.45]);
  translate([1, 56.45, 66.55]) cube([0.7, 2.7, 0.55]);
  translate([1, 56.45, 70.1]) cube([0.7, 2.7, 0.45]);
  translate([1, 63.65, 66.55]) cube([0.7, 2.7, 0.55]);
  translate([1, 63.65, 70.1]) cube([0.7, 2.7, 0.45]);
  translate([1, 70.85, 66.55]) cube([0.7, 2.7, 0.55]);
  translate([1, 70.85, 70.1]) cube([0.7, 2.7, 0.45]);
  translate([5.175, 77.3, 49.55]) cube([2.7, 0.7, 0.55]);
  translate([5.175, 77.3, 53.1]) cube([2.7, 0.7, 0.45]);
  translate([11.825, 77.3, 49.55]) cube([2.7, 0.7, 0.55]);
  translate([11.825, 77.3, 53.1]) cube([2.7, 0.7, 0.45]);
  translate([18.475, 77.3, 49.55]) cube([2.7, 0.7, 0.55]);
  translate([18.475, 77.3, 53.1]) cube([2.7, 0.7, 0.45]);
  translate([25.125, 77.3, 49.55]) cube([2.7, 0.7, 0.55]);
  translate([25.125, 77.3, 53.1]) cube([2.7, 0.7, 0.45]);
  translate([5.175, 77.3, 57.35]) cube([2.7, 0.7, 0.55]);
  translate([5.175, 77.3, 60.9]) cube([2.7, 0.7, 0.45]);
  translate([11.825, 77.3, 57.35]) cube([2.7, 0.7, 0.55]);
  translate([11.825, 77.3, 60.9]) cube([2.7, 0.7, 0.45]);
  translate([18.475, 77.3, 57.35]) cube([2.7, 0.7, 0.55]);
  translate([18.475, 77.3, 60.9]) cube([2.7, 0.7, 0.45]);
  translate([25.125, 77.3, 57.35]) cube([2.7, 0.7, 0.55]);
  translate([25.125, 77.3, 60.9]) cube([2.7, 0.7, 0.45]);
  translate([5.175, 77.3, 66.55]) cube([2.7, 0.7, 0.55]);
  translate([5.175, 77.3, 70.1]) cube([2.7, 0.7, 0.45]);
  translate([11.825, 77.3, 66.55]) cube([2.7, 0.7, 0.55]);
  translate([11.825, 77.3, 70.1]) cube([2.7, 0.7, 0.45]);
  translate([18.475, 77.3, 66.55]) cube([2.7, 0.7, 0.55]);
  translate([18.475, 77.3, 70.1]) cube([2.7, 0.7, 0.45]);
  translate([25.125, 77.3, 66.55]) cube([2.7, 0.7, 0.55]);
  translate([25.125, 77.3, 70.1]) cube([2.7, 0.7, 0.45]);
  translate([31.3, 56.45, 66.55]) cube([0.7, 2.7, 0.55]);
  translate([31.3, 56.45, 70.1]) cube([0.7, 2.7, 0.45]);
  translate([31.3, 63.65, 66.55]) cube([0.7, 2.7, 0.55]);
  translate([31.3, 63.65, 70.1]) cube([0.7, 2.7, 0.45]);
  translate([31.3, 70.85, 66.55]) cube([0.7, 2.7, 0.55]);
  translate([31.3, 70.85, 70.1]) cube([0.7, 2.7, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([2.75, 53.55, 45.2]) cube([27.5, 2.2, 33.9]);
  translate([3.95, 55.4, 45.2]) cube([25.1, 20.6, 29.5]);
  translate([9.3, 51.5, 48.8]) cube([14.4, 3, 25.4]);
  translate([0, 52.45, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) union() { union() {
  hull() { translate([8.15, 50.3]) circle(r=0.325, $fn=12); translate([8.15, 57.8]) circle(r=0.325, $fn=12); }
  hull() { translate([8.15, 57.8]) circle(r=0.325, $fn=12); translate([7.85, 59.3]) circle(r=0.325, $fn=12); }
  hull() { translate([7.85, 59.3]) circle(r=0.325, $fn=12); translate([7.85, 72.3]) circle(r=0.325, $fn=12); }
  translate([8.15, 50.3]) circle(r=0.75, $fn=16);
  translate([7.85, 72.3]) circle(r=0.75, $fn=16);
}
union() {
  hull() { translate([24.85, 50.3]) circle(r=0.325, $fn=12); translate([24.85, 57.8]) circle(r=0.325, $fn=12); }
  hull() { translate([24.85, 57.8]) circle(r=0.325, $fn=12); translate([25.15, 59.3]) circle(r=0.325, $fn=12); }
  hull() { translate([25.15, 59.3]) circle(r=0.325, $fn=12); translate([25.15, 72.3]) circle(r=0.325, $fn=12); }
  translate([24.85, 50.3]) circle(r=0.75, $fn=16);
  translate([25.15, 72.3]) circle(r=0.75, $fn=16);
}
union() {
  hull() { translate([2, 49.2]) circle(r=0.325, $fn=12); translate([2, 61.2]) circle(r=0.325, $fn=12); }
  hull() { translate([2, 61.2]) circle(r=0.325, $fn=12); translate([2.5, 62.2]) circle(r=0.325, $fn=12); }
  hull() { translate([2.5, 62.2]) circle(r=0.325, $fn=12); translate([2.5, 72.7]) circle(r=0.325, $fn=12); }
  translate([2, 49.2]) circle(r=0.75, $fn=16);
  translate([2.5, 72.7]) circle(r=0.75, $fn=16);
}
union() {
  hull() { translate([31, 49.2]) circle(r=0.325, $fn=12); translate([31, 61.2]) circle(r=0.325, $fn=12); }
  hull() { translate([31, 61.2]) circle(r=0.325, $fn=12); translate([30.5, 62.2]) circle(r=0.325, $fn=12); }
  hull() { translate([30.5, 62.2]) circle(r=0.325, $fn=12); translate([30.5, 72.7]) circle(r=0.325, $fn=12); }
  translate([31, 49.2]) circle(r=0.75, $fn=16);
  translate([30.5, 72.7]) circle(r=0.75, $fn=16);
} }
  translate([0.85, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.48) union() { union() {
  hull() { translate([53.2, 49.5]) circle(r=0.3, $fn=12); translate([53.2, 60.2]) circle(r=0.3, $fn=12); }
  hull() { translate([53.2, 60.2]) circle(r=0.3, $fn=12); translate([53.65, 61.2]) circle(r=0.3, $fn=12); }
  hull() { translate([53.65, 61.2]) circle(r=0.3, $fn=12); translate([53.65, 72.5]) circle(r=0.3, $fn=12); }
  translate([53.2, 49.5]) circle(r=0.65, $fn=16);
  translate([53.65, 72.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([76.8, 49.5]) circle(r=0.3, $fn=12); translate([76.8, 60.2]) circle(r=0.3, $fn=12); }
  hull() { translate([76.8, 60.2]) circle(r=0.3, $fn=12); translate([76.35, 61.2]) circle(r=0.3, $fn=12); }
  hull() { translate([76.35, 61.2]) circle(r=0.3, $fn=12); translate([76.35, 72.5]) circle(r=0.3, $fn=12); }
  translate([76.8, 49.5]) circle(r=0.65, $fn=16);
  translate([76.35, 72.5]) circle(r=0.65, $fn=16);
} }
  translate([0, 78.15, 0]) rotate([90, 0, 0]) linear_extrude(height=0.48) union() { union() {
  hull() { translate([3.6, 49.5]) circle(r=0.3, $fn=12); translate([3.6, 60.7]) circle(r=0.3, $fn=12); }
  hull() { translate([3.6, 60.7]) circle(r=0.3, $fn=12); translate([4.05, 61.7]) circle(r=0.3, $fn=12); }
  hull() { translate([4.05, 61.7]) circle(r=0.3, $fn=12); translate([4.05, 72.5]) circle(r=0.3, $fn=12); }
  translate([3.6, 49.5]) circle(r=0.65, $fn=16);
  translate([4.05, 72.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([29.4, 49.5]) circle(r=0.3, $fn=12); translate([29.4, 60.7]) circle(r=0.3, $fn=12); }
  hull() { translate([29.4, 60.7]) circle(r=0.3, $fn=12); translate([28.95, 61.7]) circle(r=0.3, $fn=12); }
  hull() { translate([28.95, 61.7]) circle(r=0.3, $fn=12); translate([28.95, 72.5]) circle(r=0.3, $fn=12); }
  translate([29.4, 49.5]) circle(r=0.65, $fn=16);
  translate([28.95, 72.5]) circle(r=0.65, $fn=16);
} }
  translate([5.2, 52.7, 50.1]) rotate([90, 0, 0]) linear_extrude(height=1.3) translate([-1, 0]) square([2, 3.2]);
  translate([5.2, 52.7, 57.9]) rotate([90, 0, 0]) linear_extrude(height=1.3) translate([-1, 0]) square([2, 3.2]);
  translate([5.2, 52.7, 67.1]) rotate([90, 0, 0]) linear_extrude(height=1.3) union() { translate([-1, 0]) square([2, 2.2]); translate([0, 2.2]) circle(r=1, $fn=16); }
  translate([27.8, 52.7, 50.1]) rotate([90, 0, 0]) linear_extrude(height=1.3) translate([-1, 0]) square([2, 3.2]);
  translate([27.8, 52.7, 57.9]) rotate([90, 0, 0]) linear_extrude(height=1.3) translate([-1, 0]) square([2, 3.2]);
  translate([27.8, 52.7, 67.1]) rotate([90, 0, 0]) linear_extrude(height=1.3) union() { translate([-1, 0]) square([2, 2.2]); translate([0, 2.2]) circle(r=1, $fn=16); }
  translate([0.4, 57.8, 50.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([0.4, 65, 50.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([0.4, 72.2, 50.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([0.4, 57.8, 57.9]) rotate([90, 0, 90]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([0.4, 65, 57.9]) rotate([90, 0, 90]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([0.4, 72.2, 57.9]) rotate([90, 0, 90]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([0.4, 57.8, 67.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([0.4, 65, 67.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([0.4, 72.2, 67.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([6.525, 78.6, 50.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([13.175, 78.6, 50.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([19.825, 78.6, 50.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([26.475, 78.6, 50.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([6.525, 78.6, 57.9]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([13.175, 78.6, 57.9]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([19.825, 78.6, 57.9]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([26.475, 78.6, 57.9]) rotate([90, 0, 0]) linear_extrude(height=3.2) translate([-1, 0]) square([2, 3]);
  translate([6.525, 78.6, 67.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([13.175, 78.6, 67.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([19.825, 78.6, 67.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([26.475, 78.6, 67.1]) rotate([90, 0, 0]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([29.4, 57.8, 67.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([29.4, 65, 67.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
  translate([29.4, 72.2, 67.1]) rotate([90, 0, 90]) linear_extrude(height=3.2) union() { translate([-1, 0]) square([2, 2]); translate([0, 2]) circle(r=1, $fn=16); }
}
}
  }
  difference() {
  color([0.210, 0.260, 0.350]) {
union() {
  translate([1, 52, 75.2]) cube([31, 26, 0.75]);
  polyhedron(points=[[1, 52, 75.95], [32, 52, 75.95], [32, 78, 75.95], [1, 78, 75.95], [3.2, 54.2, 79.56], [29.8, 54.2, 79.56], [29.8, 75.8, 79.56], [3.2, 75.8, 79.56]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([3, 54, 79.36]) cube([27, 22, 0.55]);
  polyhedron(points=[[3.2, 54.2, 79.76], [29.8, 54.2, 79.76], [29.8, 75.8, 79.76], [3.2, 75.8, 79.76], [4.2, 55.2, 80.7], [28.8, 55.2, 80.7], [28.8, 74.8, 80.7], [4.2, 74.8, 80.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([4.9667, 52.15, 76.15]) cube([2.4, 3, 2.5]);
  translate([4.8167, 52.05, 78.3]) cube([2.7, 3.1, 0.45]);
  translate([4.9667, 74.85, 76.15]) cube([2.4, 3, 2.5]);
  translate([15.3, 52.15, 76.15]) cube([2.4, 3, 2.5]);
  translate([15.15, 52.05, 78.3]) cube([2.7, 3.1, 0.45]);
  translate([15.3, 74.85, 76.15]) cube([2.4, 3, 2.5]);
  translate([25.6333, 52.15, 76.15]) cube([2.4, 3, 2.5]);
  translate([25.4833, 52.05, 78.3]) cube([2.7, 3.1, 0.45]);
  translate([25.6333, 74.85, 76.15]) cube([2.4, 3, 2.5]);
  translate([1.15, 55.1333, 76.15]) cube([3, 2.4, 2.5]);
  translate([28.85, 55.1333, 76.15]) cube([3, 2.4, 2.5]);
  translate([1.15, 63.8, 76.15]) cube([3, 2.4, 2.5]);
  translate([28.85, 63.8, 76.15]) cube([3, 2.4, 2.5]);
  translate([1.15, 72.4667, 76.15]) cube([3, 2.4, 2.5]);
  translate([28.85, 72.4667, 76.15]) cube([3, 2.4, 2.5]);
}
}
  color([0.150, 0.180, 0.220]) {
union() {
  translate([2.75, 53.55, 45.2]) cube([27.5, 2.2, 33.9]);
  translate([7.5, 58.8, 80.15]) cube([1.8, 12.4, 0.8]);
  translate([11.3, 58.8, 80.15]) cube([1.8, 12.4, 0.8]);
  translate([15.1, 58.8, 80.15]) cube([1.8, 12.4, 0.8]);
  translate([18.9, 58.8, 80.15]) cube([1.8, 12.4, 0.8]);
  translate([22.7, 58.8, 80.15]) cube([1.8, 12.4, 0.8]);
}
}
}
}
  union() {
  difference() {
    color([0.310, 0.480, 0.610]) {
union() {
  translate([32, 55.4, 46.7]) cube([15.6, 19.2, 7.8]);
  translate([32, 55, 46.7]) cube([16, 20, 1.35]);
  union() {
  translate([32.8, 55.8, 45.7]) cube([14.4, 18.4, 1.1]);
  polyhedron(points=[[32.95, 63.3, 45.87], [32.8, 63.3, 45.87], [32.46, 63.3, 46.15], [32.8, 63.3, 46.43], [32.95, 63.3, 46.43], [32.95, 66.7, 45.87], [32.8, 66.7, 45.87], [32.46, 66.7, 46.15], [32.8, 66.7, 46.43], [32.95, 66.7, 46.43]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[47.05, 63.3, 45.87], [47.2, 63.3, 45.87], [47.54, 63.3, 46.15], [47.2, 63.3, 46.43], [47.05, 63.3, 46.43], [47.05, 66.7, 45.87], [47.2, 66.7, 45.87], [47.54, 66.7, 46.15], [47.2, 66.7, 46.43], [47.05, 66.7, 46.43]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
}
  translate([32, 55, 46.7]) cube([1.15, 1.15, 7.8]);
  translate([32, 73.85, 46.7]) cube([1.15, 1.15, 7.8]);
  translate([46.85, 55, 46.7]) cube([1.15, 1.15, 7.8]);
  translate([46.85, 73.85, 46.7]) cube([1.15, 1.15, 7.8]);
  translate([34.074, 55, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([34.074, 55, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([38.6073, 55, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([38.6073, 55, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([43.1407, 55, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([43.1407, 55, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([34.074, 74.3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([34.074, 74.3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([38.6073, 74.3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([38.6073, 74.3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([43.1407, 74.3, 47.55]) cube([2.7853, 0.7, 0.55]);
  translate([43.1407, 74.3, 50.65]) cube([2.7853, 0.7, 0.45]);
  translate([47.3, 57.7333, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 57.7333, 50.65]) cube([0.7, 2.8, 0.45]);
  translate([47.3, 63.6, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 63.6, 50.65]) cube([0.7, 2.8, 0.45]);
  translate([47.3, 69.4667, 47.55]) cube([0.7, 2.8, 0.55]);
  translate([47.3, 69.4667, 50.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([38.4, 70.5, 45.3]) cylinder(h=2.2, r=2.7, $fn=24);
  translate([44.24, 65, 45.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.7675, 1.175]) circle(r=0.31, $fn=10); translate([-1.7675, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([-1.7675, -1.175]) circle(r=0.31, $fn=10); translate([-0.2635, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.175]) circle(r=0.31, $fn=10); translate([0.5944, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([0.5944, -1.175]) circle(r=0.31, $fn=10); translate([1.0155, 0.188]) circle(r=0.31, $fn=10); } hull() { translate([1.0155, 0.188]) circle(r=0.31, $fn=10); translate([1.4366, -1.175]) circle(r=0.31, $fn=10); } hull() { translate([1.4366, -1.175]) circle(r=0.31, $fn=10); translate([1.7675, 1.175]) circle(r=0.31, $fn=10); } }
  translate([33.45, 56.45, 46.75]) cube([13.1, 17.1, 6.95]);
  translate([35.4667, 57.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([40, 57.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([44.5333, 57.05, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([35.4667, 75.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([40, 75.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([44.5333, 75.6, 48.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.0427, 0]) square([2.0853, 1.5073]); translate([0, 1.5073]) circle(r=1.0427, $fn=16); }
  translate([45.95, 59.1333, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([45.95, 65, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
  translate([45.95, 70.8667, 48.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) union() { translate([-1.05, 0]) square([2.1, 1.5]); translate([0, 1.5]) circle(r=1.05, $fn=16); }
}
}
  }
  color([0.240, 0.480, 0.440]) {
union() {
  union() {
  translate([32, 55, 54.5]) cube([16, 20, 0.75]);
  polyhedron(points=[[32, 55, 55.25], [48, 55, 55.25], [48, 75, 55.25], [32, 75, 55.25], [35.2775, 58.2775, 58.7], [44.7225, 58.2775, 58.7], [44.7225, 71.7225, 58.7], [35.2775, 71.7225, 58.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
}
}
}
  union() {
    translate([28.5, 61, 46.75]) cube([5.5, 12, 6.65]);
  }
}
