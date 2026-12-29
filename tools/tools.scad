// Printed tools for putting the keys together (../switch_hall/spec.md §2; use: spec.md)
//
//   pusher, anvil          press a bushing into its tube, straight, up against the rim
//   magnet_tray            holds the collars while the magnets are glued in, all the same way up
//   collar_pusher          presses the finished collar onto the rod, by its edge only
//   rod_base, rod_guide    hold rods square in 16 caps while the glue sets
//
// All sizes come from ../switch_hall/key.scad; the tools fit discant and bass.
// Every part is drawn as it is printed, standing on z = 0, no support.
//
// make builds   ../build/tools/<part>.stl and plate.3mf (Makefile)

include <../switch_hall/key.scad>

part = "none";       // pusher, anvil, collar_pusher, magnet_tray, rod_base, rod_guide (key.scad draws nothing for these)
$fa = 4; $fs = 0.2;

// ---------------------------------------------------------------- bass and discant
// this file sees key.scad with the discant's tilt; the bass's flat board gives the cap a longer skirt
lift       = collar_d / 2 * tan(board_tilt);                 // the collar's, on the discant only
cap_total  = cap_h + skirt_l;                                // the discant's cap, 9.56
cap_total_bass = cap_total + tilt_rise - cu_t - lift;        // the bass's, 10.5
bass_riser = 10;                                             // the bass's back row (../bass/layout.scad)
tube_out   = z_tt - z_sht;                                   // the tube's end over the shroud: least on the discant

/* [Pusher: a spare dowel pin as the pilot, a shoulder on the bushing's face] */
pu_d     = 4.8;      // in the 5.2 bore
pu_pin   = 7;        // the pin's length in the stem, glued; the other half is the pilot
pu_stem  = 22;       // reaches the bushing in the bass's back row, and clears the discant's thumb bar
pu_knob  = [32, 18]; // flat below, so a vice or a drill press can push too

/* [Anvil: carries the tube's rim against the push] */
an_h     = 30;       // the cover's other rows hang down to 10 below the tube's end
an_d     = 13;       // clear of the thumb bar, 7.9 from the first row's axes, and of the next tubes
an_base  = 60;
an_deep  = 1.1;      // the tube's end stands this deep in it
an_fit   = 0.4;      // over the tube's diameter

/* [The tools' own magnets: d3 x 1, of the 200 bought; the keys' are 1.5 long since 2026-12-27] */
fm_l     = 1;

/* [Collar pusher: hollow in front, a magnet set back in it holds the collar] */
cp_d     = 4.8;      // in the 5.3 bore
cp_in    = 3.6;      // presses on the collar's edge, clear of its magnet and the glue round it
cp_gap   = 2.5;      // its own magnet so far back: about 0.2 N, holds the collar, lets go of it in the tube
cp_stem  = 12;       // the collar's face lies 3.7 deep; the discant's cover leans under the knob
cp_knob  = [20, 14];

/* [Magnet tray] */
mt_fit   = 0.4;      // over the collar's diameter
mt_floor = 1;        // under the fixed magnets
mt_pocket = fm_l + 0.1;   // the fixed magnets a hair below the well's floor
mt_n     = [11, 5];  // the short collars: 55
mt_p     = 10;
mt_well  = 1.6;      // the short collars stand 1.9 out: magnet and glue stay above the tray
mt_ln    = 9;        // the long collars, the bass's back row
mt_lp    = 12;
mt_side  = 4.7;      // their fixed magnets: two beside each collar, across the row ...
mt_down  = 1.5;      // ... and so much lower than the collar's own, so they pull it down
mt_edge  = 4;

/* [Rod jig] */
rj_n     = 4;        // 4 x 4
rj_p     = 18;
rj_cap   = 0.4;      // over the cap's diameter: the cap finds its place under the rod
rj_floor = 3;
rj_deep  = 2.2;      // the cap's 3.2 disc in its pocket
rj_out   = 0.4;      // the rod's end stands this far out of the guide when it is home
rj_boss  = 9;        // round each bushing, inside the skirt (d12.4)
rj_ring  = 15.4;     // the skirt's room in the guide's underside
rj_post  = 6;
rj_peg   = [4, 3];

// ---------------------------------------------------------------- derived, checked
al_long   = collar_h + bass_riser;                       // 13.5
mt_top    = mt_floor + mt_pocket + mt_well;              // the tray over the short collars
mt_ltop   = mt_floor + al_long - mag_l / 2 - mt_down + fm_l / 2;   // the side magnets flush with the block's top
rj_z      = cap_roof + rod_l - rj_out - bush_l;          // guide's underside over the pocket's floor
rj_ring_h = 1;

assert(pu_stem >= z_step + bass_riser - z_top + 3, "pusher too short for the bass's back row");
assert(pu_d <= bore_lo - 0.3 && pu_d > bush_d + 1.5, "pusher's stem: in the bore, on the bushing's face");
assert(rod_l - pu_pin >= bush_l + rim_t + 1, "the pilot does not reach the anvil");
cp_deep = (z_cb - z_top) + cp_knob[0] / 2 * tan(board_tilt);   // the collar's face under the cover, the knob's edge
assert(cp_stem >= cp_deep + 3, "collar pusher's knob meets the cover");
assert(cp_d <= bore_lo - 0.4 && cp_in >= mag_pocket + 0.3 && cp_in <= collar_d - 0.7, "collar pusher: in the bore, on the collar's edge only");
assert(an_deep <= tube_out - 0.2, "the anvil meets the shroud before the tube");
assert(mt_side - mag_pocket / 2 - (collar_d + mt_fit) / 2 >= 0.6, "wall between long collar and side magnet");
assert(mt_well <= collar_h - mag_l - 0.2, "the magnet's joint inside the tray's well: glue would hold the collar in it");
assert(mt_ltop - mt_floor <= al_long - mag_l - 0.2, "the same for the long collars");
assert(rj_z + rj_ring_h >= max(cap_total, cap_total_bass) + 0.4, "the skirt touches the guide");
assert(rj_boss <= skirt_id - 2 && rj_ring >= skirt_od + 1, "the skirt's room in the guide");
assert(rj_p * sqrt(2) / 2 >= (cap_d + rj_cap) / 2 + rj_post / 2 + 1, "posts too near the caps");
echo(str("caps ", cap_total, " (discant) and ", cap_total_bass, " (bass) high; guide from ", rj_z, "; tube's end ", tube_out, " over the shroud"));

// ---------------------------------------------------------------- parts
module pusher() let(k = pu_knob) difference() {
    union() {
        cylinder(d1 = k[0] - 3, d2 = k[0], h = 1.5);
        translate([0, 0, 1.5]) cylinder(d = k[0], h = k[1] - 5.5);
        translate([0, 0, k[1] - 4]) cylinder(d1 = k[0], d2 = k[0] - 8, h = 4);
        translate([0, 0, k[1]]) cylinder(d1 = 9, d2 = pu_d, h = 2.1);   // the stem's foot
        cylinder(d = pu_d, h = k[1] + pu_stem);
    }
    translate([0, 0, k[1] + pu_stem - pu_pin]) cylinder(d = cap_sock_d, h = pu_pin + 1);   // as the cap's socket
}
module collar_pusher() let(k = cp_knob, top = k[1] + cp_stem) difference() {
    union() {
        cylinder(d1 = k[0] - 2, d2 = k[0], h = 1);
        translate([0, 0, 1]) cylinder(d = k[0], h = k[1] - 4);
        translate([0, 0, k[1] - 3]) cylinder(d1 = k[0], d2 = k[0] - 6, h = 3);
        translate([0, 0, k[1]]) cylinder(d1 = 9, d2 = cp_d, h = 2.1);   // the stem's foot
        cylinder(d = cp_d, h = top);
    }
    translate([0, 0, top - cp_gap]) cylinder(d = cp_in, h = cp_gap + 1);
    translate([0, 0, top - cp_gap - fm_l]) cylinder(d = mag_pocket, h = fm_l + 1);   // its magnet
}
module anvil() difference() {
    union() {
        cylinder(d = an_base, h = 4);
        translate([0, 0, 4]) cylinder(d1 = 30, d2 = an_d, h = 8);
        cylinder(d = an_d, h = an_h);
    }
    translate([0, 0, an_h - an_deep]) cylinder(d = tube_od + an_fit, h = an_deep + 1);
    translate([0, 0, an_h - 0.4]) cylinder(d1 = tube_od + an_fit, d2 = tube_od + an_fit + 1, h = 0.5);
    translate([0, 0, an_h - an_deep - 5]) cylinder(d = bore_hi, h = 6);    // the pilot's end
}

function mt_x(i, n, p) = (i - (n - 1) / 2) * p;
mt_size = [max((mt_n[0] - 1) * mt_p, (mt_ln - 1) * mt_lp) + collar_d + 2 * mt_edge, mt_n[1] * mt_p + 8];
mt_lw   = 2 * mt_side + mag_pocket + 3;                 // the long collars' block, across
mt_mark = 6;                                            // a strip for the lettering in front
module magnet_tray() difference() {
    union() {
        translate([-mt_size[0] / 2, -mt_mark, 0]) cube([mt_size[0], mt_size[1] + mt_mark, mt_top]);
        translate([-mt_size[0] / 2, mt_size[1] - 0.01, 0]) cube([mt_size[0], mt_lw, mt_ltop]);
    }
    for (i = [0 : mt_n[0] - 1], j = [0 : mt_n[1] - 1])
        translate([mt_x(i, mt_n[0], mt_p), 4 + (j + 0.5) * mt_p, 0]) {
            translate([0, 0, mt_floor]) cylinder(d = mag_pocket, h = mt_top);
            translate([0, 0, mt_top - mt_well]) cylinder(d = collar_d + mt_fit, h = mt_well + 1);
        }
    for (i = [0 : mt_ln - 1]) translate([mt_x(i, mt_ln, mt_lp), mt_size[1] + mt_lw / 2, 0]) {
        translate([0, 0, mt_floor]) cylinder(d = collar_d + mt_fit, h = mt_ltop);
        for (s = [-1, 1]) translate([0, s * mt_side, mt_ltop - fm_l]) cylinder(d = mag_pocket, h = 2);
    }
    // which way up the fixed magnets go
    translate([0, -mt_mark / 2 + 1, mt_top - 0.6]) mt_text("FIXED MAGNETS: MARK UP");
    translate([0, mt_size[1] + 0.6, mt_ltop / 2 + 1]) rotate([90, 0, 0]) mt_text("FIXED MAGNETS: MARK DOWN");
}
module mt_text(t) linear_extrude(2) text(t, size = 4, halign = "center", valign = "center", font = "DejaVu Sans:style=Bold");

rj_span = (rj_n - 1) * rj_p;
module rj_at() for (i = [0 : rj_n - 1], j = [0 : rj_n - 1]) translate([mt_x(i, rj_n, rj_p), mt_x(j, rj_n, rj_p), 0]) children();
module rj_posts() for (x = [-1, 1], y = [-1, 1]) translate([x, y, 0] * (rj_span - rj_p) / 2) children();
module rj_plate(w, h) translate([-w / 2, -w / 2, 0]) cube([w, w, h]);
module rod_base() difference() {
    union() {
        rj_plate(rj_span + cap_d + 5, rj_floor + rj_deep);
        rj_posts() {
            cylinder(d = rj_post, h = rj_floor + rj_z);
            cylinder(d = rj_peg[0], h = rj_floor + rj_z + rj_peg[1] - 0.8);
            translate([0, 0, rj_floor + rj_z + rj_peg[1] - 0.81]) cylinder(d1 = rj_peg[0], d2 = rj_peg[0] - 1.6, h = 0.8);
        }
    }
    rj_at() translate([0, 0, rj_floor]) cylinder(d = cap_d + rj_cap, h = 5);
    rj_at() translate([0, 0, rj_floor + rj_deep - 0.5]) cylinder(d1 = cap_d + rj_cap, d2 = cap_d + rj_cap + 1.02, h = 0.51);
}
// printed with its upper face down: the skirts' rings open upwards; as thick as the bushings are long
module rod_guide() difference() {
    rj_plate(rj_span + cap_d + 9, bush_l);
    rj_at() {
        translate([0, 0, -1]) cylinder(d = bush_od - bush_fit, h = bush_l + 2);   // as the tube's seat
        translate([0, 0, -0.01]) cylinder(d1 = bush_od + 0.6, d2 = bush_od - bush_fit, h = 0.35);
        translate([0, 0, bush_l - 0.34]) cylinder(d2 = bush_od + 0.6, d1 = bush_od - bush_fit, h = 0.35);
        translate([0, 0, bush_l - rj_ring_h]) difference() {
            cylinder(d = rj_ring, h = rj_ring_h + 1);
            translate([0, 0, -1]) cylinder(d = rj_boss, h = rj_ring_h + 3);
        }
    }
    rj_posts() translate([0, 0, -1]) cylinder(d = rj_peg[0] + 0.5, h = bush_l + 2);
}

if (part == "pusher")           pusher();
else if (part == "anvil")       anvil();
else if (part == "collar_pusher") collar_pusher();
else if (part == "magnet_tray") magnet_tray();
else if (part == "rod_base")    rod_base();
else if (part == "rod_guide")   rod_guide();
