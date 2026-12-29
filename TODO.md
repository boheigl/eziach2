# Open items (updated 2026-12-29)

Collected from the specs. Each item names the files it touches. Finished items are taken out
(they are in the specs and in this file's git history); the numbers stay, as specs, the
firmware and `assembly/bringup.md` cite them.

## To check on the printed parts

15a. **Second holder test print** (`discant/`: `make bambu`, `holder_test_x2d.3mf`: the
    outer holder's corner, the cam's inner holder with `lever_one`, the detent's): the
    plate in without play and without force; the lever, with the grub screw set, snaps
    down firmly and the holder does not pull off by hand; the detent clicks in and holds;
    the three leads go along the groove and round into the channel (now at x 8, open to
    the pad's face; it ends at the test piece's cut).
16. Stiffness of the PETG inner holders: if they yield, the calibration shifts.
17. Detent: root strain (1.6–2.0 %, estimated) and the stored hold (about 30 N,
    estimated); the cam's hold in play (about 55 N, estimated).
18. Room for the JST cable's splice in the bass's tunnel.
18a. Standing print of the discant housing: stable at 101 mm on its front edge
     (`discant/spec.md`, Printing).
18b. Supports under the thumb bar's lobes when printing the cover (`discant/spec.md` §3.2).
18c. Bass back cover and earphone jack (`bass/spec.md`, Back cover and Electronics):
     - the cover slides in from −x over its 45° ramp, past pillars and ribs (0 and 0.2
       clear), and hits nothing on the way;
     - the jack goes in from behind, 5 mm short of the wall and 2.4–3.0 mm above its
       place, drops into the saddle and slides into the hole (the window is narrow);
     - the cover's rib sits about 0.3 mm over the jack body: if it binds on the lugs,
       sand it; if it rattles, tape on the body;
     - tap the jack's hole M6 × 0.75 (wall and boss, 3.5 thick) and screw the jack in;
       pulled towards the main board it has wall and boss alone (about 19 MPa at 20 N,
       estimated): try it by hand on the print.

## To measure on the bought parts

21. **Load cell drift** in play: zero over 30 min with a hand on it and from a cold
    start (the seller: 1.5 N per 10 °C); decides how often the firmware re-tares.
    On the assembled instrument at bring-up (#26) [2026-11-21: the real heat path
    through hand plate and holders, the real NAU7802 and divider]: `force track off`,
    `force log on`, capture the console, `grep '^F,'`; a known weight checks the
    estimated 2190 counts/N on the way. `firmware/spec.md` §4, §6.
22. **Spring force** of a built key: 119 g at rest, 149 g at the bottom [from the
    catalogue's rate, ±10 %]. `switch_hall/spec.md` §5.
23. **Battery NTC**: about 10 kΩ from P14 (TS) to GND at room temperature, falling when warmed.
    `main_pcb/spec.md` §2.
24. **Discant 3.3 V on plugging**: with a scope on DET and the contacts' 3.3 V, check that
    Q3 comes on only after all pins touch (expected 3–7 ms after DET, fully at about
    12 ms). `main_pcb/spec.md` §3.

## On the instrument

25. **Overload stops**: set S1/S2 at about 40 N on the hand plate's top edge (kitchen
    scale) and about 70 N on the strap (luggage scale). `assembly/spec.md`.
26. **Firmware bring-up**: builds, never run on hardware. Check the key direction old →
    new, the force sign, the synth's load at full polyphony and the latency.
    `firmware/spec.md`.

15b. **Fit test of one key** (`build/key_proto/fit_test_x2d.3mf`): the sizes changed 2026-12-26,
     none printed yet: bushing's way in ⌀5.30 and seat ⌀5.15, the hole over it ⌀3.8, the rod's
     socket ⌀3.15 in the cap (the collar's stays ⌀3.0), 0.7 round the shroud under the skirt;
     for the spring the tube ⌀6.4 with a drawn-in top edge, the boss ⌀6.8 × 1, the shroud ⌀11. The
     spring must be quieter, the thinner tube (0.62 at the seat) stand the pressing. The
     bushing must hold, the rod pass and go in without drilling. Before the big covers. Since 2026-12-27 collar and tube are
     0.5 longer (magnets ⌀3 × 1.5): older prints do not go with new ones. On the
     8-key prototype then the board screws in their new ⌀1.6 pilots (one stripped at 1.7): do they
     hold after five times out and in?

26a. **Bare boards first** [given 2026-12-06]: when the boards arrive, the function tests of
     `assembly/bringup.md` (German), before any of them goes in; they cover 20, 23 and 24, and
     use the console's `i2c` scan.
