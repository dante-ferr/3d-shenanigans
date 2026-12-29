// System Diorama - 8x Free-Spinning Corner Belt Rollers (5.0 mm OD, 3.70 mm ID)
$fn = 36;

module corner_roller() {
  difference() {
    union() {
      cylinder(h=0.8, r=3.1);
      translate([0, 0, 0.79])
        cylinder(h=0.45, r1=3.1, r2=2.5);
      translate([0, 0, 0.7])
        cylinder(h=6.6, r=2.5);
      translate([0, 0, 6.76])
        cylinder(h=0.45, r1=2.5, r2=3.1);
      translate([0, 0, 7.2])
        cylinder(h=0.8, r=3.1);
    }
    translate([0, 0, -0.5])
      cylinder(h=9, r=1.85);
  }
}

color([0.680, 0.700, 0.730]) union() {
  translate([58.2521, 29.1919, 25.5]) corner_roller();
  translate([63.1919, 24.2521, 25.5]) corner_roller();
  translate([118.8081, 24.2521, 25.5]) corner_roller();
  translate([123.7479, 29.1919, 25.5]) corner_roller();
  translate([123.7479, 48.8081, 25.5]) corner_roller();
  translate([118.8081, 53.7479, 25.5]) corner_roller();
  translate([63.1919, 53.7479, 25.5]) corner_roller();
  translate([58.2521, 48.8081, 25.5]) corner_roller();
}
