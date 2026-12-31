#!/usr/bin/env python3
"""Turns plate.3mf and fit_test.3mf into Bambu Studio projects for the Bambu Lab X2D in
PETG, sliced, so they open without the "not from Bambu Lab" note and print as they are.

    python3 bambu.py BAMBU BUILD_DIR [NAME ...]

BAMBU is the Bambu Studio AppImage, an extracted one's AppRun (or a link to it), or "flatpak" for the Flathub app com.bambulab.BambuStudio
[2026-11-22: the AppImage wants ffmpeg 7 and WebKitGTK, which Ubuntu 24.04 lacks]. The
Flatpak's bambu-studio is run directly with its runtime's loader and libraries, not through
`flatpak run`, which needs user namespaces and a D-Bus session (both missing in containers).

Takes the system profiles out of Bambu Studio (its profiles inherit from one
another; the command line wants them whole), lays the spec's settings over the process
(spec.md, Printing), and has Bambu Studio's command line load each 3MF, keep its layout,
slice it and save it as a project: BUILD_DIR/<NAME>_x2d.3mf for each BUILD_DIR/<NAME>.3mf
(default plate and fit_test; ../discant/Makefile passes holder_test).

Smooth walls for the springs [2026-12-13: the spring scraped audibly along the shroud's
printed wall]: a scarf seam on the outer walls (the surface of every hole too) instead of
a seam's ridge, outer walls at no more than OUTER_WALL_SPEED, and the objects with the keys'
tubes and shrouds (TUBE_OBJECTS) at TUBE_LAYER, half the steps of the 0.20 layers. A
per-object layer height is read only from Bambu Studio's own projects, so those plates are
sliced twice: once as they come, then again from that project with the objects' layer
height set in its model_settings.config. So are plates whose objects have settings of
their own (OBJECT_SET) or support enforcers (SUPPORT_SET).

The command line leaves the plate's printer_model_id empty (the G-code itself names the
X2D); pressing "Slice plate" in Bambu Studio before sending fills it, as for any project.
"""
import glob, json, os, re, subprocess, sys, zipfile

MACHINE  = "Bambu Lab X2D 0.4 nozzle"
PROCESS  = "0.20mm Standard @BBL X2D"
FILAMENT = "Bambu PETG Basic @BBL X2D 0.4 nozzle"   # [given 2026-12-31; PETG HF before, an assumption]
# the spec's settings over the system process [chosen, spec.md]
PROCESS_SET = {
    "wall_loops": "3",
    "top_shell_layers": "5",
    "bottom_shell_layers": "5",
    "sparse_infill_density": "25%",
    "sparse_infill_pattern": "gyroid",
    "enable_support": "0",
    "seam_position": "aligned",
    "enable_prime_tower": "0",       # one filament
    "curr_bed_type": "Textured PEI Plate",
    # [2026-12-13] scarf seam on the outer walls; the process's setting counts only with the override
    "seam_slope_type": "external",
    "override_filament_scarf_seam_setting": "1",
}
OUTER_WALL_SPEED = 80    # mm/s, every extruder variant (the profile's 200 / 500; 50 stays 50)
# objects (the plate.py files' part names) that carry the keys' tubes and shrouds, and their layer height
TUBE_OBJECTS = {"cover", "tube", "tubes", "springs", "discant_cover", "bass_cover"}
TUBE_LAYER = "0.12"
# objects with settings of their own (../print/): a brim for what stands on a narrow foot
OBJECT_SET = {
    "discant_housing": {"brim_type": "outer_only", "brim_width": "8"},
    "collar_long":     {"brim_type": "outer_only", "brim_width": "3"},
}
# objects with support enforcers (plate3mf.py): support there and nowhere else
SUPPORT_SET = {"enable_support": "1", "support_type": "normal(manual)"}
# plates printed slower than the process, mm/s at most: the housing stands 101 tall on a narrow edge
PLATE_SPEED = {"discant_housing": {"outer_wall_speed": 50, "inner_wall_speed": 100, "sparse_infill_speed": 100,
                                   "internal_solid_infill_speed": 100}}


def profiles(root):
    idx = {}
    for kind in ("machine", "process", "filament"):
        for f in glob.glob(os.path.join(root, kind, "**", "*.json"), recursive=True):
            try:
                j = json.load(open(f))
            except ValueError:
                continue
            if "name" in j:
                idx[j["name"]] = j
    return idx


def flat(idx, name):
    """The preset with everything it inherits, its own values last."""
    j = idx[name]
    out = flat(idx, j["inherits"]) if j.get("inherits") else {}
    out.update(j)
    return out


def flatpak_files(ref):
    loc = subprocess.run(["flatpak", "info", "--show-location", ref], capture_output=True, text=True, check=True)
    return os.path.join(loc.stdout.strip(), "files")


def studio(bambu, work):
    """The command that runs Bambu Studio, and its BBL profiles' folder."""
    if bambu == "flatpak":
        app = flatpak_files("com.bambulab.BambuStudio")
        meta = open(os.path.join(os.path.dirname(app), "metadata")).read()
        runtime = flatpak_files(re.search(r"^runtime=(.*)/(.*)/(.*)$", meta, re.M).expand(r"\1//\3"))
        libs = ":".join(os.path.join(d, s) for d in (app, runtime) for s in ("lib", "lib/x86_64-linux-gnu"))
        loader = os.path.join(runtime, "lib", "x86_64-linux-gnu", "ld-linux-x86-64.so.2")
        return [loader, "--library-path", libs, os.path.join(app, "bin", "bambu-studio")], \
            os.path.join(app, "share", "BambuStudio", "profiles", "BBL")
    real = os.path.realpath(bambu)
    if os.path.basename(real) == "AppRun":        # an AppImage already extracted (squashfs-root/AppRun)
        return [bambu], os.path.join(os.path.dirname(real), "resources", "profiles", "BBL")
    subprocess.run([bambu, "--appimage-extract", "resources/profiles/BBL/*"], cwd=work,
                   check=True, stdout=subprocess.DEVNULL)
    return [bambu], os.path.join(work, "squashfs-root", "resources", "profiles", "BBL")


def main(bambu, build, names=("plate", "fit_test")):
    work = os.path.join(build, ".bambu")          # the extracted profiles and the whole presets
    os.makedirs(work, exist_ok=True)
    run, bbl = studio(bambu, work)
    idx = profiles(bbl)

    machine = flat(idx, MACHINE)
    process = flat(idx, PROCESS)
    filament = flat(idx, FILAMENT)
    process.update(PROCESS_SET)
    process["outer_wall_speed"] = ["%g" % min(float(v), OUTER_WALL_SPEED)
                                   for v in process["outer_wall_speed"]]
    filament["filament_scarf_seam_type"] = ["external"]   # the same, should the filament's count
    # whole presets, marked as the user's own based on the system ones
    for p, name, base in ((machine, MACHINE, MACHINE), (process, PROCESS + " - " + os.path.basename(build).replace("_", " "), PROCESS),
                          (filament, FILAMENT, FILAMENT)):
        p["name"] = name
        p["from"] = "User" if p is process else "system"
        p.pop("inherits", None)
        if p is process:
            p["inherits"] = base
    paths = {}
    for key, p in (("machine", machine), ("process", process), ("filament", filament)):
        paths[key] = os.path.join(work, key + ".json")
        json.dump(p, open(paths[key], "w"), indent=1)

    def slice_(src, dst, settings=True):
        cmd = run + ["--debug", "2"]
        if settings:
            cmd += ["--load-settings", paths["machine"] + ";" + paths["process"],
                    "--load-filaments", paths["filament"]]
        cmd += ["--arrange", "0", "--orient", "0",
                "--slice", "0",
                "--outputdir", build, "--export-3mf", dst,
                os.path.join(build, src)]
        if os.path.exists(os.path.join(build, dst)) and src != dst:
            os.remove(os.path.join(build, dst))
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(os.path.join(build, dst)):
            sys.stderr.write(r.stdout[-3000:] + r.stderr[-3000:])
            sys.exit("Bambu Studio failed on %s (exit %d)" % (src, r.returncode))

    for src, dst in ((n + ".3mf", n + "_x2d.3mf") for n in names):
        print("  BAMBU   ", os.path.join(build, dst), flush=True)
        own = dict(process)
        for key, top in PLATE_SPEED.get(src[:-4], {}).items():
            own[key] = ["%g" % min(float(v), top) for v in process[key]]
        json.dump(own, open(paths["process"], "w"), indent=1)
        slice_(src, dst)
        tmp = dst.replace(".3mf", "_layers.3mf")
        if set_objects(os.path.join(build, dst), os.path.join(build, tmp)):
            slice_(tmp, dst, settings=False)
            os.remove(os.path.join(build, tmp))


def set_objects(project, out):
    """Copies the project with its objects' own settings (TUBE_LAYER on TUBE_OBJECTS, OBJECT_SET,
    the support enforcers); False if no object has any."""
    z = zipfile.ZipFile(project)
    cfg = z.read("Metadata/model_settings.config").decode()
    hit = []
    def obj(m):
        name = re.search(r'<metadata key="name" value="([^"]*)"/>', m.group(0)).group(1)
        own = dict(OBJECT_SET.get(name, {}))
        if name in TUBE_OBJECTS:
            own["layer_height"] = TUBE_LAYER
        o = m.group(0)
        parts = re.findall(r'<part id="[^"]*" subtype="[^"]*"', o)
        if len(parts) > 1:                        # the second mesh: the enforcers (plate3mf.py)
            assert len(parts) == 2, name
            own.update(SUPPORT_SET)
            o = o.replace(parts[1], parts[1].replace("normal_part", "support_enforcer"))
        if not own:
            return o
        hit.append("%s (%s)" % (name, ", ".join("%s %s" % kv for kv in own.items())))
        for key in own:
            o = re.sub(r'\n\s*<metadata key="%s" value="[^"]*"/>' % key, "", o)
        return re.sub(r'(<metadata key="name" value="[^"]*"/>)',
                      lambda n: n.group(1) + "".join('\n    <metadata key="%s" value="%s"/>' % kv for kv in own.items()),
                      o, count=1)
    cfg = re.sub(r"<object id=.*?</object>", obj, cfg, flags=re.S)
    if not hit:
        return False
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as w:
        for i in z.infolist():
            if i.filename == "Metadata/model_settings.config":
                w.writestr(i, cfg)
            elif not i.filename.startswith("Metadata/plate_1.gcode"):   # sliced again
                w.writestr(i, z.read(i.filename))
    print("            " + ", ".join(sorted(set(hit))), flush=True)
    return True


if __name__ == "__main__":
    main(sys.argv[1] if sys.argv[1] == "flatpak" else os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "../build/key_proto"),
         sys.argv[3:] or ("plate", "fit_test"))
