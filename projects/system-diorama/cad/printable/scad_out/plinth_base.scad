// System Diorama - Printable Hollow Plinth Base (Bambu Lab A1 mini)
// World coordinates match layout.toml origin (0, 0, 0) at front-left of main plinth.
$fn = 36;

difference() {
  union() {
    // Stage A: Hollow outer shell + front tilted bezel
    difference() {
      union() {
        color([0.130, 0.160, 0.210]) {
translate([0, 0, 0]) cube([150, 80, 39.3]);
}
        color([0.130, 0.160, 0.210]) {
translate([0, -20, 0]) cube([22, 20, 14.8]);
}
        color([0.130, 0.160, 0.210]) {
translate([77, -20, 0]) cube([56.6, 20, 14.8]);
}
        color([0.130, 0.160, 0.210]) {
translate([133.6, -20, 0]) cube([16.4, 20, 39.3]);
}
        color([0.180, 0.220, 0.280]) {
translate([22, -20, 0]) cube([55, 20.5, 3.2795]);
polyhedron(points=[[20, -20, 0], [20, 0, 0], [20, 0, 37.3205], [20, -20, 2.6795], [22, -20, 0], [22, 0, 0], [22, 0, 37.3205], [22, -20, 2.6795]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
polyhedron(points=[[75, -20, 0], [75, 0, 0], [75, 0, 37.3205], [75, -20, 2.6795], [77, -20, 0], [77, 0, 0], [77, 0, 37.3205], [77, -20, 2.6795]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);

    translate([22, -20, 2.6795])
      rotate([-30, 0, 0])
        translate([0, -4.4, 0])
          cube([55, 5.9, 40]);
    
translate([22, -2.5, 35.8205]) cube([55, 4.5, 3.4795]);
}
      }
      color([0.130, 0.160, 0.210]) union() {
        translate([2, 2, 2]) cube([146, 76, 41.3]);
        translate([2, -18, 2]) cube([18, 18.2, 16.8]);
        translate([79, -18, 2]) cube([52.6, 18.2, 16.8]);
        translate([135.6, -18, 2]) cube([12.4, 18.2, 41.3]);
        translate([2, -0.2, 14.8]) cube([19.5, 2, 25.5]);
        translate([77.5, -0.2, 14.8]) cube([56.1, 2, 25.5]);
        translate([24, -1, 8]) cube([51, 5, 26]);
        color([0.180, 0.220, 0.280]) {

    intersection() {
      translate([20, -28, 2]) cube([59, 30, 36]);
      translate([22, -20, 2.6795])
        rotate([-30, 0, 0])
          translate([1.7, -2.6, 2.2])
            cube([51.6, 24.0, 35.6]);
    }
    

    translate([22, -20, 2.6795])
      rotate([-30, 0, 0]) {
        translate([6.8, -5.4, 4.4])
          cube([41.4, 8.4, 31.2]);
        translate([0, -3.95, 0])
          rotate([90, 0, 0])
            linear_extrude(height=0.60)
              union() { union() {
  hull() { translate([2, 2]) circle(r=0.35, $fn=12); translate([10, 2]) circle(r=0.35, $fn=12); }
  hull() { translate([10, 2]) circle(r=0.35, $fn=12); translate([12, 3.2]) circle(r=0.35, $fn=12); }
  translate([2, 2]) circle(r=0.85, $fn=16);
  translate([12, 3.2]) circle(r=0.85, $fn=16);
}
union() {
  hull() { translate([53, 2]) circle(r=0.35, $fn=12); translate([45, 2]) circle(r=0.35, $fn=12); }
  hull() { translate([45, 2]) circle(r=0.35, $fn=12); translate([43, 3.2]) circle(r=0.35, $fn=12); }
  translate([53, 2]) circle(r=0.85, $fn=16);
  translate([43, 3.2]) circle(r=0.85, $fn=16);
}
union() {
  hull() { translate([2, 38]) circle(r=0.35, $fn=12); translate([11, 38]) circle(r=0.35, $fn=12); }
  hull() { translate([11, 38]) circle(r=0.35, $fn=12); translate([13, 36.8]) circle(r=0.35, $fn=12); }
  translate([2, 38]) circle(r=0.85, $fn=16);
  translate([13, 36.8]) circle(r=0.85, $fn=16);
}
union() {
  hull() { translate([53, 38]) circle(r=0.35, $fn=12); translate([44, 38]) circle(r=0.35, $fn=12); }
  hull() { translate([44, 38]) circle(r=0.35, $fn=12); translate([42, 36.8]) circle(r=0.35, $fn=12); }
  translate([53, 38]) circle(r=0.85, $fn=16);
  translate([42, 36.8]) circle(r=0.85, $fn=16);
}
union() {
  hull() { translate([2.6, 8]) circle(r=0.35, $fn=12); translate([2.6, 17]) circle(r=0.35, $fn=12); }
  hull() { translate([2.6, 17]) circle(r=0.35, $fn=12); translate([4.2, 18.6]) circle(r=0.35, $fn=12); }
  hull() { translate([4.2, 18.6]) circle(r=0.35, $fn=12); translate([4.2, 26]) circle(r=0.35, $fn=12); }
  translate([2.6, 8]) circle(r=0.85, $fn=16);
  translate([4.2, 26]) circle(r=0.85, $fn=16);
}
union() {
  hull() { translate([52.4, 8]) circle(r=0.35, $fn=12); translate([52.4, 17]) circle(r=0.35, $fn=12); }
  hull() { translate([52.4, 17]) circle(r=0.35, $fn=12); translate([50.8, 18.6]) circle(r=0.35, $fn=12); }
  hull() { translate([50.8, 18.6]) circle(r=0.35, $fn=12); translate([50.8, 26]) circle(r=0.35, $fn=12); }
  translate([52.4, 8]) circle(r=0.85, $fn=16);
  translate([50.8, 26]) circle(r=0.85, $fn=16);
} }
      }
    
}
      }
    }
    // Stage B: Internal cradles, roller pins, USB alcove, Hall bracket
    color([0.130, 0.160, 0.210]) union() {
      translate([2, 1.8, 14.3]) cube([19.5, 2, 25]);
      translate([77.5, 1.8, 14.3]) cube([56.1, 2, 25]);
      polyhedron(points=[[8, 69, 0], [8, 80, 0], [8, 80, 33], [8, 69, 24], [30, 69, 0], [30, 80, 0], [30, 80, 33], [30, 69, 24]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
      translate([10.5, 15, 1.9]) cube([3, 53, 6.2]);
      translate([24.5, 15, 1.9]) cube([3, 53, 6.2]);
      translate([3.2, 18, 1.9]) cube([1.5, 14, 9.5]);
      translate([3.2, 50, 1.9]) cube([1.5, 14, 9.5]);
      translate([9, 12.1, 1.9]) cube([20, 1.6, 9.5]);
      translate([33.3, 18, 1.9]) cube([2.4, 14, 9.5]);
      translate([33.3, 41, 1.9]) cube([2.4, 28, 8.5]);
      translate([4.6, 24.5, 7.5]) cube([0.35, 1.4, 4]);
      translate([33.05, 24.5, 7.5]) cube([0.35, 1.4, 4]);
      translate([4.6, 56.5, 7.5]) cube([0.35, 1.4, 4]);
      translate([33.05, 56.5, 7.5]) cube([0.35, 1.4, 4]);
      translate([36.5, 38.5, 1.9]) cube([3.5, 3.5, 1.6]);
      translate([36.5, 68.6, 1.9]) cube([3.5, 3.5, 1.6]);
      translate([64, 38.5, 1.9]) cube([3.5, 3.5, 1.6]);
      translate([64, 68.6, 1.9]) cube([3.5, 3.5, 1.6]);
      translate([40, 36.2, 1.9]) cube([24, 1.5, 6]);
      translate([40, 72.9, 1.9]) cube([24, 1.5, 6]);
      translate([68.3, 40, 1.9]) cube([1.5, 7, 6]);
      translate([68.3, 63.6, 1.9]) cube([1.5, 7, 6]);
      translate([45, 37.6, 3.2]) cube([1.4, 0.35, 4.4]);
      translate([45, 72.65, 3.2]) cube([1.4, 0.35, 4.4]);
      translate([57.6, 37.6, 3.2]) cube([1.4, 0.35, 4.4]);
      translate([57.6, 72.65, 3.2]) cube([1.4, 0.35, 4.4]);
      translate([91, 50.8159, 1.9]) cylinder(h=2.1, r=15.8, $fn=48);
      
    difference() {
      translate([91, 50.8159, 3.9]) cylinder(h=10.1, r=16, $fn=48);
      translate([91, 50.8159, 3.8]) cylinder(h=10.5, r=14.3, $fn=48);
      translate([93, 42.3159, 3.8]) cube([20, 17, 11]);
    }
    
      translate([91, 33.3159, 1.9]) cylinder(h=20.1, r=3.4, $fn=24);
      translate([91, 68.3159, 1.9]) cylinder(h=20.1, r=3.4, $fn=24);
      translate([110.3, 10, 1.9]) cube([1.4, 12, 5]);
      translate([110.3, 39, 1.9]) cube([1.4, 12, 5]);
      translate([115, 6.3, 1.9]) cube([28.5, 1.4, 5]);
      translate([115, 53.3, 1.9]) cube([28.5, 1.4, 5]);
      translate([58.2521, 29.1919, 1.9]) cylinder(h=22.6, r=3, $fn=24);
      translate([58.2521, 29.1919, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
      translate([58.2521, 29.1919, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
      translate([58.2521, 29.1919, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
      translate([63.1919, 24.2521, 1.9]) cylinder(h=22.6, r=3, $fn=24);
      translate([63.1919, 24.2521, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
      translate([63.1919, 24.2521, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
      translate([63.1919, 24.2521, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
      union() {
  translate([106.5, 27, 1.9]) cylinder(h=22.6, r=2.8, $fn=24);
  hull() {
  translate([106.5, 27, 12.5]) cylinder(h=12, r=2.6, $fn=20);
  translate([118.8081, 24.2521, 22.3]) cylinder(h=2.2, r=2.5, $fn=20);
}
  translate([118.8081, 24.2521, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
  translate([118.8081, 24.2521, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
  translate([118.8081, 24.2521, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
  hull() {
  translate([106.5, 27, 12.85]) cylinder(h=11.65, r=2.6, $fn=20);
  translate([123.7479, 29.1919, 22.3]) cylinder(h=2.2, r=2.5, $fn=20);
}
  translate([123.7479, 29.1919, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
  translate([123.7479, 29.1919, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
  translate([123.7479, 29.1919, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
}
      union() {
  translate([121, 58.2, 1.9]) cylinder(h=22.6, r=2.8, $fn=24);
  hull() {
  translate([121, 58.2, 13.2144]) cylinder(h=11.2856, r=2.6, $fn=20);
  translate([123.7479, 48.8081, 22.3]) cylinder(h=2.2, r=2.5, $fn=20);
}
  translate([123.7479, 48.8081, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
  translate([123.7479, 48.8081, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
  translate([123.7479, 48.8081, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
  hull() {
  translate([121, 58.2, 18.3876]) cylinder(h=6.1124, r=2.6, $fn=20);
  translate([118.8081, 53.7479, 22.3]) cylinder(h=2.2, r=2.5, $fn=20);
}
  translate([118.8081, 53.7479, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
  translate([118.8081, 53.7479, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
  translate([118.8081, 53.7479, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
}
      union() {
  translate([72, 51.5, 1.9]) cylinder(h=22.6, r=2.8, $fn=24);
  hull() {
  translate([72, 51.5, 15]) cylinder(h=9.5, r=2.6, $fn=20);
  translate([63.1919, 53.7479, 22.3]) cylinder(h=2.2, r=2.5, $fn=20);
}
  translate([63.1919, 53.7479, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
  translate([63.1919, 53.7479, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
  translate([63.1919, 53.7479, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
  hull() {
  translate([72, 51.5, 15.35]) cylinder(h=9.15, r=2.6, $fn=20);
  translate([58.2521, 48.8081, 22.3]) cylinder(h=2.2, r=2.5, $fn=20);
}
  translate([58.2521, 48.8081, 24.4]) cylinder(h=0.9, r=2.25, $fn=24);
  translate([58.2521, 48.8081, 25.2]) cylinder(h=9.3, r=1.5, $fn=28);
  translate([58.2521, 48.8081, 34.49]) cylinder(h=0.5, r1=1.5, r2=1.15, $fn=28);
}
      polyhedron(points=[[53.7, 61, 31.9], [53.7, 78.2, 16.9], [53.7, 78.2, 33.7], [53.7, 61, 33.7], [76.3, 61, 31.9], [76.3, 78.2, 16.9], [76.3, 78.2, 33.7], [76.3, 61, 33.7]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
      translate([53.7, 61, 33.6]) cube([1.5, 14.5, 3]);
      translate([74.8, 61, 33.6]) cube([1.5, 14.5, 3]);
      translate([53.7, 58.6, 31.9]) cube([6.5, 1.6, 4.7]);
      translate([68, 58.6, 31.9]) cube([6.5, 1.6, 4.7]);
      polyhedron(points=[[1.85, 20, 37.45], [2, 20, 37.45], [2.45, 20, 37.85], [2, 20, 38.25], [1.85, 20, 38.25], [1.85, 26, 37.45], [2, 26, 37.45], [2.45, 26, 37.85], [2, 26, 38.25], [1.85, 26, 38.25]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
      polyhedron(points=[[1.85, 54, 37.45], [2, 54, 37.45], [2.45, 54, 37.85], [2, 54, 38.25], [1.85, 54, 38.25], [1.85, 60, 37.45], [2, 60, 37.45], [2.45, 60, 37.85], [2, 60, 38.25], [1.85, 60, 38.25]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
      polyhedron(points=[[148.15, 20, 37.45], [148, 20, 37.45], [147.55, 20, 37.85], [148, 20, 38.25], [148.15, 20, 38.25], [148.15, 26, 37.45], [148, 26, 37.45], [147.55, 26, 37.85], [148, 26, 38.25], [148.15, 26, 38.25]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
      polyhedron(points=[[148.15, 54, 37.45], [148, 54, 37.45], [147.55, 54, 37.85], [148, 54, 38.25], [148.15, 54, 38.25], [148.15, 60, 37.45], [148, 60, 37.45], [147.55, 60, 37.85], [148, 60, 38.25], [148.15, 60, 38.25]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
      polyhedron(points=[[100, 78.15, 37.45], [100, 78, 37.45], [100, 77.55, 37.85], [100, 78, 38.25], [100, 78.15, 38.25], [106, 78.15, 37.45], [106, 78, 37.45], [106, 77.55, 37.85], [106, 78, 38.25], [106, 78.15, 38.25]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
      polyhedron(points=[[92, 3.65, 37.45], [92, 3.8, 37.45], [92, 4.25, 37.85], [92, 3.8, 38.25], [92, 3.65, 38.25], [98, 3.65, 37.45], [98, 3.8, 37.45], [98, 4.25, 37.85], [98, 3.8, 38.25], [98, 3.65, 38.25]], faces=[[1, 2, 3, 4, 0], [9, 8, 7, 6, 5], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 3, 2], [8, 9, 4, 3], [9, 5, 0, 4]], convexity=10);
      polyhedron(points=[[1.8, 14, 28.2], [2, 14, 28.2], [6.8, 14, 33], [6.8, 14, 34.4], [1.8, 14, 34.4], [1.8, 22, 28.2], [2, 22, 28.2], [6.8, 22, 33], [6.8, 22, 34.4], [1.8, 22, 34.4]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
      polyhedron(points=[[1.8, 54, 28.2], [2, 54, 28.2], [6.8, 54, 33], [6.8, 54, 34.4], [1.8, 54, 34.4], [1.8, 62, 28.2], [2, 62, 28.2], [6.8, 62, 33], [6.8, 62, 34.4], [1.8, 62, 34.4]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
      polyhedron(points=[[148.2, 14, 28.2], [148, 14, 28.2], [143.2, 14, 33], [143.2, 14, 34.4], [148.2, 14, 34.4], [148.2, 22, 28.2], [148, 22, 28.2], [143.2, 22, 33], [143.2, 22, 34.4], [148.2, 22, 34.4]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
      polyhedron(points=[[148.2, 54, 28.2], [148, 54, 28.2], [143.2, 54, 33], [143.2, 54, 34.4], [148.2, 54, 34.4], [148.2, 62, 28.2], [148, 62, 28.2], [143.2, 62, 33], [143.2, 62, 34.4], [148.2, 62, 34.4]], faces=[[0, 1, 2, 3, 4], [5, 9, 8, 7, 6], [0, 5, 6, 1], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], convexity=10);
      polyhedron(points=[[20, 78.2, 28.2], [20, 78, 28.2], [20, 73.2, 33], [20, 73.2, 34.4], [20, 78.2, 34.4], [28, 78.2, 28.2], [28, 78, 28.2], [28, 73.2, 33], [28, 73.2, 34.4], [28, 78.2, 34.4]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
      polyhedron(points=[[104, 78.2, 28.2], [104, 78, 28.2], [104, 73.2, 33], [104, 73.2, 34.4], [104, 78.2, 34.4], [112, 78.2, 28.2], [112, 78, 28.2], [112, 73.2, 33], [112, 73.2, 34.4], [112, 78.2, 34.4]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
      difference() { translate([68.6, 42.6, 1.9]) cube([6.3, 6.8, 2.2]); translate([69.8, 43.8, 1.7]) cube([3.9, 4.4, 2.6]); }
      polyhedron(points=[[8, 1.95, 24.55], [8, 1.8, 24.55], [8, 1.35, 25], [8, 1.8, 25.45], [8, 1.95, 25.45], [14, 1.95, 24.55], [14, 1.8, 24.55], [14, 1.35, 25], [14, 1.8, 25.45], [14, 1.95, 25.45]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
      polyhedron(points=[[102, 1.95, 24.55], [102, 1.8, 24.55], [102, 1.35, 25], [102, 1.8, 25.45], [102, 1.95, 25.45], [108, 1.95, 24.55], [108, 1.8, 24.55], [108, 1.35, 25], [108, 1.8, 25.45], [108, 1.95, 25.45]], faces=[[0, 4, 3, 2, 1], [5, 6, 7, 8, 9], [0, 1, 6, 5], [1, 2, 7, 6], [2, 3, 8, 7], [3, 4, 9, 8], [4, 0, 5, 9]], convexity=10);
    }
  }
  // Stage C: Post-cuts (USB bay, wire tunnels, pilot holes, outer PCB traces)
  color([0.130, 0.160, 0.210]) union() {
    polyhedron(points=[[7, -3, 2], [15, -3, 2], [15, -3, 7.5], [11, -3, 11.5], [7, -3, 7.5], [7, 4.5, 2], [15, 4.5, 2], [15, 4.5, 7.5], [11, 4.5, 11.5], [7, 4.5, 7.5]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
    polyhedron(points=[[96, -3, 2], [106, -3, 2], [106, -3, 7.5], [101, -3, 12.5], [96, -3, 7.5], [96, 4.5, 2], [106, 4.5, 2], [106, 4.5, 7.5], [101, 4.5, 12.5], [96, 4.5, 7.5]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
    polyhedron(points=[[137, -3, 2], [146, -3, 2], [146, -3, 10], [141.5, -3, 14.5], [137, -3, 10], [137, 4.5, 2], [146, 4.5, 2], [146, 4.5, 10], [141.5, 4.5, 14.5], [137, 4.5, 10]], faces=[[4, 3, 2, 1, 0], [6, 7, 8, 9, 5], [1, 6, 5, 0], [2, 7, 6, 1], [3, 8, 7, 2], [4, 9, 8, 3], [0, 5, 9, 4]], convexity=10);
    translate([132.1, -13, 2]) cube([5, 8, 8]);
    polyhedron(points=[[10, 71, 2], [10, 82, 2], [10, 82, 33], [10, 71, 22], [28, 71, 2], [28, 82, 2], [28, 82, 33], [28, 71, 22]], faces=[[1, 2, 3, 0], [7, 6, 5, 4], [4, 5, 1, 0], [5, 6, 2, 1], [6, 7, 3, 2], [7, 4, 0, 3]], convexity=10);
    translate([12.5, 68.5, 8]) cube([13, 3.5, 8]);
    translate([15.5, 71, -0.5]) cube([7, 11, 9]);
    translate([91, 33.3159, 12]) cylinder(h=12.5, r=1.45, $fn=20);
    translate([91, 68.3159, 12]) cylinder(h=12.5, r=1.45, $fn=20);
    translate([60, 72, 28.7]) cube([10, 4.5, 6]);
    translate([-0.05, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.50) union() {
union() {
  hull() { translate([5.5, 6.2]) circle(r=0.36, $fn=12); translate([22.4, 6.2]) circle(r=0.36, $fn=12); }
  hull() { translate([22.4, 6.2]) circle(r=0.36, $fn=12); translate([26.9, 10.7]) circle(r=0.36, $fn=12); }
  hull() { translate([26.9, 10.7]) circle(r=0.36, $fn=12); translate([44.8, 10.7]) circle(r=0.36, $fn=12); }
  translate([5.5, 6.2]) circle(r=0.92, $fn=16);
  translate([44.8, 10.7]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([5.5, 8.6]) circle(r=0.36, $fn=12); translate([20.8, 8.6]) circle(r=0.36, $fn=12); }
  hull() { translate([20.8, 8.6]) circle(r=0.36, $fn=12); translate([25.3, 13.1]) circle(r=0.36, $fn=12); }
  hull() { translate([25.3, 13.1]) circle(r=0.36, $fn=12); translate([43.2, 13.1]) circle(r=0.36, $fn=12); }
  translate([5.5, 8.6]) circle(r=0.92, $fn=16);
  translate([43.2, 13.1]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([49.6, 11.8]) circle(r=0.36, $fn=12); translate([60.8, 11.8]) circle(r=0.36, $fn=12); }
  hull() { translate([60.8, 11.8]) circle(r=0.36, $fn=12); translate([64.8, 7.8]) circle(r=0.36, $fn=12); }
  hull() { translate([64.8, 7.8]) circle(r=0.36, $fn=12); translate([74.5, 7.8]) circle(r=0.36, $fn=12); }
  translate([49.6, 11.8]) circle(r=0.92, $fn=16);
  translate([74.5, 7.8]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([51.2, 14.2]) circle(r=0.36, $fn=12); translate([62.4, 14.2]) circle(r=0.36, $fn=12); }
  hull() { translate([62.4, 14.2]) circle(r=0.36, $fn=12); translate([66.4, 10.2]) circle(r=0.36, $fn=12); }
  hull() { translate([66.4, 10.2]) circle(r=0.36, $fn=12); translate([74.5, 10.2]) circle(r=0.36, $fn=12); }
  translate([51.2, 14.2]) circle(r=0.92, $fn=16);
  translate([74.5, 10.2]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([8.5, 31.8]) circle(r=0.36, $fn=12); translate([19.2, 31.8]) circle(r=0.36, $fn=12); }
  hull() { translate([19.2, 31.8]) circle(r=0.36, $fn=12); translate([22.7, 28.3]) circle(r=0.36, $fn=12); }
  hull() { translate([22.7, 28.3]) circle(r=0.36, $fn=12); translate([35.2, 28.3]) circle(r=0.36, $fn=12); }
  translate([8.5, 31.8]) circle(r=0.92, $fn=16);
  translate([35.2, 28.3]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([11.5, 29.1]) circle(r=0.36, $fn=12); translate([17.6, 29.1]) circle(r=0.36, $fn=12); }
  hull() { translate([17.6, 29.1]) circle(r=0.36, $fn=12); translate([21.1, 25.6]) circle(r=0.36, $fn=12); }
  hull() { translate([21.1, 25.6]) circle(r=0.36, $fn=12); translate([33.6, 25.6]) circle(r=0.36, $fn=12); }
  translate([11.5, 29.1]) circle(r=0.92, $fn=16);
  translate([33.6, 25.6]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([41.6, 31.1]) circle(r=0.36, $fn=12); translate([57.6, 31.1]) circle(r=0.36, $fn=12); }
  hull() { translate([57.6, 31.1]) circle(r=0.36, $fn=12); translate([61.6, 27.1]) circle(r=0.36, $fn=12); }
  hull() { translate([61.6, 27.1]) circle(r=0.36, $fn=12); translate([72.5, 27.1]) circle(r=0.36, $fn=12); }
  translate([41.6, 31.1]) circle(r=0.92, $fn=16);
  translate([72.5, 27.1]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([44, 28.5]) circle(r=0.36, $fn=12); translate([56, 28.5]) circle(r=0.36, $fn=12); }
  hull() { translate([56, 28.5]) circle(r=0.36, $fn=12); translate([60, 24.5]) circle(r=0.36, $fn=12); }
  hull() { translate([60, 24.5]) circle(r=0.36, $fn=12); translate([72.5, 24.5]) circle(r=0.36, $fn=12); }
  translate([44, 28.5]) circle(r=0.92, $fn=16);
  translate([72.5, 24.5]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([32, 6.2]) circle(r=0.36, $fn=12); translate([35.5, 9.7]) circle(r=0.36, $fn=12); }
  hull() { translate([35.5, 9.7]) circle(r=0.36, $fn=12); translate([35.5, 18]) circle(r=0.36, $fn=12); }
  hull() { translate([35.5, 18]) circle(r=0.36, $fn=12); translate([38.5, 21]) circle(r=0.36, $fn=12); }
  translate([32, 6.2]) circle(r=0.92, $fn=16);
  translate([38.5, 21]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([47.2, 11.8]) circle(r=0.36, $fn=12); translate([47.2, 20.5]) circle(r=0.36, $fn=12); }
  hull() { translate([47.2, 20.5]) circle(r=0.36, $fn=12); translate([44.4, 23.3]) circle(r=0.36, $fn=12); }
  translate([47.2, 11.8]) circle(r=0.92, $fn=16);
  translate([44.4, 23.3]) circle(r=0.92, $fn=16);
}
}
    translate([149.55, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=0.50) union() {
union() {
  hull() { translate([5.5, 6.2]) circle(r=0.36, $fn=12); translate([22.4, 6.2]) circle(r=0.36, $fn=12); }
  hull() { translate([22.4, 6.2]) circle(r=0.36, $fn=12); translate([26.9, 10.7]) circle(r=0.36, $fn=12); }
  hull() { translate([26.9, 10.7]) circle(r=0.36, $fn=12); translate([44.8, 10.7]) circle(r=0.36, $fn=12); }
  translate([5.5, 6.2]) circle(r=0.92, $fn=16);
  translate([44.8, 10.7]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([5.5, 8.6]) circle(r=0.36, $fn=12); translate([20.8, 8.6]) circle(r=0.36, $fn=12); }
  hull() { translate([20.8, 8.6]) circle(r=0.36, $fn=12); translate([25.3, 13.1]) circle(r=0.36, $fn=12); }
  hull() { translate([25.3, 13.1]) circle(r=0.36, $fn=12); translate([43.2, 13.1]) circle(r=0.36, $fn=12); }
  translate([5.5, 8.6]) circle(r=0.92, $fn=16);
  translate([43.2, 13.1]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([49.6, 11.8]) circle(r=0.36, $fn=12); translate([60.8, 11.8]) circle(r=0.36, $fn=12); }
  hull() { translate([60.8, 11.8]) circle(r=0.36, $fn=12); translate([64.8, 7.8]) circle(r=0.36, $fn=12); }
  hull() { translate([64.8, 7.8]) circle(r=0.36, $fn=12); translate([74.5, 7.8]) circle(r=0.36, $fn=12); }
  translate([49.6, 11.8]) circle(r=0.92, $fn=16);
  translate([74.5, 7.8]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([51.2, 14.2]) circle(r=0.36, $fn=12); translate([62.4, 14.2]) circle(r=0.36, $fn=12); }
  hull() { translate([62.4, 14.2]) circle(r=0.36, $fn=12); translate([66.4, 10.2]) circle(r=0.36, $fn=12); }
  hull() { translate([66.4, 10.2]) circle(r=0.36, $fn=12); translate([74.5, 10.2]) circle(r=0.36, $fn=12); }
  translate([51.2, 14.2]) circle(r=0.92, $fn=16);
  translate([74.5, 10.2]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([8.5, 31.8]) circle(r=0.36, $fn=12); translate([19.2, 31.8]) circle(r=0.36, $fn=12); }
  hull() { translate([19.2, 31.8]) circle(r=0.36, $fn=12); translate([22.7, 28.3]) circle(r=0.36, $fn=12); }
  hull() { translate([22.7, 28.3]) circle(r=0.36, $fn=12); translate([35.2, 28.3]) circle(r=0.36, $fn=12); }
  translate([8.5, 31.8]) circle(r=0.92, $fn=16);
  translate([35.2, 28.3]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([11.5, 29.1]) circle(r=0.36, $fn=12); translate([17.6, 29.1]) circle(r=0.36, $fn=12); }
  hull() { translate([17.6, 29.1]) circle(r=0.36, $fn=12); translate([21.1, 25.6]) circle(r=0.36, $fn=12); }
  hull() { translate([21.1, 25.6]) circle(r=0.36, $fn=12); translate([33.6, 25.6]) circle(r=0.36, $fn=12); }
  translate([11.5, 29.1]) circle(r=0.92, $fn=16);
  translate([33.6, 25.6]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([41.6, 31.1]) circle(r=0.36, $fn=12); translate([57.6, 31.1]) circle(r=0.36, $fn=12); }
  hull() { translate([57.6, 31.1]) circle(r=0.36, $fn=12); translate([61.6, 27.1]) circle(r=0.36, $fn=12); }
  hull() { translate([61.6, 27.1]) circle(r=0.36, $fn=12); translate([72.5, 27.1]) circle(r=0.36, $fn=12); }
  translate([41.6, 31.1]) circle(r=0.92, $fn=16);
  translate([72.5, 27.1]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([44, 28.5]) circle(r=0.36, $fn=12); translate([56, 28.5]) circle(r=0.36, $fn=12); }
  hull() { translate([56, 28.5]) circle(r=0.36, $fn=12); translate([60, 24.5]) circle(r=0.36, $fn=12); }
  hull() { translate([60, 24.5]) circle(r=0.36, $fn=12); translate([72.5, 24.5]) circle(r=0.36, $fn=12); }
  translate([44, 28.5]) circle(r=0.92, $fn=16);
  translate([72.5, 24.5]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([32, 6.2]) circle(r=0.36, $fn=12); translate([35.5, 9.7]) circle(r=0.36, $fn=12); }
  hull() { translate([35.5, 9.7]) circle(r=0.36, $fn=12); translate([35.5, 18]) circle(r=0.36, $fn=12); }
  hull() { translate([35.5, 18]) circle(r=0.36, $fn=12); translate([38.5, 21]) circle(r=0.36, $fn=12); }
  translate([32, 6.2]) circle(r=0.92, $fn=16);
  translate([38.5, 21]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([47.2, 11.8]) circle(r=0.36, $fn=12); translate([47.2, 20.5]) circle(r=0.36, $fn=12); }
  hull() { translate([47.2, 20.5]) circle(r=0.36, $fn=12); translate([44.4, 23.3]) circle(r=0.36, $fn=12); }
  translate([47.2, 11.8]) circle(r=0.92, $fn=16);
  translate([44.4, 23.3]) circle(r=0.92, $fn=16);
}
}
    translate([35.0, 80.05, 0]) rotate([90, 0, 0]) linear_extrude(height=0.50) union() {
union() {
  hull() { translate([5.5, 6.2]) circle(r=0.36, $fn=12); translate([30.8, 6.2]) circle(r=0.36, $fn=12); }
  hull() { translate([30.8, 6.2]) circle(r=0.36, $fn=12); translate([35.3, 10.7]) circle(r=0.36, $fn=12); }
  hull() { translate([35.3, 10.7]) circle(r=0.36, $fn=12); translate([61.6, 10.7]) circle(r=0.36, $fn=12); }
  translate([5.5, 6.2]) circle(r=0.92, $fn=16);
  translate([61.6, 10.7]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([5.5, 8.6]) circle(r=0.36, $fn=12); translate([28.6, 8.6]) circle(r=0.36, $fn=12); }
  hull() { translate([28.6, 8.6]) circle(r=0.36, $fn=12); translate([33.1, 13.1]) circle(r=0.36, $fn=12); }
  hull() { translate([33.1, 13.1]) circle(r=0.36, $fn=12); translate([59.4, 13.1]) circle(r=0.36, $fn=12); }
  translate([5.5, 8.6]) circle(r=0.92, $fn=16);
  translate([59.4, 13.1]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([68.2, 11.8]) circle(r=0.36, $fn=12); translate([83.6, 11.8]) circle(r=0.36, $fn=12); }
  hull() { translate([83.6, 11.8]) circle(r=0.36, $fn=12); translate([87.6, 7.8]) circle(r=0.36, $fn=12); }
  hull() { translate([87.6, 7.8]) circle(r=0.36, $fn=12); translate([104.5, 7.8]) circle(r=0.36, $fn=12); }
  translate([68.2, 11.8]) circle(r=0.92, $fn=16);
  translate([104.5, 7.8]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([70.4, 14.2]) circle(r=0.36, $fn=12); translate([85.8, 14.2]) circle(r=0.36, $fn=12); }
  hull() { translate([85.8, 14.2]) circle(r=0.36, $fn=12); translate([89.8, 10.2]) circle(r=0.36, $fn=12); }
  hull() { translate([89.8, 10.2]) circle(r=0.36, $fn=12); translate([104.5, 10.2]) circle(r=0.36, $fn=12); }
  translate([70.4, 14.2]) circle(r=0.92, $fn=16);
  translate([104.5, 10.2]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([8.5, 31.8]) circle(r=0.36, $fn=12); translate([26.4, 31.8]) circle(r=0.36, $fn=12); }
  hull() { translate([26.4, 31.8]) circle(r=0.36, $fn=12); translate([29.9, 28.3]) circle(r=0.36, $fn=12); }
  hull() { translate([29.9, 28.3]) circle(r=0.36, $fn=12); translate([48.4, 28.3]) circle(r=0.36, $fn=12); }
  translate([8.5, 31.8]) circle(r=0.92, $fn=16);
  translate([48.4, 28.3]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([11.5, 29.1]) circle(r=0.36, $fn=12); translate([24.2, 29.1]) circle(r=0.36, $fn=12); }
  hull() { translate([24.2, 29.1]) circle(r=0.36, $fn=12); translate([27.7, 25.6]) circle(r=0.36, $fn=12); }
  hull() { translate([27.7, 25.6]) circle(r=0.36, $fn=12); translate([46.2, 25.6]) circle(r=0.36, $fn=12); }
  translate([11.5, 29.1]) circle(r=0.92, $fn=16);
  translate([46.2, 25.6]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([57.2, 31.1]) circle(r=0.36, $fn=12); translate([79.2, 31.1]) circle(r=0.36, $fn=12); }
  hull() { translate([79.2, 31.1]) circle(r=0.36, $fn=12); translate([83.2, 27.1]) circle(r=0.36, $fn=12); }
  hull() { translate([83.2, 27.1]) circle(r=0.36, $fn=12); translate([102.5, 27.1]) circle(r=0.36, $fn=12); }
  translate([57.2, 31.1]) circle(r=0.92, $fn=16);
  translate([102.5, 27.1]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([60.5, 28.5]) circle(r=0.36, $fn=12); translate([77, 28.5]) circle(r=0.36, $fn=12); }
  hull() { translate([77, 28.5]) circle(r=0.36, $fn=12); translate([81, 24.5]) circle(r=0.36, $fn=12); }
  hull() { translate([81, 24.5]) circle(r=0.36, $fn=12); translate([102.5, 24.5]) circle(r=0.36, $fn=12); }
  translate([60.5, 28.5]) circle(r=0.92, $fn=16);
  translate([102.5, 24.5]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([44, 6.2]) circle(r=0.36, $fn=12); translate([47.5, 9.7]) circle(r=0.36, $fn=12); }
  hull() { translate([47.5, 9.7]) circle(r=0.36, $fn=12); translate([47.5, 18]) circle(r=0.36, $fn=12); }
  hull() { translate([47.5, 18]) circle(r=0.36, $fn=12); translate([50.5, 21]) circle(r=0.36, $fn=12); }
  translate([44, 6.2]) circle(r=0.92, $fn=16);
  translate([50.5, 21]) circle(r=0.92, $fn=16);
}
union() {
  hull() { translate([64.9, 11.8]) circle(r=0.36, $fn=12); translate([64.9, 20.5]) circle(r=0.36, $fn=12); }
  hull() { translate([64.9, 20.5]) circle(r=0.36, $fn=12); translate([62.1, 23.3]) circle(r=0.36, $fn=12); }
  translate([64.9, 11.8]) circle(r=0.92, $fn=16);
  translate([62.1, 23.3]) circle(r=0.92, $fn=16);
}
}
    translate([0, -19.55, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) union() {
union() {
  hull() { translate([4.8, 5.5]) circle(r=0.36, $fn=12); translate([8.12, 5.5]) circle(r=0.36, $fn=12); }
  hull() { translate([8.12, 5.5]) circle(r=0.36, $fn=12); translate([10.72, 8.1]) circle(r=0.36, $fn=12); }
  hull() { translate([10.72, 8.1]) circle(r=0.36, $fn=12); translate([17.2, 8.1]) circle(r=0.36, $fn=12); }
  translate([4.8, 5.5]) circle(r=0.9, $fn=16);
  translate([17.2, 8.1]) circle(r=0.9, $fn=16);
}
}
    translate([0, -19.55, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) union() {
union() {
  hull() { translate([82.8, 5.5]) circle(r=0.36, $fn=12); translate([97.34, 5.5]) circle(r=0.36, $fn=12); }
  hull() { translate([97.34, 5.5]) circle(r=0.36, $fn=12); translate([99.94, 8.1]) circle(r=0.36, $fn=12); }
  hull() { translate([99.94, 8.1]) circle(r=0.36, $fn=12); translate([128.2, 8.1]) circle(r=0.36, $fn=12); }
  translate([82.8, 5.5]) circle(r=0.9, $fn=16);
  translate([128.2, 8.1]) circle(r=0.9, $fn=16);
}
union() {
  hull() { translate([86.5, 8.3]) circle(r=0.36, $fn=12); translate([94.28, 8.3]) circle(r=0.36, $fn=12); }
  hull() { translate([94.28, 8.3]) circle(r=0.36, $fn=12); translate([96.68, 10.7]) circle(r=0.36, $fn=12); }
  hull() { translate([96.68, 10.7]) circle(r=0.36, $fn=12); translate([114.68, 10.7]) circle(r=0.36, $fn=12); }
  hull() { translate([114.68, 10.7]) circle(r=0.36, $fn=12); translate([117.08, 8.3]) circle(r=0.36, $fn=12); }
  translate([86.5, 8.3]) circle(r=0.9, $fn=16);
  translate([117.08, 8.3]) circle(r=0.9, $fn=16);
}
}
    translate([0, -19.55, 0]) rotate([90, 0, 0]) linear_extrude(height=0.55) union() {
union() {
  hull() { translate([138.3, 18]) circle(r=0.36, $fn=12); translate([139.75, 18]) circle(r=0.36, $fn=12); }
  hull() { translate([139.75, 18]) circle(r=0.36, $fn=12); translate([142.35, 20.6]) circle(r=0.36, $fn=12); }
  hull() { translate([142.35, 20.6]) circle(r=0.36, $fn=12); translate([145.2, 20.6]) circle(r=0.36, $fn=12); }
  translate([138.3, 18]) circle(r=0.9, $fn=16);
  translate([145.2, 20.6]) circle(r=0.9, $fn=16);
}
union() {
  hull() { translate([138, 27.5]) circle(r=0.36, $fn=12); translate([141.125, 27.5]) circle(r=0.36, $fn=12); }
  hull() { translate([141.125, 27.5]) circle(r=0.36, $fn=12); translate([143.325, 29.7]) circle(r=0.36, $fn=12); }
  hull() { translate([143.325, 29.7]) circle(r=0.36, $fn=12); translate([145.5, 29.7]) circle(r=0.36, $fn=12); }
  translate([138, 27.5]) circle(r=0.9, $fn=16);
  translate([145.5, 29.7]) circle(r=0.9, $fn=16);
}
union() {
  hull() { translate([138, 12.5]) circle(r=0.36, $fn=12); translate([142.375, 12.5]) circle(r=0.36, $fn=12); }
  hull() { translate([142.375, 12.5]) circle(r=0.36, $fn=12); translate([144.375, 14.5]) circle(r=0.36, $fn=12); }
  hull() { translate([144.375, 14.5]) circle(r=0.36, $fn=12); translate([145.5, 14.5]) circle(r=0.36, $fn=12); }
  translate([138, 12.5]) circle(r=0.9, $fn=16);
  translate([145.5, 14.5]) circle(r=0.9, $fn=16);
}
}
    translate([-10, -30, -10]) cube([170, 120, 10]);
    translate([-10, -30, 39.3]) cube([170, 120, 15]);
  }
}
