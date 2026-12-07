import numpy as np,trimesh,json,sys,os
sys.path.insert(0,'.')
exec(open('hub_demo.py').read().split("views=((10,-90)")[0])   # reuse registration objects
res={}
cs=sorted(dcs,key=lambda c:c.centroid[0])   # patient-right first? (x negative = right in app frame)
names=['ejaculatory-duct-right','ejaculatory-duct-left']
for n,c in zip(names,cs):
    L=np.linalg.norm(c.bounds[1]-c.bounds[0]);vol=c.volume;
    # centreline length approx by PCA extent
    u,sv,vt=np.linalg.svd(c.vertices-c.vertices.mean(0),full_matrices=False);ax=vt[0];t=(c.vertices-c.vertices.mean(0))@ax;length=t.max()-t.min()
    res[n]={'faces':len(c.faces),'length_mm':round(length*1000,1),'mean_diam_mm':round(2*np.sqrt(abs(vol)/np.pi/length)*1000,2),'centroid_x_mm':round(c.centroid[0]*1000,2),'watertight':bool(c.is_watertight),'euler':int(c.euler_number)}
# simplification
try:
    import fast_simplification
    have=True
except Exception as e: have=False
res['simplifier']=have
out=[]
for n,c in zip(names,cs):
    try:
        s=c.simplify_quadric_decimation(face_count=6000)
    except Exception as e:
        res['simplify_error']=str(e)[:100];break
    d=trimesh.proximity.closest_point(c,s.vertices)[1]
    d2=trimesh.proximity.closest_point(s,c.vertices[::10])[1]
    res[n].update({'decimated_faces':len(s.faces),'decimated_watertight':bool(s.is_watertight),'hausdorff_um':round(float(max(d.max(),d2.max()))*1e6,1)});s.metadata['name']=n;out.append((n,s))
# pick tests: rays toward each duct midpoint from 6 directions, prostate opaque vs isolated
zp=zmesh('Prostate')
tests={}
for n,c in zip(names,cs):
    tgt=c.vertices.mean(0);hits_op=hits_iso=0;N=0
    for az in range(0,360,60):
        for el in (-30,30,70):
            a=np.deg2rad(az);e=np.deg2rad(el);o=tgt+0.1*np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])
            d=(tgt-o)/np.linalg.norm(tgt-o);N+=1
            hp=zp.ray.intersects_location([o],[d])[0];hd=c.ray.intersects_location([o],[d])[0]
            if len(hd)==0: continue
            dd=np.linalg.norm(hd-o,axis=1).min();dp=np.linalg.norm(hp-o,axis=1).min() if len(hp) else 1e9
            hits_iso+=1; hits_op+= (dd<dp)
    tests[n]={'rays':N,'duct_hit_when_isolated':hits_iso,'duct_first_hit_with_prostate_opaque':int(hits_op)}
res['pick']=tests
# L/R distinctness / separability
res['lr_overlap_in_x_mm']=round(float((cs[0].bounds[1][0]-cs[1].bounds[0][0])*1000),2)
res['scale']=float(sc)
# export experimental GLB (decimated, named nodes, app frame, metres)
if out:
    sc_=trimesh.Scene()
    for n,s in out:
        s=s.copy();v=s.vertices;s.vertices=np.c_[v[:,0],v[:,2],-v[:,1]]
        sc_.add_geometry(s,node_name=n,geom_name=n)
    os.makedirs('hub_demo/exp',exist_ok=True);sc_.export('hub_demo/exp/hubmap-ejaculatory-duct-demo.glb')
    res['glb_bytes']=os.path.getsize('hub_demo/exp/hubmap-ejaculatory-duct-demo.glb')
json.dump(res,open('hub_demo/findings.json','w'),indent=1);print(json.dumps(res,indent=1))
