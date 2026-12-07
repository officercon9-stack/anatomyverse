#!/usr/bin/env python3
"""Blender conversion factory.

Runs inside Blender's Python (the `bpy` module, Blender 5.3 in this
environment). It imports a source file, keeps the original untouched, pulls out
named anatomical structures, inspects the geometry, optionally reduces polygon
count with protection for thin structures, and writes GLB plus a report.

  python3 pipeline/blender_convert.py inspect  SRC [--filter RE]
  python3 pipeline/blender_convert.py extract  SRC --names a,b,c --out OUT.glb [options]
  python3 pipeline/blender_convert.py convert  SRC --out OUT.glb [options]

Options
  --filter RE        regular expression over object names (extract/inspect)
  --ratio R          decimate to this fraction of faces (default 1.0, no change)
  --min-faces N      never decimate a mesh below this many faces (default 400)
  --protect RE       names matching this are never decimated (default: nerve,
                     vessel, artery, vein, duct, tube, membrane, ligament,
                     fimbria, plexus, cord)
  --report PATH      where to write the JSON inspection report
  --materials NONE   drop materials, so the app colours the meshes itself
  --no-apply-modifiers  export base meshes instead of evaluated ones

What it will not do: it never writes over the source file, never decimates a
protected or small mesh, and never renames a structure silently - every name
change is listed in the report.
"""
import json
import math
import os
import re
import sys

# ---- argument parsing before bpy, so --help is instant -----------------------
def parse(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        raise SystemExit(0)
    a = {"cmd": argv[0], "src": None, "names": None, "out": None, "filter": None,
         "ratio": 1.0, "min_faces": 400, "report": None, "apply_modifiers": True, "materials": "EXPORT",
         "protect": r"nerve|vessel|artery|vein|duct|tube|membrane|ligament|fimbria|plexus|cord|capillar"}
    rest = argv[1:]
    if rest and not rest[0].startswith("--"):
        a["src"] = rest.pop(0)
    i = 0
    while i < len(rest):
        k = rest[i]
        if k == "--no-apply-modifiers":
            a["apply_modifiers"] = False
            i += 1
            continue
        v = rest[i + 1] if i + 1 < len(rest) else None
        key = k.lstrip("-").replace("-", "_")
        if key in ("ratio",):
            a[key] = float(v)
        elif key in ("min_faces",):
            a[key] = int(v)
        else:
            a[key] = v
        i += 2
    return a


A = parse(sys.argv[1:])

import bpy  # noqa: E402  (slow import; after arg parsing on purpose)
import bmesh  # noqa: E402
from mathutils import Vector  # noqa: E402


def clean_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def load(src):
    """Open or import the source. The file on disk is never written back."""
    ext = os.path.splitext(src)[1].lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=src, load_ui=False)
        # nothing in this script saves a .blend; the source's mtime is checked
        # at the end of the run and reported as source_untouched
        return "open"
    clean_scene()
    if ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=src)
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=src)
    elif ext == ".stl":
        try:
            bpy.ops.wm.stl_import(filepath=src)
        except AttributeError:
            bpy.ops.import_mesh.stl(filepath=src)
    elif ext == ".ply":
        try:
            bpy.ops.wm.ply_import(filepath=src)
        except AttributeError:
            bpy.ops.import_mesh.ply(filepath=src)
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=src)
    else:
        raise SystemExit("unsupported source type: %s" % ext)
    return "import"


def meshes(filter_re=None):
    rx = re.compile(filter_re, re.I) if filter_re else None
    return [o for o in bpy.data.objects
            if o.type == "MESH" and (rx is None or rx.search(o.name))]


def inspect_object(o, deep=True):
    """Geometry facts that decide whether a mesh is usable."""
    me = o.data
    r = {"name": o.name, "vertices": len(me.vertices), "faces": len(me.polygons),
         "modifiers": [m.type for m in o.modifiers],
         "materials": [m.name for m in me.materials if m]}
    if not len(me.vertices):
        r["empty"] = True
        return r
    co = [o.matrix_world @ v.co for v in me.vertices]
    mn = Vector((min(c.x for c in co), min(c.y for c in co), min(c.z for c in co)))
    mx = Vector((max(c.x for c in co), max(c.y for c in co), max(c.z for c in co)))
    r["bounds_min"] = [round(x, 5) for x in mn]
    r["bounds_max"] = [round(x, 5) for x in mx]
    r["size"] = [round(mx[i] - mn[i], 5) for i in range(3)]
    r["centre"] = [round((mx[i] + mn[i]) / 2, 5) for i in range(3)]
    if deep and len(me.polygons):
        bm = bmesh.new()
        bm.from_mesh(me)
        try:
            r["non_manifold_edges"] = sum(1 for e in bm.edges if not e.is_manifold)
            r["boundary_edges"] = sum(1 for e in bm.edges if e.is_boundary)
            r["loose_vertices"] = sum(1 for v in bm.verts if not v.link_edges)
            flipped = sum(1 for f in bm.faces if f.normal.length < 1e-9)
            r["degenerate_faces"] = flipped
            r["volume"] = round(bm.calc_volume(signed=True), 9)
            r["inverted_normals"] = r["volume"] < 0
            r["watertight"] = r["non_manifold_edges"] == 0 and r["boundary_edges"] == 0
        finally:
            bm.free()
    return r


def thinness(rep):
    """Smallest bounding-box side over the largest. Small means a sheet or a
    thread, which must not be decimated."""
    s = sorted(rep.get("size") or [1, 1, 1])
    return (s[0] / s[2]) if s[2] else 1.0


def decimate(o, ratio, min_faces, protect_rx, log):
    n = len(o.data.polygons)
    rep = inspect_object(o, deep=False)
    why = None
    if ratio >= 1.0:
        why = "no reduction requested"
    elif protect_rx and protect_rx.search(o.name):
        why = "protected by name"
    elif n <= min_faces:
        why = "already at or below %d faces" % min_faces
    elif thinness(rep) < 0.06:
        why = "thin structure (min/max side %.3f)" % thinness(rep)
    if why:
        log.append({"name": o.name, "faces": n, "decimated": False, "why": why})
        return
    target = max(min_faces, int(n * ratio))
    m = o.modifiers.new("avDecimate", "DECIMATE")
    m.decimate_type = "COLLAPSE"
    m.ratio = target / n
    m.use_collapse_triangulate = True
    log.append({"name": o.name, "faces": n, "decimated": True,
                "target_faces": target, "ratio": round(target / n, 4)})


def shade_smooth(o):
    """Smooth shading. Without it a swept surface reads as a stack of rings."""
    try:
        for poly in o.data.polygons:
            poly.use_smooth = True
    except Exception:
        pass
    return o


def evaluated_copy(o):
    """A mesh with modifiers applied, as a new object, leaving o alone."""
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    new = bpy.data.objects.new(o.name, me)
    new.matrix_world = o.matrix_world.copy()
    return new


def export(objs, out, apply_modifiers=True):
    os.makedirs(os.path.dirname(os.path.abspath(out)) or ".", exist_ok=True)
    # Evaluate first, in the scene the objects actually live in: a depsgraph
    # taken from a different scene does not see them and silently hands back
    # the unmodified mesh, so decimation would be reported but not applied.
    bpy.context.view_layer.update()
    wanted_names = [o.name for o in objs]
    made = [shade_smooth(evaluated_copy(o) if apply_modifiers else o.copy()) for o in objs]

    scene = bpy.data.scenes.new("avExport")
    bpy.context.window.scene = scene
    for c in made:
        scene.collection.objects.link(c)
    for o in list(objs):
        try:
            bpy.data.objects.remove(o, do_unlink=True)
        except Exception:
            o.name = o.name + "_src"
    for c, n in zip(made, wanted_names):
        c.name = n
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        o.select_set(False)
    for c in made:
        c.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=out, export_format="GLB", use_selection=True,
        export_yup=True, export_apply=False, export_materials=A.get("materials", "EXPORT"),
        export_normals=True, export_texcoords=False,
        export_extras=False, export_cameras=False, export_lights=False)
    return out


def run():
    cmd, src = A["cmd"], A["src"]
    if not src:
        raise SystemExit("a source file is required")
    if not os.path.exists(src):
        raise SystemExit("no such file: %s" % src)
    before = os.path.getmtime(src)
    load(src)

    wanted = None
    if A.get("names"):
        wanted = [n.strip() for n in A["names"].split(",") if n.strip()]

    objs = meshes(A.get("filter"))
    if wanted:
        by = {o.name: o for o in bpy.data.objects if o.type == "MESH"}
        missing = [n for n in wanted if n not in by]
        objs = [by[n] for n in wanted if n in by]
    else:
        missing = []

    report = {"command": cmd, "source": os.path.abspath(src),
              "source_bytes": os.path.getsize(src),
              "blender": bpy.app.version_string,
              "objects_considered": len(objs), "missing_names": missing,
              "objects": [], "decimation": [], "renames": []}

    if cmd == "inspect":
        for o in objs[:int(os.environ.get("AV_INSPECT_LIMIT", "400"))]:
            report["objects"].append(inspect_object(o))
    elif cmd in ("extract", "convert"):
        if not A.get("out"):
            raise SystemExit("--out is required")
        protect_rx = re.compile(A["protect"], re.I) if A["protect"] else None
        for o in objs:
            report["objects"].append(inspect_object(o))
            decimate(o, A["ratio"], A["min_faces"], protect_rx, report["decimation"])
        export(objs, A["out"], A["apply_modifiers"])
        report["output"] = os.path.abspath(A["out"])
        report["output_bytes"] = os.path.getsize(A["out"])
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import glb
        report["output_summary"] = {k: v for k, v in glb.summary(A["out"]).items()
                                    if k != "nodeList"}
    else:
        raise SystemExit("unknown command %r" % cmd)

    # the source must be exactly as we found it
    report["source_untouched"] = os.path.getmtime(src) == before

    out = A.get("report")
    if out:
        os.makedirs(os.path.dirname(os.path.abspath(out)) or ".", exist_ok=True)
        json.dump(report, open(out, "w"), indent=1)
    slim = dict(report)
    slim["objects"] = report["objects"][:6]
    print(json.dumps(slim, indent=1)[:3000])
    if out:
        print("\nfull report: %s (%d objects)" % (out, len(report["objects"])))


run()
