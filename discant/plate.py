#!/usr/bin/env python3
"""Puts the discant's printed parts on the Bambu Lab X2D's plate as 3MF files any slicer
opens, with ../key_proto/plate.py's writer: each part lying as printed (print.scad).

    python3 plate.py BUILD_DIR      reads BUILD_DIR/print_<part>.stl, writes
                                    BUILD_DIR/holder_test.3mf  the gauge's holder corner and
                                                               the bass's inner holders (the
                                                               cam's, the detent's) with one
                                                               cam lever, to try the fits first
                                    BUILD_DIR/test_print.3mf   the bushing's tubes, the screws'
                                                               holes (fit_test.scad) and the
                                                               self-tapping screws' joints
                                                               (screw_test.scad), the
                                                               spring's room (wider shrouds
                                                               and skirts), one plate
Each is written when its parts are built.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "key_proto"))
from plate import write_3mf     # noqa: E402

HOLDER_TEST = [("holder_test", 1, [(128, 140)]),
               ("inner_cam", 1, [(108, 110)]),        # the playing position's, with the cam's shoe
               ("inner_detent", 1, [(148, 110)]),     # the stored position's
               ("lever_one", 1, [(108, 85)])]         # one cam with its arm, for inner_cam

# [2026-12-06] one test print: on the left the bushing's tubes (12 sizes) and the screws' holes,
# level and upright (fit_test.scad); on the right the self-tapping screws' three joints, five
# pilot sizes each, with their spacers (screw_test.scad)
TEST_PRINT = [("tubes", 1, [(80, 200)]),         # 5 rows of tubes: y 160 .. 240
              ("screws_h", 1, [(80, 150)]),
              ("screws_v", 1, [(80, 135)]),
              ("keyboard", 1, [(190, 200)]),          # standing, its foot along y
              ("keyboard_spacer", 1, [(190, 180)]),
              ("pillars", 1, [(190, 162)]),
              ("cover_spacer", 1, [(190, 145)]),
              ("pads", 1, [(190, 128)]),
              ("board_spacer", 1, [(190, 112)]),
              # [2026-12-16] the spring's room: 4 tubes with wider shrouds, 12 caps for them
              ("springs", 1, [(80, 110)]),
              ("caps", 1, [(190, 70)])]

if __name__ == "__main__":
    build = sys.argv[1] if len(sys.argv) > 1 else "../build/discant"
    if os.path.exists(os.path.join(build, "print_holder_test.stl")):
        write_3mf(os.path.join(build, "holder_test.3mf"), HOLDER_TEST, build, "Discant holder test")
    if os.path.exists(os.path.join(build, "print_tubes.stl")):
        write_3mf(os.path.join(build, "test_print.3mf"), TEST_PRINT, build, "Test print: bushings and screws")
