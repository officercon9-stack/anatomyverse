"""Export Z-Anatomy lung curves (bronchi, pulmonary arteries and veins) as polylines in the app frame.
Run with the bpy module:  python3 export_zanatomy_lung_curves.py <Startup.blend> <out.json>
App frame: x = body left, y = up, z = anterior (Blender Z-Anatomy: x left, z up, -y anterior)."""
import bpy, json, re, sys
from mathutils import Vector
from mathutils.geometry import interpolate_bezier
blend, out = sys.argv[1], sys.argv[2]
bpy.ops.wm.open_mainfile(filepath=blend)
PAT = re.compile(r'(segmental (bronchus|artery)|lingular (artery|segmental bronchus)|vein of (left|right) lung|lingular vein|lobar (bronchus|artery)|main bronchus|pulmonary (artery|vein)|intermediate bronchus|basal vein|Anteromedial basal)', re.I)
res = {}
for o in bpy.data.objects:
    if o.type != 'CURVE' or not PAT.search(o.name):
        continue
    M = o.matrix_world
    lines = []
    for sp in o.data.splines:
        pts = []
        if sp.type == 'BEZIER':
            bp = sp.bezier_points
            for i in range(len(bp) - 1):
                seg = interpolate_bezier(bp[i].co, bp[i].handle_right, bp[i + 1].handle_left, bp[i + 1].co, 12)
                pts.extend(seg if i == 0 else seg[1:])
        else:
            pts = [Vector(p.co[:3]) for p in sp.points]
        w = [M @ Vector(p) for p in pts]
        if len(w) > 1:
            lines.append([[round(v.x, 5), round(v.z, 5), round(-v.y, 5)] for v in w])
    if lines:
        res[o.name] = {'lines': lines, 'bevel': o.data.bevel_depth * max(M.to_scale())}
# lung lobes (meshes) for the global fit
for o in bpy.data.objects:
    if o.type == 'MESH' and re.match(r'(Superior|Middle|Inferior) lobe of (left|right) lung$', o.name):
        M = o.matrix_world
        res['MESH:' + o.name] = {'verts': [[round(w.x, 5), round(w.z, 5), round(-w.y, 5)] for w in (M @ v.co for v in o.data.vertices)]}
json.dump(res, open(out, 'w'))
print(len(res), 'curves')
