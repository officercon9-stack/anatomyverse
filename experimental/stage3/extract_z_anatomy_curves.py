import bpy,json,numpy as np,re
bpy.ops.wm.open_mainfile(filepath='/home/claude/work/male/zz/Z-Anatomy/Startup.blend')
names={'Left testicular artery':'testicular-artery-left','Right testicular artery.r':'testicular-artery-right','Left testicular vein':'testicular-vein-left','Right testicular vein':'testicular-vein-right','Genital branch of genitofemoral nerve.l':'genital-branch-genitofemoral-nerve-left','Genital branch of genitofemoral nerve.r':'genital-branch-genitofemoral-nerve-right'}
dg=bpy.context.evaluated_depsgraph_get();out={}
for o in bpy.data.objects:
    if o.name in names:
        e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();M=o.matrix_world
        v=np.array([list(M@p.co) for p in m.vertices]);t=np.array([list(x.vertices) for x in m.loop_triangles])
        print(o.name,len(v),len(t),o.data.bevel_depth,o.data.bevel_resolution,o.data.resolution_u,[mm.type for mm in o.modifiers],round(float(v.min(0)[0]),3),round(float(v.max(0)[0]),3))
        out[names[o.name]]={'v':np.round(v,5).tolist(),'f':t.tolist()}
json.dump(out,open('zcord_meshes.json','w'))
