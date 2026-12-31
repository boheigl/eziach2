#!/usr/bin/env python3
"""Puts the instrument's printed parts on the Bambu Lab X2D's plates (spec.md), through
../common/plate3mf.py, each part lying as printed (print.scad).

    python3 plate.py BUILD_DIR PLATE   reads BUILD_DIR/print_<part>.stl, writes
                                       BUILD_DIR/PLATE/PLATE.3mf
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from plate3mf import write_3mf     # noqa: E402


def grid(n, cols, x0, y0, pitch):
    return [(x0 + pitch * (i % cols), y0 + pitch * (i // cols)) for i in range(n)]


PLATES = {  # part, count, centres, True: with its support enforcers
    "discant_cover":   [("discant_cover", 1, [(128, 128)], True)],
    "discant_housing": [("discant_housing", 1, [(128, 128)], True)],
    "discant_keys":    [("cap", 46, grid(46, 10, 38, 40, 20)),
                        ("collar", 46, grid(46, 12, 45, 150, 15))],
    "bass_case":       [("bass_case", 1, [(128, 128)], True)],
    "bass_covers":     [("bass_cover", 1, [(128, 215)]),
                        ("bass_back_cover", 1, [(128, 128)]),
                        ("lever", 1, [(128, 45)])],
    "bass_keys":       [("bass_cap", 18, grid(18, 6, 78, 80, 20)),
                        ("collar", 9, grid(9, 9, 68, 150, 15)),
                        ("collar_long", 9, grid(9, 9, 68, 170, 15))],
}

if __name__ == "__main__":
    build, plate = sys.argv[1:3]
    for p in PLATES[plate]:
        assert p[1] == len(p[2]), p[0]
    os.makedirs(os.path.join(build, plate), exist_ok=True)
    write_3mf(os.path.join(build, plate, plate + ".3mf"), PLATES[plate], build, "Eziach " + plate.replace("_", " "))
