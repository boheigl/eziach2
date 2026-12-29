// Fit tests [given 2026-12-06: the bushing does not go in, too tight; and the screws'
// holes, self-tapping or for inserts; both as they lie in the final print]:
//
// "tubes": a piece of the discant's cover with 20 keys' tubes, as the cover prints: the
// plate flat on the bed, the tubes up, leaning 10.6 deg (the keys stand vertical on the
// slope, cover.scad). Each tube is ../switch_hall/key.scad's tube_body() / tube_cut(),
// built by the Makefile with other sizes (../build/discant/fit/tube_body_<slip>_<fit>.stl):
// across (columns) the bushing's way in, bore_lo = bush_od + slip (5.3 is today's [2026-12-26]), along
// (rows) its seat, bush_od - fit (5.15 is today's [2026-12-26], 5.0 before; the test 5.05 … 5.25, as holes print about
// 0.27 small in PETG HF [Bambu's forum], so 5.0 held the bushing far too tight). The sizes are engraved on the
// plate's top: the way in in front of each column, the seat left of each row.
//
// "screws_h", "screws_v": a row of holes in a block, their axes level (as the discant's
// housing and the bass's deck print, standing) or upright (as the bass's back cover's
// pillars and the main board's pads print, the bass on its hand face). Groups, each size
// engraved on the top beside its hole:
//   P 1.6 1.7 1.8   pilots for the M2 screws to cut their own thread in, 6 deep (1.7 today)
//   A 3.0 … 3.3     M2 inserts ⌀3.6 (Ruthex, CNC Kitchen; 3.2 their figure), 4.3 deep
//   B 2.5 … 2.8     M2 inserts ⌀3.0 (Hanglife M2 x 3; no figure found), 4.3 deep
// Each hole has 1.4 mm or more round it, as the ⌀6 bosses (../insert.scad).
//
// [2026-12-16: the key prototype's springs were too tight and scratched, where unknown]
// "springs": a row of 4 tubes like "tubes", the shroud wider each time: the spring's room
// shroud_id = 8.0 + 2 x shroud_gap, 8.60 / 8.90 / 9.20 / 9.50 (8.60 then, 9.40 since 2026-12-26), engraved in front.
// The bushing's way in 5.40 and seat 5.15 (the middle of "tubes"; glue the bushing if it is
// loose). The tube itself (⌀6.4 since 2026-12-26, 6.6 before, in the spring's ⌀7.1) stays: its wall round the bushing
// leaves no room.
// "caps": for each of those tubes three caps, the skirt's gap round the shroud 0.30 / 0.45 /
// 0.60 (0.30 then, 0.70 since 2026-12-26), each with its shroud's and its skirt's inner ⌀ engraved in the top.
//
// make fit_test (Makefile): ../build/discant/print_<part>.stl and fit_test.3mf.

include <hall.scad>

part  = "tubes";                  // "tubes", "screws_h", "screws_v", "springs", "caps"
slips = [0.15, 0.25, 0.35, 0.45]; // the Makefile passes the same lists it built the tubes for
fits  = [0, -0.05, -0.1, -0.15, -0.2];
sgaps = [0.3, 0.45, 0.6, 0.75];   // shroud_gap, the Makefile passes these too
kgaps = [0.3, 0.45, 0.6];         // skirt_gap
spr_slip = 0.35; spr_fit = -0.1;  // the springs' tubes' bushing sizes (as the Makefile)
spring_od = 8; shroud_wall = 0.8; // as key.scad
bush_od = 5.05;                   // as key.scad (measured)
F = "../build/discant/fit/";

$fa = 2; $fs = 0.1;

// --- tubes
pitch  = 14;                      // the tubes' shrouds are ⌀11.0
margin = 7;                       // front and left: room for the engraved sizes
lab_d  = 0.4;                     // engraving depth
nx = len(slips); ny = len(fits);
plate_x = [-margin - pitch / 2, (nx - 0.5) * pitch];
plate_y = [-margin - pitch / 2, (ny - 0.5) * pitch + 3];   // + the shrouds' lean at their tops (13 x tan 10.6 deg)

function num(v) = let(c = round(v * 100), r = c % 100) str(floor(c / 100), ".", r < 10 ? "0" : "", r);   // 5 -> "5.00"
module tube_stl(kind, s, f) import(str(F, "tube_", kind, "_", s, "_", f, ".stl"));
// the key's frame at a point of the slab (board top on its axis at key_ztop, as at_key())
module at_slab(x, y) translate(slab_pt([x, y, 0]) - [0, 0, key_ztop]) children();
module below_top() on_slab() translate([-500, -500, -100]) cube([1000, 1000, 100]);
module off_slab() rotate([-slab_t, 0, 0]) translate([0, 0, -key_ztop]) children();
// text engraved in the plate's top
module top_text(t, x, y, h = 3) on_slab() translate([x, y, cover_t - lab_d])
    linear_extrude(lab_d + 0.01) text(t, size = h, halign = "center", valign = "center", font = "Liberation Sans:style=Bold");

module tubes() difference() {
    union() {
        on_slab() translate([plate_x[0], plate_y[0], 0]) cube([plate_x[1] - plate_x[0], plate_y[1] - plate_y[0], cover_t]);
        difference() {
            for (i = [0 : nx - 1], j = [0 : ny - 1]) at_slab(i * pitch, j * pitch) tube_stl("body", slips[i], fits[j]);
            below_top();
        }
    }
    for (i = [0 : nx - 1], j = [0 : ny - 1]) at_slab(i * pitch, j * pitch) {
        tube_stl("cut", slips[i], fits[j]);
        translate([0, 0, -3]) cylinder(d = bush_od + slips[i], h = 4);   // the way in, down through the plate (cover.scad)
    }
    for (i = [0 : nx - 1]) top_text(num(bush_od + slips[i]), i * pitch, plate_y[0] + margin / 2 + 0.3, 2.6);
    for (j = [0 : ny - 1]) top_text(num(bush_od - fits[j]), plate_x[0] + margin / 2 + 0.6, j * pitch, 2.2);
}

// --- springs: one row of tubes, the shroud wider each time
module spr_stl(kind, g) import(str(F, "sprtube_", kind, "_", g, ".stl"));
module springs() let(n = len(sgaps), px = [-margin - pitch / 2, (n - 0.5) * pitch], py = [-margin - pitch / 2, pitch / 2 + 3])
difference() {
    union() {
        on_slab() translate([px[0], py[0], 0]) cube([px[1] - px[0], py[1] - py[0], cover_t]);
        difference() {
            for (i = [0 : n - 1]) at_slab(i * pitch, 0) spr_stl("body", sgaps[i]);
            below_top();
        }
    }
    for (i = [0 : n - 1]) at_slab(i * pitch, 0) {
        spr_stl("cut", sgaps[i]);
        translate([0, 0, -3]) cylinder(d = bush_od + spr_slip, h = 4);
    }
    for (i = [0 : n - 1]) top_text(num(spring_od + 2 * sgaps[i]), i * pitch, py[0] + margin / 2 + 0.3, 2.6);
}

// --- caps: top down, a column per shroud, a row per skirt gap
cap_pitch = 17;
module caps() for (i = [0 : len(sgaps) - 1], j = [0 : len(kgaps) - 1])
    translate([i * cap_pitch, j * cap_pitch, 0]) rotate([180, 0, 0])
        import(str(F, "cap_", sgaps[i], "_", kgaps[j], ".stl"));

// --- screws
holes = [["P", 1.6, 6], ["P", 1.7, 6], ["P", 1.8, 6],
         ["A", 3.0, 4.3], ["A", 3.1, 4.3], ["A", 3.2, 4.3], ["A", 3.3, 4.3],
         ["B", 2.5, 4.3], ["B", 2.6, 4.3], ["B", 2.7, 4.3], ["B", 2.8, 4.3]];
step = 8.5;                       // hole to hole: 5.2 or more of wall between the largest
gap  = 4;                         // more between the groups
blk_h = 9;                        // the block across the holes' axes
blk_d = 8;                        // along them: 6 or 4.3 deep, the rest closed
function hx(i) = 5 + i * step + (i >= 3 ? gap : 0) + (i >= 7 ? gap : 0);
blk_l = hx(len(holes) - 1) + 5;

module screw_block(level) difference() {
    cube([blk_l, blk_d, blk_h]);
    for (i = [0 : len(holes) - 1]) let(h = holes[i]) {
        if (level)  // the axis along y, level: into the block's front face
            translate([hx(i), -0.01, blk_h / 2]) rotate([-90, 0, 0]) cylinder(d = h[1], h = h[2] + 0.01);
        else        // the axis upright: into its top
            translate([hx(i), blk_d / 2, blk_h - h[2]]) cylinder(d = h[1], h = h[2] + 0.01);
        // the size, on the top beside the hole (level: behind it; upright: in front of it)
        translate([hx(i), level ? blk_d - 2.2 : 1.3, blk_h - lab_d]) linear_extrude(lab_d + 0.01)
            text(num(h[1]), size = 1.9, halign = "center", valign = "center", font = "Liberation Sans:style=Bold");
    }
    // the groups' letters on the front face, under the first hole of each
    for (g = [[0, "P"], [3, "A"], [7, "B"]]) translate([hx(g[0]) - step / 2 - 0.3, -0.01, 1.2])
        rotate([90, 0, 0]) mirror([0, 0, 1]) linear_extrude(lab_d + 0.01)
            text(g[1], size = 2.6, halign = "center", font = "Liberation Sans:style=Bold");
}
assert(blk_h / 2 - 3.3 / 2 >= 1.4 - 1e-6 && blk_d - 6 >= 1.4 - 1e-6, "too little wall round the holes");

if (part == "tubes") off_slab() tubes();
if (part == "screws_h") screw_block(true);
if (part == "screws_v") screw_block(false);
if (part == "springs") off_slab() springs();
if (part == "caps") caps();
