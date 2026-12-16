# Open items (2026-11-15, updated 2026-11-25)

Collected from the specs and the battery check. Each item names the files it touches.

## Battery and charger (checked 2026-11-15)

Cell found: a 606090 LiPo of 4000 mAh, e.g. DNK606090 ([datasheet](https://www.dnkpower.com/wp-content/uploads/2023/11/DNK606090-3.7V-4000mAh-Lipo-Battery-Specification.pdf)):
92 × 60 × 6.0 mm with its PCM (others list 92.5), charge 4.2 V at 0.2 C recommended
(0.5 C max), 0–45 °C while charging. The PCM trips at 4.275 V overcharge, 2.5 V
over-discharge, 3–5 A overcurrent, and on a short. 3-wire variants carry a 10k NTC on
JST-PH ([example](https://zaitronics.com.au/products/3-7v-4000mah-lipo-battery-lithium-polymer-606090-3-pin)).

1. ~~**Cradle 90 → 93 mm**~~ done 2026-11-15 (`bass/case.scad`, specs, BOM).
2. ~~**R8 (TMR) 75k → 68k**~~ done (C36871); routed 2026-11-16.
3. ~~**NTC on TS**~~ done: P14 = TS, R5 gone, P13 the NTC's return for a taped-on NTC;
   main board routed 2026-11-16, all nets, no clearance errors.

## Electronics

4. ~~**Discant Hall board routing**~~ done 2026-11-15: finished by hand, 0 open, no copper
   errors (`hall_pcb/spec.md` §5). A new `build.sh discant` would lose the hand edits.
5. ~~**Bass Hall board routing**~~ done 2026-11-16: finished by hand, 0 open.
6. ~~**The discant's 3.3 V ramp after DET**~~ done 2026-11-15: R14 10k → 100k, Q3 on
   3–7 ms after DET, fully after about 12 ms (`main_pcb/spec.md` §3). In the main board's
   routing run with the NTC changes.
7. ~~**Strain gauges**~~ done 2026-11-15: bought half-bridge load cells, 50 kg, 1000 Ω, 1 mV/V
   (`strain_gauge/spec.md` §4a). Measured against the STEP and E+/E−: #19, #20.

## Mechanics

8. ~~**Flexure plates**~~ done: the load cell's own plate.
9. ~~**Overload stop**~~ done 2026-11-20: the cells are rated by moment (490 N × 7 mm),
   a hand's 100 N far out exceeds it, so adjustable M3 grub screw stops beside the gauges
   (`assembly/spec.md`, Overload stops; `discant/spec.md` §7). Set on the instrument.
10. ~~**Gauge polarity**~~ done: a firmware sign, set once by pressing.

## Parts and ordering

11. ~~**Adhesive**~~ done 2026-11-15: slow 2-component epoxy (e.g. UHU plus endfest), rod ends
    roughened; not cyanoacrylate. `switch_hall/spec.md` §2, `BOM.md`.
12. ~~**Screws**~~ done 2026-11-15: bass key board 12 × M2 × 6 DIN 965 brass; main board
    3 × M2 × 3 ISO 7045 A2. `BOM.md`, `bass/spec.md`, `main_pcb/spec.md`.
13. ~~**PG2541-03-003P**~~ settled 2026-11-15: 50 in stock = 16 instruments; buy ahead into
    JLCPCB's private library. Fallback: the same pin as 2-pin strip PG2541-02-001P
    (C49451493, 897 in stock), with a new contact grid. `contact_pcb/spec.md`.
14. ~~**Contacts' panel**~~ done 2026-11-15: JLCPCB's V-cut needs a 70 × 70 panel, so the
    panel is now 16 × 25 with milled gaps and tabs with mouse bites (economic assembly
    from 10 × 10 fits). `contact_pcb/spec.md`, `gen_pcb.py`.

## To check on the printed parts

15. ~~Plate fits~~ printed 2026-11-22: the plate rattled in both holders, the inner holder
    tipped on the W, the spring lock neither clicked in nor held. Since 2026-11-25: crush
    ribs in both holders, a cam lever clamping the playing holders, a 1.5 mm detent tongue
    for storing (`strain_gauge/spec.md`, `assembly/spec.md` Latches).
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

19. ~~**Load cell plate**~~ measured 2026-11-21: 30 × 23.3 × 2.5 (the STEP 25), the arms
    1.7 shorter; the lead glued along the column, 4 thick, 1.5 proud of one face, the
    glue 7.1 wide and 19 long from the top edge. Plate
    model, inner holder's recess (1.8 deep) and the outer holder's lead gap (6.4)
    follow. `strain_gauge/spec.md` §1, §5, §6.
20. ~~**Load cell resistance**~~ measured 2026-11-21: red–yellow and black–yellow 1 kΩ,
    black–red 2 kΩ: 1000 Ω per gauge, yellow the middle, 1.65 mA per cell.
    `strain_gauge/spec.md` §4a, `hall_pcb/spec.md` §3a.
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
26. **Firmware bring-up**: runs on the first main board since 2026-12-13 (console, USB-MIDI,
    DAC, `play`). Check the key direction old → new, the force sign, the synth's load at
    full polyphony and the latency. Synth load done 2026-12-13: a bass chord peaked at about
    200 % and crackled; after three fixes in TinySoundFont 14 notes (28 voices) take 46 %
    (`bench`), `demo` peaks at 80 % and sounds clean. `firmware/spec.md`.

15b. **Fit test, tubes and screws** [2026-12-06] (`discant/`: `make test_print_bambu`, one print
     with 15c): which way
     in and seat take the bushing, which pilot or insert hole holds; then the sizes into
     `key.scad`, `pilot_d` or `insert.scad` (`discant/spec.md`, Printing).
15d. **Spring test** [2026-12-16] (in the same test print; the key prototype's springs were
     too tight and scratched, where unknown): 4 tubes with the shroud ⌀8.60 … 9.50, 3 caps
     each with the skirt's gap 0.30 … 0.60; which touches, and the smallest that runs
     freely, into `key.scad` (`shroud_gap`, `skirt_gap`) (`discant/spec.md`, Printing).
15c. **Screw test** [2026-12-06] (in the same test print): the self-tapping brass
     screws in the three joints, pilots 1.5 … 1.9; decides `pilot_d` and whether the M2
     inserts (branch `gewindeeinsaetze`) are needed.

26a. **Bare boards first** [given 2026-12-06]: when the boards arrive, the function tests of
     `assembly/bringup.md` (German), before any of them goes in; they cover 20, 23 and 24, and
     use the console's `i2c` scan.
26b. **Charger starts at 100 mA** [found 2026-12-12, first main board]: R30 pulls EN1 up to
     +3V3, which is not there yet when USB is plugged, so the BQ24074 starts in USB100
     mode (EN1 = EN2 = 0); without a battery VSYS sank to 1.6 V, EN1 hung at 1.3 V, the
     ESP32 reset every 3 s and U3 and D2 got hot. Bodged for the test: 47k from the module's
     pin 5 (IO5 = EN1) to VBUS; then VSYS 4.4 V, 3.3 V, nothing warm (removed again: with
     the cell attached the board starts without it). To do in
     `main_pcb/design.py` and `spec.md` §2: pull EN1 up from VBUS (EN1 abs. max 7 V) and drive it from IO5
     through a series resistor, before the next order.
     The bodge is marginal: IO5's protection diode clamps EN1 to about 0.6 V while the
     3.3 V is still down, so a cold start on USB alone sometimes stays in USB100. The
     design fix needs a series resistor between IO5 and EN1, so the VBUS pull-up wins.
26c. **No battery, no stable USB** [found 2026-12-13]: on USB alone the board lost power
     (reset "power on", RTC lost) about when TinyUSB started or the firmware switched the
     charger to 1 A, and U3 and D2 got hot. With the cell attached it runs stably in the
     1 A mode (MIDI mounted, charging, U3 warm, D2 only warmed by U3). Bring-up on USB
     alone (`assembly/bringup.md` 2–5) needs the cell on this board; whether the charger's
     battery detection without a cell is the cause is unverified.

## Ordering

27. Main board, Hall boards and contact panel at JLCPCB; buy PG2541-03-003P ahead.
    Unverified: whether the contact panel's second design costs extra.
    `contact_pcb/spec.md`.
