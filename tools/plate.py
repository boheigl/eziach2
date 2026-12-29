#!/usr/bin/env python3
"""Arranges the tools on the Bambu Lab X2D's plate: BUILD_DIR/plate.3mf, through
../common/plate3mf.py.

    python3 plate.py BUILD_DIR      reads BUILD_DIR/print_<part>.stl
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from plate3mf import write_3mf     # noqa: E402

PLATE = [  # part, count, centres
    ("magnet_tray", 1, [(75, 60)]),
    ("rod_base",    1, [(60, 160)]),
    ("rod_guide",   1, [(150, 160)]),
    ("anvil",       1, [(175, 60)]),
    ("pusher",      1, [(225, 60)]),
    ("collar_pusher", 1, [(225, 100)]),
]

if __name__ == "__main__":
    build = sys.argv[1] if len(sys.argv) > 1 else "../build/tools"
    write_3mf(os.path.join(build, "plate.3mf"), PLATE, build, "Key assembly tools")
