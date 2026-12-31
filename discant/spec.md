# Discant — design record

The discant (treble) side of the accordion: 46 Hall-sensor keys on one board, the
printed housing (a thin tray) under it, the cover plate with the keys' tubes and the
thumb bar over it, and the strain gauges with the contacts that link it to the bass.
The key itself is recorded in `../switch_hall/spec.md`, the board in
`../hall_pcb/spec.md`, the electronics in the bass (`../main_pcb/`, `../bass/spec.md`).

Numbers are tagged by where they come from: **[given]** stated by the user,
**[datasheet]** taken from a manufacturer's document, **[chosen]** a design
decision made here, **[estimated]** calculated rather than measured,
**[unverified]** still to be confirmed.

The board's outline, holes, wire pads and part bodies are not copied by hand: they
come from the routed KiCad board through `../hall_pcb/discant/board.scad` (written by
`../hall_pcb/export_scad.py`), which `hall.scad` includes for every part here.

The previous design (four stepped push-button boards, a housing with 46 guides and a
cover of four boxes) is in the git history.

---

## 1. Key layout [given]

**46 keys in four rows of 13, 12, 11 and 10**, 20 mm apart along a row. Row k is moved
by k × (10, 16, 3) mm: half a pitch along the row, 16 mm across it and 3 mm up, so the
rows climb towards +y. [given: the key positions of the earlier DiscantCase,
../shape/OrderOnShape20260107]

**One Hall-sensor board under all 46 keys** [given 2026-11-13] (`../hall_pcb/discant/`),
in the rows' slope plane: tilted up by atan(3/16) = 10.62° about x. Its top copper meets
every key's axis at the same height relative to the key (`key_ztop`, `hall.scad`), so
every key sees the same board under it, with a DRV5055 on its axis. Outline a trapezoid,
265.8 mm along the front edge, 186.2 along the back, 64.8 deep in its plane; 27 screw
holes on a 40 mm grid.

`hall.scad` defines the **slab frame** (X along the rows, Y up the slope in the board's
plane, W out of its top face) and maps it into the discant's frame (row 0, z up) with
`on_slab()`. Housing and cover are built in the slab frame.

The keys (`../switch_hall/`) stand entirely above the board: rod in a bronze bushing in
the cover's tube, cap on top, the magnet's collar below, spring round the tube.
`keys.scad` places all 46 at rest and pressed for the assembly and the 3D view.

## 2. Housing [given 2026-11-13: the cases as small as possible]

`housing.scad` → `housing.stl`: **one printed tray** under the board, in the slab frame
(`hall.scad`):

- **Floor** 1.2 mm thick, its top 0.3 mm under the tallest part on the board's
  underside [chosen]. Parts deeper than the rest stand into the floor, which is thinner
  under them: on this board the NAU7802 (`deep_parts`).
- **Rim** round the board up to its top face: 0.3 mm fit, 1.2 mm wall. Its outer face
  (and the cover plate's edge) follows the board's rounded corners, R 5.5; at the two front
  corners it is filled out square under the rounding's widest point, in line with the
  thumb bar's ends (`hall.scad` `case_shape2d()`) [given 2026-11-22].
- **What carries the board:** a ledge along its edge and a ⌀4.4 boss at every screw hole,
  from the floor up to the board's underside, clear of the parts' bodies. The bosses
  carry the ⌀1.6 pilots for the cover's screws (§3).
- **Thumb bar shelf** [given 2026-11-14: stiff enough]: along the tray's front face, at its
  bottom, a ledge 2.5 mm deep and 1.6 high. The thumb bar's back sits on it, so pressed
  down the bar bears on the tray, not only on the cover plate; pressed back, on the
  tray's front face.
- **Gauge pad** on the back face, with both gauges' outer holders growing out of it, and
  the channels for the wires (§7).
  Its block reaches 1 over the cover plate's back edge, a lip the cover goes under: 0.3 over
  the plate and round its edge (`cover_gap` in `housing.scad`) [given 2026-11-21: 0.01 and 0
  before]. Checked by moving the housing 0.05 against the cover in all six directions: the
  plate on the rim is the only contact left.
- **Shoulder strap's eyes** [given 2026-11-22: a strap for the right shoulder, on the
  discant, on the housing's back near both ends of the rows; slots as on the bass do not
  fit; then: carabiners; both eyes pulled towards (−1, −2), the upper (−X) and the lower
  (+X) alike, not mirrored]: the floor is 1.2 thick
  with 1.65 under the board, so nothing passes inside the tray; at the thumb bar's ends the
  first row's last caps stand right behind it. So on the tray's underside (the side to the
  body), in each front corner, a fin in the pull's plane, 4 thick, 24 long, standing 7.5
  out of the underside, with a slot 12 × 5 along the pull for the carabiner [assumed: wire
  up to 4 thick, gate opening 6 or more; given 2026-11-22: the slot longer than the ⌀5 hole
  first, so the carabiner goes in easily]; the carabiner hangs in line with the pull. 4.5 of
  material between the slot's front end and the fin's end along the pull. Each is as far out as the slanted side (2.5
  in) and the front face (Y −8) allow, both parallel, along (−1, −2) (`strap_bridges()` in
  `housing.scad`): the upper from X −115.7, Y 14.4 to its end at X −126.4, Y −7.1, the
  lower from X 116.8, Y 14.4 to its end at X 106.0, Y −7.1. Printed standing (Printing), the fin
  stands 27° off upright; its lower end (the pull's) is a 45° wedge, the slot's back end a
  teardrop with its tip up. A bar across the pull, as for a tab, would have lain 27° off level in
  the print. At 100 N on a hook [estimate, as the bass's strap]: about 3 MPa in shear
  between slot and end, a few MPa at the root (PETG). Played, they face the body, clear of
  the bass; stored, they are the package's back, 4.6 behind the deck's back face
  (`../assembly/spec.md`, Stored).
- **Size** (built STL, discant frame): x −131.3 … 131.3, y −11.3 … 87.6 including the
  gauge holders, z −11.2 (the strap's eyes) … 20.5.

## 3. Cover and mounting [given 2026-11-13: variant A, one flat plate on the tilted board]

`cover.scad` → `cover.stl`: a plate 2.4 mm thick [given 2026-11-14: 1.2 before] over board
and rim, in the slab frame. Nothing of it goes below the board's top face.

- At every key it carries the key's **tube and shroud** (`../switch_hall/key.scad`
  `tube_body()` / `tube_cut()`): the tube guides the plunger, the shroud hides the spring
  under the cap's skirt, and inside the shroud a level floor is the spring's seat,
  whatever the plate's tilt. A bore under each tube lets the bushing in from below.
- A 1.3 mm **recess over the wire pads** J1 … J3 for the solder joints (§6) [2026-11-26: was 0.8; with the wires modelled one by one their ends could stand only 0.4 over the board under it].
- **Assembly** (`../switch_hall/spec.md`): the cover lies on a jig whose pins reach into
  the tubes from below; plungers in from below, springs from above, caps pressed on.
  Off the jig the springs hold every plunger against its step, so the cover is one unit
  with all 46 keys. It goes onto the board in the housing.
- Held by **27 M2 × 6 countersunk brass machine screws** (DIN 965 CuZn, near the
  magnets [given 2026-11-15]; heads flush in 90° countersinks ⌀4 in the cover) on the
  board's 40 mm grid (`../hall_pcb/spec.md`), through cover (2.4) and board (1.67),
  ⌀2.2 clearance in both, into ⌀1.6 pilots in ⌀4.4 bosses of the housing. The screw
  cuts its own thread there, about 1.9 mm deep (bosses 1.65 plus the floor; the pilot
  stops 0.4 above the outside, M2 × 8 would go through). [chosen]
  - **Loads:** the springs push between seat and bushing, both in the cover, so they
    load no screw; a press pushes cover and board onto the bosses. Only the thumb
    bar's side loads (shear, spread over 27 screws) and lifting the discant by its
    cover pull or shear them. Pull-out about 100 … 200 N per screw [estimated].
  - **Pilot ⌀1.6** [given 2026-12-26: a screw stripped at 1.7 in the 8-key prototype;
    at 1.6 in the test print they still went in fairly well]. ⌀1.7 before [given 2026-11-15], as
    printed holes come out 0.1 … 0.2 under size and soft brass may tear in its slot.
  - **Tightening:** with two fingers on a small screwdriver, stop when the head is
    flush; the thread in the plastic strips long before the brass breaks. When
    reopened, turn each screw back until it drops into its thread before driving it,
    or every assembly cuts a new one.

### 3.2 Thumb bar [given: on the −y side]

Part of the cover, along its whole front edge. Its section is
`thumb_bar.scad`'s `thumb_profile()` (a straight back; one curve with two
lobes and a waist touching the back). Its parameters and place come from the thumb bar
of the earlier DiscantCase (`../shape/OrderOnShape20260107/DiscantCase - Case.step`,
converted with FreeCAD, cut at x −60). That section was put into row 0's frame by
matching the first row's cap tops (old caps tilted by atan(3/16); old cap top centre to
z 8 over hole 1), then the profile was fitted to its outer contour from the top down to
z −19 (the old foot below, which held the old cover, left out): 0.2 mm rms, 0.9 mm max.

- Profile: back 21.7, back angle 86.1°, small radius 1.2, large radius 20.6 (blend
  0.8). The defaults in `thumb_bar.scad` (40, 57°, 4, 15) only serve its own preview.
- Place, relative to the first row as fitted (hole axis y 0, caps ⌀15 with their front
  edge at y −7.5 and their top at z 8): the back upright at y −13.9, z −18.8 … +2.9 (top
  5.1 below the caps' top); the lobes out to y −15.0 at z +1.0 and −17.1; the waist
  touches the back at z −7.9. From the back to 0.4 mm in front of the caps (y −7.9) it
  is solid, so it overlaps the cover plate along its whole length.
- **It follows the keys' tops** [given 2026-11-13]: the Hall keys' caps stand higher
  (`key.scad` `key_cap_top()`), so the bar moves up with them by `tb_dz`.
- **7 mm under the caps** [given 2026-11-21]: the first row's cap tops stand 7.0 over the
  bar's top along the keys' axis (`tb_above`; 5.1 as fitted above). The whole bar, profile
  unchanged, sits 1.9 lower; its back still sits on the shelf. Its foot, which then reached
  1.8 below the tray's underside (0.1 above it before), is cut flush with it (W = `w_b`,
  in the slope's plane) [given 2026-11-21]. Only the gauge pad at the back reaches lower.
  The foot's front edge is rounded, R2 (`tb_round`) [given 2026-11-21]: over its lowest
  3 mm the bar's front stands back, 2.8 at the foot; above that the profile is unchanged.
- **Its ends one rounding with the case** [given 2026-11-22]: the bar ends at the case's
  sides, x ±131.26 (`case_x_max`: the widest point of the case's front corner rounding;
  3.4 shorter on each side than before), its outer end edges rounded in plan R 5.5
  (`tb_end_r`, as the case's corners; R 4 before). Under the bar the case's front corners
  are filled out square to that line (`case_shape2d()`, §2), so in plan the case's side
  runs on, round its corner, straight down the bar's end and round to the bar's front.
- **Ribs to the plate** [given 2026-11-21: a little stiffer, the keys must not strike, not
  bulky, nothing past the housing in x/y]: 6 thin triangular ribs (2 thick, `tb_rib_t`),
  each in the middle of a gap between the first row's keys (9 from either axis: clear of
  the caps, r 7.5, and the skirts, r 7.0), from the bar's back at its full height (14.05)
  down onto the cover plate at the keys' axes' line (`tb_web()`); only in the gaps with no
  cover screw under them (x −90, −50, −10, 30, 70, 110; the screws at Y −3.5 sit in the
  others). The bar's top stays 0.8 under the pressed caps' rims (underside 14.85). Played and stored it touches none of the bass's parts
  (solid intersection, 2026-11-21).
- **Never cut** [given 2026-11-14]: it keeps its whole profile over its whole length;
  the bass makes room for it (its box is longer, `../bass/layout.scad`).
- Its back sits on the housing's shelf (§2); the tray and the board stay whole, the bar
  ends at their front face. Fit [given 2026-11-21; 0 before]: 0.3 to the tray's front face
  and the shelf's front and ends (`tb_gap`, the case's fit), 0.1 over the shelf (`tb_gap_s`):
  the cover sits on the rim and the bosses, pressed hard the bar comes down onto the shelf.
- Printing: the bar makes the cover's front heavier; its foot stands
  4.5 mm below the plate's underside, so the plate prints on support (Printing).

## 4. Open points

1. **Plate fit** in the outer holders, 0.15 mm, printed in the housing (§7) [unverified].
   Print the test piece first (Printing): `make bambu` writes `holder_test_x2d.3mf`,
   one gauge's corner of the housing standing as in the whole print (outer holder with
   its slot, dowel pin holes, the stop's tongue, cut level in the pad), 47 × 11 × 30 mm,
   and beside it the bass's two inner holders [given 2026-11-22], the playing one with the
   cam's shoe and lugs and the stored one with the detent, each 23 × 15 × 21 mm standing
   on its bridge as in the bass's print, and one cam lever for the first (`lever_one`,
   upside down) [2026-11-25]. **First print (2026-11-22, the spring lock):** the plate
   rattled in both holders, across and sideways, the inner holder tipped on the W, and the
   lock's tongue neither clicked in nor held. Now crush ribs in both holders, the cam's
   clamp for playing and a 1.5 mm detent tongue for storing (`../strain_gauge/spec.md`).
   The bought plate should go in to the pad with a firm push and no play after; the pin
   then goes through. Into the cam's holder: the W from above, the axle (⌀2) through lugs
   and lever, an M2 × 3 grub screw into the shoe's hole (tap M2 first), then turn the screw
   until the lever snaps down firmly and the plate sits without play; it should not pull
   off by hand. Into the detent's: the tongues click in; it lets go to a firm pull (about
   15 N for one holder with its two [estimated]). Print with `make bambu` again.
2. **Support under the cover's plate** (Printing): whether it comes off cleanly [unverified].
3. **Standing print's stability** (below) [unverified]: 101 mm tall on a narrow edge.

## Printing [given 2026-11-20: standing, on a 256 × 256 bed (Bambu Lab X2D, PETG)]

- **Housing: standing on its front edge, the outer holders up, diagonal on the bed.**
  262.5 × 100 × 16 mm, too long for the bed lying straight; standing it takes
  about 190 mm along the diagonal, 101 mm high. Only a strip 1.6 mm wide touches the bed; the
  shelf (2.5 up) and the gauge pad (69 up) need support [found 2026-12-31] (`../print/spec.md`).
  - Why [computed from `housing.stl`]: lying flat, the holders stand 2.5 mm below the
    tray's bottom, so the whole bottom (about 17 500 mm² of overhang) would print on
    supports, and the plate's fit (0.15 mm a face) would lie in the layer height with the
    slots' roofs as bridges. Standing, both fitted sizes of the plate's slots lie in the
    plane of the layers (`../strain_gauge/spec.md` §8), holders and bottom grow without
    overhang, about 2 500 mm² of small overhangs are left (bosses, ledges), and the bottom
    stays flat and smooth. The overload stops' tongues stand out sideways there, so each
    has a 45° gusset under it (`gauge_link.scad`). On the holders' tips it would be top-heavy (the
    tray 100 mm up on two small feet).
  - Moving the plates' plane 2.5 mm so the holders are flush with the bottom (to print
    it flat) was weighed and not done: the measurement would not suffer (a few % of
    arm, set by calibration), but the plate's fit would then lie in the layer height,
    and the wire channels, pad, boss and the stored position would all change.
  - Against wobbling at the top, where the holders are: a wide brim (8–10 mm), slower
    outer walls in the top third, and a few break-off ribs at the sides, added in the
    slicer.
- **Cover: flat, underside down, diagonal** (271 × 73 × 29 mm, about 214 mm along the
  diagonal): the tubes up, leaning 10.6°. It stands on the thumb bar's foot, the plate
  4.5 mm over the bed: support under the whole plate, none in the tubes [found 2026-12-31;
  "the plate on the bed" before] (`../print/spec.md`). [2026-12-06: "top down" before, which meant this]
  **Smooth tubes and shrouds** [2026-12-13: the spring scraped audibly along the shroud's
  layer ridges]: in the slicer a height-range modifier at 0.12 mm layers from the plate's
  top up over the tubes (the rest at 0.2), scarf seam on the outer walls, outer walls at
  80 mm/s at most, the PETG dried; as `../common/bambu.py` does for the test prints.
  The bass's cover the same.
- **Test print** [given 2026-12-06: one print for both]: `make test_print_bambu` (about
  4 h 15 min, 61 g with the spring test, the tubes at 0.12 mm [2026-12-29]; `make test_view` shows it in 3D) puts
  the tests below on one plate, the fit test on the left, the screw test on the right, the
  spring test's tubes under the fit test and its caps under the screw test.
- **Fit test** [given 2026-12-06: the bushing did not go into a printed tube; the screws'
  holes to choose] (`fit_test.scad`), as the parts lie:
  - a piece of cover with 20 tubes (the real `tube_body()` / `tube_cut()`, leaning as in
    the cover): the bushing's way in ⌀5.20 / 5.30 / 5.40 / 5.50 across, its seat
    ⌀5.05 / 5.10 / 5.15 / 5.20 / 5.25 along, engraved on the top. Today's are 5.30 and 5.15 [2026-12-26]; 5.20 and 5.00 before.
    [2026-12-06: Bambu's forum measured PETG HF holes about 0.27 mm small (their wiki
    starts PETG's X-Y hole compensation at 0.1 a side); our prints run without it, so
    5.20 prints about 4.93 (the bushing sticks, as found) and 5.00 about 4.73 (0.32 too
    tight); the seat's row was 5.00 … 5.10 before. The compensation stays 0: it widens
    every hole, the gauge plates' slots too, which were fitted without it.] The way in
    must let the bushing (⌀5.05 measured) slide freely, the seat hold it with a firm press
    up against the rim. The tube's wall gets thinner with them (the tube was ⌀6.6 then, ⌀6.4 since 2026-12-26; the spring's inside 7.1): 0.65 at 5.30, 0.55 at 5.50;
    round the seat 0.67 at 5.25.
    **Result** [given 2026-12-26]: the bushings went into every size; chosen the middle, way in
    5.30 and seat 5.15, for reserve both ways [the hold in that tube still to be checked].
    If only a wider size works, the slicer's X-Y hole compensation is the other way out,
    as `../key_proto/spec.md` says.
  - the screws' holes in two blocks, the axes level (as the housing and the bass's deck
    print, standing) and upright (as the bass's pillars and the main board's pads): pilots
    ⌀1.6 / 1.7 / 1.8 for the brass screws to cut their own thread (P), holes ⌀3.0 … 3.3 for
    ⌀3.6 inserts (A: Ruthex, CNC Kitchen) and ⌀2.5 … 2.8 for ⌀3.0 inserts (B: Hanglife).
  The chosen sizes go into `../switch_hall/key.scad` (`bush_slip`, `bush_fit`), the
  housing's and the bass's `pilot_d`, or `../insert.scad`.
- **Spring test** [given 2026-12-16: on the key prototype the springs were too tight and
  scratched, where unknown] (`fit_test.scad` "springs", "caps"): printed holes come out
  about 0.27 small, so the spring's 0.3 a side in the shroud and the skirt's 0.3 round the
  shroud print about 0.15, less where the leaning tube's layers step.
  - 4 tubes in a piece of cover, as the cover prints, the shroud's inside
    ⌀8.60 / 8.90 / 9.20 / 9.50 (`shroud_gap` 0.30 … 0.75; 8.60 then, 9.40 since 2026-12-26), engraved in front;
    the bushing's way in 5.40 and seat 5.15 (glue the bushing if it is loose);
  - for each of them 3 caps, top down, the skirt's gap round the shroud 0.30 / 0.45 / 0.60
    (`skirt_gap`; 0.30 then, 0.70 since 2026-12-26; ⌀14 the most the cap allows), the shroud's and the skirt's
    inside engraved in the top.
  - The tube (⌀6.4 since 2026-12-26, 6.6 before, in the spring's ⌀7.1) is not varied: its wall round the bushing leaves no
    room. If the spring rubs on it, that shows on every tube.
  To try: bushing into the tube, a UY8-25 round it, the rod through the bushing and pressed
  into a cap (no glue), then press the cap fully down a few times, straight and at its edge,
  and let go: the spring must come back freely and not scratch; then the same with the
  next skirt. Note where it touches (spring in the shroud, skirt over the shroud, spring on
  the tube). The smallest sizes that run freely go into `../switch_hall/key.scad`
  (`shroud_gap`, `skirt_gap`).
- **Screw test** [given 2026-12-06: the self-tapping screws, with variants]
  (`screw_test.scad`): the three joints as built and
  as printed, each with pilots ⌀1.5 … 1.9, the size engraved beside each, with a spacer as
  thick as what the screw goes through, so it reaches as deep as in the instrument: the key
  boards' (a standing piece of floor with ⌀4.4 bosses; cover and board as one 4.07 plate;
  M2 × 6 brass, 1.9 into the pilot), the back cover's (⌀6 pillars; a 1.6 plate; M2 × 6,
  4.4 deep) and the main board's (the front wall with 0.47 pads; a 1.0 plate; M2 × 3 A2,
  2.0 deep). Each size: starts straight, cuts without force, holds by two fingers, and
  still holds after five times out and in. **Result** [given 2026-12-26]: ⌀1.7 fits well in
  every orientation, 1.6 fairly well; but one screw stripped at 1.7 in the 8-key prototype's
  board joint, only 1.9 deep: ⌀1.6 for the key boards (discant, bass, prototype), 1.7 stays for
  the main board; the back cover has inserts [2026-12-27].

## 5. Files

The sources lie in `discant/`. `make` (or `make -j`) in `discant/` builds every file
below into `build/discant/` at the top of the repository (not under version control),
rebuilding only what changed; it first has `../switch_hall/` build the key's parts and
`../strain_gauge/` the gauge's.

| File | Content |
|---|---|
| `hall.scad` | the board in the discant's frame (slab frame, `on_slab()`), the tray's dimensions and the thumb bar's shelf; shared by all parts here |
| `housing.scad`, `housing.stl` | the tray under the board: floor, rim, ledge and bosses, the shelf, the gauge pad with the outer holders and the wires' channels, the shoulder strap's eyes |
| `cover.scad`, `cover.stl` | the cover plate with the 46 keys' tubes and shrouds, the screw countersinks, the pads' recess and the thumb bar (§3.2) |
| `board.scad`, `board.stl`, `board_parts.stl` | the board's laminate with its holes, and the parts' bodies on its underside |
| `keys.scad`, `keys.stl`, `keys_down.stl` | the 46 keys in place, at rest and pressed (springs left out) |
| `gauge_link.scad`, `gauge_link.stl` | two strain gauges (plates) with their pins, the contact board, and the wires from contacts and gauges to the board's pads; the outer holders, pad, groove and channels are in the housing (§7) |
| `view3d.html`, `../common/embed_parts.py`, `../common/viewer_nav.js` | 3D view of the discant: board, parts, housing, cover, link and the keys, with Press, a section and gestures. `make` writes `build/discant/view3d.html` with every part embedded by `embed_parts.py`, one file that loads nothing else, so it also works in the claude.ai viewer on a phone |
| `print.scad`, `plate.py` | the housing as printed (standing, holders up) and its test piece `print_holder_test.stl` (Printing); `plate.py` puts the test piece on the X2D's plate, `holder_test.3mf` |
| `Makefile` | builds the files above; `make bambu` also the sliced Bambu Studio project `holder_test_x2d.3mf` (X2D, PETG, 0.2 mm; `../common/bambu.py`, needs the AppImage) |

## 6. The key board's bus [given 2026-11-13: one Hall-sensor board for all 46 keys; the electronics in the bass]

The four key boards, their 14-way FFCs, the per-board expanders (PCAL9555A,
20h…23h) and the hole behind the slanted face are gone; their last state is in the
git history.

- **The Hall-sensor board** (`../hall_pcb/discant/`) reads all keys with six ADS7128 at
  10h…15h, and the gauges with a NAU7802 at 2Ah [chosen 2026-11-15]. No connector: at
  the middle of its back edge three rows of wire pads, J1 (bus: INT, 3V3, SDA, SCL,
  GND) at X 0, J2 and J3 (each gauge's E+, middle, E−) at X ∓12.
- **Wires:** from the contacts and the gauges, through channels under the board's back
  edge and up through the pads, soldered on the top (`gauge_link.scad`: `contact_pts()`,
  `lead_pts()`). Lengths: the Wiring section of `../assembly/spec.md`.

## 7. Gauge and link to the bass module

`gauge_link.scad`. **Not final:** bodies are assumed sizes [unverified].

- **Bass module** [given]: separate, 2 × 9 keys (same closed contacts), with the
  battery, joined by a detachable connector that carries all cabling.
- **Force path** [given]: discant → gauges → connector → bass. Two gauges side by
  side [given], which also holds against torsion, central on the +y side [given]:
  x = ±25 [chosen; the outline's middle is −6.7]. Plates in the slope's plane
  [given; earlier the x/y plane]: tilted up by atan(3/16) = 10.62° about x, as the rows
  climb and the housing's bottom runs, about the middle of the pad's face; they sense
  force normal to that plane. So stored (`../assembly/spec.md`) they point straight up
  the bass, and played the discant's slope plane lies level.
- **Fixed side** [given: part of the 3D-printed housing, no screws]: a gauge pad,
  96 × 10.8 mm on the back face, a wedge whose face turns with the plates (4 mm thick at
  the bottom, 2 at the top), with both outer holders growing out of it,
  so housing, pad and holders are one print, out to y = 89.6. They reach past the
  bottom plane, which ends at the back face. Each plate slides into its holder from
  the far end, leads ahead of it, until its edge lands on the pad; then the inner
  holder; then a dowel pin ⌀1.5 × 10 across each jaw, four in all, keeps it in.
  [chosen] [unverified: the 0.15 mm plate fit, printed in the housing]
- **Inner holders** [given: the gauge is three parts; the inner holder is the bass's]:
  printed with the bass on one mount (`../bass/link.scad`); the bass slides them onto
  the plates' W and off again. The contacts are the spring-pin boards between the
  outer holders (below, and `../contact_pcb/`).
- **Reading:** each bridge reads moment, force × arm from the gauges (7 mm as
  designed; on the bass the hand's push acts about 56 mm away, `../bass/spec.md` §4). The sum follows the force, the difference the twist. Arm and the bass
  module's weight therefore enter the reading. [estimated: with two gauges full
  scale is about 2 × 1400 N·mm, so about 35 N at an 81 mm arm]
- **Readout** [given: housed, in the housing, no screws; chosen 2026-11-15: on the
  Hall-sensor board]: the NAU7802 for both half bridges sits on the key board's
  underside at the middle of its back edge (`../hall_pcb/spec.md` §3a); the link board
  in a pocket beside the pad, its lid and the plug from J1 are gone. Analog beside the
  board's digital parts is checked there. The pad now runs x = −46 … 46.
- **Wire ways:** the gauges' leads leave the plates towards the pad, into a 3.2 × 1.5 mm
  groove in it, open to the pad's face there (between the strips). From the groove at
  each plate's middle (x = ∓25) a channel 3 mm wide runs **straight**, slanting through pad
  and back wall under the board's back edge to under the pad row at x = ∓12 (about 15 mm
  of lead each), from 0.3 into the floor to just under the board: the gauge plane lies at
  the gap under the board, so the leads are pushed in where they leave the plate and come
  out under J2 / J3, go up through the pads and are soldered on the top. It passes the
  board's screw boss at x = ±20 0.13 clear and takes the ledge under the board's back edge
  from x ≈ ±10.5 to ±21. [2026-11-25: the channels were at x = ∓12, behind the strip, so
  the groove's turn into them lay in a closed tunnel, and the test print's three loose
  leads could not be threaded round it; then at ∓8 with a chamfer at the turn, still two
  turns out of sight.] Under the
  plates' edges the groove runs behind a 1 mm strip, the plates' stop; elsewhere it
  is open to the pad's face or the holders. The cover has a 1.3 mm recess over the
  pad rows for the joints. A gauge's three leads lie flat side by side (0.63 apart) and
  turn by 67° on their way down the groove: off the plate their row runs along x, into the
  slanting channel it runs across it, so none cuts across another's bend [2026-11-26: as a
  ring, then as an untwisted row, they touched where they leave the plate and at the turn].
  The NAU7802 (1.75 high) stands 0.4 into the tray's floor
  (0.8 left under it; `hall.scad` `deep_parts`).
- **Contacts** [given: closing as the bass slides on; chosen 2026-11-15: the pad half of
  `../contact_pcb/`]: a boss on the pad between the outer holders (10 × 7 mm, to y = 83.4
  in the gauge frame) carries a 1.6 mm board, 10 × 7 mm, with six gold pads ⌀2.2, 2 × 3
  at 2.54 across and 3.0 up, facing the bass's spring pins: 3.3 V, GND, SDA, SCL,
  INT, DET (tied to GND on the board: switches the bass's system on) [2026-11-25: nine
  pads, 10 × 9]. Five wires (3V3,
  GND, SDA, SCL, INT) are soldered to its back pads, in a 7.2 × 5.2 × 1.5 mm recess of the
  boss, and a ⌀2.2 bore down the boss leads them (a 1.3 mm bundle) into the
  pad's groove and straight on through the channel at x = 0 (which reaches on under the groove to its front, where the wires turn down into it [2026-11-26]) to the key board's J1
  (28 mm). The board is glued onto the boss, its edges flush with the boss's (the same
  outline): that locates it within a few tenths, and the pins' tips stay on the pads up
  to ±0.65 mm [given 2026-11-20: glue only; docs/review/contact_pcb.md MINOR 5].
  The latches in the inner holders carry the load, not the contacts.
  `../assembly/spec.md`, Contacts.
- **Overload stops** [given 2026-11-20: adjustable screw stops; replaces "no stop needed" of
  2026-11-15, which compared the push with the cells' 490 N and left out the arm]: a tongue
  on each outer holder's outboard face, in a slot of the bass's mount, with two grub
  screws set by load (`../assembly/spec.md`, Overload stops).

Checked by solid intersection (2026-11-15, with the NAU7802 on the board; control pair
overlapping): the wires touch only the pads they end at; housing, board, its parts and
cover are clear of each other. The paths of plates and inner holders into the outer
holders were checked before and are unchanged.
