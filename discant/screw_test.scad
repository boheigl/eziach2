// Screw test [given 2026-12-06: a test object for the self-tapping screws, with variants]:
// the instrument's three kinds of screw joint, each as it is built and as it prints, so a
// screw goes as deep into its pilot as it will in the instrument; each in five pilot sizes,
// ⌀1.5 … 1.9 (today 1.6 for the key boards, 1.7 for the others; the M2 tap drill is 1.6, printed holes come out small).
//
// "keyboard": the key boards' 39 screws (discant 27, bass 12): a piece of the housing's
//     floor (1.2) with ⌀4.4 bosses 1.65 high (hall.scad: the tallest part 1.35 + 0.3), the
//     pilot 0.4 short of the outside. Standing, the bosses level, as the discant's housing
//     (on its front edge) and the bass's deck (the bass on its hand face) print.
//     "keyboard_spacer": cover (2.4) and board (1.67) as one plate, ⌀2.2 holes with the
//     cover's 90° countersinks: M2 × 6 brass countersunk (DIN 965) then reaches 1.9 into
//     the pilot, as in the instrument.
// "pillars": the bass's back cover's 3 screws: ⌀6 pillars, pilots 6 deep, upright (the bass
//     on its hand face). "cover_spacer": the back cover, 1.6, countersunk: M2 × 6 reaches 4.4.
// "pads": the main board's 3 screws: the front wall (3) with pads ⌀4.5 × 0.47, pilots 2
//     into the wall, upright. "board_spacer": the main board, 1.0: M2 × 3 pan head (A2) reaches 2.0.
//
// The pilot's size is engraved beside each joint, the same on its spacer. Try each size:
// does the screw start straight, cut without force, hold when tightened by two fingers until
// the head sits, and still hold after five times out and in (the instrument will be opened)?
//
// make screw_test (Makefile): ../build/discant/print_<part>.stl and screw_test.3mf.

part = "keyboard";   // keyboard, keyboard_spacer, pillars, cover_spacer, pads, board_spacer

pilots = [1.5, 1.6, 1.7, 1.8, 1.9];
n      = len(pilots);
pitch  = 9;
lab_d  = 0.4;
L      = n * pitch + 4;
function px(i) = 2 + pitch / 2 + i * pitch;
function num(v) = let(c = round(v * 10)) str(floor(c / 10), ".", c % 10);

$fa = 2; $fs = 0.1;

// the joints' sizes [from the sources, 2026-12-06]
floor_t  = 1.2;     // ../discant/hall.scad case_floor (the bass's: ../bass/layout.scad, the same)
boss_h   = 1.65;    // h_max 1.35 + part_gap 0.3 (both boards' tallest part is 1.35)
boss_d   = 4.4;     // ../discant/housing.scad, ../bass/case.scad
keep     = 0.4;     // floor_keep: the pilot stops this short of the outside
cover_t  = 2.4;     // ../discant/hall.scad
board_t  = 1.67;    // hall_t
pillar_d = 6;       // ../bass/case.scad
pillar_p = 6;       //   its pilot's depth
back_t   = 1.6;     // ../bass/layout.scad
wall_t   = 3;       // the bass's front wall
pad_h    = 0.47;    // ../bass/elec.scad (main board 0.47 over the wall)
pad_d    = 4.5;
pad_p    = 2.0;     //   the pilot into the wall
main_t   = 1.0;     // the main board
screw_d  = 2.2;     // clearance
csk_d    = 4.0;     // 90° countersink for the heads (⌀3.8)

// engraved text on a face: lying in xy, reading from +z
module label(t, h = 2.6) linear_extrude(lab_d + 0.01)
    text(t, size = h, halign = "center", valign = "center", font = "Liberation Sans:style=Bold");

// --- the key boards' joint, standing: the floor a wall in x-z, the bosses along +y
wall_h = 14;
foot   = [-6, 9];       // the foot along y, for standing steady
boss_z = 8;             // the bosses' axis over the bed (their underside an overhang, as in the housing)
module keyboard() difference() {
    union() {
        translate([0, 0, 0]) cube([L, floor_t, wall_h]);
        translate([0, foot[0], 0]) cube([L, foot[1] - foot[0], 1.6]);
        for (i = [0 : n - 1]) translate([px(i), floor_t - 0.01, boss_z]) rotate([-90, 0, 0]) cylinder(d = boss_d, h = boss_h + 0.01);
    }
    for (i = [0 : n - 1]) {
        translate([px(i), keep, boss_z]) rotate([-90, 0, 0]) cylinder(d = pilots[i], h = floor_t + boss_h);
        // the size on the foot's top in front of the boss
        translate([px(i), 6.2, 1.6 - lab_d]) rotate(180) label(num(pilots[i]), 2.4);   // reads from the bosses' side
    }
}
// cover and board as one plate, flat, the countersinks up
module spacer(t, csk) difference() {
    cube([L, 9, t]);
    for (i = [0 : n - 1]) {
        translate([px(i), 4.5, -1]) cylinder(d = screw_d, h = t + 2);
        if (csk) translate([px(i), 4.5, t - (csk_d - screw_d) / 2]) cylinder(d1 = screw_d, d2 = csk_d + 0.2, h = (csk_d - screw_d) / 2 + 0.01);
    }
    // its sizes on the front edge's top, between the holes' rows: on a strip, so they fit
    for (i = [0 : n - 1]) translate([px(i), 1.3, t - lab_d]) label(num(pilots[i]), 1.9);
}

// --- the back cover's joint, upright: pillars on a base, the pilots from their tops
pil_h = 9;
module pillars() difference() {
    union() {
        cube([L, 12, 1.6]);
        for (i = [0 : n - 1]) translate([px(i), 7, 0]) cylinder(d = pillar_d, h = pil_h);
    }
    for (i = [0 : n - 1]) {
        translate([px(i), 7, pil_h - pillar_p]) cylinder(d = pilots[i], h = pillar_p + 0.01);
        translate([px(i), 2, 1.6 - lab_d]) label(num(pilots[i]), 2.2);
    }
}

// --- the main board's joint, upright: the front wall with pads, the pilots 2 into the wall
module pads() difference() {
    union() {
        cube([L, 12, wall_t]);
        for (i = [0 : n - 1]) translate([px(i), 7, wall_t - 0.01]) cylinder(d = pad_d, h = pad_h + 0.01);
    }
    for (i = [0 : n - 1]) {
        translate([px(i), 7, wall_t - pad_p]) cylinder(d = pilots[i], h = pad_p + pad_h + 0.01);
        translate([px(i), 2, wall_t - lab_d]) label(num(pilots[i]), 2.2);
    }
}

assert(keep + floor_t + boss_h - keep > 1.9 + 0.3, "the key boards' pilot too short for M2 x 6");

if (part == "keyboard")        keyboard();
if (part == "keyboard_spacer") spacer(cover_t + board_t, true);
if (part == "pillars")         pillars();
if (part == "cover_spacer")    spacer(back_t, true);
if (part == "pads")            pads();
if (part == "board_spacer")    spacer(main_t, false);
