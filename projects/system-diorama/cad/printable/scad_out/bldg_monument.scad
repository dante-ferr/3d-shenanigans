// System Diorama - Modular Keyed Building Block: bldg_monument (MON)
// World coordinates match layout.toml. Prints flat upright on its keyed base with ZERO supports.
$fn = 32;

union() {
  union() {
  color([0.860, 0.840, 0.790]) {

    union() {
      difference() {
        union() {
          translate([80, 30, 40.7]) cube([28, 18, 0.65]);
          translate([81, 31, 41.25]) cube([26, 16, 0.65]);
          translate([94, 39, 41.7]) cylinder(h=0.55, r=3.2, $fn=28);
          // Flat solid 1.0 mm keyed base plate + SW keying lug + Option A side-dimple snap nubs
          translate([80.9, 30.9, 39.7]) cube([26.2, 16.2, 1.15]);
          translate([80.55, 32.5, 39.7]) cube([0.55, 2.2, 1.1]);
          polyhedron(points=[[92.3, 31.05, 39.87], [92.3, 30.9, 39.87], [92.3, 30.56, 40.15], [92.3, 30.9, 40.43], [92.3, 31.05, 40.43], [95.7, 31.05, 39.87], [95.7, 30.9, 39.87], [95.7, 30.56, 40.15], [95.7, 30.9, 40.43], [95.7, 31.05, 40.43]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10); polyhedron(points=[[92.3, 46.95, 39.87], [92.3, 47.1, 39.87], [92.3, 47.44, 40.15], [92.3, 47.1, 40.43], [92.3, 46.95, 40.43], [95.7, 46.95, 39.87], [95.7, 47.1, 39.87], [95.7, 47.44, 40.15], [95.7, 47.1, 40.43], [95.7, 46.95, 40.43]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
        }
        union() {
          // Upper Ø 4.8 mm uplight aperture through rosette + wider 8.1 mm bottom recess over LED #11 collar!
          translate([94, 39, 41]) cylinder(h=2.5, r=2.4, $fn=28);
          translate([94, 39, 39.2]) cylinder(h=2.05, r=4.05, $fn=28);
          translate([94, 33.8, 39.65]) mirror([1, 0, 0]) linear_extrude(height=0.50) union() { hull() { translate([-0.96, -1.5]) circle(r=0.34, $fn=10); translate([-0.96, 1.5]) circle(r=0.34, $fn=10); } hull() { translate([-0.96, 1.5]) circle(r=0.34, $fn=10); translate([0, -0.36]) circle(r=0.34, $fn=10); } hull() { translate([0, -0.36]) circle(r=0.34, $fn=10); translate([0.96, 1.5]) circle(r=0.34, $fn=10); } hull() { translate([0.96, 1.5]) circle(r=0.34, $fn=10); translate([0.96, -1.5]) circle(r=0.34, $fn=10); } }
        }
      }
      translate([91.4, 38.6, 41.55]) cube([5.2, 0.8, 0.5]);
      translate([93.6, 36.4, 41.55]) cube([0.8, 5.2, 0.5]);
      translate([94, 39, 41.55]) cylinder(h=0.6, r=0.95, $fn=16);
    }
    
}
  color([0.860, 0.840, 0.790]) {
translate([82.9, 31.9, 41.8]) cube([4.2, 4.2, 1.1]);
}
  color([0.860, 0.840, 0.790]) {
translate([85, 34, 42.8]) cylinder(h=0.6, r=2.05, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([85, 34, 43.3]) cylinder(h=11, r1=1.7, r2=1.52, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([85, 34, 54.3]) cylinder(h=0.85, r1=1.52, r2=2.15, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([82.8, 31.8, 55.1]) cube([4.4, 4.4, 0.9]);
}
  color([0.860, 0.840, 0.790]) {
translate([82.9, 41.9, 41.8]) cube([4.2, 4.2, 1.1]);
}
  color([0.860, 0.840, 0.790]) {
translate([85, 44, 42.8]) cylinder(h=0.6, r=2.05, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([85, 44, 43.3]) cylinder(h=11, r1=1.7, r2=1.52, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([85, 44, 54.3]) cylinder(h=0.85, r1=1.52, r2=2.15, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([82.8, 41.8, 55.1]) cube([4.4, 4.4, 0.9]);
}
  color([0.860, 0.840, 0.790]) {
translate([100.9, 31.9, 41.8]) cube([4.2, 4.2, 1.1]);
}
  color([0.860, 0.840, 0.790]) {
translate([103, 34, 42.8]) cylinder(h=0.6, r=2.05, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([103, 34, 43.3]) cylinder(h=11, r1=1.7, r2=1.52, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([103, 34, 54.3]) cylinder(h=0.85, r1=1.52, r2=2.15, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([100.8, 31.8, 55.1]) cube([4.4, 4.4, 0.9]);
}
  color([0.860, 0.840, 0.790]) {
translate([100.9, 41.9, 41.8]) cube([4.2, 4.2, 1.1]);
}
  color([0.860, 0.840, 0.790]) {
translate([103, 44, 42.8]) cylinder(h=0.6, r=2.05, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([103, 44, 43.3]) cylinder(h=11, r1=1.7, r2=1.52, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([103, 44, 54.3]) cylinder(h=0.85, r1=1.52, r2=2.15, $fn=28);
}
  color([0.860, 0.840, 0.790]) {
translate([100.8, 41.8, 55.1]) cube([4.4, 4.4, 0.9]);
}
  color([0.860, 0.840, 0.790]) {
translate([82.5, 31.5, 55.9]) cube([23, 15, 1.4]);
}
  color([0.860, 0.840, 0.790]) {
translate([82.1, 31.1, 57.2]) cube([23.8, 15.8, 0.85]);
}
  color([0.300, 0.440, 0.430]) {
polyhedron(points=[[82.1, 31.1, 58], [105.9, 31.1, 58], [105.9, 46.9, 58], [82.1, 46.9, 58], [84.7, 33.7, 60.1], [103.3, 33.7, 60.1], [103.3, 44.3, 60.1], [84.7, 44.3, 60.1]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
}
}
}
