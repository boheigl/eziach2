#!/usr/bin/env python3
"""Puts the discant's printed parts on the Bambu Lab X2D's plate as 3MF files any slicer
opens, with ../key_proto/plate.py's writer: each part lying as printed (print.scad).

    python3 plate.py BUILD_DIR      reads BUILD_DIR/print_<part>.stl, writes
                                    BUILD_DIR/holder_test.3mf  the gauge's holder corner and
                                                               the bass's inner holders (the
                                                               cam's, the detent's) with one
                                                               cam lever, to try the fits first
                                    BUILD_DIR/fit_test.3mf     the bushing's tubes and the
                                                               screws' holes (fit_test.scad)
                                    BUILD_DIR/screw_test.3mf   the self-tapping screws' joints
                                                               (screw_test.scad)
Each is written when its parts are built.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "key_proto"))
from plate import write_3mf     # noqa: E402

HOLDER_TEST = [("holder_test", 1, [(128, 140)]),
               ("inner_cam", 1, [(108, 110)]),        # the playing position's, with the cam's shoe
               ("inner_detent", 1, [(148, 110)]),     # the stored position's
               ("lever_one", 1, [(108, 85)])]         # one cam with its arm, for inner_cam

# [2026-12-06] the bushing's tubes (12 sizes) and the screws' holes, level and upright (fit_test.scad)
FIT_TEST = [("tubes", 1, [(128, 140)]),
            ("screws_h", 1, [(128, 95)]),
            ("screws_v", 1, [(128, 75)])]

# [2026-12-06] the self-tapping screws' joints, five pilot sizes each, and their spacers (screw_test.scad)
SCREW_TEST = [("keyboard", 1, [(128, 150)]),          # standing, its foot along y
              ("keyboard_spacer", 1, [(128, 125)]),
              ("pillars", 1, [(128, 105)]),
              ("cover_spacer", 1, [(128, 85)]),
              ("pads", 1, [(128, 68)]),
              ("board_spacer", 1, [(128, 50)])]

if __name__ == "__main__":
    build = sys.argv[1] if len(sys.argv) > 1 else "../build/discant"
    if os.path.exists(os.path.join(build, "print_holder_test.stl")):
        write_3mf(os.path.join(build, "holder_test.3mf"), HOLDER_TEST, build, "Discant holder test")
    if os.path.exists(os.path.join(build, "print_tubes.stl")):
        write_3mf(os.path.join(build, "fit_test.3mf"), FIT_TEST, build, "Discant fit test: tubes and screws")
    if os.path.exists(os.path.join(build, "print_keyboard.stl")):
        write_3mf(os.path.join(build, "screw_test.3mf"), SCREW_TEST, build, "Screw test: self-tapping M2, five pilots")
