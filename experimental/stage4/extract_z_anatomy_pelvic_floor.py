import bpy, json, numpy as np, re
bpy.ops.wm.open_mainfile(filepath='/home/claude/work/male/zz/Z-Anatomy/Startup.blend')
want = ['Coccygeus muscle.l','Coccygeus muscle.r','Iliococcygeus muscle.l','Iliococcygeus muscle.r',
        'Pubococcygeus muscle.l','Pubococcygeus muscle.r','Pubo-analis muscle.l','Pubo-analis muscle.r',
        'Tendinous arch of levator ani.l','Tendinous arch of levator ani.r',
        'External anal sphincter.l','External anal sphincter.r',
        'Urinary bladder','Sacrotuberous ligament.l','Sacrotuberous ligament.r']
extra = re.compile(r'^(hip bone|sacrum|coccyx|pubic symphysis|interpubic|rectum|anal canal|obturator internus|piriformis)', re.I)
dg = bpy.context.evaluated_depsgraph_get()
out = {}
for o in bpy.data.objects:
    if o.type != 'MESH':
        continue
    if o.name in want or extra.match(o.name):
        e = o.evaluated_get(dg)
        m = e.to_mesh()
        m.calc_loop_triangles()
        M = o.matrix_world
        v = np.array([list(M @ p.co) for p in m.vertices])
        t = np.array([list(x.vertices) for x in m.loop_triangles])
        if len(v) == 0:
            continue
        out[o.name] = {'v': np.round(v, 5).tolist(), 'f': t.tolist()}
        mn = v.min(0).round(3); mx = v.max(0).round(3)
        print(o.name, len(v), len(t), mn, mx)
json.dump(out, open('/home/claude/work/s4/zpelvic.json', 'w'))
