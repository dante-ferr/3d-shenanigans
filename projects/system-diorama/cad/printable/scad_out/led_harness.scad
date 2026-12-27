// System Diorama - Drop-In Right-Side-Up LED Wire Harness & Floor-Standing Group-LED Standoffs
// Open-top U-channels hold wires by gravity; perimeter frame rests on 6 plinth ledges (zero glue!).
$fn = 24;

color([0.200, 0.620, 0.660]) union() {
  // 1. Main perimeter open-top wire-routing frame + LED #16 (B1+W2) & LED #21 (S5+RF) shelves
  difference() {
    union() {
      translate([4.6, 4.6, 32.5]) cube([4.4, 70.8, 3]);
      translate([4.6, 4.6, 32.5]) cube([140.8, 4.4, 3]);
      translate([141, 4.6, 32.5]) cube([4.4, 70.8, 3]);
      translate([4.6, 71, 32.5]) cube([47.4, 4.4, 3]);
      translate([77.5, 71, 32.5]) cube([67.9, 4.4, 3]);
      union() {
  translate([77.7, 62.7, 32.5]) cube([17.6, 12.6, 1.2]);
  translate([77.7, 62.7, 33.65]) cube([17.6, 1, 0.8]);
  translate([77.7, 74.3, 33.65]) cube([17.6, 1, 0.8]);
}
      union() {
  translate([132.9, 9.7, 32.5]) cube([12.6, 17.6, 1.2]);
  translate([132.9, 9.7, 33.65]) cube([1, 17.6, 0.8]);
  translate([144.5, 9.7, 33.65]) cube([1, 17.6, 0.8]);
}
      translate([4.6, 26, 35.4]) cube([1, 4, 2.65]);
      translate([54, 4.6, 35.4]) cube([4, 1, 2.65]);
      translate([144.4, 58, 35.4]) cube([1, 4, 2.65]);
      translate([96, 74.4, 35.4]) cube([4, 1, 2.65]);
    }
    union() {
      translate([5.6, 5.6, 33.7]) cube([2.4, 68.8, 2.4]);
      translate([5.6, 5.6, 33.7]) cube([138.8, 2.4, 2.4]);
      translate([142, 5.6, 33.7]) cube([2.4, 68.8, 2.4]);
      translate([5.6, 72, 33.7]) cube([46.4, 2.4, 2.4]);
      translate([77.5, 72, 33.7]) cube([66.9, 2.4, 2.4]);
    }
  }
  // Opaque group-LED light-baffle chimneys (z=38.05, 0.15 mm below socket bosses)
  difference() {
  union() {
    translate([76.7, 61.7, 32.5]) cube([1, 13.6, 5.55]);
    translate([95.3, 61.7, 32.5]) cube([1, 13.6, 5.55]);
    translate([76.7, 61.7, 32.5]) cube([19.6, 1, 5.55]);
    translate([76.7, 74.3, 32.5]) cube([19.6, 1, 5.55]);
  }
  union() {
    translate([76.5, 71.9, 32.45]) cube([1.4, 2.6, 3.65]);
    translate([95.1, 71.9, 32.45]) cube([1.4, 2.6, 3.65]);
  }
}
  difference() {
  union() {
    translate([131.9, 8.7, 32.5]) cube([1, 19.6, 5.55]);
    translate([144.5, 8.7, 32.5]) cube([1, 19.6, 5.55]);
    translate([131.9, 8.7, 32.5]) cube([13.6, 1, 5.55]);
    translate([131.9, 27.3, 32.5]) cube([13.6, 1, 5.55]);
  }
  union() {
    translate([141.9, 8.5, 32.45]) cube([2.6, 1.4, 3.65]);
    translate([141.9, 27.1, 32.45]) cube([2.6, 1.4, 3.65]);
  }
}
  // 2. Courtyard LED #13 (N9+E9) floor-standing pedestal (locks into plinth floor collar)
  union() {
  translate([70, 44, 3.15]) cube([3.5, 4, 30.85]);
  polyhedron(points=[[70, 44, 26.5], [70, 46.5, 26.5], [70, 46.5, 33.9], [70, 44, 33.9], [62.5, 44, 33.9], [62.5, 46.5, 33.9]], faces=[[3, 2, 1, 0], [4, 3, 0], [2, 5, 1], [1, 5, 4, 0], [4, 5, 2, 3]], convexity=10);
  difference() {
    polyhedron(points=[[57.4, 33.9, 33.9], [75, 33.9, 33.9], [75, 46.5, 33.9], [57.4, 46.5, 33.9], [56, 32.5, 38.05], [76.4, 32.5, 38.05], [76.4, 47.9, 38.05], [56, 47.9, 38.05]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
    union() {
      polyhedron(points=[[58.4, 34.9, 35.1], [74, 34.9, 35.1], [74, 45.5, 35.1], [58.4, 45.5, 35.1], [57, 33.5, 38.55], [75.4, 33.5, 38.55], [75.4, 46.9, 38.55], [57, 46.9, 38.55]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
      translate([55.9, 38.9, 35.1]) cube([3, 2.6, 3.4]);
      translate([73.5, 38.9, 35.1]) cube([3, 2.6, 3.4]);
    }
  }
}
  // 3. Apron-West LED #22 (P1+P2+P3) floor-standing cradle
  union() {
  translate([2.3, -16.7, 8.6]) cube([17.4, 12.4, 1.4]);
  translate([2.3, -16.7, 3.2]) cube([1.6, 12.4, 5.5]);
  translate([18.1, -16.7, 3.2]) cube([1.6, 12.4, 5.5]);
  translate([2.3, -16.7, 9.95]) cube([17.4, 1, 0.8]);
  translate([2.3, -5.3, 9.95]) cube([17.4, 1, 0.8]);
}
  // 4. Apron-East LED #23 (P4+P5+P7+P8) floor-standing cradle
  union() {
  translate([100.5, -16.3, 8.6]) cube([18, 12.6, 1.4]);
  translate([100.5, -16.3, 3.2]) cube([1.6, 12.6, 5.5]);
  translate([116.9, -16.3, 3.2]) cube([1.6, 12.6, 5.5]);
  translate([100.5, -16.3, 9.95]) cube([18, 1, 0.8]);
  translate([100.5, -4.7, 9.95]) cube([18, 1, 0.8]);
}
}
