// System Diorama - Drop-In Right-Side-Up LED Wire Harness & Floor-Standing Group-LED Standoffs
// Open-top U-channels hold wires by gravity; perimeter frame rests on 6 plinth ledges (zero glue!).
$fn = 24;

color([0.200, 0.620, 0.660]) union() {
  // 1. Main perimeter open-top wire-routing frame + LED #16 (B1+W2) & LED #21 (S5+RF) shelves
  union() {
    translate([7, 7, 34.6]) cube([4.4, 66, 1.2]);
translate([7, 7, 35.7]) cube([1, 66, 2.1]);
translate([10.4, 7, 35.7]) cube([1, 66, 2.1]);
    translate([7, 7, 34.6]) cube([136, 4.4, 1.2]);
translate([7, 7, 35.7]) cube([136, 1, 2.1]);
translate([7, 10.4, 35.7]) cube([136, 1, 2.1]);
    translate([138.6, 7, 34.6]) cube([4.4, 66, 1.2]);
translate([138.6, 7, 35.7]) cube([1, 66, 2.1]);
translate([142, 7, 35.7]) cube([1, 66, 2.1]);
    translate([7, 68.6, 34.6]) cube([45, 4.4, 1.2]);
translate([7, 68.6, 35.7]) cube([45, 1, 2.1]);
translate([7, 72, 35.7]) cube([45, 1, 2.1]);
    translate([77.5, 68.6, 34.6]) cube([65.5, 4.4, 1.2]);
translate([77.5, 68.6, 35.7]) cube([65.5, 1, 2.1]);
translate([77.5, 72, 35.7]) cube([65.5, 1, 2.1]);
    union() {
  translate([78, 64.4, 34.6]) cube([13, 6.4, 1.2]);
  translate([78, 64.4, 35.75]) cube([13, 1, 0.8]);
  translate([78, 69.8, 35.75]) cube([13, 1, 0.8]);
}
    union() {
  translate([134.8, 11.5, 34.6]) cube([6.4, 14, 1.2]);
  translate([134.8, 11.5, 35.75]) cube([1, 14, 0.8]);
  translate([140.2, 11.5, 35.75]) cube([1, 14, 0.8]);
}
  }
  // 2. Courtyard LED #13 (N9+E9) floor-standing pedestal (locks into plinth floor collar)
  union() {
  translate([70, 44, 3.15]) cube([3.5, 4, 29.35]);
  polyhedron(points=[[70, 44, 24.4], [70, 48, 24.4], [70, 48, 32.4], [70, 44, 32.4], [62, 44, 32.4], [62, 48, 32.4]], faces=[[3, 2, 1, 0], [4, 3, 0], [2, 5, 1], [1, 5, 4, 0], [4, 5, 2, 3]], convexity=10);
  translate([61.8, 42, 32.4]) cube([12, 8, 1.4]);
  translate([61.8, 42, 33.75]) cube([12, 1, 0.8]);
  translate([61.8, 49, 33.75]) cube([12, 1, 0.8]);
}
  // 3. Apron-West LED #22 (P1+P2+P3) floor-standing cradle
  union() {
  translate([5.5, -15.75, 8.6]) cube([12, 10.5, 1.4]);
  translate([5.5, -15.75, 3.2]) cube([1.6, 10.5, 5.5]);
  translate([15.9, -15.75, 3.2]) cube([1.6, 10.5, 5.5]);
  translate([5.5, -15.75, 9.95]) cube([12, 1, 0.8]);
  translate([5.5, -6.25, 9.95]) cube([12, 1, 0.8]);
}
  // 4. Apron-East LED #23 (P4+P5+P7+P8) floor-standing cradle
  union() {
  translate([98.5, -16.9, 8.6]) cube([22, 6.2, 1.4]);
  translate([98.5, -16.9, 3.2]) cube([1.6, 6.2, 5.5]);
  translate([118.9, -16.9, 3.2]) cube([1.6, 6.2, 5.5]);
  translate([98.5, -16.9, 9.95]) cube([22, 1, 0.8]);
  translate([98.5, -11.7, 9.95]) cube([22, 1, 0.8]);
}
}
