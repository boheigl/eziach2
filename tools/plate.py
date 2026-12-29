#!/usr/bin/env python3
"""Arranges the tools on the Bambu Lab X2D's plate: BUILD_DIR/plate.3mf, through
../key_proto/plate.py's 3MF writer.

    python3 plate.py BUILD_DIR      reads BUILD_DIR/print_<part>.stl
"""
import os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "key_proto"))
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location("proto_plate", os.path.join(sys.path[0], "plate.py"))
proto = module_from_spec(spec)
spec.loader.exec_module(proto)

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
    proto.write_3mf(os.path.join(build, "plate.3mf"), PLATE, build, "Key assembly tools")
