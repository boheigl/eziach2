// The instrument's printed parts, each turned as it prints; plate.py puts them on the
// Bambu Lab X2D's plates (spec.md). The long ones lie diagonally.
//
//   discant_cover    underside down, tubes up. The thumb bar's foot stands on the bed; the
//                    plate itself lies 4.5 above it (the foot is level with the housing's
//                    bottom), so the whole plate is supported
//   discant_housing  standing on its front edge, the outer holders up (../discant/spec.md)
//   bass_case        on its hand face
//   bass_cover       underside down, tubes up
//   bass_back_cover  on its inner face
//   lever            upside down
//   cap, collar, collar_long    cap top down, collars magnet pocket up (../key_proto/print.scad);
//                    the long collar is for the bass's back row
//
// support = true gives a part's support enforcers instead: boxes round the faces that need
// support, in the same place. Only there does the slicer support, so none grows inside the
// keys' tubes. Heights below are over the bed.

part = "discant_cover";
support = false;

B    = "../build/";
tilt = atan(3 / 16);            // the discant's slope
key_ztop = 0.835;               // the cover's underside on the slope (../discant/hall.scad)

// a box from corner a to corner b
module box(a, b) translate(a) cube(b - a);

module discant_cover() {
    // the plate's underside is z 0 here, the bar's foot (the bed) -4.52
    // within the plate's outline (a plain box would stand past the bed), and the bar's step
    // over the shelf, at -2.8
    if (support) translate([0, 0, -3.2]) linear_extrude(3.5) intersection() {
        hull() projection(cut = true) translate([0, 0, -1]) lying();
        translate([-132, -12.6]) square([264, 72]);
    }
    else lying();
    module lying() rotate([-tilt, 0, 0]) translate([0, 0, -key_ztop]) import(str(B, "discant/cover.stl"));
}

module discant_housing() {
    if (support) {               // the bed: z -11.85
        box([-132, -1.1, -10], [132, 2.2, -8.8]);            // the shelf, 2.5 up
        box([-46.5, -4.7, 56], [46.5, 0.85, 58.05]);         // the gauge pad's front, 69 up
        box([-46.5, 3.6, 57], [46.5, 6.4, 58.05]);           // its back, inside the tray
    } else rotate([90 - tilt, 0, 0]) import(str(B, "discant/housing.stl"));
}

module bass_case() {
    if (support) {               // the bed: z -12.5
        for (x = [-32, 18]) box([x, 9.9, 15.5], [x + 24, 22.4, 16.8]);   // the playing position's inner
                                                                       // holders, 12 out from the wall, 29 up
        box([86, 131.2, -3.6], [90, 135.9, -2.9]);           // the start of the jack's saddle
    } else rotate([90, 0, 0]) import(str(B, "bass/case.stl"));
}

if (part == "discant_cover")        rotate([0, 0, 45]) discant_cover();
else if (part == "discant_housing") rotate([0, 0, 45]) discant_housing();
else if (part == "bass_case")       bass_case();
else if (part == "bass_cover")      import(str(B, "bass/cover.stl"));
else if (part == "bass_back_cover") rotate([90, 0, 0]) import(str(B, "bass/back_cover.stl"));
else if (part == "lever")           import(str(B, "discant/print_lever.stl"));
else if (part == "cap")             rotate([180, 0, 0]) import(str(B, "switch_hall/cap.stl"));
else if (part == "bass_cap")        rotate([180, 0, 0]) import(str(B, "switch_hall/bass0_cap.stl"));
else if (part == "collar")          rotate([180, 0, 0]) import(str(B, "print/collar.stl"));
else if (part == "collar_long")     rotate([180, 0, 0]) import(str(B, "print/collar_long.stl"));
