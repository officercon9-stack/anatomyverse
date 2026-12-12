"""Export named Z-Anatomy meshes (modifiers applied) in the app frame (x left, y up, z anterior), metres.
  python3 export_zanatomy_meshes.py <Startup.blend> <out.json> <name regex>"""
import bpy, json, re, sys
blend, out, pat = sys.argv[1], sys.argv[2], re.compile(sys.argv[3])
bpy.ops.wm.open_mainfile(filepath=blend)
dg = bpy.context.evaluated_depsgraph_get(); res = {}
for o in bpy.data.objects:
    if o.type != 'MESH' or not pat.search(o.name) or o.name.endswith(('.j', '.t', '.g', '.i')):
        continue
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles(); M = o.matrix_world
    V = []
    for v in me.vertices:
        w = M @ v.co; V += [round(w.x, 6), round(w.z, 6), round(-w.y, 6)]
    T = [i for t in me.loop_triangles for i in t.vertices]
    if T: res[o.name] = {'v': V, 't': T}
    ev.to_mesh_clear()
json.dump(res, open(out, 'w')); print(len(res), 'meshes')
