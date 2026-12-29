# Hall-sensor key — design record

The key of discant and bass. It replaced the earlier contact key (felt ring, washers on
copper half-rings; in the git history) and builds lower.
Tags: **[given]**, **[datasheet]**, **[chosen]**,
**[estimated]**, **[unverified]**.

`key.scad` is the source and asserts every check below; `viewer.html` (three.js)
rebuilds the same geometry from parameters copied at the top of its script.
**Change a value in both places.** `make` writes the parts to
`../build/switch_hall/`.

## 1. Requirements [given]

- Actuation point set by calibration, per key, **as early as possible** after the
  key leaves its rest (user, 2026-11-14): see §6.
- No click; force rising linearly with travel, like a spring.
- About 100 g at rest, "ideally not much more" at the bottom.
- Stroke 3 mm; it stays 3 mm (user, 2026-11-14, after a shorter stroke was
  offered for a steeper field at rest).
- As low as possible.
- A conventional spring under the cap (user, 2026-11-13). This replaced a
  first version with a pair of preformed CuBe2 leaves under the board: those
  reached 100 → 142 g at 19.6 mm height. It was never committed.

## 2. Principle [chosen]

The key works like a linear Hall-effect keyboard switch. Everything that moves
is above the board, and **the board has no key holes**.

- **Tube:** the cover plate (2.4 mm on the board's top, as in
  `../discant/cover.scad`) carries a fixed tube at every key, with a sintered bronze
  sleeve bearing (d3 × D5 × 4, oil-impregnated, stock; the bought ones measure D5.05
  [given 2026-11-26]) in it.
- **Plunger:** a stock dowel pin ISO 2338 ⌀3 h8 × 14, stainless A1, in every key (the
  bass's back row too) [given 2026-11-21: stock lengths, no cutting; given 2026-12-05: the
  discant's pins in the bass, 3 × 24 in the back row before], runs in the bushing; a printed collar on
  its lower end carries the magnet and the stop washer and touches nothing.
- **Bushing from below, against a rim** [given 2026-11-15]: the tube's lower bore
  (⌀5.3) lets the bushing slide in from below; it is pressed into its seat (⌀5.15) up
  against a 0.8 mm rim at the tube's top. At rest the spring pulls the collar up
  against the bushing (1.2 N, and a knock when a key is let go): the rim takes that
  by its shape, with no glue and no screw. Screwing from above, as on an acoustic
  Steirische, does not fit: the spring stands round the tube right up to the cap, so a
  plate over the tubes would cut through it.
- **Joints on the rod** [given 2026-11-15]: the rod is glued 2.7 mm deep
  into the cap (socket ⌀3.15 [2026-12-26: 2.95 before, every cap had to be drilled]; ⌀3.0 in the
  collar, which presses on well [given 2026-12-26]; 3.2 mm thick, 0.5 over the socket; 3 and 2.5 with the 13.8 mm rod cut
  from bar before 2026-11-21) and glued 1.5 mm deep into the collar (3.5 mm high, over the magnet's 1.5 and a 0.5 web; 3 with the 1 mm magnet before 2026-12-27). Both carry the spring's force at rest.
- **Spring:** a stock compression spring stands on a seat round the tube and pushes
  the cap up.

**Assembly of one key**, before the cover is screwed onto the board:

1. Take a dowel pin 3 × 14 (in every key); its ends come chamfered.
   Roughen both ends over about 3 mm (240 grit; the ground surface holds glue
   poorly) and degrease them with isopropanol; keep the middle, which runs in the
   bushing, smooth and clean.
2. Press and glue the rod into the cap's socket, square, down to the bottom.

   **Adhesive** [chosen 2026-11-15]: a slow 2-component epoxy, e.g. UHU plus endfest
   (about 90 min to work, firm after 12 h), for both joints. Slow, because one mix then
   does a whole cover and the spring holds the collar while it cures (step 6), and
   slow epoxies are the stronger. Not cyanoacrylate: thin, it creeps along the rod into
   the bushing and the stop washer and fixes the key. A small drop with a toothpick
   into the hole (not on the rod), squeeze-out wiped off. Glued length 2.7 mm in the
   cap, 1.5 mm in the collar (over the magnet's web): about 25 and 14 mm²,
   some 50 N at a few N/mm² on PETG, against 1.2 N and a knock. [estimated]

   **Or, with nothing to mix** [2026-11-23, to try on the prototype first]: a one-part MS
   polymer (hybrid) adhesive, e.g. UHU Max Repair or Pattex 100 % Repair Gel. Pasty, so it
   does not creep; it stays elastic and takes the knock; it holds on metal and most
   plastics, on PETG not yet tried. Weaker than epoxy, about 2–3 N/mm² [typical for MS
   polymers]: about 30 N in the collar's 14 mm², still far over 1.2 N; and the key pulls
   apart more easily (Taking a key apart, below). It cures with air moisture, slowly in
   the blind holes: leave the cover on its caps 1–2 days instead of 12 h. Not for the
   contacts' pad board (`../assembly/spec.md`, Contacts): its glue line must stay 0.1 mm
   thin and stiff; there epoxy, or a double-sided tape no thicker than about 0.1 mm.
3. Glue the magnet into the collar from below (a little slow epoxy in the pocket, the
   magnet pushed up against the web, the excess wiped off its face); every key with the
   same pole down (check against a marked magnet). [2026-11-26: the magnets measure ⌀3.1,
   the pocket is ⌀3.25, a slip fit; it was ⌀3.05, a press fit they did not go into.]
4. Cover upside down: the bushing into the tube from below, up against the rim.
5. Cover the right way up: the spring round the tube onto its seat, the O-ring into
   the cap's counterbore, the rod with the cap from above through the bushing.
6. Cover turned over onto its caps (the springs keep the keys at rest): wipe the rod's
   lower end with isopropanol [2026-11-23: it has just passed the oil-impregnated
   bushing, and epoxy holds poorly on oily steel; this joint carries the spring at rest],
   let it dry, then the stop washer over the rod's end (it holds itself), then the collar
   glued on until the rod sits on the web over the magnet. The spring pulls the collar against the
   bushing while the glue sets; no jig, but a pusher that takes the collar by its edge (`../tools/spec.md`). No glue may reach washer or bushing: little glue, in the collar's hole
   only. Leave the cover on its caps until the glue is firm (12 h).
7. When all keys are in: the cover onto the board, the brass screws (27 on the discant); then each key
   calibrated once at rest and once pressed.

**Taking a key apart** [2026-11-23] (to change a spring, a bushing or a damaged key): the
collar cannot be reached; it runs inside the tube's ⌀5.3 bore, its lower face 3.75 above
the tube's bottom at rest and still 0.75 pressed, and from below a drill meets the rod's
steel end first. Cutting the cap is awkward too: its skirt (⌀14.0, 0.8 wall, about 6.4
long) runs 0.8 round the shroud, so no jaw gets inside, and any cut through its 3.2 mm disc
ends at the steel rod. So the key is pulled apart [estimated, to try on the prototype]:

1. The cover off the board (the brass screws); the tubes are then open below.
2. Hold the cover and pull the cap straight up (flat pliers on its rim, a cloth between).
   The collar holds the rod through stop washer and bushing, so both glued joints are
   pulled: the collar's (1.5 deep, about 14 mm²) gives first, rather than the cap's (2.7
   deep, about 25 mm²), at some 50 N. The bushing is only pressed up against its rim
   (about 5 MPa in the rim's PETG; 4 before its hole went to ⌀3.8). Do not twist: rod and collar turn freely.
3. Rod and cap come out at the top, with spring and O-ring; collar, magnet and stop
   washer drop out below. Nothing is cut; clean the glue off the rod's end and the collar.
   Should the cap's joint give instead, the rod stays: pull it down and out with collar,
   magnet and washer (the collar passes the ⌀5.3 bore, the rod the bushing).
4. Only if pulling fails: heat. A soldering iron pressed through the cap's 0.5 mm roof
   onto the rod's end softens epoxy and PETG, and the spring helps lift the cap. A few
   seconds only: the rod carries the heat towards the magnet, and N52 loses strength for
   good above about 80 °C. The collar's 0.5 web between the rod's end and the magnet
   [2026-11-23] holds much of it back (PETG conducts heat poorly; not computed); the
   magnet comes out with the collar and can be replaced. To take the magnet out (it is glued), pierce
   the web from above (a needle or a ⌀2 pin through the rod's hole) and push it out; the
   collar is then lost. Taken apart normally, collar and magnet stay one unit.
5. Back together: the rod up through the bushing (from below with its collar, or from
   above with the cap), spring and O-ring on top, the missing part glued on as in steps
   2 and 6 above. A cap glued on last is pushed up off the rod by the spring: hold it
   down (a weight or a clamp) until the glue is firm (12 h).

A retaining ring instead of the glued collar (DIN 6799) does not fit [checked 2026-11-23]:
size 2.3 for a 3 mm shaft is ⌀6.3 outside, more than the tube (⌀6.4) leaves inside it; it
goes on sideways, but the rod's end never leaves the tube; and it would have to sit under
the collar, where the magnet is, with a groove turned into every dowel pin.
- **Sensor:** a linear ratiometric Hall sensor in SOT-23 (DRV5055A2,
  ±42 mT) sits on the board's **underside, exactly on the key's axis**, and
  senses through the board. A magnet magnetised along its axis is glued into
  the collar's lower face.
- **Stops**, both soft, so nothing clicks [given: user chose O-ring below,
  sheet washer above, 2026-11-13]. They replaced felt, which sets over time and
  is not available in these sizes:
  - **Bottom:** a stock O-ring, 4 × 1.5 (silicone, about 50 Shore A, or NBR
    70), lies in a 0.5 mm counterbore (⌀7.2) in the cap's underside round the
    pin. It stands 1 mm out and lands on the tube's top after 3 mm. It also
    centres the spring's top coil.
  - **Rest:** a washer punched with hollow punches from 1 mm silicone or PU
    sheet, ⌀4.5 / ⌀2.5. It sits slightly tight on the ⌀3 rod, rests on the
    collar and bears on the bushing's lower face.
    **Or a stock O-ring 2.5 × 1** [2026-11-23: no punching; NBR 70 or silicone]:
    1 mm high like the washer, so the rest position stays; stretched onto the ⌀3
    rod it sits tight and grows to about ⌀4.9 outside [estimated], 0.1 inside the
    tube's ⌀5.3 bore, and bears on the bushing's face (⌀3 … 5) as before. Its round
    section gives softer at first, if anything quieter on release. Not 3 × 1: ⌀5
    outside is too close to the bore's 5.2 and may rub. Whether it sets more than the
    sheet washer the prototype shows.
  - **Rest position drift:** if the washer sets over time, the key rests a
    little lower. The firmware should keep tracking each key's rest reading
    while the key is not pressed.

## 3. Geometry (key frame, at rest)

**One sensor board for the discant** [given, 2026-11-13]: `../hall_pcb/` lies in
the staircase's slope plane, tilted against every row by atan(3/16) = 10.6°.
`board_tilt` in key.scad lifts the collar by its radius × tan(tilt) = 0.43 mm, so
that its edge up the slope keeps 0.3 mm from the board, and lengthens the way to
the sensor through the board. The numbers below include it; the board is drawn
flat.

**Bass back row** [chosen]: the bass board lies flat under both rows
(`board_tilt = 0`) and the back row stands 10 mm higher. `riser` in key.scad
raises the stop washer, the bushing, the spring seat, the tube top and everything above
by that much, and the printed collar grows by it (⌀4.4 × **13.5** instead of 3.5; the rod
still glued 1.5 deep into its top, the magnet in its lower face); the magnet keeps its
place at the board. So the rod is the same 3 × 14 as everywhere [given 2026-12-05; it was
3 × 24, with collar, washer and bushing at the board], and everything from the stop washer
up is the front row's key, 10 mm higher; spring, stops, field and guide are the same
(cap top 30.6 instead of 20.6 above the board's middle). Taking such a key apart works
the same way. **Room round the long collar** [2026-12-05]: its lower end hangs 14.5 mm under
the bushing, so a collar glued 1° askew (0.23 mm) and the rod's play in the bushing
(about 0.1 mm there [estimated]) take up most of the 0.45 mm gap of the ⌀5.3 bore. Below
the spring seat the tube is solid out to the shroud (⌀11.0), so the bore opens to **⌀6.0**
there (0.8 gap, 2.1 mm wall), up to 1 mm under the seat (z 13.3), with a 45° lead-in back to
⌀5.3 for the bushing on its way up; only the collar's top 3.9 mm under the stop washer run
in ⌀5.3, where they hardly move sideways. The discant's and the bass's front row's 3.5 mm
collars hang only 4.5 mm under the bushing (about 0.08 mm sideways) and keep ⌀5.3. Only part that differs: 9 long collars. The Makefile builds
both rows as `bass0_*` / `bass1_*`.

| | z | |
|---|---|---|
| Board, no hole | −0.8 … 0.8 | |
| Hall sensor, underside | −1.935 … −0.835 | element assumed 0.55 below its mounting face [unverified; the datasheet's Figure 6-5 gives 0.65 ± 0.08 in the SOT-23, about 0.1 mm off, not acted on] |
| Cover plate | 0.8 … 3.2 | |
| Spring seat, between tube and shroud | 4.75 (§5) | |
| Tube ⌀6.4 [2026-12-26: ⌀6.6 before], its top edge drawn in to ⌀6.0 over 0.8: lower bore ⌀5.3, bushing seat ⌀5.15 [2026-12-26: ⌀5.2 and ⌀5.0 before], rim with ⌀3.8 [2026-12-26: ⌀3.4 before, printed under ⌀3] | 0.8 … 13.85; bushing 9.05 … 13.05, rim 13.05 … 13.85 | |
| Collar ⌀4.4 × 3.5 with magnet ⌀3 × 1.5 and a 0.5 web over it | 4.55 … 8.05 | 0.3 above the tilted board at its edge, lower stop |
| Rod ⌀3 × 14 (dowel pin) | 6.55 … 20.55 | 1.5 into the collar, 2.7 into the cap |
| Silicone washer ⌀4.5 / ⌀2.5 × 1 on the collar | 8.05 … 9.05 | upper stop |
| O-ring 4 × 1.5 in the cap | 16.85 … 18.35 | lands on the tube's top after 3 mm |
| Cap ⌀15 × 3.2, R0.5 | 17.85 … 21.05 | |

- **Height** from the cap top to the board's underside is **21.9 mm** on the discant
  (21.5 on the bass's flat board); 3.3 more than before the rim (0.8), the longer
  collar (1) and the thicker cap (1) [2026-11-15], 0.2 for the 14 mm dowel pin
  [2026-11-21] and 0.5 for the 1.5 mm magnet [2026-12-27]. Only the sensor (1.1 mm) is below
  the board.
- For comparison, the switch key is 27.1 mm (cap top to its guide tube's bottom),
  and the leaf version was 19.6 mm.
- Relative to its own board, the cap top stands 7.1 mm higher than with the
  switch key. The housing under the boards no longer needs key guides, so the
  staircase can be built correspondingly flatter.

## 3a. Hidden spring [given: user, 2026-11-13]

- **Skirt:** one piece with the cap, ⌀14.0 / ⌀12.4, reaching 7.3 mm below the
  cap's underside (6.4 on the discant).
- **Shroud:** on the cover plate, ⌀11.0 / ⌀9.4, 0.7 mm radially round the spring
  [given 2026-12-26: the quietest of four printed, ⌀10.1 … 11; ⌀10.8 / ⌀9.2 before; 2026-12-13: was ⌀10.2 / ⌀8.6, 0.3 round the spring; the spring scraped audibly along
  the printed wall].
- They never touch: 0.7 mm radial gap [given 2026-12-26: as wide as the ⌀15 cap allows;
  0.3, skirt ⌀13.0 / ⌀11.4, before], so a cap glued on askew by up to about 5° stays clear. At rest the skirt overlaps the shroud
  by 1 mm, so the spring is never visible.
- At the lower stop the skirt stays 0.3 mm above the cover.
- No extra height; the cap's ⌀15 footprint is unchanged.

## 4. Guide

- **One bushing is the whole guide** [given 2026-11-14]: steel in oiled sintered bronze,
  μ about 0.1 [estimated]. A press jams only beyond bush_l / (2 μ) = 20 mm off the
  axis, and still beyond 8 mm dry (μ 0.25); the cap's edge is at 7.5.
- The collar runs in the ⌀5.3 bore with 0.45 mm round it and touches nothing.
- The tube's wall is 0.62 mm round the bushing and 0.55 round the lower bore [2026-12-26, from
  the fit test; 0.8 and 0.7 before], where
  the spring stands round it; that part carries no load.

## 5. Spring

**A standard part** [given 2026-11-15: stainless, a standard spring, not a custom one;
UY8-25 with the lowered seat]: **Misumi UY8-25**, SUS304-WPB stainless, ⌀8
outside × 0.45 wire × 25 free length, closed ends, inside ⌀7.1, 12 coils (solid 5.4).
Cold drawn 304 is weakly magnetic (Misumi says so), far less than spring steel; the
per-key calibration takes the rest out (§6).

- **Seat** [given 2026-11-15]: a level floor between the tube (⌀6.4) and the shroud
  (⌀9.4), 13.1 mm under the cap's underside (`spring_rest`), so the force stays as
  chosen whatever the heights below. Since the rim, the longer collar and the thicker
  cap raised the cap by 2.8 mm, and the 1.5 mm magnet by 0.5 more, the seat stands 1.5 mm above the plate's top (z 4.75),
  about 3.1 mm of material under it at its thinnest. It may not come lower than
  0.8 mm above the board at its outer edge up the discant's slope (`seat_floor`,
  asserted); that limit was reached when the seat was a groove in the plate.
- **Centring boss** [2026-12-13]: round the tube's foot on the seat, ⌀6.8 × 1.0 with a
  0.4 × 45° chamfer at its top, 0.15 radially inside the spring [2026-12-26: ⌀6.9 × 1.5 before]. The bottom coil sits on
  it, so the spring stands on the axis at both ends (the O-ring centres the top) and
  cannot wander the tube's play out to the shroud. Before, it stood loose on the
  flat seat, leant (closed, unground ends) and scraped along the shroud's wall.
- **Room inside the spring** [given 2026-12-26: it rubs on its inside most]: 0.35 radially to
  the tube (0.25 before), and the tube's top edge drawn in, so no coil catches on it.
- **O-ring counterbore** ⌀7.1 (0.05 round the O-ring instead of 0.1), so it stays
  inside the spring and the top coil keeps its seat.

| | |
|---|---|
| Rate | 0.098 N/mm ±10 % [catalogue] |
| Length at rest / at the bottom | 13.1 / 10.1 mm (shortest working length 6.25 [catalogue]) |
| Force at rest → at the bottom | **119 → 149 g (+25 %)**, both halves [from the catalogue's rate; ±10 %] |
| Shear stress at the bottom | 310 N/mm², uncorrected |

Misumi's light series have one rate per size and free lengths in 5 mm steps, so the
force cannot be tuned finely. With this spring the seat sets the force: as high as the
old floor 139 → 169 g; on the plate's top 126 → 156 g; lower the floor gets too thin.
The neighbours (⌀8, seat as now): C-UV8-25 (0.4 wire, 0.049 N/mm) 70 → 84 g; C-UY8-20
(0.4 wire) 69 → 99 g. No stock spring of any maker searched gives about 100 g
with a flat rise in this room (Gutekunst's 4536 and Misumi's sizes, 2026-11-15): that
needs a soft spring heavily preloaded, wire 0.4 on ⌀8 (index 19), which no catalogue
keeps. The custom alternative: 0.4 × ⌀8 × 25 in 1.4310 with 7 active coils, 104 → 126 g
(+22 %).

Before: a spring-steel ⌀8 × 0.4 × 25 with 8 coils, 105 → 128 g (+22 %).

## 6. Sensor [estimated, field of a cylinder magnet on its axis]

- **Magnet:** ⌀3 × 1.5 N52 in the collar [given 2026-12-27: more signal at the top of
  the stroke; ⌀3 × 1 since 2026-11-23, ⌀3 × 1.5 before that]. About a third more field
  change at rest than ⌀3 × 1. It sits in the collar's lower face, as near the sensor as
  before, a printed web 0.5 over it, and the rod on the web; the collar is 0.5 longer for
  it, so bushing, cap and all above stand 0.5 higher. The web helps: pushing the collar on until the rod sits presses on PETG, not on the
  brittle sintered magnet; the glue stays off the magnet; the rod sits at the same depth
  whatever the magnet's tolerance; and it keeps a soldering iron's heat from the magnet
  (Taking a key apart). Its
  lower face is 6.0 mm from the sensor element at rest and 3.0 mm at the bottom (along
  the axis, through the tilted board).
- **Field:** discant 8.1 mT at rest, 41.9 mT at the bottom (the magnets' measured ⌀3.1;
  5.9 and 32.4 with ⌀3 × 1), just inside the DRV5055A2's ±42 mT
  range; the bass, its board flat, the magnet 0.45 closer: 9.9 and 58.6 mT, past 42 mT in
  the last 0.45 mm of the stroke (0.1 with ⌀3 × 1), where the sensor clips [chosen 2026-11-26: the A2, twice
  the A3's 15 mV/mT; the A3 (±85 mT) kept on 2026-11-23 for its margin. The clipping is
  harmless: the keys switch at the top (`../firmware/spec.md` §3); key.scad checks the
  range up to 80 % of the stroke, 90 % with ⌀3 × 1].
- **Calibration:** the field rises monotonically but not linearly with travel.
  The firmware stores each key's rest and bottom readings and maps the reading
  back to travel. Switching itself does not use it [given 2026-11-20]: a key goes
  on a fixed number of ADC counts above its rest reading and off below a smaller one,
  so it switches at the top of the stroke whatever happens at the bottom (see Early
  actuation; `../firmware/spec.md` §3).
- **Early actuation:** at rest the field rises by 3.5 mT/mm on the discant, 4.5 on the bass
  (2.6 and 3.4 with ⌀3 × 1);
  0.1 / 0.2 / 0.5 mT above the rest reading are reached after 29 / 57 / 138 µm
  on the discant (38 / 75 / 181 with ⌀3 × 1). One ADC step (12 bit, DRV5055A2 at 3.3 V) is about 0.027 mT, about
  8 µm here. The limit is
  not the field but noise, temperature drift and how exactly the key returns to
  its rest on the soft washer: the firmware tracks each key's rest reading while
  the key is up and triggers a little above it, e.g. on at 0.15 mm and off at
  0.08 mm. How small this can be is to be measured on a prototype. [estimated]
- **Iron near the magnet:** spring, screws and the pads' finish bend the field a little,
  the same way at every press; the per-key calibration takes it out. To keep it small:
  a stainless spring (§5), brass screws in the key boards (`../hall_pcb/spec.md`), and
  HASL rather than ENIG (its nickel) on the sensor boards [chosen 2026-11-15].
- **Crosstalk:** pressing a neighbour on the same board (20 mm away) changes the
  reading by 0.04 mT, under 0.1 % of the swing. It can be ignored.
- **Supply:** the DRV5055 draws 2 mA typical, 4 mA maximum at 3.3 V, continuously
  [datasheet: SBAS640C, 5.5]: 64 sensors 130 … 260 mA, budgeted on the main board
  (`../main_pcb/spec.md`).
- **Noise:** 0.2 mT peak to peak at 3.3 V [datasheet], about 4 ADC steps or 60 µm of
  travel at rest; switch on the ADS7128's averaging (OSR) to trigger near rest.
- **Electronics:** each board needs 13 analog inputs, from an MCU or ADCs on the
  I²C bus, in place of the PCAL9555A. Still open.

## 7. Checks

**Asserts in key.scad:**
- Guide span against the cap's radius (jamming).
- Spring length at the bottom against its minimum; spring has preload.
- Tube against the spring's inside; tube walls.
- O-ring inside the spring, landing on the tube; washer meets the step and clears the bore.
- Magnet fits the collar; field within the sensor's range.
- Cap against the next board's front edge and against the next board's caps.

**Collision checks on the STLs:**
- **Within the key, at rest and at the lower stop:** the parts touch only at the
  two stops, as intended (the washer also grips the pin). The spring is clear
  of the tube, the plunger, the cap and the O-ring.
- **In the staircase:** cap, plunger, spring, tube with cover plate, sensor
  and board of one key were checked against every part of the keys at
  (±10, 16, 3) and (0 / ±20, 32, 6), each at rest and at the lower stop
  (540 pairs). Nothing overlaps.
- **Control:** a part against itself overlaps, as it should.
