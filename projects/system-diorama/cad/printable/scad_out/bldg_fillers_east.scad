// System Diorama - Modular Keyed Building Block: bldg_fillers_east (BM, BR, RF)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  difference() {
    color([0.280, 0.420, 0.560]) {
union() {
  translate([101.9, 70.4, 40.7]) cube([5.2, 5.2, 7]);
  translate([101.5, 70, 40.7]) cube([6, 6, 1.35]);
  union() {
  translate([102.2, 70.7, 39.7]) cube([4.6, 4.6, 1.1]);
}
  translate([101.5, 70, 40.7]) cube([0.96, 0.96, 7]);
  translate([101.5, 75.04, 40.7]) cube([0.96, 0.96, 7]);
  translate([106.54, 70, 40.7]) cube([0.96, 0.96, 7]);
  translate([106.54, 75.04, 40.7]) cube([0.96, 0.96, 7]);
  translate([103.322, 70, 41.55]) cube([2.356, 0.7, 0.55]);
  translate([103.322, 70, 44.65]) cube([2.356, 0.7, 0.45]);
  translate([103.322, 75.3, 41.55]) cube([2.356, 0.7, 0.55]);
  translate([103.322, 75.3, 44.65]) cube([2.356, 0.7, 0.45]);
  translate([101.5, 71.822, 41.55]) cube([0.7, 2.356, 0.55]);
  translate([101.5, 71.822, 44.65]) cube([0.7, 2.356, 0.45]);
  translate([106.8, 71.822, 41.55]) cube([0.7, 2.356, 0.55]);
  translate([106.8, 71.822, 44.65]) cube([0.7, 2.356, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([104.5, 73, 39.3]) cylinder(h=2.2, r=1.65, $fn=24);
  translate([104.5, 71.55, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.2635, 0.775]) circle(r=0.31, $fn=10); translate([-1.2555, 0.775]) circle(r=0.31, $fn=10); } hull() { translate([-1.2555, 0.775]) circle(r=0.31, $fn=10); translate([-1.2555, -0.775]) circle(r=0.31, $fn=10); } hull() { translate([-1.2555, -0.775]) circle(r=0.31, $fn=10); translate([-0.2635, -0.775]) circle(r=0.31, $fn=10); } hull() { translate([-1.2555, 0]) circle(r=0.31, $fn=10); translate([-0.4619, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.4619, 0.496]) circle(r=0.31, $fn=10); translate([0.8091, 0.775]) circle(r=0.31, $fn=10); } hull() { translate([0.8091, 0.775]) circle(r=0.31, $fn=10); translate([0.8091, -0.775]) circle(r=0.31, $fn=10); } hull() { translate([0.4123, -0.775]) circle(r=0.31, $fn=10); translate([1.2059, -0.775]) circle(r=0.31, $fn=10); } }
  translate([102.75, 71.25, 40.75]) cube([3.5, 3.5, 6.15]);
  translate([104.5, 71.85, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.45) translate([-0.828, 0]) square([1.656, 2.55]);
  translate([104.5, 76.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.45) translate([-0.828, 0]) square([1.656, 2.55]);
  translate([100.9, 73, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.45) translate([-0.828, 0]) square([1.656, 2.55]);
  translate([105.65, 73, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.45) translate([-0.828, 0]) square([1.656, 2.55]);
}
}
  }
  color([0.240, 0.290, 0.360]) {
union() {
  union() {
  translate([101.5, 70, 47.7]) cube([6, 6, 0.75]);
  polyhedron(points=[[101.5, 70, 48.45], [107.5, 70, 48.45], [107.5, 76, 48.45], [101.5, 76, 48.45], [102.46, 70.96, 50.16], [106.54, 70.96, 50.16], [106.54, 75.04, 50.16], [102.46, 75.04, 50.16]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([102.26, 70.76, 49.96]) cube([4.48, 4.48, 0.55]);
  polyhedron(points=[[102.46, 70.96, 50.36], [106.54, 70.96, 50.36], [106.54, 75.04, 50.36], [102.46, 75.04, 50.36], [102.94, 71.44, 50.7], [106.06, 71.44, 50.7], [106.06, 74.56, 50.7], [102.94, 74.56, 50.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
  translate([103.51, 70.15, 48.65]) cube([1.98, 1.76, 1.2312]);
  translate([103.36, 70.05, 49.5312]) cube([2.28, 1.86, 0.45]);
  translate([103.51, 74.09, 48.65]) cube([1.98, 1.76, 1.2312]);
}
}
}
}
  union() {
  difference() {
    color([0.290, 0.360, 0.520]) {
union() {
  translate([137.4, 68.4, 40.7]) cube([7.2, 6.2, 8.6]);
  translate([137, 68, 40.7]) cube([8, 7, 1.35]);
  union() {
  translate([137.8, 68.8, 39.7]) cube([6.4, 5.4, 1.1]);
}
  translate([137, 68, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([137, 73.88, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([143.88, 68, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([143.88, 73.88, 40.7]) cube([1.12, 1.12, 8.6]);
  translate([139.45, 68, 44.1]) cube([3.1, 0.75, 0.65]);
  translate([139.6, 74.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([139.6, 74.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([137, 70.1, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([137, 70.1, 44.65]) cube([0.7, 2.8, 0.45]);
  translate([144.3, 70.1, 41.55]) cube([0.7, 2.8, 0.55]);
  translate([144.3, 70.1, 44.65]) cube([0.7, 2.8, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([141, 71.5, 39.3]) cylinder(h=2.2, r=2.15, $fn=24);
  translate([141, 69.55, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.2635, 0.775]) circle(r=0.31, $fn=10); translate([-1.2555, 0.775]) circle(r=0.31, $fn=10); } hull() { translate([-1.2555, 0.775]) circle(r=0.31, $fn=10); translate([-1.2555, -0.775]) circle(r=0.31, $fn=10); } hull() { translate([-1.2555, -0.775]) circle(r=0.31, $fn=10); translate([-0.2635, -0.775]) circle(r=0.31, $fn=10); } hull() { translate([-1.2555, 0]) circle(r=0.31, $fn=10); translate([-0.4619, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.5425]) circle(r=0.31, $fn=10); translate([0.4619, 0.775]) circle(r=0.31, $fn=10); } hull() { translate([0.4619, 0.775]) circle(r=0.31, $fn=10); translate([1.1067, 0.775]) circle(r=0.31, $fn=10); } hull() { translate([1.1067, 0.775]) circle(r=0.31, $fn=10); translate([1.2555, 0.465]) circle(r=0.31, $fn=10); } hull() { translate([1.2555, 0.465]) circle(r=0.31, $fn=10); translate([0.2635, -0.775]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, -0.775]) circle(r=0.31, $fn=10); translate([1.2555, -0.775]) circle(r=0.31, $fn=10); } }
  translate([138.45, 69.45, 40.75]) cube([5.1, 4.1, 7.75]);
  translate([141, 70.05, 41.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) union() { translate([-1.15, 0]) square([2.3, 1.75]); translate([0, 1.75]) circle(r=1.15, $fn=16); }
  translate([141, 75.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([136.4, 71.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([142.95, 71.5, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.65) translate([-1.05, 0]) square([2.1, 2.55]);
}
}
  }
  color([0.190, 0.230, 0.290]) {
union() {
  union() {
  translate([137, 68, 49.3]) cube([8, 7, 0.6]);
  polyhedron(points=[[137, 68, 49.9], [145, 68, 49.9], [145, 75, 49.9], [137, 75, 49.9], [137, 71.5, 51.7], [145, 71.5, 51.7]], faces=[[1, 2, 3, 0], [4, 5, 1, 0], [5, 4, 3, 2], [3, 4, 0], [5, 2, 1]], convexity=10);
  translate([137.2, 71.15, 51.25]) cube([7.6, 0.7, 0.45]);
}
  translate([138.25, 72.29, 49.6]) cube([1.5, 1.5, 2]);
}
}
}
  union() {
  difference() {
    color([0.370, 0.520, 0.570]) {
union() {
  translate([137.4, 6.4, 40.7]) cube([6.2, 5.2, 6.6]);
  translate([137, 6, 40.7]) cube([7, 6, 1.35]);
  union() {
  translate([137.7, 6.7, 39.7]) cube([5.6, 4.6, 1.1]);
}
  translate([137, 6, 40.7]) cube([0.96, 0.96, 6.6]);
  translate([137, 11.04, 40.7]) cube([0.96, 0.96, 6.6]);
  translate([143.04, 6, 40.7]) cube([0.96, 0.96, 6.6]);
  translate([143.04, 11.04, 40.7]) cube([0.96, 0.96, 6.6]);
  translate([139.1, 6, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([139.1, 6, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([139.1, 11.3, 41.55]) cube([2.8, 0.7, 0.55]);
  translate([139.1, 11.3, 44.65]) cube([2.8, 0.7, 0.45]);
  translate([137, 7.597, 44.1]) cube([0.75, 2.806, 0.65]);
  translate([143.3, 7.822, 41.55]) cube([0.7, 2.356, 0.55]);
  translate([143.3, 7.822, 44.65]) cube([0.7, 2.356, 0.45]);
}
}
    color([0.150, 0.180, 0.220]) {
union() {
  translate([140.5, 9, 39.3]) cylinder(h=2.2, r=1.45, $fn=20);
  translate([140.5, 9, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.2635, 0.925]) circle(r=0.31, $fn=10); translate([-1.4475, 0.925]) circle(r=0.31, $fn=10); } hull() { translate([-1.4475, 0.925]) circle(r=0.31, $fn=10); translate([-1.4475, -0.925]) circle(r=0.31, $fn=10); } hull() { translate([-1.4475, -0.925]) circle(r=0.31, $fn=10); translate([-0.2635, -0.925]) circle(r=0.31, $fn=10); } hull() { translate([-1.4475, 0]) circle(r=0.31, $fn=10); translate([-0.5003, 0]) circle(r=0.31, $fn=10); } hull() { translate([0.2635, 0.925]) circle(r=0.31, $fn=10); translate([1.4475, 0.925]) circle(r=0.31, $fn=10); } hull() { translate([1.4475, 0.925]) circle(r=0.31, $fn=10); translate([1.4475, -0.925]) circle(r=0.31, $fn=10); } hull() { translate([1.4475, -0.925]) circle(r=0.31, $fn=10); translate([0.2635, -0.925]) circle(r=0.31, $fn=10); } hull() { translate([0.5003, 0]) circle(r=0.31, $fn=10); translate([1.4475, 0]) circle(r=0.31, $fn=10); } }
  translate([138.25, 7.25, 40.75]) cube([4.5, 3.5, 5.75]);
  translate([140.5, 7.85, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.45) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([140.5, 12.6, 42.1]) rotate([90, 0, 0]) linear_extrude(height=2.45) translate([-1.05, 0]) square([2.1, 2.55]);
  translate([136.4, 9, 41.1]) rotate([90, 0, 90]) linear_extrude(height=2.45) union() { translate([-1.003, 0]) square([2.006, 1.897]); translate([0, 1.897]) circle(r=1.003, $fn=16); }
  translate([142.15, 9, 42.1]) rotate([90, 0, 90]) linear_extrude(height=2.45) translate([-0.828, 0]) square([1.656, 2.55]);
}
}
  }
  color([0.170, 0.250, 0.380]) {
union() {
  union() {
  translate([137, 6, 47.3]) cube([7, 6, 0.6]);
  polyhedron(points=[[137, 6, 47.9], [144, 6, 47.9], [144, 12, 47.9], [137, 12, 47.9], [138.71, 7.71, 49.7], [142.29, 7.71, 49.7], [142.29, 10.29, 49.7], [138.71, 10.29, 49.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
}
}
}
