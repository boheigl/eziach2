# Key assembly tools

Three printed tools for the keys (`../switch_hall/spec.md` §2) [given 2026-12-24]. They fit
discant and bass; `tools.scad` takes every size from `../switch_hall/key.scad` and asserts
the clearances. Tags as in `../switch_hall/spec.md`. **None of them has been printed or
tried yet**: try them on the 8-key prototype (`../key_proto/`) first.

`make -C tools` writes `../build/tools/plate.3mf` (all five parts, one plate);
`make -C tools bambu` the sliced X2D project `plate_x2d.3mf`. PETG, 0.2 mm layers, no
support, every part as it lies.

| Part | Needs besides the print |
|---|---|
| pusher | 1 dowel pin 3 × 14, glued in |
| anvil | – |
| magnet tray | 73 magnets ⌀3 × 1, glued in: 55 for the short collars, 18 for the 9 long ones (fill only as many places as you want to use) |
| rod base, rod guide | 1 bronze bushing 3 × 5 × 4 per place used, up to 16 |

Magnets: 200 bought, 64 in the keys and 8 in the prototype leave 128. The guide's
bushings can be ones meant for the keys: press them out again when the rods are done.

## Pusher and anvil: bushing into the tube

Make once: the pin glued into the stem down to the bottom; 7 mm stay out as the pilot.

1. Anvil on the table. Cover upside down over it, the tube's end in the anvil's pocket. The
   pocket is round the key's axis, so the discant's cover leans by 10.6°. Hold it there.
2. Drop the bushing into the bore from above; it slides to its seat.
3. Pusher in, pilot through the bushing and into the anvil's hole, and press until it
   stops. The anvil carries the 0.8 mm rim, so press only with the tube standing in it.
   The force is about 100 N at most [estimated].

The stem (⌀4.8) reaches the bass's back row, 10 mm deeper; there and at the discant's
thumb bar the knob stays clear of the cover.

## Magnet tray: magnets into the collars

Every place has fixed magnets that pull the loose one down against the collar's web, the
right way up. A magnet the wrong way round is pushed out, so it shows at once.

Make once: the bought magnets come as a stick, all lying the same way. Mark one end of the
stick, and mark each magnet's same face before sliding it off. Glue them in with slow epoxy, flush:

- **short collars** (55 wells): mark **up**;
- **long collars** (the raised block, two small pockets beside each well): mark **down**.
  They lie beside the collar's magnet instead of under it, so they must be the other way
  round for the same result.

Let the glue set, then check with one loose magnet: over every well it is drawn in with
its mark up.

Use: collars in, magnet pocket up; a little slow epoxy in each pocket; magnet in with
plastic or brass tweezers (steel ones hold it); wipe off the excess; 12 h. The collars
stand 1.4 mm (long ones 1.25) out of the tray, so the magnet's joint is above it. Glue that runs
down the collar would stick it to the tray.

Pull on the loose magnet [computed, charged-disc model, N52]: about 0.14 N or more in the
short wells, about 0.09 N in the long ones; its weight is 0.0006 N.

## Rod base and guide: rod into the cap

Make once: press a bushing into each hole of the guide, on a flat table, flush on both
faces.

1. Caps top down into the base. They have 0.2 mm of play all round and find their place
   under the rod.
2. A small drop of slow epoxy into each socket with a toothpick.
3. Guide on the four posts, **rings down** (the skirts reach into them).
4. Rods (ends roughened and degreased) through the bushings into the sockets; press each
   down with something flat until it stops. About 0.4 mm then stand out of the guide; more
   means that the rod is not at the bottom.
5. Lift the guide off once, wipe any squeezed-out glue from the O-ring's counterbore, put
   it back. 12 h, then guide off, caps out.

The angle comes from the bushing's 4 mm on the rod, parallel to the base. The bushings leave
oil on the rod's free end: wipe it before the collar is glued on, as the key's own
bushing requires anyway.

## Checked [2026-12-24]

By solid intersection of the built STLs, controls overlapping: pusher and anvil at all 46
keys of the discant's cover and all 18 of the bass's; discant and bass caps with rod, base
and guide; a short collar in the tray. The magnets' pull was computed, not measured.
