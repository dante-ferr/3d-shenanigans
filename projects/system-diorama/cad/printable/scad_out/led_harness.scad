// System Diorama - Drop-In Right-Side-Up LED Wire Harness & Floor-Standing Group-LED Standoffs
// Open-top U-channels hold wires by gravity; perimeter frame rests on 6 plinth ledges (zero glue!).
$fn = 24;

color([0.200, 0.620, 0.660]) union() {
  // 1. Main perimeter open-top wire-routing frame + LED #2 (Stop 2+W2) & LED #7 (S5+RF) shelves
  difference() {
    union() {
      translate([4.6, 4.6, 32.5]) cube([7, 70.8, 3.2]);
      translate([4.6, 4.6, 32.5]) cube([140.8, 7, 3.2]);
      translate([138.4, 4.6, 32.5]) cube([7, 70.8, 3.2]);
      translate([4.6, 68.4, 32.5]) cube([47.4, 7, 3.2]);
      translate([77.5, 68.4, 32.5]) cube([67.9, 7, 3.2]);
      translate([77.7, 62.7, 32.5]) cube([19.2, 12.6, 1]);
      translate([132.9, 9.7, 32.5]) cube([12.6, 19.2, 1]);
      translate([4.6, 26, 35.6]) cube([1, 4, 3.55]);
      translate([54, 4.6, 35.6]) cube([4, 1, 3.55]);
      translate([144.4, 4.6, 35.6]) cube([1, 3.6, 3.55]);
      translate([96, 74.4, 35.6]) cube([4, 1, 2.45]);
    }
    union() {
      translate([5.6, 5.6, 33.5]) cube([5, 68.8, 2.8]);
      translate([5.6, 5.6, 33.5]) cube([138.8, 5, 2.8]);
      translate([139.4, 5.6, 33.5]) cube([5, 68.8, 2.8]);
      translate([5.6, 69.4, 33.5]) cube([46.4, 5, 2.8]);
      translate([77.5, 69.4, 33.5]) cube([66.9, 5, 2.8]);
      translate([24.75, 68, 33.5]) cube([5.5, 1.8, 2.8]);
      translate([10.2, 50.25, 33.5]) cube([1.8, 5.5, 2.8]);
      translate([10.2, 41.25, 33.5]) cube([1.8, 5.5, 2.8]);
      translate([10.2, 13.05, 33.5]) cube([1.8, 5.5, 2.8]);
      translate([13.05, 10.2, 33.5]) cube([5.5, 1.8, 2.8]);
      translate([98.25, 10.2, 33.5]) cube([5.5, 1.8, 2.8]);
      translate([77.75, 62.75, 33.5]) cube([19.1, 12.5, 3.2]);
      translate([132.95, 9.75, 33.5]) cube([12.5, 19.1, 3.2]);
    }
  }
  // Opaque group-LED light-baffle chimneys (z=38.05, 0.15 mm below socket bosses)
  difference() {
  union() {
    translate([76.7, 61.7, 32.5]) cube([1, 13.6, 5.55]);
    translate([96.9, 61.7, 32.5]) cube([1, 13.6, 5.55]);
    translate([76.7, 61.7, 32.5]) cube([21.2, 1, 5.55]);
    translate([76.7, 74.3, 32.5]) cube([21.2, 1, 5.55]);
  }
  union() {
    translate([76.5, 65, 32.45]) cube([1.4, 8, 3.45]);
    translate([96.7, 65, 32.45]) cube([1.4, 8, 3.45]);
  }
}
  difference() {
  union() {
    translate([131.9, 8.7, 32.5]) cube([1, 21.2, 5.55]);
    translate([144.5, 8.7, 32.5]) cube([1, 21.2, 5.55]);
    translate([131.9, 8.7, 32.5]) cube([13.6, 1, 5.55]);
    translate([131.9, 28.9, 32.5]) cube([13.6, 1, 5.55]);
  }
  union() {
    translate([135.2, 8.5, 32.45]) cube([8, 1.4, 3.45]);
    translate([135.2, 28.7, 32.45]) cube([8, 1.4, 3.45]);
  }
}
  // 2. Courtyard LED #17 (N9+E9) floor-standing pedestal (locks into plinth floor collar)
  union() {
  translate([70, 44, 3.15]) cube([3.5, 4, 30.85]);
  polyhedron(points=[[70, 44, 26.5], [70, 48, 26.5], [70, 48, 33.9], [70, 44, 33.9], [62.5, 44, 33.9], [62.5, 48, 33.9]], faces=[[3, 2, 1, 0], [4, 3, 0], [2, 5, 1], [1, 5, 4, 0], [4, 5, 2, 3]], convexity=10);
  difference() {
    polyhedron(points=[[59.9, 30.6, 33.9], [73.5, 30.6, 33.9], [73.5, 49.8, 33.9], [59.9, 49.8, 33.9], [59.9, 29.6, 38.05], [73.5, 29.6, 38.05], [73.5, 50.8, 38.05], [59.9, 50.8, 38.05]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
    union() {
      polyhedron(points=[[60.9, 31.6, 35.1], [72.5, 31.6, 35.1], [72.5, 48.8, 35.1], [60.9, 48.8, 35.1], [60.9, 30.6, 38.55], [72.5, 30.6, 38.55], [72.5, 49.8, 38.55], [60.9, 49.8, 38.55]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
      translate([58.4, 37.2, 35.1]) cube([3, 6, 3.4]);
      translate([72, 31.6, 35.1]) cube([3, 6, 3.4]);
    }
  }
  translate([72.5, 38.7, 37.95]) cube([1, 2.6, 1.2]);
  translate([59.9, 31, 37.95]) cube([1, 2.6, 1.2]);
}
  // LED #15 Cradle (A1: P1-P3)
  union() {
  translate([2.3, -16.7, 8.6]) cube([17.4, 12.4, 1.4]);
  translate([2.3, -16.7, 3.2]) cube([1.6, 12.4, 5.5]);
  translate([18.1, -16.7, 3.2]) cube([1.6, 12.4, 5.5]);
  translate([2.3, -16.7, 9.95]) cube([17.4, 1, 0.8]);
  translate([2.3, -5.3, 9.95]) cube([17.4, 1, 0.8]);
}
  // LED #10 Cradle (A2/A5: P4+P5)
  union() {
  translate([90, -17.3, 8.6]) cube([18, 12.6, 1.4]);
  translate([90, -17.3, 3.2]) cube([1.6, 12.6, 5.5]);
  translate([106.4, -17.3, 3.2]) cube([1.6, 12.6, 5.5]);
  translate([90, -17.3, 9.95]) cube([18, 1, 0.8]);
  translate([90, -5.7, 9.95]) cube([18, 1, 0.8]);
}
  // LED #9 Cradle (A3: P7+P8)
  union() {
  translate([112.5, -17.3, 8.6]) cube([18, 12.6, 1.4]);
  translate([112.5, -17.3, 3.2]) cube([1.6, 12.6, 5.5]);
  translate([128.9, -17.3, 3.2]) cube([1.6, 12.6, 5.5]);
  translate([112.5, -17.3, 9.95]) cube([18, 1, 0.8]);
  translate([112.5, -5.7, 9.95]) cube([18, 1, 0.8]);
}
}
