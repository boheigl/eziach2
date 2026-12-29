#!/usr/bin/env python3
"""Arranges the prototype's printed parts on the Bambu Lab X2D's plate, as 3MF files any
slicer opens (../common/plate3mf.py): each part lying as printed (print.scad).

    python3 plate.py BUILD_DIR      reads BUILD_DIR/print_<part>.stl, writes
                                    BUILD_DIR/plate.3mf     everything for one prototype
                                    BUILD_DIR/fit_test.3mf  one tube, cap and collar, to try
                                                            the press fits first
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from plate3mf import write_3mf     # noqa: E402

PLATE = [  # part, count, centres
    ("tray",   1, [(70, 40)]),
    ("cover",  1, [(70, 100)]),
    ("board",  1, [(70, 155)]),
    ("cap",    8, [(150 + 22 * i, 40 + 22 * j) for j in range(2) for i in range(4)]),
    ("collar", 8, [(150 + 12 * i, 100 + 12 * j) for j in range(2) for i in range(4)]),
]
FIT_TEST = [
    ("tube",   1, [(118, 128)]),
    ("cap",    1, [(143, 128)]),
    ("collar", 1, [(160, 128)]),
]

if __name__ == "__main__":
    build = sys.argv[1] if len(sys.argv) > 1 else "../build/key_proto"
    write_3mf(os.path.join(build, "plate.3mf"), PLATE, build, "Key prototype 2 x 4")
    write_3mf(os.path.join(build, "fit_test.3mf"), FIT_TEST, build, "Key prototype fit test")
