// M2 heat-set threaded inserts [given 2026-12-06: inserts instead of screws cutting their own
// thread in printed pilots; the boards unchanged]: the key boards' screws (discant 27, bass 12),
// the bass's back cover (3) and the main board (3). Short M2 inserts for 3D prints, e.g.
// Ruthex or CNC Kitchen [unverified: the hole the bought ones want, ⌀3.2 assumed, as their
// tables give; to check against the parts in hand, as for the M3 ones].
ins_d     = 3.2;     // the hole
ins_l     = 3;       // the insert's length
ins_extra = 0.3;     // the hole deeper than the insert: the melt pushed ahead has room
ins_hole  = ins_l + ins_extra;
ins_keep  = 0.4;     // plastic left under the hole (a closed floor)
ins_boss  = 6.0;     // a boss round one: 1.4 wall round the hole, 1.2 round the insert's ⌀3.6 knurl
