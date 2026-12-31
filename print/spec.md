# Print plates of the real instrument

Every printed part of one instrument, turned as it prints and arranged on six plates for
the Bambu Lab X2D in PETG (Bambu PETG Basic [given 2026-12-31]). `make -C print -j6 bambu` writes them sliced to
`build/print/<plate>/<plate>_x2d.3mf` (about half a minute; Bambu Studio needed); `make -C print`
only the `<plate>.3mf` for any slicer. **Print the tests first** (`../TODO.md` 15a, 15b,
15d): the holders and the keys' fits are in these parts.

| Plate | Parts | Time, PETG [Bambu Studio's estimate, 2026-12-31] | Support |
|---|---|---|---|
| `discant_cover` | cover, diagonal | 6.4 h, 102 g | under the whole plate |
| `discant_housing` | housing, standing, diagonal | 3.4 h, 66 g | under the shelf and the gauge pad |
| `discant_keys` | 46 caps, 46 collars | 2.3 h, 39 g | none |
| `bass_case` | case, on its hand face | 4.9 h, 150 g | under the inner holders, the jack's saddle |
| `bass_covers` | cover, back cover, lever | 4.0 h, 92 g | none |
| `bass_keys` | 18 caps, 9 collars, 9 long collars | 1.2 h, 18 g | none |

**Settings:** as the prototype's (`../key_proto/spec.md`, Printing; `../common/bambu.py`), the two
covers with tubes at 0.12 mm layers throughout. The housing gets an 8 mm brim and slower
walls and infill (50 and 100 mm/s at most) over its whole height; the long collars a 3 mm brim.
Press "Slice plate" once in Bambu Studio before sending.

**Support** [found 2026-12-31, from slices of the STLs; the specs said none or little was needed]:

- **Discant cover:** the thumb bar's foot is level with the housing's bottom, so lying flat
  the cover stands on the foot (about 660 mm²) and its plate is 4.5 mm above the bed. All of
  it (about 13 000 mm²) is supported. That face lies on the board and the housing's rim:
  clean it of support remains, or the cover does not sit flat.
- **Discant housing:** on its front edge only a strip 1.6 mm wide touches the bed; the shelf
  beside it starts 2.5 mm up, the gauge pad 69 mm up, 4 to 5 mm out from the bottom. The
  pad's support stands on the bed and steadies the print on that side. Break-off ribs are not
  included.
- **Bass case:** the playing position's two inner holders start 29 mm up and stand 12 mm out
  from the wall; the start of the jack's saddle (6 mm²) hangs 0.4 mm free.

Support is enforced only there (`print.scad`, `support = true`), never automatic: automatic
support would also grow inside the keys' tubes. The G-code was checked: on the discant
cover no support above 4.32 mm. The same slices showed no other floating start over 0.6 mm²
except an edge on the back cover (2 mm², 0.2 thick, over the jack), left as it is; the rest
are bridges.

**Not tried yet:** none of these plates has been printed.

`plate.py` holds the arrangement, `print.scad` the orientations and the enforcers.
