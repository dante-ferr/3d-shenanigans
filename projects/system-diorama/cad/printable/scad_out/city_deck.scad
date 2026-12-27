// System Diorama - Printable Modular Keyed City Deck + Street Props + Engraved Socket Codes
// World coordinates match layout.toml origin (0, 0, 0) at front-left of main plinth.
$fn = 32;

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
  translate([0, 0.25, 0]) rotate([90, 0, 0]) linear_extrude(height=21.25) polygon(points=[[88, 15.1], [133.3, 15.1], [133.3, 40.7], [122, 40.7], [88, 15.9527]]);
}
}
    }
    union() {
      color([0.190, 0.220, 0.270]) {
intersection() {
  translate([0, 0, 16]) linear_extrude(height=32) union() { polygon(points=[[79, -20], [86, -20], [86.0144, -9.7059], [86.0576, -9.4147], [86.1292, -9.1291], [86.2284, -8.8519], [86.3542, -8.5858], [86.5056, -8.3333], [86.681, -8.0968], [86.8787, -7.8787], [87.0968, -7.681], [87.3333, -7.5056], [87.5858, -7.3542], [87.8519, -7.2284], [88.1291, -7.1292], [88.4147, -7.0576], [88.7059, -7.0144], [89, -7], [122, -7], [122.9802, -6.9518], [123.9509, -6.8079], [124.9028, -6.5694], [125.8268, -6.2388], [126.714, -5.8192], [127.5557, -5.3147], [128.3439, -4.7301], [129.0711, -4.0711], [129.7301, -3.3439], [130.3147, -2.5557], [130.8192, -1.714], [131.2388, -0.8268], [131.5694, 0.0972], [131.8079, 1.0491], [131.9518, 2.0198], [132, 3], [125, 3], [124.9856, 2.7059], [124.9424, 2.4147], [124.8708, 2.1291], [124.7716, 1.8519], [124.6458, 1.5858], [124.4944, 1.3333], [124.319, 1.0968], [124.1213, 0.8787], [123.9032, 0.681], [123.6667, 0.5056], [123.4142, 0.3542], [123.1481, 0.2284], [122.8709, 0.1292], [122.5853, 0.0576], [122.2941, 0.0144], [122, 0], [89, 0], [88.0198, -0.0482], [87.0491, -0.1921], [86.0972, -0.4306], [85.1732, -0.7612], [84.286, -1.1808], [83.4443, -1.6853], [82.6561, -2.2699], [81.9289, -2.9289], [81.2699, -3.6561], [80.6853, -4.4443], [80.1808, -5.286], [79.7612, -6.1732], [79.4306, -7.0972], [79.1921, -8.0491], [79.0482, -9.0198], [79, -10]]); translate([125, 2.5]) square([7, 29.5]); }
  translate([0, 36.0, 0]) rotate([90, 0, 0]) linear_extrude(height=60.0) polygon(points=[[70, 16.3], [89, 16.3], [122, 40.3], [140, 40.3], [140, 45], [70, 45]]);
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
      color([0.740, 0.800, 0.850]) {
translate([10.65, 29.2, 46.05]) cube([0.7, 8.4, 0.8]);
}
      color([0.740, 0.800, 0.850]) {
translate([17.65, 29.2, 46.05]) cube([0.7, 8.4, 0.8]);
}
      color([0.740, 0.800, 0.850]) {
translate([24.65, 29.2, 46.05]) cube([0.7, 8.4, 0.8]);
}
      color([0.740, 0.800, 0.850]) {
translate([4.4, 28.5, 46.1]) cube([27.2, 0.65, 0.75]);
}
      color([0.130, 0.160, 0.210]) {
union() {
translate([1.55, 52.55, 45.5]) cube([29.9, 24.9, 1.6]);
translate([1.2, 54.75, 45.5]) cube([0.65, 2.9, 1.6]);
translate([2.75, 53.55, 38.7]) cube([27.5, 2.2, 8.4]);
translate([3.95, 55.4, 38.7]) cube([25.1, 20.6, 8.4]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
translate([80.65, 30.65, 39.5]) cube([26.7, 16.7, 1.6]);
translate([80.3, 32.25, 39.5]) cube([0.65, 2.7, 1.6]);
translate([94, 39, 37.7]) cylinder(h=3.5, r=2.6, $fn=28);
translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([93.04, 32.3]) circle(r=0.34, $fn=10); translate([93.04, 35.3]) circle(r=0.34, $fn=10); } hull() { translate([93.04, 35.3]) circle(r=0.34, $fn=10); translate([94, 33.44]) circle(r=0.34, $fn=10); } hull() { translate([94, 33.44]) circle(r=0.34, $fn=10); translate([94.96, 35.3]) circle(r=0.34, $fn=10); } hull() { translate([94.96, 35.3]) circle(r=0.34, $fn=10); translate([94.96, 32.3]) circle(r=0.34, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([32.55, 55.55, 45.5]) cube([14.9, 18.9, 1.6]);
  translate([37.1, 67.3, 38.8]) cube([5.8, 5.8, 8.4]);
  translate([34.75, 61.45, 38.9]) cube([10.5, 17.5, 3.6]);
  translate([40, 65, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([38.4245, 58.425]) circle(r=0.31, $fn=10); translate([38.4245, 56.375]) circle(r=0.31, $fn=10); } hull() { translate([38.4245, 56.375]) circle(r=0.31, $fn=10); translate([39.7365, 56.375]) circle(r=0.31, $fn=10); } hull() { translate([40.2635, 58.425]) circle(r=0.31, $fn=10); translate([40.5521, 56.375]) circle(r=0.31, $fn=10); } hull() { translate([40.5521, 56.375]) circle(r=0.31, $fn=10); translate([40.9195, 57.564]) circle(r=0.31, $fn=10); } hull() { translate([40.9195, 57.564]) circle(r=0.31, $fn=10); translate([41.2869, 56.375]) circle(r=0.31, $fn=10); } hull() { translate([41.2869, 56.375]) circle(r=0.31, $fn=10); translate([41.5755, 58.425]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([57.55, 64.55, 39.5]) cube([14.9, 8.9, 1.6]);
  translate([57.2, 65.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([62.1, 66.9, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([56.25, 64.55, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([56.25, 74.35, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([70.2, 69.8, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([64.5488, 67.152]) circle(r=0.31, $fn=10); translate([65.0752, 67.575]) circle(r=0.31, $fn=10); } hull() { translate([65.0752, 67.575]) circle(r=0.31, $fn=10); translate([65.0752, 65.225]) circle(r=0.31, $fn=10); } hull() { translate([64.4736, 65.225]) circle(r=0.31, $fn=10); translate([65.6768, 65.225]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([84.55, 64.55, 39.5]) cube([14.9, 12.9, 1.6]);
  translate([89.1, 69.8, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([83.25, 67.45, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([83.25, 77.25, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([92, 68.1, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.48, 0.8]) circle(r=0.31, $fn=10); translate([0.08, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.08, 1.25]) circle(r=0.31, $fn=10); translate([0.08, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.56, -1.25]) circle(r=0.31, $fn=10); translate([0.72, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([91.248, 67.2225]) circle(r=0.31, $fn=10); translate([91.5488, 67.575]) circle(r=0.31, $fn=10); } hull() { translate([91.5488, 67.575]) circle(r=0.31, $fn=10); translate([92.5264, 67.575]) circle(r=0.31, $fn=10); } hull() { translate([92.5264, 67.575]) circle(r=0.31, $fn=10); translate([92.752, 67.105]) circle(r=0.31, $fn=10); } hull() { translate([92.752, 67.105]) circle(r=0.31, $fn=10); translate([91.248, 65.225]) circle(r=0.31, $fn=10); } hull() { translate([91.248, 65.225]) circle(r=0.31, $fn=10); translate([92.752, 65.225]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([109.55, 64.55, 39.5]) cube([14.9, 10.9, 1.6]);
  translate([109.2, 65.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([114.1, 68.3, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([108.25, 65.95, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([108.25, 75.75, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([117, 66.6, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 0.875]) circle(r=0.31, $fn=10); translate([-0.48, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.48, 1.25]) circle(r=0.31, $fn=10); translate([0.56, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.56, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0.75]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([116.248, 67.575]) circle(r=0.31, $fn=10); translate([117.752, 67.575]) circle(r=0.31, $fn=10); } hull() { translate([117.752, 67.575]) circle(r=0.31, $fn=10); translate([117.752, 65.225]) circle(r=0.31, $fn=10); } hull() { translate([117.752, 65.225]) circle(r=0.31, $fn=10); translate([116.248, 65.225]) circle(r=0.31, $fn=10); } hull() { translate([116.5488, 66.4]) circle(r=0.31, $fn=10); translate([117.752, 66.4]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([141.55, 40.55, 39.5]) cube([6.9, 14.9, 1.6]);
  translate([142.4, 45.6, 37.7]) cube([4.8, 4.8, 3.5]);
  translate([139.55, 39.25, 39.22]) cube([0.7, 17.5, 0.48]);
  translate([149.35, 39.25, 39.22]) cube([0.7, 17.5, 0.48]);
  translate([144.2, 43.2, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.48, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([144.408, 42.775]) circle(r=0.31, $fn=10); translate([144.408, 41.7575]) circle(r=0.31, $fn=10); } hull() { translate([144.408, 41.7575]) circle(r=0.31, $fn=10); translate([145.592, 41.7575]) circle(r=0.31, $fn=10); } hull() { translate([145.3552, 42.775]) circle(r=0.31, $fn=10); translate([145.3552, 40.925]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([134.55, 24.55, 39.5]) cube([12.9, 12.9, 1.6]);
  translate([134.2, 25.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([138.1, 30.3, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([132.25, 27.95, 39.22]) cube([13.25, 0.7, 0.48]);
  translate([132.25, 37.75, 39.22]) cube([13.25, 0.7, 0.48]);
  translate([141, 28.6, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -0.125]) circle(r=0.31, $fn=10); translate([0.8, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([0.48, 1.25]) circle(r=0.31, $fn=10); translate([0.48, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([141.752, 27.575]) circle(r=0.31, $fn=10); translate([140.248, 27.575]) circle(r=0.31, $fn=10); } hull() { translate([140.248, 27.575]) circle(r=0.31, $fn=10); translate([140.248, 26.447]) circle(r=0.31, $fn=10); } hull() { translate([140.248, 26.447]) circle(r=0.31, $fn=10); translate([141.752, 26.447]) circle(r=0.31, $fn=10); } hull() { translate([141.752, 26.447]) circle(r=0.31, $fn=10); translate([141.752, 25.225]) circle(r=0.31, $fn=10); } hull() { translate([141.752, 25.225]) circle(r=0.31, $fn=10); translate([140.248, 25.225]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([108.55, 1.55, 39.5]) cube([10.9, 11.9, 1.6]);
  translate([108.2, 2.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([111.1, 6.3, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([108.75, 4.5, 39.22]) cube([0.7, 13.45, 0.48]);
  translate([118.55, 4.5, 39.22]) cube([0.7, 13.45, 0.48]);
  translate([118.8, 9.2, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0.05]) circle(r=0.31, $fn=10); translate([0.8, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0.05]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([111.552, 10.375]) circle(r=0.31, $fn=10); translate([110.048, 10.375]) circle(r=0.31, $fn=10); } hull() { translate([110.048, 10.375]) circle(r=0.31, $fn=10); translate([110.048, 8.025]) circle(r=0.31, $fn=10); } hull() { translate([110.048, 8.025]) circle(r=0.31, $fn=10); translate([111.552, 8.025]) circle(r=0.31, $fn=10); } hull() { translate([111.552, 8.025]) circle(r=0.31, $fn=10); translate([111.552, 9.2]) circle(r=0.31, $fn=10); } hull() { translate([111.552, 9.2]) circle(r=0.31, $fn=10); translate([110.048, 9.2]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([78.55, 5.55, 39.5]) cube([15.9, 7.9, 1.6]);
  translate([78.2, 6.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([83.6, 6.9, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([77.75, 4.55, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([77.75, 14.35, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([91.3, 9.8, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0]) circle(r=0.31, $fn=10); translate([-0.8, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([85.748, 8.575]) circle(r=0.31, $fn=10); translate([87.252, 8.575]) circle(r=0.31, $fn=10); } hull() { translate([87.252, 8.575]) circle(r=0.31, $fn=10); translate([86.2744, 6.225]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([64.55, 1.55, 39.5]) cube([10.9, 11.9, 1.6]);
  translate([64.2, 2.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([67.1, 6.3, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([64.75, 4.5, 39.22]) cube([0.7, 13.45, 0.48]);
  translate([74.55, 4.5, 39.22]) cube([0.7, 13.45, 0.48]);
  translate([74.8, 9.2, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.24, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([66.048, 8.025]) circle(r=0.31, $fn=10); translate([67.552, 8.025]) circle(r=0.31, $fn=10); } hull() { translate([67.552, 8.025]) circle(r=0.31, $fn=10); translate([67.552, 10.375]) circle(r=0.31, $fn=10); } hull() { translate([67.552, 10.375]) circle(r=0.31, $fn=10); translate([66.048, 10.375]) circle(r=0.31, $fn=10); } hull() { translate([66.048, 10.375]) circle(r=0.31, $fn=10); translate([66.048, 8.025]) circle(r=0.31, $fn=10); } hull() { translate([66.048, 9.2]) circle(r=0.31, $fn=10); translate([67.552, 9.2]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([65.55, 25.55, 39.5]) cube([10.9, 10.9, 1.6]);
  translate([65.2, 26.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([68.1, 29.3, 37.7]) cube([5.8, 5.8, 3.5]);
  translate([62.25, 26.95, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([62.25, 36.75, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([71, 27.6, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([70.248, 26.225]) circle(r=0.31, $fn=10); translate([71.752, 26.225]) circle(r=0.31, $fn=10); } hull() { translate([71.752, 26.225]) circle(r=0.31, $fn=10); translate([71.752, 28.575]) circle(r=0.31, $fn=10); } hull() { translate([71.752, 28.575]) circle(r=0.31, $fn=10); translate([70.248, 28.575]) circle(r=0.31, $fn=10); } hull() { translate([70.248, 28.575]) circle(r=0.31, $fn=10); translate([70.248, 27.4]) circle(r=0.31, $fn=10); } hull() { translate([70.248, 27.4]) circle(r=0.31, $fn=10); translate([71.752, 27.4]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([34.55, 38.55, 45.5]) cube([12.9, 10.9, 1.6]);
  translate([34.2, 39.3, 45.5]) cube([0.65, 2.3, 1.6]);
  translate([38.1, 42.3, 38.8]) cube([5.8, 5.8, 8.4]);
  translate([32.25, 39.95, 38.9]) cube([17.5, 10.5, 3.6]);
  translate([41, 40, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 0]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([39.6869, 41.056]) circle(r=0.31, $fn=10); translate([40.1461, 41.425]) circle(r=0.31, $fn=10); } hull() { translate([40.1461, 41.425]) circle(r=0.31, $fn=10); translate([40.1461, 39.375]) circle(r=0.31, $fn=10); } hull() { translate([39.6213, 39.375]) circle(r=0.31, $fn=10); translate([40.6709, 39.375]) circle(r=0.31, $fn=10); } hull() { translate([41.2635, 39.375]) circle(r=0.31, $fn=10); translate([42.5755, 39.375]) circle(r=0.31, $fn=10); } hull() { translate([42.5755, 39.375]) circle(r=0.31, $fn=10); translate([42.5755, 41.425]) circle(r=0.31, $fn=10); } hull() { translate([42.5755, 41.425]) circle(r=0.31, $fn=10); translate([41.2635, 41.425]) circle(r=0.31, $fn=10); } hull() { translate([41.2635, 41.425]) circle(r=0.31, $fn=10); translate([41.2635, 39.375]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([3.55, 3.55, 45.5]) cube([14.9, 7.9, 1.6]);
  translate([3.2, 4.3, 45.5]) cube([0.65, 2.3, 1.6]);
  translate([8.1, 4.9, 38.8]) cube([5.8, 5.8, 8.4]);
  translate([2.25, 2.55, 38.9]) cube([17.5, 10.5, 3.6]);
  translate([11, 13.2, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -0.125]) circle(r=0.31, $fn=10); translate([1.8635, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([1.5435, 1.25]) circle(r=0.31, $fn=10); translate([1.5435, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([9.4245, 6.425]) circle(r=0.31, $fn=10); translate([9.7131, 4.375]) circle(r=0.31, $fn=10); } hull() { translate([9.7131, 4.375]) circle(r=0.31, $fn=10); translate([10.0805, 5.564]) circle(r=0.31, $fn=10); } hull() { translate([10.0805, 5.564]) circle(r=0.31, $fn=10); translate([10.4479, 4.375]) circle(r=0.31, $fn=10); } hull() { translate([10.4479, 4.375]) circle(r=0.31, $fn=10); translate([10.7365, 6.425]) circle(r=0.31, $fn=10); } hull() { translate([11.5259, 6.056]) circle(r=0.31, $fn=10); translate([11.9851, 6.425]) circle(r=0.31, $fn=10); } hull() { translate([11.9851, 6.425]) circle(r=0.31, $fn=10); translate([11.9851, 4.375]) circle(r=0.31, $fn=10); } hull() { translate([11.4603, 4.375]) circle(r=0.31, $fn=10); translate([12.5099, 4.375]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([63.45, 74.45, 39.5]) cube([9.1, 4.1, 1.6]);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([36.55, 2.55, 45.5]) cube([8.9, 7.9, 1.6]);
  translate([36.2, 3.3, 45.5]) cube([0.65, 2.3, 1.6]);
  translate([38.1, 3.9, 38.8]) cube([5.8, 5.8, 8.4]);
  translate([32.25, 1.55, 38.9]) cube([17.5, 10.5, 3.6]);
  translate([41, 12.2, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.05]) circle(r=0.31, $fn=10); translate([1.8635, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0.05]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 45.05]) linear_extrude(height=0.55) union() { hull() { translate([39.4245, 5.425]) circle(r=0.31, $fn=10); translate([39.7131, 3.375]) circle(r=0.31, $fn=10); } hull() { translate([39.7131, 3.375]) circle(r=0.31, $fn=10); translate([40.0805, 4.564]) circle(r=0.31, $fn=10); } hull() { translate([40.0805, 4.564]) circle(r=0.31, $fn=10); translate([40.4479, 3.375]) circle(r=0.31, $fn=10); } hull() { translate([40.4479, 3.375]) circle(r=0.31, $fn=10); translate([40.7365, 5.425]) circle(r=0.31, $fn=10); } hull() { translate([41.2635, 5.1175]) circle(r=0.31, $fn=10); translate([41.5259, 5.425]) circle(r=0.31, $fn=10); } hull() { translate([41.5259, 5.425]) circle(r=0.31, $fn=10); translate([42.3787, 5.425]) circle(r=0.31, $fn=10); } hull() { translate([42.3787, 5.425]) circle(r=0.31, $fn=10); translate([42.5755, 5.015]) circle(r=0.31, $fn=10); } hull() { translate([42.5755, 5.015]) circle(r=0.31, $fn=10); translate([41.2635, 3.375]) circle(r=0.31, $fn=10); } hull() { translate([41.2635, 3.375]) circle(r=0.31, $fn=10); translate([42.5755, 3.375]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([75.55, 66.55, 39.5]) cube([7.9, 5.9, 1.6]);
  translate([77.3, 67.3, 37.7]) cube([4.4, 4.4, 3.5]);
  translate([70.75, 64.25, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([70.75, 74.05, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([79.5, 64.9, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0]) circle(r=0.31, $fn=10); translate([0.2635, 0]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([59.55, 40.55, 39.5]) cube([9.9, 5.9, 1.6]);
  translate([63.8, 41.3, 37.7]) cube([4.4, 4.4, 3.5]);
  translate([57.25, 38.25, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([57.25, 48.05, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([66, 38.9, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([62.104, 44.6]) circle(r=0.31, $fn=10); translate([60.696, 44.6]) circle(r=0.31, $fn=10); } hull() { translate([60.696, 44.6]) circle(r=0.31, $fn=10); translate([60.696, 42.4]) circle(r=0.31, $fn=10); } hull() { translate([60.696, 42.4]) circle(r=0.31, $fn=10); translate([62.104, 42.4]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([70.55, 43.55, 39.5]) cube([5.9, 8.9, 1.6]);
  translate([73.5, 48, 37.7]) cylinder(h=3.5, r=1.95, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([95.55, 2.55, 39.5]) cube([5.9, 10.9, 1.6]);
  translate([96.3, 5.8, 37.7]) cube([4.4, 4.4, 3.5]);
  translate([93.25, 4.5, 39.22]) cube([0.7, 12.25, 0.48]);
  translate([103.05, 4.5, 39.22]) cube([0.7, 12.25, 0.48]);
  translate([98.5, 13.2, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.8235, -1.25]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([134.55, 44.55, 39.5]) cube([5.9, 6.9, 1.6]);
  translate([135.3, 45.8, 37.7]) cube([4.4, 4.4, 3.5]);
  translate([132.25, 39.25, 39.22]) cube([0.7, 17.5, 0.48]);
  translate([142.05, 39.25, 39.22]) cube([0.7, 17.5, 0.48]);
  translate([137.5, 43.4, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([140.55, 14.55, 39.5]) cube([6.9, 8.9, 1.6]);
  translate([140.2, 15.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([141.6, 16.6, 37.7]) cube([4.8, 4.8, 3.5]);
  translate([138.75, 10.25, 39.22]) cube([0.7, 17.5, 0.48]);
  translate([148.55, 10.25, 39.22]) cube([0.7, 17.5, 0.48]);
  translate([144, 14.4, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0.8]) circle(r=0.31, $fn=10); translate([1.1435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.1435, 1.25]) circle(r=0.31, $fn=10); translate([1.1435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5035, -1.25]) circle(r=0.31, $fn=10); translate([1.7835, -1.25]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([109.55, 45.55, 39.5]) cube([6.9, 6.9, 1.6]);
  translate([109.2, 46.3, 39.5]) cube([0.65, 2.3, 1.6]);
  translate([110.6, 46.6, 37.7]) cube([4.8, 4.8, 3.5]);
  translate([104.25, 43.75, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([104.25, 53.55, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([118.2, 49, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.875]) circle(r=0.31, $fn=10); translate([0.5835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 1.25]) circle(r=0.31, $fn=10); translate([1.6235, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.6235, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0.75]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([112.408, 47.775]) circle(r=0.31, $fn=10); translate([113.592, 47.775]) circle(r=0.31, $fn=10); } hull() { translate([113, 47.775]) circle(r=0.31, $fn=10); translate([113, 45.925]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([137.55, 68.55, 39.5]) cube([6.9, 5.9, 1.6]);
  translate([138.8, 69.3, 37.7]) cube([4.4, 4.4, 3.5]);
  translate([132.25, 66.25, 39.22]) cube([13.25, 0.7, 0.48]);
  translate([132.25, 76.05, 39.22]) cube([13.25, 0.7, 0.48]);
  translate([141, 66.9, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([140.7365, 70.325]) circle(r=0.31, $fn=10); translate([139.7445, 70.325]) circle(r=0.31, $fn=10); } hull() { translate([139.7445, 70.325]) circle(r=0.31, $fn=10); translate([139.7445, 68.775]) circle(r=0.31, $fn=10); } hull() { translate([139.7445, 68.775]) circle(r=0.31, $fn=10); translate([140.7365, 68.775]) circle(r=0.31, $fn=10); } hull() { translate([139.7445, 69.55]) circle(r=0.31, $fn=10); translate([140.5381, 69.55]) circle(r=0.31, $fn=10); } hull() { translate([141.2635, 70.0925]) circle(r=0.31, $fn=10); translate([141.4619, 70.325]) circle(r=0.31, $fn=10); } hull() { translate([141.4619, 70.325]) circle(r=0.31, $fn=10); translate([142.1067, 70.325]) circle(r=0.31, $fn=10); } hull() { translate([142.1067, 70.325]) circle(r=0.31, $fn=10); translate([142.2555, 70.015]) circle(r=0.31, $fn=10); } hull() { translate([142.2555, 70.015]) circle(r=0.31, $fn=10); translate([141.2635, 68.775]) circle(r=0.31, $fn=10); } hull() { translate([141.2635, 68.775]) circle(r=0.31, $fn=10); translate([142.2555, 68.775]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([137.45, 6.45, 39.5]) cube([6.1, 5.1, 1.6]);
  translate([140.5, 9, 37.7]) cylinder(h=3.5, r=1.45, $fn=20);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([140.2365, 9.925]) circle(r=0.31, $fn=10); translate([139.0525, 9.925]) circle(r=0.31, $fn=10); } hull() { translate([139.0525, 9.925]) circle(r=0.31, $fn=10); translate([139.0525, 8.075]) circle(r=0.31, $fn=10); } hull() { translate([139.0525, 8.075]) circle(r=0.31, $fn=10); translate([140.2365, 8.075]) circle(r=0.31, $fn=10); } hull() { translate([139.0525, 9]) circle(r=0.31, $fn=10); translate([139.9997, 9]) circle(r=0.31, $fn=10); } hull() { translate([140.7635, 9.925]) circle(r=0.31, $fn=10); translate([141.9475, 9.925]) circle(r=0.31, $fn=10); } hull() { translate([141.9475, 9.925]) circle(r=0.31, $fn=10); translate([141.9475, 8.075]) circle(r=0.31, $fn=10); } hull() { translate([141.9475, 8.075]) circle(r=0.31, $fn=10); translate([140.7635, 8.075]) circle(r=0.31, $fn=10); } hull() { translate([141.0003, 9]) circle(r=0.31, $fn=10); translate([141.9475, 9]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([101.95, 70.45, 39.5]) cube([5.1, 5.1, 1.6]);
  translate([102.7, 71.2, 37.7]) cube([3.6, 3.6, 3.5]);
  translate([95.75, 67.75, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([95.75, 77.55, 39.22]) cube([17.5, 0.7, 0.48]);
  translate([104.5, 68.4, 39.25]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([104.2365, 72.325]) circle(r=0.31, $fn=10); translate([103.2445, 72.325]) circle(r=0.31, $fn=10); } hull() { translate([103.2445, 72.325]) circle(r=0.31, $fn=10); translate([103.2445, 70.775]) circle(r=0.31, $fn=10); } hull() { translate([103.2445, 70.775]) circle(r=0.31, $fn=10); translate([104.2365, 70.775]) circle(r=0.31, $fn=10); } hull() { translate([103.2445, 71.55]) circle(r=0.31, $fn=10); translate([104.0381, 71.55]) circle(r=0.31, $fn=10); } hull() { translate([104.9619, 72.046]) circle(r=0.31, $fn=10); translate([105.3091, 72.325]) circle(r=0.31, $fn=10); } hull() { translate([105.3091, 72.325]) circle(r=0.31, $fn=10); translate([105.3091, 70.775]) circle(r=0.31, $fn=10); } hull() { translate([104.9123, 70.775]) circle(r=0.31, $fn=10); translate([105.7059, 70.775]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([3.55, -10.45, 15.5]) cube([8.9, 9.9, 1.6]);
  translate([3.2, -9.7, 15.5]) cube([0.65, 2.3, 1.6]);
  translate([5.1, -7.7, 14.3]) cube([5.8, 5.8, 2.9]);
  translate([2.75, -13.55, 14.72]) cube([0.7, 11.05, 0.48]);
  translate([12.55, -13.55, 14.72]) cube([0.7, 11.05, 0.48]);
  translate([8, -9.4, 14.75]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.875]) circle(r=0.31, $fn=10); translate([0.5835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 1.25]) circle(r=0.31, $fn=10); translate([1.6235, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.6235, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0.75]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 15.05]) linear_extrude(height=0.55) union() { hull() { translate([6.4245, -9.625]) circle(r=0.31, $fn=10); translate([7.0805, -7.575]) circle(r=0.31, $fn=10); } hull() { translate([7.0805, -7.575]) circle(r=0.31, $fn=10); translate([7.7365, -9.625]) circle(r=0.31, $fn=10); } hull() { translate([6.6869, -8.9075]) circle(r=0.31, $fn=10); translate([7.4741, -8.9075]) circle(r=0.31, $fn=10); } hull() { translate([8.5259, -7.944]) circle(r=0.31, $fn=10); translate([8.9851, -7.575]) circle(r=0.31, $fn=10); } hull() { translate([8.9851, -7.575]) circle(r=0.31, $fn=10); translate([8.9851, -9.625]) circle(r=0.31, $fn=10); } hull() { translate([8.4603, -9.625]) circle(r=0.31, $fn=10); translate([9.5099, -9.625]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([13.55, -9.45, 15.5]) cube([5.9, 8.9, 1.6]);
  translate([16.5, -5, 14.3]) cylinder(h=2.9, r=1.95, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([4.55, -18.45, 15.5]) cube([10.9, 6.9, 1.6]);
  translate([4.2, -17.7, 15.5]) cube([0.65, 2.3, 1.6]);
  translate([10, -15, 14.3]) cylinder(h=2.9, r=2.2, $fn=20);
  translate([0, 0, 15.05]) linear_extrude(height=0.55) union() { hull() { translate([8.2005, -16.2]) circle(r=0.31, $fn=10); translate([8.9685, -13.8]) circle(r=0.31, $fn=10); } hull() { translate([8.9685, -13.8]) circle(r=0.31, $fn=10); translate([9.7365, -16.2]) circle(r=0.31, $fn=10); } hull() { translate([8.5077, -15.36]) circle(r=0.31, $fn=10); translate([9.4293, -15.36]) circle(r=0.31, $fn=10); } hull() { translate([10.5707, -14.232]) circle(r=0.31, $fn=10); translate([11.1083, -13.8]) circle(r=0.31, $fn=10); } hull() { translate([11.1083, -13.8]) circle(r=0.31, $fn=10); translate([11.1083, -16.2]) circle(r=0.31, $fn=10); } hull() { translate([10.4939, -16.2]) circle(r=0.31, $fn=10); translate([11.7227, -16.2]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([89.55, -17.45, 15.5]) cube([9.9, 7.9, 1.6]);
  translate([89.2, -16.7, 15.5]) cube([0.65, 2.3, 1.6]);
  translate([91.6, -16.1, 14.3]) cube([5.8, 5.8, 2.9]);
  translate([85.75, -18.45, 14.72]) cube([17.5, 0.7, 0.48]);
  translate([85.75, -8.65, 14.72]) cube([17.5, 0.7, 0.48]);
  translate([94.5, -8.4, 14.75]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
  translate([0, 0, 15.05]) linear_extrude(height=0.55) union() { hull() { translate([92.9245, -16.625]) circle(r=0.31, $fn=10); translate([93.5805, -14.575]) circle(r=0.31, $fn=10); } hull() { translate([93.5805, -14.575]) circle(r=0.31, $fn=10); translate([94.2365, -16.625]) circle(r=0.31, $fn=10); } hull() { translate([93.1869, -15.9075]) circle(r=0.31, $fn=10); translate([93.9741, -15.9075]) circle(r=0.31, $fn=10); } hull() { translate([94.7635, -14.8825]) circle(r=0.31, $fn=10); translate([95.0259, -14.575]) circle(r=0.31, $fn=10); } hull() { translate([95.0259, -14.575]) circle(r=0.31, $fn=10); translate([95.8787, -14.575]) circle(r=0.31, $fn=10); } hull() { translate([95.8787, -14.575]) circle(r=0.31, $fn=10); translate([96.0755, -14.985]) circle(r=0.31, $fn=10); } hull() { translate([96.0755, -14.985]) circle(r=0.31, $fn=10); translate([94.7635, -16.625]) circle(r=0.31, $fn=10); } hull() { translate([94.7635, -16.625]) circle(r=0.31, $fn=10); translate([96.0755, -16.625]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([100.55, -16.45, 15.5]) cube([6.9, 6.9, 1.6]);
  translate([104, -13, 14.3]) cylinder(h=2.9, r=2.2, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([116.15, -19.45, 15.5]) cube([5.9, 6.9, 1.6]);
  translate([119.1, -16, 14.3]) cylinder(h=2.9, r=1.95, $fn=20);
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([123.15, -15.45, 15.5]) cube([9.9, 5.9, 1.6]);
  translate([128.1, -12.5, 14.3]) cylinder(h=2.9, r=1.95, $fn=20);
  translate([0, 0, 15.05]) linear_extrude(height=0.55) union() { hull() { translate([126.3005, -13.7]) circle(r=0.31, $fn=10); translate([127.0685, -11.3]) circle(r=0.31, $fn=10); } hull() { translate([127.0685, -11.3]) circle(r=0.31, $fn=10); translate([127.8365, -13.7]) circle(r=0.31, $fn=10); } hull() { translate([126.6077, -12.86]) circle(r=0.31, $fn=10); translate([127.5293, -12.86]) circle(r=0.31, $fn=10); } hull() { translate([128.3635, -11.3]) circle(r=0.31, $fn=10); translate([129.8995, -11.3]) circle(r=0.31, $fn=10); } hull() { translate([129.8995, -11.3]) circle(r=0.31, $fn=10); translate([129.8995, -13.7]) circle(r=0.31, $fn=10); } hull() { translate([129.8995, -13.7]) circle(r=0.31, $fn=10); translate([128.3635, -13.7]) circle(r=0.31, $fn=10); } hull() { translate([128.6707, -12.5]) circle(r=0.31, $fn=10); translate([129.8995, -12.5]) circle(r=0.31, $fn=10); } }
}
}
      color([0.130, 0.160, 0.210]) {
union() {
  translate([134.15, -13.45, 39.5]) cube([12.9, 12.9, 1.6]);
  translate([140.6, -7, 38.8]) cylinder(h=2.4, r=2.2, $fn=20);
  translate([0, 0, 39.05]) linear_extrude(height=0.55) union() { hull() { translate([138.8005, -8.2]) circle(r=0.31, $fn=10); translate([139.5685, -5.8]) circle(r=0.31, $fn=10); } hull() { translate([139.5685, -5.8]) circle(r=0.31, $fn=10); translate([140.3365, -8.2]) circle(r=0.31, $fn=10); } hull() { translate([139.1077, -7.36]) circle(r=0.31, $fn=10); translate([140.0293, -7.36]) circle(r=0.31, $fn=10); } hull() { translate([140.8635, -5.8]) circle(r=0.31, $fn=10); translate([140.8635, -7.12]) circle(r=0.31, $fn=10); } hull() { translate([140.8635, -7.12]) circle(r=0.31, $fn=10); translate([142.3995, -7.12]) circle(r=0.31, $fn=10); } hull() { translate([142.0923, -5.8]) circle(r=0.31, $fn=10); translate([142.0923, -8.2]) circle(r=0.31, $fn=10); } }
}
}
      color([0.740, 0.800, 0.850]) {
union() {
translate([90.5, 16.9, 40.1]) cube([0.8, 5.2, 0.45]);
translate([92.05, 16.9, 40.1]) cube([0.8, 5.2, 0.45]);
translate([93.6, 16.9, 40.1]) cube([0.8, 5.2, 0.45]);
translate([95.15, 16.9, 40.1]) cube([0.8, 5.2, 0.45]);
translate([96.7, 16.9, 40.1]) cube([0.8, 5.2, 0.45]);
translate([48.1, 16.9, 40.1]) cube([0.75, 5.2, 0.45]);
translate([125.9, 8, 40.1]) cube([5.2, 0.75, 0.45]);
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
  hull() { translate([4.5, 13.8]) circle(r=0.325, $fn=12); translate([18.5, 13.8]) circle(r=0.325, $fn=12); }
  hull() { translate([18.5, 13.8]) circle(r=0.325, $fn=12); translate([19.8, 12.5]) circle(r=0.325, $fn=12); }
  translate([4.5, 13.8]) circle(r=0.65, $fn=16);
  translate([19.8, 12.5]) circle(r=0.65, $fn=16);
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
      color([0.130, 0.160, 0.210]) {
translate([21.9, -25, -5]) cube([55.2, 25, 50]);
}
    }
  }
  color([0.130, 0.160, 0.210]) {
difference() { union() { translate([2.25, 5, 36.9]) cube([1.45, 70, 2.5]); translate([146.3, 5, 36.9]) cube([1.45, 70, 2.5]); translate([32, 76.3, 36.9]) cube([19, 1.45, 2.5]); translate([79, 76.3, 36.9]) cube([66.75, 1.45, 2.5]); translate([82, 4.05, 36.9]) cube([26, 1.45, 2.5]); } union() { translate([2.15, 37.7, 37.2]) cube([0.5, 6.6, 1.3]); translate([147.35, 37.7, 37.2]) cube([0.5, 6.6, 1.3]); translate([99.7, 77.35, 37.2]) cube([6.6, 0.5, 1.3]); translate([99.7, 3.95, 37.2]) cube([6.6, 0.5, 1.3]); } }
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
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([57.2, 64.2, 38.2]) cube([15.6, 9.6, 1.25]); union() { translate([62.1, 66.9, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([56.25, 64.55, 38.12]) cube([17.5, 0.7, 0.48]); translate([56.25, 74.35, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([70.2, 69.8, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([84.2, 64.2, 38.2]) cube([15.6, 11.6, 1.25]); union() { translate([89.1, 69.8, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([83.25, 67.45, 38.12]) cube([17.5, 0.7, 0.48]); translate([83.25, 77.25, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([92, 68.1, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.48, 0.8]) circle(r=0.31, $fn=10); translate([0.08, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.08, 1.25]) circle(r=0.31, $fn=10); translate([0.08, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.56, -1.25]) circle(r=0.31, $fn=10); translate([0.72, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([109.2, 64.2, 38.2]) cube([15.6, 11.6, 1.25]); union() { translate([114.1, 68.3, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([108.25, 65.95, 38.12]) cube([17.5, 0.7, 0.48]); translate([108.25, 75.75, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([117, 66.6, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 0.875]) circle(r=0.31, $fn=10); translate([-0.48, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.48, 1.25]) circle(r=0.31, $fn=10); translate([0.56, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.56, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0.75]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([141.2, 40.2, 38.2]) cube([4.6, 15.6, 1.25]); union() { translate([142.4, 45.6, 37.8]) cube([4.8, 4.8, 2]); } }
}
  union() { translate([139.55, 39.25, 38.12]) cube([0.7, 17.5, 0.48]); translate([149.35, 39.25, 38.12]) cube([0.7, 17.5, 0.48]); }
}
  translate([144.2, 43.2, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.48, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([134.2, 24.2, 38.2]) cube([11.6, 13.6, 1.25]); union() { translate([138.1, 30.3, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([132.25, 27.95, 38.12]) cube([13.25, 0.7, 0.48]); translate([132.25, 37.75, 38.12]) cube([13.25, 0.7, 0.48]); }
}
  translate([141, 28.6, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -0.125]) circle(r=0.31, $fn=10); translate([0.8, -0.125]) circle(r=0.31, $fn=10); } hull() { translate([0.48, 1.25]) circle(r=0.31, $fn=10); translate([0.48, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([108.2, 4.2, 38.2]) cube([11.6, 9.6, 1.25]); union() { translate([111.1, 6.3, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([108.75, 4.5, 38.12]) cube([0.7, 13.45, 0.48]); translate([118.55, 4.5, 38.12]) cube([0.7, 13.45, 0.48]); }
}
  translate([118.8, 9.2, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0.05]) circle(r=0.31, $fn=10); translate([0.8, 0.05]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0.05]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([78.2, 5.2, 38.2]) cube([16.6, 8.6, 1.25]); union() { translate([83.6, 6.9, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([77.75, 4.55, 38.12]) cube([17.5, 0.7, 0.48]); translate([77.75, 14.35, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([91.3, 9.8, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 0]) circle(r=0.31, $fn=10); translate([-0.8, 0]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([64.2, 4.2, 38.2]) cube([11.6, 9.6, 1.25]); union() { translate([67.1, 6.3, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([64.75, 4.5, 38.12]) cube([0.7, 13.45, 0.48]); translate([74.55, 4.5, 38.12]) cube([0.7, 13.45, 0.48]); }
}
  translate([74.8, 9.2, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.24, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([65.2, 25.2, 38.2]) cube([11.6, 11.6, 1.25]); union() { translate([68.1, 29.3, 37.8]) cube([5.8, 5.8, 2]); } }
}
  union() { translate([62.25, 26.95, 38.12]) cube([17.5, 0.7, 0.48]); translate([62.25, 36.75, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([71, 27.6, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, -1.25]) circle(r=0.31, $fn=10); translate([0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 1.25]) circle(r=0.31, $fn=10); translate([-0.8, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.8, 0]) circle(r=0.31, $fn=10); translate([0.8, 0]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([75.2, 66.2, 38.2]) cube([8.6, 6.6, 1.25]); union() { translate([77.3, 67.3, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([70.75, 64.25, 38.12]) cube([17.5, 0.7, 0.48]); translate([70.75, 74.05, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([79.5, 64.9, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0]) circle(r=0.31, $fn=10); translate([0.2635, 0]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([59.2, 40.2, 38.2]) cube([10.6, 6.6, 1.25]); union() { translate([63.8, 41.3, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([57.25, 38.25, 38.12]) cube([17.5, 0.7, 0.48]); translate([57.25, 48.05, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([66, 38.9, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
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
  translate([98.5, 13.2, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.8235, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([134.2, 44.2, 38.2]) cube([6.6, 7.6, 1.25]); union() { translate([135.3, 45.8, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([132.25, 39.25, 38.12]) cube([0.7, 17.5, 0.48]); translate([142.05, 39.25, 38.12]) cube([0.7, 17.5, 0.48]); }
}
  translate([137.5, 43.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([140.2, 14.2, 38.2]) cube([5.6, 9.6, 1.25]); union() { translate([141.6, 16.6, 37.8]) cube([4.8, 4.8, 2]); } }
}
  union() { translate([138.75, 10.25, 38.12]) cube([0.7, 17.5, 0.48]); translate([148.55, 10.25, 38.12]) cube([0.7, 17.5, 0.48]); }
}
  translate([144, 14.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.8635, 0.875]) circle(r=0.31, $fn=10); translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.5435, 1.25]) circle(r=0.31, $fn=10); translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.5035, 1.25]) circle(r=0.31, $fn=10); translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([-0.2635, 0.75]) circle(r=0.31, $fn=10); translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.8635, -1.25]) circle(r=0.31, $fn=10); translate([-0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 0.8]) circle(r=0.31, $fn=10); translate([1.1435, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.1435, 1.25]) circle(r=0.31, $fn=10); translate([1.1435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5035, -1.25]) circle(r=0.31, $fn=10); translate([1.7835, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([109.2, 45.2, 38.2]) cube([7.6, 7.6, 1.25]); union() { translate([110.6, 46.6, 37.8]) cube([4.8, 4.8, 2]); } }
}
  union() { translate([104.25, 43.75, 38.12]) cube([17.5, 0.7, 0.48]); translate([104.25, 53.55, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([118.2, 49, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.875]) circle(r=0.31, $fn=10); translate([0.5835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.5835, 1.25]) circle(r=0.31, $fn=10); translate([1.6235, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.6235, 1.25]) circle(r=0.31, $fn=10); translate([1.8635, 0.75]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 0.75]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } }
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([137.2, 68.2, 38.2]) cube([7.6, 6.6, 1.25]); union() { translate([138.8, 69.3, 37.8]) cube([4.4, 4.4, 2]); } }
}
  union() { translate([132.25, 66.25, 38.12]) cube([13.25, 0.7, 0.48]); translate([132.25, 76.05, 38.12]) cube([13.25, 0.7, 0.48]); }
}
  translate([141, 66.9, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
}
  color([0.130, 0.160, 0.210]) {
translate([137.2, 6.2, 38.2]) cube([6.6, 5.6, 1.25]);
}
  difference() {
  difference() {
  color([0.130, 0.160, 0.210]) {
difference() { translate([101.7, 70.2, 38.2]) cube([5.6, 5.6, 1.25]); union() { translate([102.7, 71.2, 37.8]) cube([3.6, 3.6, 2]); } }
}
  union() { translate([95.75, 67.75, 38.12]) cube([17.5, 0.7, 0.48]); translate([95.75, 77.55, 38.12]) cube([17.5, 0.7, 0.48]); }
}
  translate([104.5, 68.4, 38.15]) mirror([1, 0, 0]) linear_extrude(height=0.45) union() { hull() { translate([-1.5435, 0.8]) circle(r=0.31, $fn=10); translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([-0.9835, 1.25]) circle(r=0.31, $fn=10); translate([-0.9835, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([-1.6235, -1.25]) circle(r=0.31, $fn=10); translate([-0.3435, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, -1.25]) circle(r=0.31, $fn=10); translate([1.8635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([1.8635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, 1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 1.25]) circle(r=0.31, $fn=10); translate([0.2635, -1.25]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0]) circle(r=0.31, $fn=10); translate([1.8635, 0]) circle(r=0.31, $fn=10); } }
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
translate([17, -19.1, 16.6])
  rotate([0, 0, 0])
    union() {
      translate([0, -0.48, 0]) cube([3.8, 0.96, 1.35]);
      translate([-0.15, -0.6, 1.25]) cube([4.1, 1.2, 0.32]);
      translate([-0.7, -0.7, 0]) cube([1.4, 1.4, 1.75]);translate([3.1, -0.7, 0]) cube([1.4, 1.4, 1.75]);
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
}
