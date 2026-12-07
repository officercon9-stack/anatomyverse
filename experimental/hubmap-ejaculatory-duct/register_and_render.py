import json,numpy as np,trimesh,sys
sys.path.insert(0,'.')
from vis import zmesh
import vis,matplotlib
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
s=trimesh.load('/home/claude/hubmapconsortium/ccf-releases/v1.2/models/VH_M_Prostate.glb')
def node(n):
    T,g=s.graph[n];m=s.geometry[g].copy();m.apply_transform(T);return m
# HuBMAP (x, y up, z anterior) -> app/blend frame (x, y AP, z up)
def tf(m,flipx=1):
    m=m.copy();v=m.vertices;m.vertices=np.c_[v[:,0]*flipx,-v[:,2],v[:,1]];
    if flipx<0: m.invert()
    return m
glandn=[n for n in s.graph.nodes_geometry if any(k in n for k in ['zone','stroma','base_of','apex_of'])]
gl=trimesh.util.concatenate([node(n) for n in glandn])
def build(flipx):
    G=tf(gl,flipx);ext=G.extents
    zp=zmesh('Prostate');zc=(zp.bounds[0]+zp.bounds[1])/2
    # uniform scale: match prostate volume-equivalent size (cube root of bbox volume)
    sc=(np.prod(zp.extents)/np.prod(ext))**(1/3)
    c=(G.bounds[0]+G.bounds[1])/2
    def place(m):
        m=tf(m,flipx);m.vertices=(m.vertices-c)*sc+zc;return m
    return sc,place
sc,place=build(1)
print('scale',round(sc,3),'app prostate extents cm',np.round(zmesh('Prostate').extents*100,2),'hubmap gland cm',np.round(tf(gl).extents*100,2))
duct=place(node('VH_M_ejaculatory_duct'))
dcs=duct.split(only_watertight=False)
sv=place(node('VH_M_seminal_vesicle'));vd=[place(node('VH_M_vas_deferens_L')),place(node('VH_M_vas_deferens_R'))]
hgl=place(gl)
zp,zl,zr=zmesh('Prostate'),zmesh('Seminal gland.l'),zmesh('Seminal gland.r');zb=zmesh('Urinary bladder')
views=((10,-90),(10,0),(85,-90))
def draw(ax,m,col,al,el,az,ctr,span):
    v=m.vertices-ctr;tri=v[m.faces];nrm=m.face_normals
    a=np.deg2rad(az);e=np.deg2rad(el);L=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])
    sh=np.clip(nrm@L,0,1)*0.6+0.4;c=np.array(matplotlib.colors.to_rgb(col))[None,:]*sh[:,None]
    c=np.c_[c,np.full(len(c),al)]
    ax.add_collection3d(Poly3DCollection(tri,facecolors=c,edgecolors=(0,0,0,0.05),linewidths=0.1))
rows=[('CURRENT APP (Z-Anatomy): prostate + seminal glands. No ejaculatory duct exists.',[(zp,'#c9a27a',1),(zl,'#e0cf9a',1),(zr,'#e0cf9a',1)]),
 ('HuBMAP set: gland, vesicle, vas fragments (blue/purple), ejaculatory ducts (red)',[(hgl,'#c9a27a',1),(sv,'#e0cf9a',1),(vd[0],'#5b8bd6',1),(vd[1],'#a05bd6',1),(duct,'#e03030',1)]),
 ('OVERLAY: HuBMAP ducts (red) inside the app prostate (transparent)',[(zp,'#c9a27a',0.22),(zl,'#e0cf9a',0.4),(zr,'#e0cf9a',0.4),(duct,'#e03030',1)])]
fig=plt.figure(figsize=(10,10))
for i,(lab,items) in enumerate(rows):
    allv=np.vstack([m.vertices for m,_,_ in items]);ctr=(allv.min(0)+allv.max(0))/2;span=0.045
    for k,(el,az) in enumerate(views):
        ax=fig.add_subplot(3,3,i*3+k+1,projection='3d')
        for m,c,al in items: draw(ax,m,c,al,el,az,np.array([0,0.02,0.822]) if i!=1 else ctr,span)
        ax.set_xlim(-span,span);ax.set_ylim(-span,span);ax.set_zlim(-span,span);ax.set_box_aspect((1,1,1));ax.set_axis_off();ax.view_init(el,az)
        if k==0: ax.text2D(0.0,1.0,lab,transform=ax.transAxes,fontsize=7.5)
fig.suptitle('Ejaculatory duct: current app model vs HuBMAP (CC BY 4.0). Columns: front, side, top. Registered by uniform scale 0.945 + centre only.',fontsize=9)
fig.savefig('hub_demo/side_by_side.png',dpi=110,bbox_inches='tight')
# fit metrics
zpc=zp
inside=trimesh.proximity.signed_distance(zpc,duct.vertices[::50])
print('duct sample pts inside app prostate (signed dist>0 means inside):',round(float((inside>0).mean()),2))
print('duct bounds cm',np.round(duct.bounds*100,2).tolist());print('app prostate bounds cm',np.round(zp.bounds*100,2).tolist())
print('components bounds x cm',[np.round(c.bounds[:,0]*100,2).tolist() for c in dcs])
np.save('hub_demo/scale.npy',np.array([sc]))
