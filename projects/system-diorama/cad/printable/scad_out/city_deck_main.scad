// System Diorama - Printable Upper Main City Deck (print/city_deck_main.stl)
// Lays nearly flat on build plate (z=36.9..46.7 mm) — eliminates 24.5 mm mid-air supports!
$fn = 32;

intersection() {
  union() {
  difference() {
    union() {
      color([0.520, 0.560, 0.610]) {
translate([0, 0, 39.3]) cube([150, 80, 1.4]);
}
      color([0.520, 0.560, 0.610]) {
translate([0, 0, 40.6]) cube([40, 80, 6.1]);
}
      color([0.520, 0.560, 0.610]) {
translate([40, 0, 40.6]) cube([8, 14, 6.1]);
}
      color([0.520, 0.560, 0.610]) {
translate([40, 25, 40.6]) cube([8, 55, 6.1]);
}
      color([0.520, 0.560, 0.610]) {
polyhedron(points=[[40, 14, 40], [48, 14, 40], [48, 25, 40], [40, 25, 40], [40, 14, 46.7], [48, 14, 40.7], [48, 25, 40.7], [40, 25, 46.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
      color([0.520, 0.560, 0.610]) {
translate([0, -20, 14.8]) cube([19.75, 20, 1.9]);
}
      color([0.130, 0.160, 0.210]) {
translate([2.25, 0, 14.8]) cube([17.5, 1.55, 25.9]);
}
      color([0.520, 0.560, 0.610]) {
translate([77.25, -20, 14.8]) cube([56.1, 20, 1.9]);
}
      color([0.130, 0.160, 0.210]) {
translate([77.75, 0, 14.8]) cube([55.6, 1.55, 25.9]);
}
      color([0.520, 0.560, 0.610]) {
translate([133.6, -20, 39.3]) cube([16.4, 20.1, 1.4]);
}
      color([0.520, 0.560, 0.610]) {
intersection() {
  translate([0, 0, 14.8]) linear_extrude(height=42) polygon(points=[[77, -20], [88, -20], [88.0048, -9.902], [88.0192, -9.8049], [88.0431, -9.7097], [88.0761, -9.6173], [88.1181, -9.5286], [88.1685, -9.4444], [88.227, -9.3656], [88.2929, -9.2929], [88.3656, -9.227], [88.4444, -9.1685], [88.5286, -9.1181], [88.6173, -9.0761], [88.7097, -9.0431], [88.8049, -9.0192], [88.902, -9.0048], [89, -9], [122, -9], [123.1762, -8.9422], [124.3411, -8.7694], [125.4834, -8.4833], [126.5922, -8.0866], [127.6568, -7.5831], [128.6668, -6.9776], [129.6127, -6.2761], [130.4853, -5.4853], [131.2761, -4.6127], [131.9776, -3.6668], [132.5831, -2.6568], [133.0866, -1.5922], [133.4833, -0.4834], [133.7694, 0.6589], [133.9422, 1.8238], [134, 3], [123, 3], [122.9952, 2.902], [122.9808, 2.8049], [122.9569, 2.7097], [122.9239, 2.6173], [122.8819, 2.5286], [122.8315, 2.4444], [122.773, 2.3656], [122.7071, 2.2929], [122.6344, 2.227], [122.5556, 2.1685], [122.4714, 2.1181], [122.3827, 2.0761], [122.2903, 2.0431], [122.1951, 2.0192], [122.098, 2.0048], [122, 2], [89, 2], [87.8238, 1.9422], [86.6589, 1.7694], [85.5166, 1.4833], [84.4078, 1.0866], [83.3432, 0.5831], [82.3332, -0.0224], [81.3873, -0.7239], [80.5147, -1.5147], [79.7239, -2.3873], [79.0224, -3.3332], [78.4169, -4.3432], [77.9134, -5.4078], [77.5167, -6.5166], [77.2306, -7.6589], [77.0578, -8.8238], [77, -10]]);
  translate([0, 0.25, 0]) rotate([90, 0, 0]) linear_extrude(height=21.25) polygon(points=[[88.5, 15.1], [133.3, 15.1], [133.3, 40.7], [122, 40.7], [88.5, 15.9415]]);
}
}
      difference() {
  intersection() {
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([58.2, 67.2, 38.2]) cube([13.6, 8.6, 1.25]); union() { translate([65.75, 69, 37.8]) cube([5, 5, 2]); } }
}
  translate([73.45, 71.5, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.48, 0.8]) circle(r=0.31, $fn=10); translate([0.08, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.08, 1.25]) circle(r=0.31, $fn=10); translate([0.08, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.56, -1.25]) circle(r=0.31, $fn=10); translate([0.72, -1.25]) circle(r=0.31, $fn=10); } }
} }
  difference() {
  union() {
    translate([4.2, 4.2, 37.95]) cube([141.6, 71.6, 2.2]);
    translate([51, 75.8, 37.95]) cube([28, 1.9, 2.2]);
  }
  union() {
    translate([82, 4.2, 37.9]) cube([26, 1.6, 2.3]);
    translate([4.2, 68, 37.9]) cube([26.8, 9.7, 2.3]);
  }
}
}
  union() { translate([59.0646, 67.875, 38.12]) cube([17.5, 0.7, 0.48]); translate([59.0646, 77.675, 38.12]) cube([17.5, 0.7, 0.48]); }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([84.2, 64.2, 38.2]) cube([15.6, 11.6, 1.25]); union() { translate([89.3, 69.9, 37.8]) cube([5.4, 5.4, 2]); } }
}
  union() { translate([83.25, 67.35, 38.12]) cube([17.5, 0.7, 0.48]); translate([83.25, 77.15, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([92, 68, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.48, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([109.2, 64.2, 38.2]) cube([15.6, 11.6, 1.25]); union() { translate([118.75, 67.5, 37.8]) cube([5, 5, 2]); } }
}
  union() { translate([112.5, 64.75, 38.12]) cube([17.5, 0.7, 0.48]); translate([112.5, 74.55, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([121.25, 65.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0.05]) circle(r=0.31, $fn=10); translate([0.8, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0.05]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([141.2, 40.2, 38.2]) cube([4.6, 15.6, 1.25]); union() { translate([140.5, 49.9, 37.8]) cube([5, 5, 2]); } }
}
  union() { translate([137.75, 43.65, 38.12]) cube([0.7, 17.5, 0.48]); translate([147.55, 43.65, 38.12]) cube([0.7, 17.5, 0.48]); }
}
  translate([142.4, 47.6, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.24, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([134.2, 24.2, 38.2]) cube([11.6, 13.6, 1.25]); union() { translate([138.3, 31.5, 37.8]) cube([5.4, 5.4, 2]); } }
}
  union() { translate([132.25, 28.95, 38.12]) cube([13.25, 0.7, 0.48]); translate([132.25, 38.75, 38.12]) cube([13.25, 0.7, 0.48]); }
}
  translate([141, 29.6, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 0]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
}
      difference() {
  intersection() {
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([109.7, 3.45, 38.2]) cube([8.6, 8.1, 1.25]); union() { translate([114.45, 6.1, 37.8]) cube([2.8, 2.8, 2]); } }
}
  translate([120.65, 7.5, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0.8]) circle(r=0.31, $fn=10); translate([1.1435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.1435, 1.25]) circle(r=0.31, $fn=10); translate([1.1435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5035, -1.25]) circle(r=0.31, $fn=10); translate([1.7835, -1.25]) circle(r=0.31, $fn=10); } }
} }
  difference() {
  union() {
    translate([4.2, 4.2, 37.95]) cube([141.6, 71.6, 2.2]);
    translate([51, 75.8, 37.95]) cube([28, 1.9, 2.2]);
  }
  union() {
    translate([82, 4.2, 37.9]) cube([26, 1.6, 2.3]);
    translate([4.2, 68, 37.9]) cube([26.8, 9.7, 2.3]);
  }
}
}
  union() { translate([106.5581, 3.5581, 38.12]) cube([17.5, 0.7, 0.48]); translate([106.5581, 13.3581, 38.12]) cube([17.5, 0.7, 0.48]); }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([78.2, 5.2, 38.2]) cube([16.6, 8.6, 1.25]); union() { translate([88.75, 7, 37.8]) cube([5, 5, 2]); } }
}
  union() { translate([82.5, 4.25, 38.12]) cube([17.5, 0.7, 0.48]); translate([82.5, 14.05, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([96.05, 9.5, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -0.125]) circle(r=0.31, $fn=10); translate([1.8635, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([1.5435, 1.25]) circle(r=0.31, $fn=10); translate([1.5435, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([64.2, 4.2, 38.2]) cube([11.6, 9.6, 1.25]); union() { translate([67.5, 7.9, 37.8]) cube([5, 5, 2]); } }
}
  union() { translate([64.75, 4.5, 38.12]) cube([0.7, 14.65, 0.48]); translate([74.55, 4.5, 38.12]) cube([0.7, 14.65, 0.48]); }
}
  translate([74.8, 10.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.05]) circle(r=0.31, $fn=10); translate([1.8635, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0.05]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([65.2, 25.2, 38.2]) cube([11.6, 11.6, 1.25]); union() { translate([70.75, 28.5, 37.8]) cube([5, 5, 2]); } }
}
  union() { translate([64.5, 25.75, 38.12]) cube([17.5, 0.7, 0.48]); translate([64.5, 35.55, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([73.25, 26.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0.8]) circle(r=0.31, $fn=10); translate([1.1435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.1435, 1.25]) circle(r=0.31, $fn=10); translate([1.1435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5035, -1.25]) circle(r=0.31, $fn=10); translate([1.7835, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([75.2, 66.2, 38.2]) cube([8.6, 6.6, 1.25]); union() { translate([77.3, 67.3, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([70.75, 64.25, 38.12]) cube([17.5, 0.7, 0.48]); translate([70.75, 74.05, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([79.5, 64.9, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 0.875]) circle(r=0.31, $fn=10); translate([-0.48, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.48, 1.25]) circle(r=0.31, $fn=10); translate([0.56, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.56, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0.75]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([59.2, 40.2, 38.2]) cube([10.6, 6.6, 1.25]); union() { translate([64.55, 41.4, 37.8]) cube([4.2, 4.2, 2]); } }
}
  union() { translate([57.9, 38.25, 38.12]) cube([17.5, 0.7, 0.48]); translate([57.9, 48.05, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([66.65, 38.9, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
}
      color([0.130, 0.160, 0.210]) {
translate([70.2, 43.2, 38.2]) cube([6.6, 9.6, 1.25]);
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([95.2, 4.2, 38.2]) cube([6.6, 9.6, 1.25]); union() { translate([96.3, 5.8, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([93.25, 4.5, 38.12]) cube([0.7, 12.25, 0.48]); translate([103.05, 4.5, 38.12]) cube([0.7, 12.25, 0.48]); }
}
  translate([98.5, 13.2, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([134.2, 44.2, 38.2]) cube([6.6, 7.6, 1.25]); union() { translate([135.3, 45.8, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([132.25, 39.25, 38.12]) cube([0.7, 17.5, 0.48]); translate([142.05, 39.25, 38.12]) cube([0.7, 17.5, 0.48]); }
}
  translate([137.5, 43.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([140.2, 14.2, 38.2]) cube([5.6, 9.6, 1.25]); union() { translate([140.7, 16.6, 37.8]) cube([4.8, 4.8, 2]); } }
}
  union() { translate([137.85, 10.25, 38.12]) cube([0.7, 17.5, 0.48]); translate([147.65, 10.25, 38.12]) cube([0.7, 17.5, 0.48]); }
}
  translate([143.1, 14.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([109.2, 45.2, 38.2]) cube([7.6, 7.6, 1.25]); union() { translate([111.6, 49.1, 37.8]) cube([2.8, 2.8, 2]); } }
}
  union() { translate([104.25, 45.25, 38.12]) cube([17.5, 0.7, 0.48]); translate([104.25, 55.05, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([118.2, 50.5, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
}
      difference() {
  intersection() {
  translate([140.5, 71, 0]) rotate([0, 0, 45]) translate([-140.5, -71, 0]) { difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([136.7, 67.7, 38.2]) cube([7.6, 6.6, 1.25]); union() { translate([139.3, 71, 37.8]) cube([2.4, 2.4, 2]); } }
}
  translate([140.5, 67.6, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0]) circle(r=0.31, $fn=10); translate([-0.8, 0]) circle(r=0.31, $fn=10); } }
} }
  difference() {
  union() {
    translate([4.2, 4.2, 37.95]) cube([141.6, 71.6, 2.2]);
    translate([51, 75.8, 37.95]) cube([28, 1.9, 2.2]);
  }
  union() {
    translate([82, 4.2, 37.9]) cube([26, 1.6, 2.3]);
    translate([4.2, 68, 37.9]) cube([26.8, 9.7, 2.3]);
  }
}
}
  union() { translate([130.9015, 66.5985, 38.12]) cube([14.5985, 0.7, 0.48]); translate([130.9015, 76.3985, 38.12]) cube([14.5985, 0.7, 0.48]); }
}
      color([0.130, 0.160, 0.210]) {
translate([137.2, 6.2, 38.2]) cube([6.6, 5.6, 1.25]);
}
      difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([101.7, 70.2, 38.2]) cube([5.6, 5.6, 1.25]); union() { translate([103.55, 73.1, 37.8]) cube([1.9, 1.9, 2]); } }
}
  union() { translate([95.75, 68.8, 38.12]) cube([17.5, 0.7, 0.48]); translate([95.75, 78.6, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([104.5, 69.45, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -0.125]) circle(r=0.31, $fn=10); translate([0.8, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([0.48, 1.25]) circle(r=0.31, $fn=10); translate([0.48, -1.25]) circle(r=0.31, $fn=10); } }
}
      color([0.130, 0.160, 0.210]) {
translate([135.8, -13.8, 38.2]) cube([11.6, 11.6, 1.25]);
}
    }
    union() {
      color([0.190, 0.220, 0.270]) {
intersection() {
  translate([0, 0, 16]) linear_extrude(height=32) union() { polygon(points=[[79, -20], [86, -20], [86.0144, -9.7059], [86.0576, -9.4147], [86.1292, -9.1291], [86.2284, -8.8519], [86.3542, -8.5858], [86.5056, -8.3333], [86.681, -8.0968], [86.8787, -7.8787], [87.0968, -7.681], [87.3333, -7.5056], [87.5858, -7.3542], [87.8519, -7.2284], [88.1291, -7.1292], [88.4147, -7.0576], [88.7059, -7.0144], [89, -7], [122, -7], [122.9802, -6.9518], [123.9509, -6.8079], [124.9028, -6.5694], [125.8268, -6.2388], [126.714, -5.8192], [127.5557, -5.3147], [128.3439, -4.7301], [129.0711, -4.0711], [129.7301, -3.3439], [130.3147, -2.5557], [130.8192, -1.714], [131.2388, -0.8268], [131.5694, 0.0972], [131.8079, 1.0491], [131.9518, 2.0198], [132, 3], [125, 3], [124.9856, 2.7059], [124.9424, 2.4147], [124.8708, 2.1291], [124.7716, 1.8519], [124.6458, 1.5858], [124.4944, 1.3333], [124.319, 1.0968], [124.1213, 0.8787], [123.9032, 0.681], [123.6667, 0.5056], [123.4142, 0.3542], [123.1481, 0.2284], [122.8709, 0.1292], [122.5853, 0.0576], [122.2941, 0.0144], [122, 0], [89, 0], [88.0198, -0.0482], [87.0491, -0.1921], [86.0972, -0.4306], [85.1732, -0.7612], [84.286, -1.1808], [83.4443, -1.6853], [82.6561, -2.2699], [81.9289, -2.9289], [81.2699, -3.6561], [80.6853, -4.4443], [80.1808, -5.286], [79.7612, -6.1732], [79.4306, -7.0972], [79.1921, -8.0491], [79.0482, -9.0198], [79, -10]]); translate([125, 2.5]) square([7, 30]); }
  translate([0, 36.0, 0]) rotate([90, 0, 0]) linear_extrude(height=60.0) polygon(points=[[70, 16.3], [89.5, 16.3], [122, 40.295], [140, 40.295], [140, 45], [70, 45]]);
}
}
      color([0.190, 0.220, 0.270]) {
union() {
translate([0, 0, 40.3]) linear_extrude(height=2.0) difference() { hull() { translate([65, 31]) circle(r=15, $fn=48); translate([117, 31]) circle(r=15, $fn=48); translate([117, 47]) circle(r=15, $fn=48); translate([65, 47]) circle(r=15, $fn=48); } hull() { translate([65, 31]) circle(r=8, $fn=40); translate([117, 31]) circle(r=8, $fn=40); translate([117, 47]) circle(r=8, $fn=40); translate([65, 47]) circle(r=8, $fn=40); } }
translate([50, 23, 40.3]) cube([7, 8, 2]);
translate([0, 0, 40.3]) linear_extrude(height=2) polygon(points=[[125, 8], [124.9615, 8.7841], [124.8463, 9.5607], [124.6555, 10.3223], [124.391, 11.0615], [124.0554, 11.7712], [123.6518, 12.4446], [123.1841, 13.0751], [122.6569, 13.6569], [122.0751, 14.1841], [121.4446, 14.6518], [120.7712, 15.0554], [120.0615, 15.391], [119.3223, 15.6555], [118.5607, 15.8463], [117.7841, 15.9615], [117, 16], [117, 23], [125, 23]]);
translate([-0.5, 16, 46.3]) cube([40.55, 7, 3]);
translate([47.95, 16, 40.3]) cube([18.1, 7, 3]);
polyhedron(points=[[39.95, 16, 46.3], [48.05, 16, 40.3], [48.05, 23, 40.3], [39.95, 23, 46.3], [39.95, 16, 50], [48.05, 16, 50], [48.05, 23, 50], [39.95, 23, 50]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
      color([0.270, 0.310, 0.370]) {
translate([4, 27, 46.5]) cube([28, 11, 1]);
}
      color([0.130, 0.160, 0.210]) {
union() {
translate([1.55, 52.55, 45.5]) cube([29.9, 24.9, 1.6]);
translate([1.2, 54.75, 45.5]) cube([0.65, 2.9, 1.6]);
translate([2.75, 53.55, 38.7]) cube([27.5, 2.2, 8.4]);
translate([3.95, 55.4, 38.7]) cube([25.1, 20.6, 8.4]);
polyhedron(points=[[14.55, 52.7, 45.81], [14.55, 52.55, 45.81], [14.55, 52.13, 46.15], [14.55, 52.55, 46.49], [14.55, 52.7, 46.49], [18.45, 52.7, 45.81], [18.45, 52.55, 45.81], [18.45, 52.13, 46.15], [18.45, 52.55, 46.49], [18.45, 52.7, 46.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
polyhedron(points=[[14.55, 77.3, 45.81], [14.55, 77.45, 45.81], [14.55, 77.87, 46.15], [14.55, 77.45, 46.49], [14.55, 77.3, 46.49], [18.45, 77.3, 45.81], [18.45, 77.45, 45.81], [18.45, 77.87, 46.15], [18.45, 77.45, 46.49], [18.45, 77.3, 46.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
translate([80.65, 30.65, 39.5]) cube([26.7, 16.7, 1.6]);
translate([80.3, 32.25, 39.5]) cube([0.65, 2.7, 1.6]);
translate([94, 39, 37.7]) cylinder(h=3.5, r=2.6, $fn=28);
translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([93.04, 32.3]) circle(r=0.34, $fn=10); translate([93.04, 35.3]) circle(r=0.34, $fn=10); } hull() { translate([93.04, 35.3]) circle(r=0.34, $fn=10); translate([94, 33.44]) circle(r=0.34, $fn=10); } hull() { translate([94, 33.44]) circle(r=0.34, $fn=10); translate([94.96, 35.3]) circle(r=0.34, $fn=10); } hull() { translate([94.96, 35.3]) circle(r=0.34, $fn=10); translate([94.96, 32.3]) circle(r=0.34, $fn=10); } }
polyhedron(points=[[92.05, 30.8, 39.81], [92.05, 30.65, 39.81], [92.05, 30.23, 40.15], [92.05, 30.65, 40.49], [92.05, 30.8, 40.49], [95.95, 30.8, 39.81], [95.95, 30.65, 39.81], [95.95, 30.23, 40.15], [95.95, 30.65, 40.49], [95.95, 30.8, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
polyhedron(points=[[92.05, 47.2, 39.81], [92.05, 47.35, 39.81], [92.05, 47.77, 40.15], [92.05, 47.35, 40.49], [92.05, 47.2, 40.49], [95.95, 47.2, 39.81], [95.95, 47.35, 39.81], [95.95, 47.77, 40.15], [95.95, 47.35, 40.49], [95.95, 47.2, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([32.55, 55.55, 45.5]) cube([14.9, 18.9, 1.6]);
  polyhedron(points=[[32.7, 63.05, 45.81], [32.55, 63.05, 45.81], [32.13, 63.05, 46.15], [32.55, 63.05, 46.49], [32.7, 63.05, 46.49], [32.7, 66.95, 45.81], [32.55, 66.95, 45.81], [32.13, 66.95, 46.15], [32.55, 66.95, 46.49], [32.7, 66.95, 46.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[47.3, 63.05, 45.81], [47.45, 63.05, 45.81], [47.87, 63.05, 46.15], [47.45, 63.05, 46.49], [47.3, 63.05, 46.49], [47.3, 66.95, 45.81], [47.45, 66.95, 45.81], [47.87, 66.95, 46.15], [47.45, 66.95, 46.49], [47.3, 66.95, 46.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([37.3, 68.5, 38.8]) cube([5.4, 5.4, 8.4]);
  translate([34.75, 62.45, 38.9]) cube([10.5, 13.35, 3.6]);
  translate([40, 66, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([38.2325, 63.235]) circle(r=0.31, $fn=10); translate([38.2325, 60.885]) circle(r=0.31, $fn=10); } hull() { translate([38.2325, 60.885]) circle(r=0.31, $fn=10); translate([39.7365, 60.885]) circle(r=0.31, $fn=10); } hull() { translate([40.2635, 63.235]) circle(r=0.31, $fn=10); translate([40.5944, 60.885]) circle(r=0.31, $fn=10); } hull() { translate([40.5944, 60.885]) circle(r=0.31, $fn=10); translate([41.0155, 62.248]) circle(r=0.31, $fn=10); } hull() { translate([41.0155, 62.248]) circle(r=0.31, $fn=10); translate([41.4366, 60.885]) circle(r=0.31, $fn=10); } hull() { translate([41.4366, 60.885]) circle(r=0.31, $fn=10); translate([41.7675, 63.235]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { translate([58.55, 67.55, 39.5]) cube([12.9, 7.9, 1.6]); }
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { translate([58.2, 68.3, 39.5]) cube([0.65, 2.3, 1.6]); }
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { polyhedron(points=[[63.05, 67.7, 39.81], [63.05, 67.55, 39.81], [63.05, 67.13, 40.15], [63.05, 67.55, 40.49], [63.05, 67.7, 40.49], [66.95, 67.7, 39.81], [66.95, 67.55, 39.81], [66.95, 67.13, 40.15], [66.95, 67.55, 40.49], [66.95, 67.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10); }
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { polyhedron(points=[[63.05, 75.3, 39.81], [63.05, 75.45, 39.81], [63.05, 75.87, 40.15], [63.05, 75.45, 40.49], [63.05, 75.3, 40.49], [66.95, 75.3, 39.81], [66.95, 75.45, 39.81], [66.95, 75.87, 40.15], [66.95, 75.45, 40.49], [66.95, 75.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10); }
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { translate([65.75, 69, 37.7]) cube([5, 5, 3.5]); }
  translate([65, 71.5, 0]) rotate([0, 0, 30]) translate([-65, -71.5, 0]) { translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([61.7338, 72.252]) circle(r=0.31, $fn=10); translate([62.2602, 72.675]) circle(r=0.31, $fn=10); } hull() { translate([62.2602, 72.675]) circle(r=0.31, $fn=10); translate([62.2602, 70.325]) circle(r=0.31, $fn=10); } hull() { translate([61.6586, 70.325]) circle(r=0.31, $fn=10); translate([62.8618, 70.325]) circle(r=0.31, $fn=10); } } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([84.55, 64.55, 39.5]) cube([14.9, 12.9, 1.6]);
  polyhedron(points=[[90.05, 64.7, 39.81], [90.05, 64.55, 39.81], [90.05, 64.13, 40.15], [90.05, 64.55, 40.49], [90.05, 64.7, 40.49], [93.95, 64.7, 39.81], [93.95, 64.55, 39.81], [93.95, 64.13, 40.15], [93.95, 64.55, 40.49], [93.95, 64.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[90.05, 77.3, 39.81], [90.05, 77.45, 39.81], [90.05, 77.87, 40.15], [90.05, 77.45, 40.49], [90.05, 77.3, 40.49], [93.95, 77.3, 39.81], [93.95, 77.45, 39.81], [93.95, 77.87, 40.15], [93.95, 77.45, 40.49], [93.95, 77.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([89.3, 69.9, 37.7]) cube([5.4, 5.4, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([86.208, 71.8225]) circle(r=0.31, $fn=10); translate([86.5088, 72.175]) circle(r=0.31, $fn=10); } hull() { translate([86.5088, 72.175]) circle(r=0.31, $fn=10); translate([87.4864, 72.175]) circle(r=0.31, $fn=10); } hull() { translate([87.4864, 72.175]) circle(r=0.31, $fn=10); translate([87.712, 71.705]) circle(r=0.31, $fn=10); } hull() { translate([87.712, 71.705]) circle(r=0.31, $fn=10); translate([86.208, 69.825]) circle(r=0.31, $fn=10); } hull() { translate([86.208, 69.825]) circle(r=0.31, $fn=10); translate([87.712, 69.825]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([109.55, 64.55, 39.5]) cube([14.9, 10.9, 1.6]);
  translate([109.2, 65.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[115.05, 64.7, 39.81], [115.05, 64.55, 39.81], [115.05, 64.13, 40.15], [115.05, 64.55, 40.49], [115.05, 64.7, 40.49], [118.95, 64.7, 39.81], [118.95, 64.55, 39.81], [118.95, 64.13, 40.15], [118.95, 64.55, 40.49], [118.95, 64.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[115.05, 75.3, 39.81], [115.05, 75.45, 39.81], [115.05, 75.87, 40.15], [115.05, 75.45, 40.49], [115.05, 75.3, 40.49], [118.95, 75.3, 39.81], [118.95, 75.45, 39.81], [118.95, 75.87, 40.15], [118.95, 75.45, 40.49], [118.95, 75.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([118.75, 67.5, 37.7]) cube([5, 5, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([113.433, 71.175]) circle(r=0.31, $fn=10); translate([114.937, 71.175]) circle(r=0.31, $fn=10); } hull() { translate([114.937, 71.175]) circle(r=0.31, $fn=10); translate([114.937, 68.825]) circle(r=0.31, $fn=10); } hull() { translate([114.937, 68.825]) circle(r=0.31, $fn=10); translate([113.433, 68.825]) circle(r=0.31, $fn=10); } hull() { translate([113.7338, 70]) circle(r=0.31, $fn=10); translate([114.937, 70]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([141.55, 40.55, 39.5]) cube([6.9, 14.9, 1.6]);
  polyhedron(points=[[141.7, 46.05, 39.81], [141.55, 46.05, 39.81], [141.13, 46.05, 40.15], [141.55, 46.05, 40.49], [141.7, 46.05, 40.49], [141.7, 49.95, 39.81], [141.55, 49.95, 39.81], [141.13, 49.95, 40.15], [141.55, 49.95, 40.49], [141.7, 49.95, 40.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[148.3, 46.05, 39.81], [148.45, 46.05, 39.81], [148.87, 46.05, 40.15], [148.45, 46.05, 40.49], [148.3, 46.05, 40.49], [148.3, 49.95, 39.81], [148.45, 49.95, 39.81], [148.87, 49.95, 40.15], [148.45, 49.95, 40.49], [148.3, 49.95, 40.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([140.5, 49.9, 37.7]) cube([5, 5, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([143.448, 46.435]) circle(r=0.31, $fn=10); translate([143.448, 45.1425]) circle(r=0.31, $fn=10); } hull() { translate([143.448, 45.1425]) circle(r=0.31, $fn=10); translate([144.952, 45.1425]) circle(r=0.31, $fn=10); } hull() { translate([144.6512, 46.435]) circle(r=0.31, $fn=10); translate([144.6512, 44.085]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([134.55, 24.55, 39.5]) cube([12.9, 12.9, 1.6]);
  translate([134.2, 25.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[139.05, 24.7, 39.81], [139.05, 24.55, 39.81], [139.05, 24.13, 40.15], [139.05, 24.55, 40.49], [139.05, 24.7, 40.49], [142.95, 24.7, 39.81], [142.95, 24.55, 39.81], [142.95, 24.13, 40.15], [142.95, 24.55, 40.49], [142.95, 24.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[139.05, 37.3, 39.81], [139.05, 37.45, 39.81], [139.05, 37.87, 40.15], [139.05, 37.45, 40.49], [139.05, 37.3, 40.49], [142.95, 37.3, 39.81], [142.95, 37.45, 39.81], [142.95, 37.87, 40.15], [142.95, 37.45, 40.49], [142.95, 37.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([138.3, 31.5, 37.7]) cube([5.4, 5.4, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([137.212, 32.175]) circle(r=0.31, $fn=10); translate([135.708, 32.175]) circle(r=0.31, $fn=10); } hull() { translate([135.708, 32.175]) circle(r=0.31, $fn=10); translate([135.708, 31.047]) circle(r=0.31, $fn=10); } hull() { translate([135.708, 31.047]) circle(r=0.31, $fn=10); translate([137.212, 31.047]) circle(r=0.31, $fn=10); } hull() { translate([137.212, 31.047]) circle(r=0.31, $fn=10); translate([137.212, 29.825]) circle(r=0.31, $fn=10); } hull() { translate([137.212, 29.825]) circle(r=0.31, $fn=10); translate([135.708, 29.825]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { translate([110.05, 3.8, 39.5]) cube([7.9, 7.4, 1.6]); }
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { translate([109.7, 4.55, 39.5]) cube([0.65, 2.3, 1.6]); }
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { polyhedron(points=[[112.486, 3.95, 39.81], [112.486, 3.8, 39.81], [112.486, 3.38, 40.15], [112.486, 3.8, 40.49], [112.486, 3.95, 40.49], [115.514, 3.95, 39.81], [115.514, 3.8, 39.81], [115.514, 3.38, 40.15], [115.514, 3.8, 40.49], [115.514, 3.95, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10); }
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { polyhedron(points=[[112.486, 11.05, 39.81], [112.486, 11.2, 39.81], [112.486, 11.62, 40.15], [112.486, 11.2, 40.49], [112.486, 11.05, 40.49], [115.514, 11.05, 39.81], [115.514, 11.2, 39.81], [115.514, 11.62, 40.15], [115.514, 11.2, 40.49], [115.514, 11.05, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10); }
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { translate([114.45, 6.1, 37.7]) cube([2.8, 2.8, 3.5]); }
  translate([114, 7.5, 0]) rotate([0, 0, 45]) translate([-114, -7.5, 0]) { translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([113.037, 8.675]) circle(r=0.31, $fn=10); translate([111.533, 8.675]) circle(r=0.31, $fn=10); } hull() { translate([111.533, 8.675]) circle(r=0.31, $fn=10); translate([111.533, 6.325]) circle(r=0.31, $fn=10); } hull() { translate([111.533, 6.325]) circle(r=0.31, $fn=10); translate([113.037, 6.325]) circle(r=0.31, $fn=10); } hull() { translate([113.037, 6.325]) circle(r=0.31, $fn=10); translate([113.037, 7.5]) circle(r=0.31, $fn=10); } hull() { translate([113.037, 7.5]) circle(r=0.31, $fn=10); translate([111.533, 7.5]) circle(r=0.31, $fn=10); } } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([78.55, 5.55, 39.5]) cube([15.9, 7.9, 1.6]);
  translate([78.2, 6.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[84.55, 5.7, 39.81], [84.55, 5.55, 39.81], [84.55, 5.13, 40.15], [84.55, 5.55, 40.49], [84.55, 5.7, 40.49], [88.45, 5.7, 39.81], [88.45, 5.55, 39.81], [88.45, 5.13, 40.15], [88.45, 5.55, 40.49], [88.45, 5.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[84.55, 13.3, 39.81], [84.55, 13.45, 39.81], [84.55, 13.87, 40.15], [84.55, 13.45, 40.49], [84.55, 13.3, 40.49], [88.45, 13.3, 39.81], [88.45, 13.45, 39.81], [88.45, 13.87, 40.15], [88.45, 13.45, 40.49], [88.45, 13.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([88.75, 7, 37.7]) cube([5, 5, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([82.933, 10.675]) circle(r=0.31, $fn=10); translate([84.437, 10.675]) circle(r=0.31, $fn=10); } hull() { translate([84.437, 10.675]) circle(r=0.31, $fn=10); translate([83.4594, 8.325]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([64.55, 1.55, 39.5]) cube([10.9, 11.9, 1.6]);
  translate([64.2, 2.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[64.7, 5.55, 39.81], [64.55, 5.55, 39.81], [64.13, 5.55, 40.15], [64.55, 5.55, 40.49], [64.7, 5.55, 40.49], [64.7, 9.45, 39.81], [64.55, 9.45, 39.81], [64.13, 9.45, 40.15], [64.55, 9.45, 40.49], [64.7, 9.45, 40.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[75.3, 5.55, 39.81], [75.45, 5.55, 39.81], [75.87, 5.55, 40.15], [75.45, 5.55, 40.49], [75.3, 5.55, 40.49], [75.3, 9.45, 39.81], [75.45, 9.45, 39.81], [75.87, 9.45, 40.15], [75.45, 9.45, 40.49], [75.3, 9.45, 40.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([67.5, 7.9, 37.7]) cube([5, 5, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([69.248, 4.225]) circle(r=0.31, $fn=10); translate([70.752, 4.225]) circle(r=0.31, $fn=10); } hull() { translate([70.752, 4.225]) circle(r=0.31, $fn=10); translate([70.752, 6.575]) circle(r=0.31, $fn=10); } hull() { translate([70.752, 6.575]) circle(r=0.31, $fn=10); translate([69.248, 6.575]) circle(r=0.31, $fn=10); } hull() { translate([69.248, 6.575]) circle(r=0.31, $fn=10); translate([69.248, 4.225]) circle(r=0.31, $fn=10); } hull() { translate([69.248, 5.4]) circle(r=0.31, $fn=10); translate([70.752, 5.4]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([65.55, 25.55, 39.5]) cube([10.9, 10.9, 1.6]);
  translate([65.2, 26.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[69.05, 25.7, 39.81], [69.05, 25.55, 39.81], [69.05, 25.13, 40.15], [69.05, 25.55, 40.49], [69.05, 25.7, 40.49], [72.95, 25.7, 39.81], [72.95, 25.55, 39.81], [72.95, 25.13, 40.15], [72.95, 25.55, 40.49], [72.95, 25.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[69.05, 36.3, 39.81], [69.05, 36.45, 39.81], [69.05, 36.87, 40.15], [69.05, 36.45, 40.49], [69.05, 36.3, 40.49], [72.95, 36.3, 39.81], [72.95, 36.45, 39.81], [72.95, 36.87, 40.15], [72.95, 36.45, 40.49], [72.95, 36.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([70.75, 28.5, 37.7]) cube([5, 5, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([67.433, 29.825]) circle(r=0.31, $fn=10); translate([68.937, 29.825]) circle(r=0.31, $fn=10); } hull() { translate([68.937, 29.825]) circle(r=0.31, $fn=10); translate([68.937, 32.175]) circle(r=0.31, $fn=10); } hull() { translate([68.937, 32.175]) circle(r=0.31, $fn=10); translate([67.433, 32.175]) circle(r=0.31, $fn=10); } hull() { translate([67.433, 32.175]) circle(r=0.31, $fn=10); translate([67.433, 31]) circle(r=0.31, $fn=10); } hull() { translate([67.433, 31]) circle(r=0.31, $fn=10); translate([68.937, 31]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([34.55, 38.55, 45.5]) cube([12.9, 10.9, 1.6]);
  translate([34.2, 39.3, 45.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[39.05, 38.7, 45.81], [39.05, 38.55, 45.81], [39.05, 38.13, 46.15], [39.05, 38.55, 46.49], [39.05, 38.7, 46.49], [42.95, 38.7, 45.81], [42.95, 38.55, 45.81], [42.95, 38.13, 46.15], [42.95, 38.55, 46.49], [42.95, 38.7, 46.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[39.05, 49.3, 45.81], [39.05, 49.45, 45.81], [39.05, 49.87, 46.15], [39.05, 49.45, 46.49], [39.05, 49.3, 46.49], [42.95, 49.3, 45.81], [42.95, 49.45, 45.81], [42.95, 49.87, 46.15], [42.95, 49.45, 46.49], [42.95, 49.3, 46.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([41.75, 41.5, 38.8]) cube([5, 5, 8.4]);
  translate([39, 35.25, 38.9]) cube([7.5, 14.25, 3.6]);
  translate([44.25, 38.8, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([36.7183, 44.752]) circle(r=0.31, $fn=10); translate([37.2447, 45.175]) circle(r=0.31, $fn=10); } hull() { translate([37.2447, 45.175]) circle(r=0.31, $fn=10); translate([37.2447, 42.825]) circle(r=0.31, $fn=10); } hull() { translate([36.6431, 42.825]) circle(r=0.31, $fn=10); translate([37.8463, 42.825]) circle(r=0.31, $fn=10); } hull() { translate([38.4485, 42.825]) circle(r=0.31, $fn=10); translate([39.9525, 42.825]) circle(r=0.31, $fn=10); } hull() { translate([39.9525, 42.825]) circle(r=0.31, $fn=10); translate([39.9525, 45.175]) circle(r=0.31, $fn=10); } hull() { translate([39.9525, 45.175]) circle(r=0.31, $fn=10); translate([38.4485, 45.175]) circle(r=0.31, $fn=10); } hull() { translate([38.4485, 45.175]) circle(r=0.31, $fn=10); translate([38.4485, 42.825]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { translate([4.25, 4, 45.5]) cube([11.9, 6.4, 1.6]); }
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { translate([3.9, 4.75, 45.5]) cube([0.65, 2.3, 1.6]); }
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { polyhedron(points=[[8.25, 4.15, 45.81], [8.25, 4, 45.81], [8.25, 3.58, 46.15], [8.25, 4, 46.49], [8.25, 4.15, 46.49], [12.15, 4.15, 45.81], [12.15, 4, 45.81], [12.15, 3.58, 46.15], [12.15, 4, 46.49], [12.15, 4.15, 46.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10); }
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { polyhedron(points=[[8.25, 10.25, 45.81], [8.25, 10.4, 45.81], [8.25, 10.82, 46.15], [8.25, 10.4, 46.49], [8.25, 10.25, 46.49], [12.15, 10.25, 45.81], [12.15, 10.4, 45.81], [12.15, 10.82, 46.15], [12.15, 10.4, 46.49], [12.15, 10.25, 46.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10); }
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { translate([10.75, 4.85, 38.8]) cube([4.7, 4.7, 8.4]); }
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { translate([13.1, 12.6, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.8235, -1.25]) circle(r=0.31, $fn=10); } } }
  translate([10.2, 7.2, 0]) rotate([0, 0, -30]) translate([-10.2, -7.2, 0]) { translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([5.7675, 8.375]) circle(r=0.31, $fn=10); translate([6.0984, 6.025]) circle(r=0.31, $fn=10); } hull() { translate([6.0984, 6.025]) circle(r=0.31, $fn=10); translate([6.5195, 7.388]) circle(r=0.31, $fn=10); } hull() { translate([6.5195, 7.388]) circle(r=0.31, $fn=10); translate([6.9406, 6.025]) circle(r=0.31, $fn=10); } hull() { translate([6.9406, 6.025]) circle(r=0.31, $fn=10); translate([7.2715, 8.375]) circle(r=0.31, $fn=10); } hull() { translate([8.0993, 7.952]) circle(r=0.31, $fn=10); translate([8.6257, 8.375]) circle(r=0.31, $fn=10); } hull() { translate([8.6257, 8.375]) circle(r=0.31, $fn=10); translate([8.6257, 6.025]) circle(r=0.31, $fn=10); } hull() { translate([8.0241, 6.025]) circle(r=0.31, $fn=10); translate([9.2273, 6.025]) circle(r=0.31, $fn=10); } } }
  translate([4.2, 4.2, 38.9]) cube([17.2615, 6.8, 3.6]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([36.55, 2.55, 45.5]) cube([8.9, 7.9, 1.6]);
  translate([36.2, 3.3, 45.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[39.326, 2.7, 45.81], [39.326, 2.55, 45.81], [39.326, 2.13, 46.15], [39.326, 2.55, 46.49], [39.326, 2.7, 46.49], [42.674, 2.7, 45.81], [42.674, 2.55, 45.81], [42.674, 2.13, 46.15], [42.674, 2.55, 46.49], [42.674, 2.7, 46.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[39.326, 10.3, 45.81], [39.326, 10.45, 45.81], [39.326, 10.87, 46.15], [39.326, 10.45, 46.49], [39.326, 10.3, 46.49], [42.674, 10.3, 45.81], [42.674, 10.45, 45.81], [42.674, 10.87, 46.15], [42.674, 10.45, 46.49], [42.674, 10.3, 46.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([42.35, 5.3, 38.8]) cube([2.4, 2.4, 8.4]);
  translate([38.3, 4.2, 38.9]) cube([8.2, 11.05, 3.6]);
  translate([43.55, 11.9, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0]) circle(r=0.31, $fn=10); translate([0.2635, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([37.7175, 7.675]) circle(r=0.31, $fn=10); translate([38.0484, 5.325]) circle(r=0.31, $fn=10); } hull() { translate([38.0484, 5.325]) circle(r=0.31, $fn=10); translate([38.4695, 6.688]) circle(r=0.31, $fn=10); } hull() { translate([38.4695, 6.688]) circle(r=0.31, $fn=10); translate([38.8906, 5.325]) circle(r=0.31, $fn=10); } hull() { translate([38.8906, 5.325]) circle(r=0.31, $fn=10); translate([39.2215, 7.675]) circle(r=0.31, $fn=10); } hull() { translate([39.7485, 7.3225]) circle(r=0.31, $fn=10); translate([40.0493, 7.675]) circle(r=0.31, $fn=10); } hull() { translate([40.0493, 7.675]) circle(r=0.31, $fn=10); translate([41.0269, 7.675]) circle(r=0.31, $fn=10); } hull() { translate([41.0269, 7.675]) circle(r=0.31, $fn=10); translate([41.2525, 7.205]) circle(r=0.31, $fn=10); } hull() { translate([41.2525, 7.205]) circle(r=0.31, $fn=10); translate([39.7485, 5.325]) circle(r=0.31, $fn=10); } hull() { translate([39.7485, 5.325]) circle(r=0.31, $fn=10); translate([41.2525, 5.325]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([75.55, 66.55, 39.5]) cube([7.9, 5.9, 1.6]);
  polyhedron(points=[[77.986, 66.7, 39.81], [77.986, 66.55, 39.81], [77.986, 66.13, 40.15], [77.986, 66.55, 40.49], [77.986, 66.7, 40.49], [81.014, 66.7, 39.81], [81.014, 66.55, 39.81], [81.014, 66.13, 40.15], [81.014, 66.55, 40.49], [81.014, 66.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[77.986, 72.3, 39.81], [77.986, 72.45, 39.81], [77.986, 72.87, 40.15], [77.986, 72.45, 40.49], [77.986, 72.3, 40.49], [81.014, 72.3, 39.81], [81.014, 72.45, 39.81], [81.014, 72.87, 40.15], [81.014, 72.45, 40.49], [81.014, 72.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([77.3, 67.3, 37.7]) cube([4.4, 4.4, 3.5]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([59.55, 40.55, 39.5]) cube([9.9, 5.9, 1.6]);
  polyhedron(points=[[62.666, 40.7, 39.81], [62.666, 40.55, 39.81], [62.666, 40.13, 40.15], [62.666, 40.55, 40.49], [62.666, 40.7, 40.49], [66.334, 40.7, 39.81], [66.334, 40.55, 39.81], [66.334, 40.13, 40.15], [66.334, 40.55, 40.49], [66.334, 40.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[62.666, 46.3, 39.81], [62.666, 46.45, 39.81], [62.666, 46.87, 40.15], [62.666, 46.45, 40.49], [62.666, 46.3, 40.49], [66.334, 46.3, 39.81], [66.334, 46.45, 39.81], [66.334, 46.87, 40.15], [66.334, 46.45, 40.49], [66.334, 46.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([64.55, 41.4, 37.7]) cube([4.2, 4.2, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([62.812, 44.675]) circle(r=0.31, $fn=10); translate([61.308, 44.675]) circle(r=0.31, $fn=10); } hull() { translate([61.308, 44.675]) circle(r=0.31, $fn=10); translate([61.308, 42.325]) circle(r=0.31, $fn=10); } hull() { translate([61.308, 42.325]) circle(r=0.31, $fn=10); translate([62.812, 42.325]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([70.55, 43.55, 39.5]) cube([5.9, 8.9, 1.6]);
  polyhedron(points=[[70.7, 46.326, 39.81], [70.55, 46.326, 39.81], [70.13, 46.326, 40.15], [70.55, 46.326, 40.49], [70.7, 46.326, 40.49], [70.7, 49.674, 39.81], [70.55, 49.674, 39.81], [70.13, 49.674, 40.15], [70.55, 49.674, 40.49], [70.7, 49.674, 40.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[76.3, 46.326, 39.81], [76.45, 46.326, 39.81], [76.87, 46.326, 40.15], [76.45, 46.326, 40.49], [76.3, 46.326, 40.49], [76.3, 49.674, 39.81], [76.45, 49.674, 39.81], [76.87, 49.674, 40.15], [76.45, 49.674, 40.49], [76.3, 49.674, 40.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([73.5, 48, 37.7]) cylinder(h=3.5, r=2.05, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([95.55, 2.55, 39.5]) cube([5.9, 10.9, 1.6]);
  polyhedron(points=[[95.7, 6.05, 39.81], [95.55, 6.05, 39.81], [95.13, 6.05, 40.15], [95.55, 6.05, 40.49], [95.7, 6.05, 40.49], [95.7, 9.95, 39.81], [95.55, 9.95, 39.81], [95.13, 9.95, 40.15], [95.55, 9.95, 40.49], [95.7, 9.95, 40.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[101.3, 6.05, 39.81], [101.45, 6.05, 39.81], [101.87, 6.05, 40.15], [101.45, 6.05, 40.49], [101.3, 6.05, 40.49], [101.3, 9.95, 39.81], [101.45, 9.95, 39.81], [101.87, 9.95, 40.15], [101.45, 9.95, 40.49], [101.3, 9.95, 40.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([96.3, 5.8, 37.7]) cube([4.4, 4.4, 3.5]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([134.55, 44.55, 39.5]) cube([5.9, 6.9, 1.6]);
  polyhedron(points=[[134.7, 46.646, 39.81], [134.55, 46.646, 39.81], [134.13, 46.646, 40.15], [134.55, 46.646, 40.49], [134.7, 46.646, 40.49], [134.7, 49.354, 39.81], [134.55, 49.354, 39.81], [134.13, 49.354, 40.15], [134.55, 49.354, 40.49], [134.7, 49.354, 40.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[140.3, 46.646, 39.81], [140.45, 46.646, 39.81], [140.87, 46.646, 40.15], [140.45, 46.646, 40.49], [140.3, 46.646, 40.49], [140.3, 49.354, 39.81], [140.45, 49.354, 39.81], [140.87, 49.354, 40.15], [140.45, 49.354, 40.49], [140.3, 49.354, 40.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([135.3, 45.8, 37.7]) cube([4.4, 4.4, 3.5]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([140.55, 14.55, 39.5]) cube([6.9, 8.9, 1.6]);
  translate([140.2, 15.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[140.7, 17.326, 39.81], [140.55, 17.326, 39.81], [140.13, 17.326, 40.15], [140.55, 17.326, 40.49], [140.7, 17.326, 40.49], [140.7, 20.674, 39.81], [140.55, 20.674, 39.81], [140.13, 20.674, 40.15], [140.55, 20.674, 40.49], [140.7, 20.674, 40.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[147.3, 17.326, 39.81], [147.45, 17.326, 39.81], [147.87, 17.326, 40.15], [147.45, 17.326, 40.49], [147.3, 17.326, 40.49], [147.3, 20.674, 39.81], [147.45, 20.674, 39.81], [147.87, 20.674, 40.15], [147.45, 20.674, 40.49], [147.3, 20.674, 40.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([140.7, 16.6, 37.7]) cube([4.8, 4.8, 3.5]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([109.55, 45.55, 39.5]) cube([6.9, 6.9, 1.6]);
  translate([109.2, 46.3, 39.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[111.646, 45.7, 39.81], [111.646, 45.55, 39.81], [111.646, 45.13, 40.15], [111.646, 45.55, 40.49], [111.646, 45.7, 40.49], [114.354, 45.7, 39.81], [114.354, 45.55, 39.81], [114.354, 45.13, 40.15], [114.354, 45.55, 40.49], [114.354, 45.7, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[111.646, 52.3, 39.81], [111.646, 52.45, 39.81], [111.646, 52.87, 40.15], [111.646, 52.45, 40.49], [111.646, 52.3, 40.49], [114.354, 52.3, 39.81], [114.354, 52.45, 39.81], [114.354, 52.87, 40.15], [114.354, 52.45, 40.49], [114.354, 52.3, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([111.6, 49.1, 37.7]) cube([2.8, 2.8, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([112.392, 48.31]) circle(r=0.31, $fn=10); translate([113.608, 48.31]) circle(r=0.31, $fn=10); } hull() { translate([113, 48.31]) circle(r=0.31, $fn=10); translate([113, 46.41]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([140.5, 71, 0]) rotate([0, 0, 45]) translate([-140.5, -71, 0]) { translate([137.05, 68.05, 39.5]) cube([6.9, 5.9, 1.6]); }
  translate([140.5, 71, 0]) rotate([0, 0, 45]) translate([-140.5, -71, 0]) { polyhedron(points=[[139.146, 68.2, 39.81], [139.146, 68.05, 39.81], [139.146, 67.63, 40.15], [139.146, 68.05, 40.49], [139.146, 68.2, 40.49], [141.854, 68.2, 39.81], [141.854, 68.05, 39.81], [141.854, 67.63, 40.15], [141.854, 68.05, 40.49], [141.854, 68.2, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10); }
  translate([140.5, 71, 0]) rotate([0, 0, 45]) translate([-140.5, -71, 0]) { polyhedron(points=[[139.146, 73.8, 39.81], [139.146, 73.95, 39.81], [139.146, 74.37, 40.15], [139.146, 73.95, 40.49], [139.146, 73.8, 40.49], [141.854, 73.8, 39.81], [141.854, 73.95, 39.81], [141.854, 74.37, 40.15], [141.854, 73.95, 40.49], [141.854, 73.8, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10); }
  translate([140.5, 71, 0]) rotate([0, 0, 45]) translate([-140.5, -71, 0]) { translate([139.3, 71, 37.7]) cube([2.4, 2.4, 3.5]); }
  translate([140.5, 71, 0]) rotate([0, 0, 45]) translate([-140.5, -71, 0]) { translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([140.2365, 70.21]) circle(r=0.31, $fn=10); translate([139.3725, 70.21]) circle(r=0.31, $fn=10); } hull() { translate([139.3725, 70.21]) circle(r=0.31, $fn=10); translate([139.3725, 68.86]) circle(r=0.31, $fn=10); } hull() { translate([139.3725, 68.86]) circle(r=0.31, $fn=10); translate([140.2365, 68.86]) circle(r=0.31, $fn=10); } hull() { translate([139.3725, 69.535]) circle(r=0.31, $fn=10); translate([140.0637, 69.535]) circle(r=0.31, $fn=10); } hull() { translate([140.7635, 70.0075]) circle(r=0.31, $fn=10); translate([140.9363, 70.21]) circle(r=0.31, $fn=10); } hull() { translate([140.9363, 70.21]) circle(r=0.31, $fn=10); translate([141.4979, 70.21]) circle(r=0.31, $fn=10); } hull() { translate([141.4979, 70.21]) circle(r=0.31, $fn=10); translate([141.6275, 69.94]) circle(r=0.31, $fn=10); } hull() { translate([141.6275, 69.94]) circle(r=0.31, $fn=10); translate([140.7635, 68.86]) circle(r=0.31, $fn=10); } hull() { translate([140.7635, 68.86]) circle(r=0.31, $fn=10); translate([141.6275, 68.86]) circle(r=0.31, $fn=10); } } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([137.45, 6.45, 39.5]) cube([6.1, 5.1, 1.6]);
  polyhedron(points=[[139.274, 6.6, 39.81], [139.274, 6.45, 39.81], [139.274, 6.03, 40.15], [139.274, 6.45, 40.49], [139.274, 6.6, 40.49], [141.726, 6.6, 39.81], [141.726, 6.45, 39.81], [141.726, 6.03, 40.15], [141.726, 6.45, 40.49], [141.726, 6.6, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[139.274, 11.4, 39.81], [139.274, 11.55, 39.81], [139.274, 11.97, 40.15], [139.274, 11.55, 40.49], [139.274, 11.4, 40.49], [141.726, 11.4, 39.81], [141.726, 11.55, 39.81], [141.726, 11.97, 40.15], [141.726, 11.55, 40.49], [141.726, 11.4, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([140.5, 10.05, 37.7]) cylinder(h=3.5, r=0.95, $fn=20);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([140.3045, 8.39]) circle(r=0.23, $fn=10); translate([139.5301, 8.39]) circle(r=0.23, $fn=10); } hull() { translate([139.5301, 8.39]) circle(r=0.23, $fn=10); translate([139.5301, 7.18]) circle(r=0.23, $fn=10); } hull() { translate([139.5301, 7.18]) circle(r=0.23, $fn=10); translate([140.3045, 7.18]) circle(r=0.23, $fn=10); } hull() { translate([139.5301, 7.785]) circle(r=0.23, $fn=10); translate([140.1496, 7.785]) circle(r=0.23, $fn=10); } hull() { translate([140.6955, 8.39]) circle(r=0.23, $fn=10); translate([141.4699, 8.39]) circle(r=0.23, $fn=10); } hull() { translate([141.4699, 8.39]) circle(r=0.23, $fn=10); translate([141.4699, 7.18]) circle(r=0.23, $fn=10); } hull() { translate([141.4699, 7.18]) circle(r=0.23, $fn=10); translate([140.6955, 7.18]) circle(r=0.23, $fn=10); } hull() { translate([140.8504, 7.785]) circle(r=0.23, $fn=10); translate([141.4699, 7.785]) circle(r=0.23, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([101.95, 70.45, 39.5]) cube([5.1, 5.1, 1.6]);
  polyhedron(points=[[103.434, 70.6, 39.81], [103.434, 70.45, 39.81], [103.434, 70.03, 40.15], [103.434, 70.45, 40.49], [103.434, 70.6, 40.49], [105.566, 70.6, 39.81], [105.566, 70.45, 39.81], [105.566, 70.03, 40.15], [105.566, 70.45, 40.49], [105.566, 70.6, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[103.434, 75.4, 39.81], [103.434, 75.55, 39.81], [103.434, 75.97, 40.15], [103.434, 75.55, 40.49], [103.434, 75.4, 40.49], [105.566, 75.4, 39.81], [105.566, 75.55, 39.81], [105.566, 75.97, 40.15], [105.566, 75.55, 40.49], [105.566, 75.4, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([103.55, 73.1, 37.7]) cube([1.9, 1.9, 3.5]);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([104.3045, 72.39]) circle(r=0.23, $fn=10); translate([103.5301, 72.39]) circle(r=0.23, $fn=10); } hull() { translate([103.5301, 72.39]) circle(r=0.23, $fn=10); translate([103.5301, 71.18]) circle(r=0.23, $fn=10); } hull() { translate([103.5301, 71.18]) circle(r=0.23, $fn=10); translate([104.3045, 71.18]) circle(r=0.23, $fn=10); } hull() { translate([103.5301, 71.785]) circle(r=0.23, $fn=10); translate([104.1496, 71.785]) circle(r=0.23, $fn=10); } hull() { translate([104.8504, 72.1722]) circle(r=0.23, $fn=10); translate([105.1214, 72.39]) circle(r=0.23, $fn=10); } hull() { translate([105.1214, 72.39]) circle(r=0.23, $fn=10); translate([105.1214, 71.18]) circle(r=0.23, $fn=10); } hull() { translate([104.8117, 71.18]) circle(r=0.23, $fn=10); translate([105.4312, 71.18]) circle(r=0.23, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([3.55, -10.45, 15.5]) cube([8.9, 9.9, 1.6]);
  translate([3.2, -9.7, 15.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[3.7, -7.334, 15.81], [3.55, -7.334, 15.81], [3.13, -7.334, 16.15], [3.55, -7.334, 16.49], [3.7, -7.334, 16.49], [3.7, -3.666, 15.81], [3.55, -3.666, 15.81], [3.13, -3.666, 16.15], [3.55, -3.666, 16.49], [3.7, -3.666, 16.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[12.3, -7.334, 15.81], [12.45, -7.334, 15.81], [12.87, -7.334, 16.15], [12.45, -7.334, 16.49], [12.3, -7.334, 16.49], [12.3, -3.666, 15.81], [12.45, -3.666, 15.81], [12.87, -3.666, 16.15], [12.45, -3.666, 16.49], [12.3, -3.666, 16.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([5.5, -8.5, 14.3]) cube([5, 5, 2.9]);
  translate([0, 0, 15.2]) linear_extrude(height=0.4) union() { hull() { translate([6.9045, -2.71]) circle(r=0.31, $fn=10); translate([7.3205, -1.41]) circle(r=0.31, $fn=10); } hull() { translate([7.3205, -1.41]) circle(r=0.31, $fn=10); translate([7.7365, -2.71]) circle(r=0.31, $fn=10); } hull() { translate([7.0709, -2.255]) circle(r=0.31, $fn=10); translate([7.5701, -2.255]) circle(r=0.31, $fn=10); } hull() { translate([8.4299, -1.644]) circle(r=0.31, $fn=10); translate([8.7211, -1.41]) circle(r=0.31, $fn=10); } hull() { translate([8.7211, -1.41]) circle(r=0.31, $fn=10); translate([8.7211, -2.71]) circle(r=0.31, $fn=10); } hull() { translate([8.3883, -2.71]) circle(r=0.31, $fn=10); translate([9.0539, -2.71]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([13.55, -9.45, 15.5]) cube([5.9, 8.9, 1.6]);
  polyhedron(points=[[13.7, -6.674, 15.81], [13.55, -6.674, 15.81], [13.13, -6.674, 16.15], [13.55, -6.674, 16.49], [13.7, -6.674, 16.49], [13.7, -3.326, 15.81], [13.55, -3.326, 15.81], [13.13, -3.326, 16.15], [13.55, -3.326, 16.49], [13.7, -3.326, 16.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[19.3, -6.674, 15.81], [19.45, -6.674, 15.81], [19.87, -6.674, 16.15], [19.45, -6.674, 16.49], [19.3, -6.674, 16.49], [19.3, -3.326, 15.81], [19.45, -3.326, 15.81], [19.87, -3.326, 16.15], [19.45, -3.326, 16.49], [19.3, -3.326, 16.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([16.5, -5, 14.3]) cylinder(h=2.9, r=2.05, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([4.55, -18.45, 15.5]) cube([10.9, 6.9, 1.6]);
  translate([4.2, -17.7, 15.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[8.05, -18.3, 15.81], [8.05, -18.45, 15.81], [8.05, -18.87, 16.15], [8.05, -18.45, 16.49], [8.05, -18.3, 16.49], [11.95, -18.3, 15.81], [11.95, -18.45, 15.81], [11.95, -18.87, 16.15], [11.95, -18.45, 16.49], [11.95, -18.3, 16.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[8.05, -11.7, 15.81], [8.05, -11.55, 15.81], [8.05, -11.13, 16.15], [8.05, -11.55, 16.49], [8.05, -11.7, 16.49], [11.95, -11.7, 15.81], [11.95, -11.55, 15.81], [11.95, -11.13, 16.15], [11.95, -11.55, 16.49], [11.95, -11.7, 16.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([12.95, -15, 14.3]) cylinder(h=2.9, r=1.8, $fn=20);
  translate([0, 0, 15.2]) linear_extrude(height=0.4) union() { hull() { translate([6.1175, -16.175]) circle(r=0.31, $fn=10); translate([6.8695, -13.825]) circle(r=0.31, $fn=10); } hull() { translate([6.8695, -13.825]) circle(r=0.31, $fn=10); translate([7.6215, -16.175]) circle(r=0.31, $fn=10); } hull() { translate([6.4183, -15.3525]) circle(r=0.31, $fn=10); translate([7.3207, -15.3525]) circle(r=0.31, $fn=10); } hull() { translate([8.4493, -14.248]) circle(r=0.31, $fn=10); translate([8.9757, -13.825]) circle(r=0.31, $fn=10); } hull() { translate([8.9757, -13.825]) circle(r=0.31, $fn=10); translate([8.9757, -16.175]) circle(r=0.31, $fn=10); } hull() { translate([8.3741, -16.175]) circle(r=0.31, $fn=10); translate([9.5773, -16.175]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([95, -14.5, 0]) rotate([0, 0, 20]) translate([-95, 14.5, 0]) { translate([90.05, -17.45, 15.5]) cube([9.9, 5.9, 1.6]); }
  translate([95, -14.5, 0]) rotate([0, 0, 20]) translate([-95, 14.5, 0]) { polyhedron(points=[[93.166, -17.3, 15.81], [93.166, -17.45, 15.81], [93.166, -17.87, 16.15], [93.166, -17.45, 16.49], [93.166, -17.3, 16.49], [96.834, -17.3, 15.81], [96.834, -17.45, 15.81], [96.834, -17.87, 16.15], [96.834, -17.45, 16.49], [96.834, -17.3, 16.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10); }
  translate([95, -14.5, 0]) rotate([0, 0, 20]) translate([-95, 14.5, 0]) { polyhedron(points=[[93.166, -11.7, 15.81], [93.166, -11.55, 15.81], [93.166, -11.13, 16.15], [93.166, -11.55, 16.49], [93.166, -11.7, 16.49], [96.834, -11.7, 15.81], [96.834, -11.55, 15.81], [96.834, -11.13, 16.15], [96.834, -11.55, 16.49], [96.834, -11.7, 16.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10); }
  translate([95, -14.5, 0]) rotate([0, 0, 20]) translate([-95, 14.5, 0]) { translate([95.05, -16.6, 14.3]) cube([4.2, 4.2, 2.9]); }
  translate([95, -14.5, 0]) rotate([0, 0, 20]) translate([-95, 14.5, 0]) { translate([0, 0, 15.2]) linear_extrude(height=0.4) union() { hull() { translate([90.8629, -15.62]) circle(r=0.31, $fn=10); translate([91.5797, -13.38]) circle(r=0.31, $fn=10); } hull() { translate([91.5797, -13.38]) circle(r=0.31, $fn=10); translate([92.2965, -15.62]) circle(r=0.31, $fn=10); } hull() { translate([91.1496, -14.836]) circle(r=0.31, $fn=10); translate([92.0098, -14.836]) circle(r=0.31, $fn=10); } hull() { translate([92.8235, -13.716]) circle(r=0.31, $fn=10); translate([93.1102, -13.38]) circle(r=0.31, $fn=10); } hull() { translate([93.1102, -13.38]) circle(r=0.31, $fn=10); translate([94.0421, -13.38]) circle(r=0.31, $fn=10); } hull() { translate([94.0421, -13.38]) circle(r=0.31, $fn=10); translate([94.2571, -13.828]) circle(r=0.31, $fn=10); } hull() { translate([94.2571, -13.828]) circle(r=0.31, $fn=10); translate([92.8235, -15.62]) circle(r=0.31, $fn=10); } hull() { translate([92.8235, -15.62]) circle(r=0.31, $fn=10); translate([94.2571, -15.62]) circle(r=0.31, $fn=10); } } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([102.55, -16.45, 15.5]) cube([6.4, 6.9, 1.6]);
  translate([102.2, -15.7, 15.5]) cube([0.65, 2.3, 1.6]);
  polyhedron(points=[[102.7, -14.354, 15.81], [102.55, -14.354, 15.81], [102.13, -14.354, 16.15], [102.55, -14.354, 16.49], [102.7, -14.354, 16.49], [102.7, -11.646, 15.81], [102.55, -11.646, 15.81], [102.13, -11.646, 16.15], [102.55, -11.646, 16.49], [102.7, -11.646, 16.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[108.8, -14.354, 15.81], [108.95, -14.354, 15.81], [109.37, -14.354, 16.15], [108.95, -14.354, 16.49], [108.8, -14.354, 16.49], [108.8, -11.646, 15.81], [108.95, -11.646, 15.81], [109.37, -11.646, 16.15], [108.95, -11.646, 16.49], [108.8, -11.646, 16.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([105.75, -11.9, 14.3]) cylinder(h=2.9, r=1.8, $fn=20);
  translate([0, 0, 15.2]) linear_extrude(height=0.4) union() { hull() { translate([104.8505, -15.59]) circle(r=0.23, $fn=10); translate([105.2025, -14.49]) circle(r=0.23, $fn=10); } hull() { translate([105.2025, -14.49]) circle(r=0.23, $fn=10); translate([105.5545, -15.59]) circle(r=0.23, $fn=10); } hull() { translate([104.9913, -15.205]) circle(r=0.23, $fn=10); translate([105.4137, -15.205]) circle(r=0.23, $fn=10); } hull() { translate([106.6495, -14.49]) circle(r=0.23, $fn=10); translate([105.9455, -14.49]) circle(r=0.23, $fn=10); } hull() { translate([105.9455, -14.49]) circle(r=0.23, $fn=10); translate([105.9455, -15.018]) circle(r=0.23, $fn=10); } hull() { translate([105.9455, -15.018]) circle(r=0.23, $fn=10); translate([106.6495, -15.018]) circle(r=0.23, $fn=10); } hull() { translate([106.6495, -15.018]) circle(r=0.23, $fn=10); translate([106.6495, -15.59]) circle(r=0.23, $fn=10); } hull() { translate([106.6495, -15.59]) circle(r=0.23, $fn=10); translate([105.9455, -15.59]) circle(r=0.23, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([116.15, -19.45, 15.5]) cube([5.9, 6.9, 1.6]);
  polyhedron(points=[[116.3, -17.354, 15.81], [116.15, -17.354, 15.81], [115.73, -17.354, 16.15], [116.15, -17.354, 16.49], [116.3, -17.354, 16.49], [116.3, -14.646, 15.81], [116.15, -14.646, 15.81], [115.73, -14.646, 16.15], [116.15, -14.646, 16.49], [116.3, -14.646, 16.49]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
  polyhedron(points=[[121.9, -17.354, 15.81], [122.05, -17.354, 15.81], [122.47, -17.354, 16.15], [122.05, -17.354, 16.49], [121.9, -17.354, 16.49], [121.9, -14.646, 15.81], [122.05, -14.646, 15.81], [122.47, -14.646, 16.15], [122.05, -14.646, 16.49], [121.9, -14.646, 16.49]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
  translate([119.1, -16, 14.3]) cylinder(h=2.9, r=2.05, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([123.15, -15.45, 15.5]) cube([9.9, 5.9, 1.6]);
  polyhedron(points=[[126.266, -15.3, 15.81], [126.266, -15.45, 15.81], [126.266, -15.87, 16.15], [126.266, -15.45, 16.49], [126.266, -15.3, 16.49], [129.934, -15.3, 15.81], [129.934, -15.45, 15.81], [129.934, -15.87, 16.15], [129.934, -15.45, 16.49], [129.934, -15.3, 16.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[126.266, -9.7, 15.81], [126.266, -9.55, 15.81], [126.266, -9.13, 16.15], [126.266, -9.55, 16.49], [126.266, -9.7, 16.49], [129.934, -9.7, 15.81], [129.934, -9.55, 15.81], [129.934, -9.13, 16.15], [129.934, -9.55, 16.49], [129.934, -9.7, 16.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([130.55, -12.5, 14.3]) cylinder(h=2.9, r=1.8, $fn=20);
  translate([0, 0, 15.2]) linear_extrude(height=0.4) union() { hull() { translate([124.1925, -13.675]) circle(r=0.31, $fn=10); translate([124.9445, -11.325]) circle(r=0.31, $fn=10); } hull() { translate([124.9445, -11.325]) circle(r=0.31, $fn=10); translate([125.6965, -13.675]) circle(r=0.31, $fn=10); } hull() { translate([124.4933, -12.8525]) circle(r=0.31, $fn=10); translate([125.3957, -12.8525]) circle(r=0.31, $fn=10); } hull() { translate([126.2235, -11.325]) circle(r=0.31, $fn=10); translate([127.7275, -11.325]) circle(r=0.31, $fn=10); } hull() { translate([127.7275, -11.325]) circle(r=0.31, $fn=10); translate([127.7275, -13.675]) circle(r=0.31, $fn=10); } hull() { translate([127.7275, -13.675]) circle(r=0.31, $fn=10); translate([126.2235, -13.675]) circle(r=0.31, $fn=10); } hull() { translate([126.5243, -12.5]) circle(r=0.31, $fn=10); translate([127.7275, -12.5]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([134.15, -13.45, 39.5]) cube([12.9, 12.9, 1.6]);
  polyhedron(points=[[138.65, -13.3, 39.81], [138.65, -13.45, 39.81], [138.65, -13.87, 40.15], [138.65, -13.45, 40.49], [138.65, -13.3, 40.49], [142.55, -13.3, 39.81], [142.55, -13.45, 39.81], [142.55, -13.87, 40.15], [142.55, -13.45, 40.49], [142.55, -13.3, 40.49]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
  polyhedron(points=[[138.65, -0.7, 39.81], [138.65, -0.55, 39.81], [138.65, -0.13, 40.15], [138.65, -0.55, 40.49], [138.65, -0.7, 40.49], [142.55, -0.7, 39.81], [142.55, -0.55, 39.81], [142.55, -0.13, 40.15], [142.55, -0.55, 40.49], [142.55, -0.7, 40.49]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
  translate([140.6, -2.9, 37.7]) cylinder(h=3.5, r=1.8, $fn=20);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([138.8325, -10.215]) circle(r=0.31, $fn=10); translate([139.5845, -7.865]) circle(r=0.31, $fn=10); } hull() { translate([139.5845, -7.865]) circle(r=0.31, $fn=10); translate([140.3365, -10.215]) circle(r=0.31, $fn=10); } hull() { translate([139.1333, -9.3925]) circle(r=0.31, $fn=10); translate([140.0357, -9.3925]) circle(r=0.31, $fn=10); } hull() { translate([140.8635, -7.865]) circle(r=0.31, $fn=10); translate([140.8635, -9.1575]) circle(r=0.31, $fn=10); } hull() { translate([140.8635, -9.1575]) circle(r=0.31, $fn=10); translate([142.3675, -9.1575]) circle(r=0.31, $fn=10); } hull() { translate([142.0667, -7.865]) circle(r=0.31, $fn=10); translate([142.0667, -10.215]) circle(r=0.31, $fn=10); } }
}
}
      color([0.310, 0.360, 0.430]) {
translate([0, 0, 40.38]) linear_extrude(height=0.57) union() {
union() {
  hull() { translate([108.35, 39]) circle(r=0.325, $fn=12); translate([114, 39]) circle(r=0.325, $fn=12); }
  hull() { translate([114, 39]) circle(r=0.325, $fn=12); translate([116.5, 36.5]) circle(r=0.325, $fn=12); }
  hull() { translate([116.5, 36.5]) circle(r=0.325, $fn=12); translate([120.5, 36.5]) circle(r=0.325, $fn=12); }
  translate([108.35, 39]) circle(r=0.65, $fn=16);
  translate([120.5, 36.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([111.5, 39]) circle(r=0.325, $fn=12); translate([114.5, 42]) circle(r=0.325, $fn=12); }
  hull() { translate([114.5, 42]) circle(r=0.325, $fn=12); translate([120, 42]) circle(r=0.325, $fn=12); }
  translate([111.5, 39]) circle(r=0.65, $fn=16);
  translate([120, 42]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([108.35, 36.8]) circle(r=0.325, $fn=12); translate([111.5, 36.8]) circle(r=0.325, $fn=12); }
  hull() { translate([111.5, 36.8]) circle(r=0.325, $fn=12); translate([115, 33.3]) circle(r=0.325, $fn=12); }
  hull() { translate([115, 33.3]) circle(r=0.325, $fn=12); translate([115, 29]) circle(r=0.325, $fn=12); }
  hull() { translate([115, 29]) circle(r=0.325, $fn=12); translate([118.5, 29]) circle(r=0.325, $fn=12); }
  translate([108.35, 36.8]) circle(r=0.65, $fn=16);
  translate([118.5, 29]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([112.5, 33.3]) circle(r=0.325, $fn=12); translate([112.5, 30.8]) circle(r=0.325, $fn=12); }
  translate([112.5, 33.3]) circle(r=0.65, $fn=16);
  translate([112.5, 30.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([93, 29.65]) circle(r=0.325, $fn=12); translate([93, 24.4]) circle(r=0.325, $fn=12); }
  translate([93, 29.65]) circle(r=0.65, $fn=16);
  translate([93, 24.4]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([95, 29.65]) circle(r=0.325, $fn=12); translate([95, 24.4]) circle(r=0.325, $fn=12); }
  translate([95, 29.65]) circle(r=0.65, $fn=16);
  translate([95, 24.4]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([91, 29.65]) circle(r=0.325, $fn=12); translate([89.8, 28.8]) circle(r=0.325, $fn=12); }
  hull() { translate([89.8, 28.8]) circle(r=0.325, $fn=12); translate([82.2, 28.8]) circle(r=0.325, $fn=12); }
  translate([91, 29.65]) circle(r=0.65, $fn=16);
  translate([82.2, 28.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([97, 29.65]) circle(r=0.325, $fn=12); translate([98.2, 28.8]) circle(r=0.325, $fn=12); }
  hull() { translate([98.2, 28.8]) circle(r=0.325, $fn=12); translate([106.8, 28.8]) circle(r=0.325, $fn=12); }
  translate([97, 29.65]) circle(r=0.65, $fn=16);
  translate([106.8, 28.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([90.5, 48.35]) circle(r=0.325, $fn=12); translate([89.3, 49.2]) circle(r=0.325, $fn=12); }
  hull() { translate([89.3, 49.2]) circle(r=0.325, $fn=12); translate([82.2, 49.2]) circle(r=0.325, $fn=12); }
  translate([90.5, 48.35]) circle(r=0.65, $fn=16);
  translate([82.2, 49.2]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([97.5, 48.35]) circle(r=0.325, $fn=12); translate([98.7, 49.2]) circle(r=0.325, $fn=12); }
  hull() { translate([98.7, 49.2]) circle(r=0.325, $fn=12); translate([106.8, 49.2]) circle(r=0.325, $fn=12); }
  translate([97.5, 48.35]) circle(r=0.65, $fn=16);
  translate([106.8, 49.2]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([81.5, 53.6]) circle(r=0.325, $fn=12); translate([89, 53.6]) circle(r=0.325, $fn=12); }
  hull() { translate([89, 53.6]) circle(r=0.325, $fn=12); translate([90.2, 52.6]) circle(r=0.325, $fn=12); }
  translate([81.5, 53.6]) circle(r=0.65, $fn=16);
  translate([90.2, 52.6]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([106.5, 53.6]) circle(r=0.325, $fn=12); translate([99, 53.6]) circle(r=0.325, $fn=12); }
  hull() { translate([99, 53.6]) circle(r=0.325, $fn=12); translate([97.8, 52.6]) circle(r=0.325, $fn=12); }
  translate([106.5, 53.6]) circle(r=0.65, $fn=16);
  translate([97.8, 52.6]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([79.65, 39]) circle(r=0.325, $fn=12); translate([74.5, 39]) circle(r=0.325, $fn=12); }
  hull() { translate([74.5, 39]) circle(r=0.325, $fn=12); translate([72.5, 41]) circle(r=0.325, $fn=12); }
  hull() { translate([72.5, 41]) circle(r=0.325, $fn=12); translate([71.2, 41]) circle(r=0.325, $fn=12); }
  translate([79.65, 39]) circle(r=0.65, $fn=16);
  translate([71.2, 41]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([79.65, 40.8]) circle(r=0.325, $fn=12); translate([76, 40.8]) circle(r=0.325, $fn=12); }
  translate([79.65, 40.8]) circle(r=0.65, $fn=16);
  translate([76, 40.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([126.8, 64.5]) circle(r=0.325, $fn=12); translate([132.5, 64.5]) circle(r=0.325, $fn=12); }
  hull() { translate([132.5, 64.5]) circle(r=0.325, $fn=12); translate([134.5, 66.5]) circle(r=0.325, $fn=12); }
  hull() { translate([134.5, 66.5]) circle(r=0.325, $fn=12); translate([134.5, 73.5]) circle(r=0.325, $fn=12); }
  translate([126.8, 64.5]) circle(r=0.65, $fn=16);
  translate([134.5, 73.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([127, 76.2]) circle(r=0.325, $fn=12); translate([130.5, 76.2]) circle(r=0.325, $fn=12); }
  hull() { translate([130.5, 76.2]) circle(r=0.325, $fn=12); translate([134.5, 76.2]) circle(r=0.325, $fn=12); }
  translate([127, 76.2]) circle(r=0.65, $fn=16);
  translate([134.5, 76.2]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([53.5, 6.5]) circle(r=0.325, $fn=12); translate([53.5, 12.2]) circle(r=0.325, $fn=12); }
  hull() { translate([53.5, 12.2]) circle(r=0.325, $fn=12); translate([56, 14]) circle(r=0.325, $fn=12); }
  hull() { translate([56, 14]) circle(r=0.325, $fn=12); translate([61.5, 14]) circle(r=0.325, $fn=12); }
  translate([53.5, 6.5]) circle(r=0.65, $fn=16);
  translate([61.5, 14]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([53.5, 6.5]) circle(r=0.325, $fn=12); translate([58, 6.5]) circle(r=0.325, $fn=12); }
  hull() { translate([58, 6.5]) circle(r=0.325, $fn=12); translate([60.5, 9]) circle(r=0.325, $fn=12); }
  hull() { translate([60.5, 9]) circle(r=0.325, $fn=12); translate([62.2, 9]) circle(r=0.325, $fn=12); }
  translate([53.5, 6.5]) circle(r=0.65, $fn=16);
  translate([62.2, 9]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([53.5, 6.5]) circle(r=0.325, $fn=12); translate([58, 6.5]) circle(r=0.325, $fn=12); }
  hull() { translate([58, 6.5]) circle(r=0.325, $fn=12); translate([60.5, 4]) circle(r=0.325, $fn=12); }
  hull() { translate([60.5, 4]) circle(r=0.325, $fn=12); translate([62.2, 4]) circle(r=0.325, $fn=12); }
  translate([53.5, 6.5]) circle(r=0.65, $fn=16);
  translate([62.2, 4]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([53.5, 6.5]) circle(r=0.325, $fn=12); translate([50.2, 6.5]) circle(r=0.325, $fn=12); }
  hull() { translate([50.2, 6.5]) circle(r=0.325, $fn=12); translate([50.2, 12.8]) circle(r=0.325, $fn=12); }
  translate([53.5, 6.5]) circle(r=0.65, $fn=16);
  translate([50.2, 12.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([53.5, 6.5]) circle(r=0.325, $fn=12); translate([53.5, 2.8]) circle(r=0.325, $fn=12); }
  hull() { translate([53.5, 2.8]) circle(r=0.325, $fn=12); translate([58.5, 2.8]) circle(r=0.325, $fn=12); }
  translate([53.5, 6.5]) circle(r=0.65, $fn=16);
  translate([58.5, 2.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([52.5, 71.5]) circle(r=0.325, $fn=12); translate([52.5, 65.5]) circle(r=0.325, $fn=12); }
  hull() { translate([52.5, 65.5]) circle(r=0.325, $fn=12); translate([54.8, 63.5]) circle(r=0.325, $fn=12); }
  translate([52.5, 71.5]) circle(r=0.65, $fn=16);
  translate([54.8, 63.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([52.5, 71.5]) circle(r=0.325, $fn=12); translate([52.5, 76.8]) circle(r=0.325, $fn=12); }
  hull() { translate([52.5, 76.8]) circle(r=0.325, $fn=12); translate([55.2, 76.8]) circle(r=0.325, $fn=12); }
  translate([52.5, 71.5]) circle(r=0.65, $fn=16);
  translate([55.2, 76.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([50.2, 67]) circle(r=0.325, $fn=12); translate([50.2, 75.5]) circle(r=0.325, $fn=12); }
  translate([50.2, 67]) circle(r=0.65, $fn=16);
  translate([50.2, 75.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([75.5, 64.2]) circle(r=0.325, $fn=12); translate([82.2, 64.2]) circle(r=0.325, $fn=12); }
  translate([75.5, 64.2]) circle(r=0.65, $fn=16);
  translate([82.2, 64.2]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([102, 64.2]) circle(r=0.325, $fn=12); translate([107.2, 64.2]) circle(r=0.325, $fn=12); }
  hull() { translate([107.2, 64.2]) circle(r=0.325, $fn=12); translate([107.2, 68.2]) circle(r=0.325, $fn=12); }
  translate([102, 64.2]) circle(r=0.65, $fn=16);
  translate([107.2, 68.2]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([134.2, 15]) circle(r=0.325, $fn=12); translate([134.2, 22.5]) circle(r=0.325, $fn=12); }
  hull() { translate([134.2, 22.5]) circle(r=0.325, $fn=12); translate([138.2, 22.5]) circle(r=0.325, $fn=12); }
  translate([134.2, 15]) circle(r=0.65, $fn=16);
  translate([138.2, 22.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([134.2, 54.5]) circle(r=0.325, $fn=12); translate([134.2, 65.5]) circle(r=0.325, $fn=12); }
  hull() { translate([134.2, 65.5]) circle(r=0.325, $fn=12); translate([135.8, 67]) circle(r=0.325, $fn=12); }
  translate([134.2, 54.5]) circle(r=0.65, $fn=16);
  translate([135.8, 67]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([141, -14.4]) circle(r=0.325, $fn=12); translate([141, -16.4]) circle(r=0.325, $fn=12); }
  hull() { translate([141, -16.4]) circle(r=0.325, $fn=12); translate([139.6, -17.8]) circle(r=0.325, $fn=12); }
  translate([141, -14.4]) circle(r=0.65, $fn=16);
  translate([139.6, -17.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([141, -16.4]) circle(r=0.325, $fn=12); translate([142.4, -17.8]) circle(r=0.325, $fn=12); }
  translate([141, -16.4]) circle(r=0.65, $fn=16);
  translate([142.4, -17.8]) circle(r=0.65, $fn=16);
}
}
}
      color([0.310, 0.360, 0.430]) {
translate([0, 0, 46.38]) linear_extrude(height=0.57) union() {
union() {
  hull() { translate([12, 45.6]) circle(r=0.325, $fn=12); translate([12, 42.8]) circle(r=0.325, $fn=12); }
  hull() { translate([12, 42.8]) circle(r=0.325, $fn=12); translate([9.5, 40.3]) circle(r=0.325, $fn=12); }
  hull() { translate([9.5, 40.3]) circle(r=0.325, $fn=12); translate([4.2, 40.3]) circle(r=0.325, $fn=12); }
  translate([12, 45.6]) circle(r=0.65, $fn=16);
  translate([4.2, 40.3]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([17.5, 45.6]) circle(r=0.325, $fn=12); translate([17.5, 41.8]) circle(r=0.325, $fn=12); }
  hull() { translate([17.5, 41.8]) circle(r=0.325, $fn=12); translate([15.5, 39.8]) circle(r=0.325, $fn=12); }
  hull() { translate([15.5, 39.8]) circle(r=0.325, $fn=12); translate([11.5, 39.8]) circle(r=0.325, $fn=12); }
  translate([17.5, 45.6]) circle(r=0.65, $fn=16);
  translate([11.5, 39.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([23.5, 45.6]) circle(r=0.325, $fn=12); translate([23.5, 41.8]) circle(r=0.325, $fn=12); }
  hull() { translate([23.5, 41.8]) circle(r=0.325, $fn=12); translate([25.5, 39.8]) circle(r=0.325, $fn=12); }
  hull() { translate([25.5, 39.8]) circle(r=0.325, $fn=12); translate([30.5, 39.8]) circle(r=0.325, $fn=12); }
  translate([23.5, 45.6]) circle(r=0.65, $fn=16);
  translate([30.5, 39.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([29, 45.6]) circle(r=0.325, $fn=12); translate([29, 42.8]) circle(r=0.325, $fn=12); }
  hull() { translate([29, 42.8]) circle(r=0.325, $fn=12); translate([31, 40.8]) circle(r=0.325, $fn=12); }
  hull() { translate([31, 40.8]) circle(r=0.325, $fn=12); translate([32.4, 40.8]) circle(r=0.325, $fn=12); }
  translate([29, 45.6]) circle(r=0.65, $fn=16);
  translate([32.4, 40.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([3, 36.5]) circle(r=0.325, $fn=12); translate([2, 35.5]) circle(r=0.325, $fn=12); }
  hull() { translate([2, 35.5]) circle(r=0.325, $fn=12); translate([2, 26]) circle(r=0.325, $fn=12); }
  hull() { translate([2, 26]) circle(r=0.325, $fn=12); translate([3, 25]) circle(r=0.325, $fn=12); }
  hull() { translate([3, 25]) circle(r=0.325, $fn=12); translate([14.5, 25]) circle(r=0.325, $fn=12); }
  translate([3, 36.5]) circle(r=0.65, $fn=16);
  translate([14.5, 25]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([18.5, 25]) circle(r=0.325, $fn=12); translate([31.5, 25]) circle(r=0.325, $fn=12); }
  hull() { translate([31.5, 25]) circle(r=0.325, $fn=12); translate([33.2, 26.7]) circle(r=0.325, $fn=12); }
  hull() { translate([33.2, 26.7]) circle(r=0.325, $fn=12); translate([33.2, 33.5]) circle(r=0.325, $fn=12); }
  translate([18.5, 25]) circle(r=0.65, $fn=16);
  translate([33.2, 33.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([4.5, 14.3]) circle(r=0.325, $fn=12); translate([18.5, 14.3]) circle(r=0.325, $fn=12); }
  hull() { translate([18.5, 14.3]) circle(r=0.325, $fn=12); translate([19.8, 13]) circle(r=0.325, $fn=12); }
  translate([4.5, 14.3]) circle(r=0.65, $fn=16);
  translate([19.8, 13]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([35.5, 13.8]) circle(r=0.325, $fn=12); translate([44.5, 13.8]) circle(r=0.325, $fn=12); }
  translate([35.5, 13.8]) circle(r=0.65, $fn=16);
  translate([44.5, 13.8]) circle(r=0.65, $fn=16);
}
}
}
      color([0.310, 0.360, 0.430]) {
translate([0, 0, 16.38]) linear_extrude(height=0.57) union() {
union() {
  hull() { translate([110.2, -10.5]) circle(r=0.325, $fn=12); translate([110.2, -14.5]) circle(r=0.325, $fn=12); }
  hull() { translate([110.2, -14.5]) circle(r=0.325, $fn=12); translate([112.2, -16.5]) circle(r=0.325, $fn=12); }
  hull() { translate([112.2, -16.5]) circle(r=0.325, $fn=12); translate([112.2, -18.8]) circle(r=0.325, $fn=12); }
  translate([110.2, -10.5]) circle(r=0.65, $fn=16);
  translate([112.2, -18.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([113.6, -11.5]) circle(r=0.325, $fn=12); translate([113.6, -14.5]) circle(r=0.325, $fn=12); }
  translate([113.6, -11.5]) circle(r=0.65, $fn=16);
  translate([113.6, -14.5]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([1.8, -17.5]) circle(r=0.325, $fn=12); translate([1.8, -11.5]) circle(r=0.325, $fn=12); }
  hull() { translate([1.8, -11.5]) circle(r=0.325, $fn=12); translate([2.5, -10.8]) circle(r=0.325, $fn=12); }
  translate([1.8, -17.5]) circle(r=0.65, $fn=16);
  translate([2.5, -10.8]) circle(r=0.65, $fn=16);
}
union() {
  hull() { translate([17.6, -17.2]) circle(r=0.325, $fn=12); translate([17.6, -13]) circle(r=0.325, $fn=12); }
  hull() { translate([17.6, -13]) circle(r=0.325, $fn=12); translate([18.6, -12]) circle(r=0.325, $fn=12); }
  translate([17.6, -17.2]) circle(r=0.65, $fn=16);
  translate([18.6, -12]) circle(r=0.65, $fn=16);
}
}
}
      color([0.130, 0.160, 0.210]) {
translate([0, 0.42, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) union() {
union() {
  hull() { translate([79.2, 28.2]) circle(r=0.325, $fn=12); translate([88.5, 28.2]) circle(r=0.325, $fn=12); }
  hull() { translate([88.5, 28.2]) circle(r=0.325, $fn=12); translate([91, 25.7]) circle(r=0.325, $fn=12); }
  hull() { translate([91, 25.7]) circle(r=0.325, $fn=12); translate([95.5, 25.7]) circle(r=0.325, $fn=12); }
  translate([79.2, 28.2]) circle(r=0.75, $fn=16);
  translate([95.5, 25.7]) circle(r=0.75, $fn=16);
}
union() {
  hull() { translate([79.2, 25.4]) circle(r=0.325, $fn=12); translate([86, 25.4]) circle(r=0.325, $fn=12); }
  hull() { translate([86, 25.4]) circle(r=0.325, $fn=12); translate([88, 23.4]) circle(r=0.325, $fn=12); }
  hull() { translate([88, 23.4]) circle(r=0.325, $fn=12); translate([91.5, 23.4]) circle(r=0.325, $fn=12); }
  translate([79.2, 25.4]) circle(r=0.75, $fn=16);
  translate([91.5, 23.4]) circle(r=0.75, $fn=16);
}
union() {
  hull() { translate([14.5, 28]) circle(r=0.325, $fn=12); translate([14.5, 34]) circle(r=0.325, $fn=12); }
  hull() { translate([14.5, 34]) circle(r=0.325, $fn=12); translate([16.5, 36]) circle(r=0.325, $fn=12); }
  hull() { translate([16.5, 36]) circle(r=0.325, $fn=12); translate([16.5, 38.5]) circle(r=0.325, $fn=12); }
  translate([14.5, 28]) circle(r=0.75, $fn=16);
  translate([16.5, 38.5]) circle(r=0.75, $fn=16);
}
union() {
  hull() { translate([17.8, 28]) circle(r=0.325, $fn=12); translate([17.8, 33]) circle(r=0.325, $fn=12); }
  translate([17.8, 28]) circle(r=0.75, $fn=16);
  translate([17.8, 33]) circle(r=0.75, $fn=16);
}
}
}
      color([0.600, 0.650, 0.710]) {
translate([39, 50.5, 45.95]) cube([1.125, 4, 1.2]);
}
      color([0.600, 0.650, 0.710]) {
translate([40.125, 50.5, 45.2]) cube([1.125, 4, 1.95]);
}
      color([0.600, 0.650, 0.710]) {
translate([41.25, 50.5, 44.45]) cube([1.125, 4, 2.7]);
}
      color([0.600, 0.650, 0.710]) {
translate([42.375, 50.5, 43.7]) cube([1.125, 4, 3.45]);
}
      color([0.600, 0.650, 0.710]) {
translate([43.5, 50.5, 42.95]) cube([1.125, 4, 4.2]);
}
      color([0.600, 0.650, 0.710]) {
translate([44.625, 50.5, 42.2]) cube([1.125, 4, 4.95]);
}
      color([0.600, 0.650, 0.710]) {
translate([45.75, 50.5, 41.45]) cube([1.125, 4, 5.7]);
}
      color([0.600, 0.650, 0.710]) {
translate([46.875, 50.5, 40.7]) cube([1.125, 4, 6.45]);
}
      color([0.130, 0.160, 0.210]) {
translate([21.9, -25, -5]) cube([55.2, 25, 50]);
}
      color([0.130, 0.160, 0.210]) {
translate([7.6, 1.1, 24.45]) cube([6.8, 0.55, 1.1]);
}
      color([0.130, 0.160, 0.210]) {
translate([101.6, 1.1, 24.45]) cube([6.8, 0.55, 1.1]);
}
    }
  }
  color([0.130, 0.160, 0.210]) {
difference() { union() { translate([2.25, 5, 36.9]) cube([1.45, 70, 2.5]); translate([146.3, 5, 36.9]) cube([1.45, 70, 2.5]); translate([32, 76.3, 36.9]) cube([19, 1.45, 2.5]); translate([79, 76.3, 36.9]) cube([66.75, 1.45, 2.5]); translate([82, 4.05, 36.9]) cube([26, 1.45, 2.5]); } union() { translate([2.1, 19.6, 37.35]) cube([0.55, 6.8, 1.05]); translate([2.1, 53.6, 37.35]) cube([0.55, 6.8, 1.05]); translate([147.35, 19.6, 37.35]) cube([0.55, 6.8, 1.05]); translate([147.35, 53.6, 37.35]) cube([0.55, 6.8, 1.05]); translate([99.6, 77.35, 37.35]) cube([6.8, 0.55, 1.05]); translate([91.6, 3.9, 37.35]) cube([6.8, 0.55, 1.05]); } }
}
  color([0.600, 0.650, 0.710]) {
translate([5.5, 36.5, 46.45]) cube([4, 0.9, 0.75]);
}
  color([0.600, 0.650, 0.710]) {
translate([12.5, 36.5, 46.45]) cube([4, 0.9, 0.75]);
}
  color([0.600, 0.650, 0.710]) {
translate([19.5, 36.5, 46.45]) cube([4, 0.9, 0.75]);
}
  color([0.600, 0.650, 0.710]) {
translate([26.5, 36.5, 46.45]) cube([4, 0.9, 0.75]);
}
  color([0.130, 0.160, 0.210]) {
difference() { translate([80.2, 30.2, 38.2]) cube([27.6, 17.6, 1.25]); union() { translate([94, 39, 37.8]) cylinder(h=2.2, r=2.6, $fn=28); translate([94, 44.2, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0.8]) circle(r=0.31, $fn=10); translate([1.1435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.1435, 1.25]) circle(r=0.31, $fn=10); translate([1.1435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5035, -1.25]) circle(r=0.31, $fn=10); translate([1.7835, -1.25]) circle(r=0.31, $fn=10); } } } }
}
  color([0.130, 0.160, 0.210]) {
difference() { translate([94, 39, 39.3]) cylinder(h=1.75, r=3.8, $fn=28); translate([94, 39, 39]) cylinder(h=2.4, r=2.6, $fn=28); }
}
  color([0.280, 0.330, 0.400]) {
union() {

    translate([78.70, 0.30, 33.75])
      rotate([90, 0, 0])
        linear_extrude(height=1.25)
          text("SYS-TOWN", size=4.85, font="Oxanium:style=Bold", spacing=0.98, $fn=28);
    
  polyhedron(points=[[78.6, 0.3, 38.4], [78.6, -0.85, 39.25], [78.6, -0.85, 39.95], [78.6, 0.3, 39.95], [113.5, 0.3, 38.4], [113.5, -0.85, 39.25], [113.5, -0.85, 39.95], [113.5, 0.3, 39.95]], faces=[[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], convexity=10);
  polyhedron(points=[[78.6, 0.3, 31.3], [78.6, -0.85, 32.15], [78.6, -0.85, 32.85], [78.6, 0.3, 32.85], [106.5, 0.3, 31.3], [106.5, -0.85, 32.15], [106.5, -0.85, 32.85], [106.5, 0.3, 32.85]], faces=[[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], convexity=10);
  polyhedron(points=[[78.6, 0.3, 30.35], [78.6, -0.6, 30.95], [78.6, -0.6, 31.45], [78.6, 0.3, 31.45], [102, 0.3, 30.35], [102, -0.6, 30.95], [102, -0.6, 31.45], [102, 0.3, 31.45]], faces=[[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], convexity=10);
}
}
  color([0.680, 0.390, 0.230]) {
translate([7.5, 32, 46.4])
  union() {
    translate([-2.2, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=4.4) polygon(points=[[-3.9, 0], [-3.9, 1.55], [-3.2, 1.95], [-1.9, 3.25], [1, 3.35], [2.1, 2.05], [3.7, 1.8], [3.9, 1.25], [3.9, 0]]);
    translate([-1.8, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=3.6) polygon(points=[[-3.4, 0], [-3.4, 1.65], [-2, 3.35], [1.1, 3.35], [2.2, 2], [3.4, 1.6], [3.4, 0]]);
    for (wy = [-2.2, 2.1]) {
      for (wx = [-2.15, 2.15]) {
        translate([wx, wy, 0.85]) rotate([0, 90, 0]) cylinder(h=0.65, r=0.85, center=true, $fn=16);
      }
    }
  }
}
  color([0.320, 0.400, 0.580]) {
translate([21.5, 32.2, 46.4])
  union() {
    translate([-2.2, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=4.4) polygon(points=[[-3.9, 0], [-3.9, 1.55], [-3.2, 1.95], [-1.9, 3.25], [1, 3.35], [2.1, 2.05], [3.7, 1.8], [3.9, 1.25], [3.9, 0]]);
    translate([-1.8, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=3.6) polygon(points=[[-3.4, 0], [-3.4, 1.65], [-2, 3.35], [1.1, 3.35], [2.2, 2], [3.4, 1.6], [3.4, 0]]);
    for (wy = [-2.2, 2.1]) {
      for (wx = [-2.15, 2.15]) {
        translate([wx, wy, 0.85]) rotate([0, 90, 0]) cylinder(h=0.65, r=0.85, center=true, $fn=16);
      }
    }
  }
}
  translate([84.2, 26.8, 40.6])
  rotate([0, 0, 180])
    union() {
      color([0.310, 0.360, 0.430]) {
translate([-2.1, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.310, 0.360, 0.430]) {
translate([1.25, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, -0.75, 0.8]) cube([4.4, 1.45, 0.45]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, 0.25, 1.15]) cube([4.4, 0.55, 0.75]);
}
    }
  translate([103.8, 26.8, 40.6])
  rotate([0, 0, 180])
    union() {
      color([0.310, 0.360, 0.430]) {
translate([-2.1, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.310, 0.360, 0.430]) {
translate([1.25, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, -0.75, 0.8]) cube([4.4, 1.45, 0.45]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, 0.25, 1.15]) cube([4.4, 0.55, 0.75]);
}
    }
  translate([84.2, 51.2, 40.6])
  rotate([0, 0, 0])
    union() {
      color([0.310, 0.360, 0.430]) {
translate([-2.1, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.310, 0.360, 0.430]) {
translate([1.25, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, -0.75, 0.8]) cube([4.4, 1.45, 0.45]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, 0.25, 1.15]) cube([4.4, 0.55, 0.75]);
}
    }
  translate([103.8, 51.2, 40.6])
  rotate([0, 0, 0])
    union() {
      color([0.310, 0.360, 0.430]) {
translate([-2.1, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.310, 0.360, 0.430]) {
translate([1.25, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, -0.75, 0.8]) cube([4.4, 1.45, 0.45]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, 0.25, 1.15]) cube([4.4, 0.55, 0.75]);
}
    }
  translate([79.4, 28.4, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -1, 0]) cube([2.8, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.12, 0.75]) cube([3.04, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.7, 0.95]) cube([2.2, 1.4, 0.75]); translate([-0.75, -0.4, 1.7]) cube([1.5, 0.8, 0.35]); }
}
  }
  translate([79.4, 49.6, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -1, 0]) cube([2.8, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.12, 0.75]) cube([3.04, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.7, 0.95]) cube([2.2, 1.4, 0.75]); translate([-0.75, -0.4, 1.7]) cube([1.5, 0.8, 0.35]); }
}
  }
  translate([109.6, 28.4, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -1, 0]) cube([2.8, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.12, 0.75]) cube([3.04, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.7, 0.95]) cube([2.2, 1.4, 0.75]); translate([-0.75, -0.4, 1.7]) cube([1.5, 0.8, 0.35]); }
}
  }
  translate([94, 51.4, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-2.2, -1, 0]) cube([4.4, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-2.32, -1.12, 0.75]) cube([4.64, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.9, -0.7, 0.95]) cube([3.8, 1.4, 0.75]); translate([-1.55, -0.4, 1.7]) cube([3.1, 0.8, 0.35]); }
}
  }
  color([0.310, 0.360, 0.430]) {
translate([88.6, 25.6, 40.6])
  union() {
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }
}
  color([0.310, 0.360, 0.430]) {
translate([90.8, 25.6, 40.6])
  union() {
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }
}
  color([0.310, 0.360, 0.430]) {
translate([97.2, 25.6, 40.6])
  union() {
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }
}
  color([0.310, 0.360, 0.430]) {
translate([99.4, 25.6, 40.6])
  union() {
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }
}
  color([0.310, 0.360, 0.430]) {
translate([109.4, 34.5, 40.6])
  union() {
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }
}
  color([0.310, 0.360, 0.430]) {
translate([109.4, 43.5, 40.6])
  union() {
    cylinder(h=0.50, r=0.68, $fn=16);
    translate([0, 0, 0.40]) cylinder(h=1.00, r1=0.56, r2=0.48, $fn=16);
    translate([0, 0, 1.25]) cylinder(h=0.35, r1=0.56, r2=0.30, $fn=16);
  }
}
  color([0.600, 0.650, 0.710]) {
translate([7, 46, 46.65]) cube([22, 4, 0.35]);
}
  color([0.600, 0.650, 0.710]) {
translate([8.5, 47.3, 46.95]) cube([19, 2.7, 0.35]);
}
  color([0.600, 0.650, 0.710]) {
translate([10, 48.6, 47.25]) cube([16, 1.4, 0.35]);
}
  translate([4.2, 48, 46.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.5, -1.2, 0]) cube([3, 2.4, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.62, -1.32, 0.75]) cube([3.24, 2.64, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.2, -0.9, 0.95]) cube([2.4, 1.8, 0.75]); translate([-0.85, -0.6, 1.7]) cube([1.7, 1.2, 0.35]); }
}
  }
  translate([31.2, 48, 46.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.5, -1.2, 0]) cube([3, 2.4, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.62, -1.32, 0.75]) cube([3.24, 2.64, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.2, -0.9, 0.95]) cube([2.4, 1.8, 0.75]); translate([-0.85, -0.6, 1.7]) cube([1.7, 1.2, 0.35]); }
}
  }
  translate([27.5, 5.6, 46.6])
  union() {
    color([0.580, 0.640, 0.700]) {
difference() { translate([-2.5, -1.6, 0]) cube([5, 3.2, 2.8]); translate([-1.6, 0.9, 1.1]) cube([3.2, 0.9, 1.25]); }
}
    color([0.300, 0.420, 0.490]) {
translate([-1.8, 1.45, 0.95]) cube([3.6, 0.45, 0.35]);
}
    color([0.700, 0.400, 0.230]) {
polyhedron(points=[[-2.8, -1.9, 2.8], [2.8, -1.9, 2.8], [2.8, 1.9, 2.8], [-2.8, 1.9, 2.8], [-1.8, -0.9, 4.2], [1.8, -0.9, 4.2], [1.8, 0.9, 4.2], [-1.8, 0.9, 4.2]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
  }
  translate([22.2, 5.6, 46.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -1, 0]) cube([2.8, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.12, 0.75]) cube([3.04, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.7, 0.95]) cube([2.2, 1.4, 0.75]); translate([-0.75, -0.4, 1.7]) cube([1.5, 0.8, 0.35]); }
}
  }
  translate([32.8, 5.6, 46.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -1, 0]) cube([2.8, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.12, 0.75]) cube([3.04, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.7, 0.95]) cube([2.2, 1.4, 0.75]); translate([-0.75, -0.4, 1.7]) cube([1.5, 0.8, 0.35]); }
}
  }
  color([0.600, 0.650, 0.710]) {
translate([20.5, 0.9, 46.6])
  rotate([0, 0, 0])
    union() {
      translate([0, -0.48, 0]) cube([14, 0.96, 1.35]);
      translate([-0.15, -0.6, 1.25]) cube([14.3, 1.2, 0.32]);
      translate([-0.7, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([6.3, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([13.3, -0.7, 0]) cube([1.4, 1.4, 1.75]);
    }
}
  color([0.600, 0.650, 0.710]) {
translate([46.8, 26.5, 46.6])
  rotate([0, 0, 90])
    union() {
      translate([0, -0.48, 0]) cube([9.5, 0.96, 1.35]);
      translate([-0.15, -0.6, 1.25]) cube([9.8, 1.2, 0.32]);
      translate([-0.7, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([8.8, -0.7, 0]) cube([1.4, 1.4, 1.75]);
    }
}
  translate([130.5, 72, 40.6])
  rotate([0, 0, 0])
    union() {
      color([0.310, 0.360, 0.430]) {
translate([-2.1, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.310, 0.360, 0.430]) {
translate([1.25, -0.75, 0]) cube([0.85, 1.5, 0.95]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, -0.75, 0.8]) cube([4.4, 1.45, 0.45]);
}
      color([0.300, 0.420, 0.490]) {
translate([-2.2, 0.25, 1.15]) cube([4.4, 0.55, 0.75]);
}
    }
  translate([130.5, 67.2, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.8, -1, 0]) cube([3.6, 2, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.92, -1.12, 0.75]) cube([3.84, 2.24, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.5, -0.7, 0.95]) cube([3, 1.4, 0.75]); translate([-1.15, -0.4, 1.7]) cube([2.3, 0.8, 0.35]); }
}
  }
  color([0.600, 0.650, 0.710]) {
translate([134.8, -19.1, 40.6])
  rotate([0, 0, 0])
    union() {
      translate([0, -0.48, 0]) cube([13.6, 0.96, 1.35]);
      translate([-0.15, -0.6, 1.25]) cube([13.9, 1.2, 0.32]);
      translate([-0.7, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([6.1, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([12.9, -0.7, 0]) cube([1.4, 1.4, 1.75]);
    }
}
  translate([136.5, -16.2, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -0.9, 0]) cube([2.8, 1.8, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.02, 0.75]) cube([3.04, 2.04, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.6, 0.95]) cube([2.2, 1.2, 0.75]); translate([-0.75, -0.3, 1.7]) cube([1.5, 0.6, 0.35]); }
}
  }
  translate([145.5, -16.2, 40.6])
  union() {
    color([0.600, 0.650, 0.710]) {
translate([-1.4, -0.9, 0]) cube([2.8, 1.8, 0.95]);
}
    color([0.600, 0.650, 0.710]) {
translate([-1.52, -1.02, 0.75]) cube([3.04, 2.04, 0.3]);
}
    color([0.180, 0.420, 0.400]) {
hull() { translate([-1.1, -0.6, 0.95]) cube([2.2, 1.2, 0.75]); translate([-0.75, -0.3, 1.7]) cube([1.5, 0.6, 0.35]); }
}
  }
  color([0.600, 0.650, 0.710]) {
translate([15.2, -19.1, 16.6])
  rotate([0, 0, 0])
    union() {
      translate([0, -0.48, 0]) cube([3.6, 0.96, 1.35]);
      translate([-0.15, -0.6, 1.25]) cube([3.9, 1.2, 0.32]);
      translate([-0.7, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([2.9, -0.7, 0]) cube([1.4, 1.4, 1.75]);
    }
}
  translate([53.5, 6.5, 40.6])
  union() {
    color([0.310, 0.360, 0.430]) {
difference() { union() { translate([-1.15, -1.15, 0]) cube([2.3, 2.3, 0.65]); translate([-0.9, -0.9, 0.55]) cube([1.8, 1.8, 2.65]); } translate([-0.35, -1.05, 0.95]) cube([0.7, 2.1, 1.95]); }
}
    color([0.720, 0.410, 0.230]) {
union() { translate([-1.02, -1.02, 3.1]) cube([2.04, 2.04, 0.42]); translate([-0.62, -0.62, 3.48]) cube([1.24, 1.24, 0.34]); }
}
  }
  translate([52.5, 71.5, 40.6])
  union() {
    color([0.310, 0.360, 0.430]) {
difference() { union() { translate([-1.15, -1.15, 0]) cube([2.3, 2.3, 0.65]); translate([-0.9, -0.9, 0.55]) cube([1.8, 1.8, 2.65]); } translate([-0.35, -1.05, 0.95]) cube([0.7, 2.1, 1.95]); }
}
    color([0.720, 0.410, 0.230]) {
union() { translate([-1.02, -1.02, 3.1]) cube([2.04, 2.04, 0.42]); translate([-0.62, -0.62, 3.48]) cube([1.24, 1.24, 0.34]); }
}
  }
  translate([130.5, 76.2, 40.6])
  union() {
    color([0.310, 0.360, 0.430]) {
difference() { union() { translate([-1.15, -1.15, 0]) cube([2.3, 2.3, 0.65]); translate([-0.9, -0.9, 0.55]) cube([1.8, 1.8, 2.45]); } translate([-0.35, -1.05, 0.95]) cube([0.7, 2.1, 1.75]); }
}
    color([0.720, 0.410, 0.230]) {
union() { translate([-1.02, -1.02, 2.9]) cube([2.04, 2.04, 0.42]); translate([-0.62, -0.62, 3.28]) cube([1.24, 1.24, 0.34]); }
}
  }
  translate([120.5, 36.5, 40.6])
  union() {
    color([0.310, 0.360, 0.430]) {
difference() { union() { translate([-1.15, -1.15, 0]) cube([2.3, 2.3, 0.65]); translate([-0.9, -0.9, 0.55]) cube([1.8, 1.8, 1.75]); } translate([-0.35, -1.05, 0.95]) cube([0.7, 2.1, 1.05]); }
}
    color([0.720, 0.410, 0.230]) {
union() { translate([-1.02, -1.02, 2.2]) cube([2.04, 2.04, 0.42]); translate([-0.62, -0.62, 2.58]) cube([1.24, 1.24, 0.34]); }
}
  }
  color([0.740, 0.800, 0.850]) {
translate([90.5, 16.9, 40.26]) cube([0.8, 5.2, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([92.05, 16.9, 40.26]) cube([0.8, 5.2, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([93.6, 16.9, 40.26]) cube([0.8, 5.2, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([95.15, 16.9, 40.26]) cube([0.8, 5.2, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([96.7, 16.9, 40.26]) cube([0.8, 5.2, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([48.1, 16.9, 40.26]) cube([0.75, 5.2, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([125.9, 8, 40.26]) cube([5.2, 0.75, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([10.65, 29.2, 46.46]) cube([0.7, 8.4, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([17.65, 29.2, 46.46]) cube([0.7, 8.4, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([24.65, 29.2, 46.46]) cube([0.7, 8.4, 0.24]);
}
  color([0.740, 0.800, 0.850]) {
translate([4.4, 28.5, 46.46]) cube([27.2, 0.65, 0.24]);
}
  color([0.600, 0.650, 0.710]) {
translate([39, 50.5, 45.95]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([39, 53.7, 45.95]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([40.125, 50.5, 45.2]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([40.125, 53.7, 45.2]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([41.25, 50.5, 44.45]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([41.25, 53.7, 44.45]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([42.375, 50.5, 43.7]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([42.375, 53.7, 43.7]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([43.5, 50.5, 42.95]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([43.5, 53.7, 42.95]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([44.625, 50.5, 42.2]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([44.625, 53.7, 42.2]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([45.75, 50.5, 41.45]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([45.75, 53.7, 41.45]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([46.875, 50.5, 40.7]) cube([1.125, 0.8, 1]);
}
  color([0.600, 0.650, 0.710]) {
translate([46.875, 53.7, 40.7]) cube([1.125, 0.8, 1]);
}
}

  difference() {
    union() {
      translate([-5, 0.0, 35.0]) cube([160, 90, 25]);
      translate([133.55, -25, 39.15]) cube([22, 26, 15]);
    }
    translate([1.8, -0.1, 14.0]) cube([18.2, 1.75, 25.25]);
    translate([77.3, -0.1, 14.0]) cube([56.2, 1.75, 25.25]);
  }
}
