#!/usr/bin/env python3
"""Writes the test prints' 3D view (test_view3d.html): plate.py's layouts of the test print
into the page's /*PLATES*/, then the parts by ../common/embed_parts.py.
usage: test_view.py BUILD_DIR OUT.html"""
import json, os, subprocess, sys

import plate     # (the one beside this file)

build, out = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
plates = {"test": [[p, c] for p, n, c in plate.TEST_PRINT]}
page = open(os.path.join(here, "test_view3d.html")).read().replace("/*PLATES*/{}", json.dumps(plates))
tmp = os.path.join(here, ".test_view3d.tmp.html")    # beside the page: embed_parts.py inlines viewer_nav.js from there
open(tmp, "w").write(page)
try:
    parts = sorted({p for v in plates.values() for p, c in v})
    subprocess.run([sys.executable, os.path.join(here, "..", "common", "embed_parts.py"), tmp, out] +
                   ["%s=%s" % (p, os.path.join(build, "print_%s.stl" % p)) for p in parts], check=True)
finally:
    os.remove(tmp)
