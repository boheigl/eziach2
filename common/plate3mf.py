"""Writes 3MF files any slicer opens (OrcaSlicer, Bambu Studio, PrusaSlicer) with printed
parts arranged on the Bambu Lab X2D's plate: one object per part, already lying as printed,
set on the bed and placed. Used by the plate.py of ../key_proto/, ../discant/, ../tools/ and ../print/.

    write_3mf(path, layout, build, title)
        layout  [(part, count, [(cx, cy), ...]), ...]; each part from build/print_<part>.stl
                a fourth value True adds build/print_<part>_support.stl, volumes in the part's
                place, as a second mesh of the object, <part>_support; bambu.py makes it the
                object's support enforcer. Another slicer takes it for a solid: set it there

Plate: the X2D's main nozzle prints 256 x 256 (the left part of the plate is the second
nozzle's too; these plates use only one). Positions are part centres in mm, origin at the
plate's front left corner.
"""
import os, struct, zipfile
from xml.sax.saxutils import escape

BED = 256


def read_stl(path):
    """Triangles of a binary or ASCII STL, as lists of three (x, y, z)."""
    data = open(path, "rb").read()
    if data[:5] == b"solid" and b"facet" in data[:400]:
        v = [tuple(float(c) for c in line.split()[1:4])
             for line in data.decode().splitlines() if line.strip().startswith("vertex")]
    else:
        n = struct.unpack("<I", data[80:84])[0]
        v = []
        for i in range(n):
            f = struct.unpack("<9f", data[84 + 50 * i + 12: 84 + 50 * i + 48])
            v += [f[0:3], f[3:6], f[6:9]]
    return [v[i:i + 3] for i in range(0, len(v), 3)]


def mesh_xml(tris, place=None):
    """Vertices (shared, set on the bed and centred in x, y; or as the triangles `place`) and triangles."""
    xs, ys, zs = ([p[i] for t in place or tris for p in t] for i in range(3))
    dx, dy, dz = -(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs)
    index, verts, faces = {}, [], []
    for t in tris:
        ids = []
        for p in t:
            key = (round(p[0] + dx, 5), round(p[1] + dy, 5), round(p[2] + dz, 5))
            if key not in index:
                index[key] = len(verts); verts.append(key)
            ids.append(index[key])
        if len(set(ids)) == 3:
            faces.append(ids)
    size = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
    xml = ["<mesh><vertices>"]
    xml += ['<vertex x="%g" y="%g" z="%g"/>' % v for v in verts]
    xml.append("</vertices><triangles>")
    xml += ['<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in faces]
    xml.append("</triangles></mesh>")
    return "".join(xml), size


def write_3mf(path, layout, build, title):
    objects, items = [], []
    for oid, (name, count, centres, *support) in enumerate(layout, start=1):
        tris = read_stl(os.path.join(build, "print_%s.stl" % name))
        xml, size = mesh_xml(tris)
        for cx, cy in centres:
            assert size[0] / 2 <= cx <= BED - size[0] / 2 and size[1] / 2 <= cy <= BED - size[1] / 2, \
                "%s off the plate at (%g, %g)" % (name, cx, cy)
        if support and support[0]:
            sup, _ = mesh_xml(read_stl(os.path.join(build, "print_%s_support.stl" % name)), tris)
            a, b = 1000 + 2 * oid, 1001 + 2 * oid
            objects.append('<object id="%d" name="%s" type="model">%s</object>' % (a, escape(name), xml))
            objects.append('<object id="%d" name="%s_support" type="model">%s</object>' % (b, escape(name), sup))
            xml = '<components><component objectid="%d"/><component objectid="%d"/></components>' % (a, b)
        objects.append('<object id="%d" name="%s" type="model">%s</object>' % (oid, escape(name), xml))
        items += ['<item objectid="%d" transform="1 0 0 0 1 0 0 0 1 %g %g 0"/>' % (oid, cx, cy) for cx, cy in centres]
        print("  %-7s %d x  %.1f x %.1f x %.1f mm" % (name, count, *size))
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             '<metadata name="Title">%s</metadata><resources>%s</resources><build>%s</build></model>'
             % (escape(title), "".join(objects), "".join(items)))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8"?>\n'
                   '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
                   '</Types>')
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8"?>\n'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
                   'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model", model)
    print("wrote", path)
