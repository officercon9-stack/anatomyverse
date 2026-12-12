#!/usr/bin/env python3
"""Dump the Z-Anatomy male genital meshes from Startup.blend to JSON.

Runs under Blender's Python (bpy, Blender 5.3 here). Same output shape as the
zpelvic.json used by build_pelvic_floor_glb.py: {object name: {"v": [...], "f": [...]}}
in the Blender world frame (Z up, anterior = -Y), evaluated meshes (modifiers applied,
so a subdivision modifier on the source object is included).

Source: Z-Anatomy, the libre 3D atlas of anatomy (CC BY-SA 4.0), itself derived from
BodyParts3D (CC BY-SA 2.1 Japan). The source file is opened read-only and never saved.

  python3 source/export_zanatomy_male_genital.py Startup.blend out.json
"""
import json
import sys

import bpy

SRC, OUT = sys.argv[1], sys.argv[2]
WANTED = [
    "Corpus cavernosum of penis",
    "Corpus spongiosum of penis",
    "Glans penis",
    "Testis.l", "Testis.r",
    "Epididymis.l", "Epididymis.r",
]

bpy.ops.wm.open_mainfile(filepath=SRC, load_ui=False)
dg = bpy.context.evaluated_depsgraph_get()
out, info = {}, {}
for name in WANTED:
    ob = bpy.data.objects.get(name)
    if ob is None or ob.type != "MESH":
        info[name] = "missing"
        continue
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    M = ob.matrix_world
    v = [list(M @ vt.co) for vt in me.vertices]
    f = [list(t.vertices) for t in me.loop_triangles]
    out[name] = {"v": v, "f": f}
    info[name] = {
        "base_vertices": len(ob.data.vertices),
        "evaluated_vertices": len(v),
        "triangles": len(f),
        "modifiers": [m.type for m in ob.modifiers],
    }
    ev.to_mesh_clear()
json.dump(out, open(OUT, "w"))
print(json.dumps(info, indent=1))
