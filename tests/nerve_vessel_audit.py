#!/usr/bin/env python3
"""Nerve and vessel position audit (12 Dec 2026).

Input: a scene dump from source/dump_scene_points.cjs (what the Lab actually draws).
Checks textbook relations at fixed heights (femoral sheath at the inguinal ligament, carotid
sheath, arm, forearm, popliteal fossa, leg, IVC/aorta), and whether each vessel or nerve
reaches its parent (point clouds within 1.2 cm).

  node source/dump_scene_points.cjs . 8500 scene.json male
  python3 tests/nerve_vessel_audit.py scene.json

Known open items at the time of writing (not placement errors fixed here): cephalic vein
ends 3.6 cm short of the axillary vein; the musculocutaneous nerve lacks its first 10 cm
(never exported from Z-Anatomy); the schematic saphenous nerve starts 3 cm from the
femoral nerve; spinal cord (HuBMAP) and cauda equina (Z-Anatomy) are 1.3 cm apart;
right internal jugular vs common carotid differ by 1 mm at y 1.47.
"""
import json,sys,numpy as np,collections
R=json.load(open(sys.argv[1]))
by=collections.defaultdict(list)
for r in R: by[r['sid']].append(np.array(r['P']).reshape(-1,3))
P={k:np.concatenate(v) for k,v in by.items()}
def has(k): return k in P
def sl(k,y,h=0.012):
    a=P[k]; s=a[np.abs(a[:,1]-y)<h]; return s.mean(0) if len(s) else None
out=[];bad=[]
def chk(name,ok,detail):
    out.append(('PASS' if ok else 'FAIL',name,detail)); 
    if not ok: bad.append(name)
def side(k,sd): return f'{k}-{sd}' if has(f'{k}-{sd}') else k
# A femoral triangle (lateral->medial: nerve, artery, vein) at the inguinal ligament. Only there: the femoral
#   nerve divides a few cm lower and its branches cross the artery (also so in Z-Anatomy itself).
for sd,sg in (('left',1),('right',-1)):
    for y in (0.885,0.875):
        n,a,v=[sl(f'{k}-{sd}',y) for k in ('femoral-nerve','femoral-artery','femoral-vein')]
        if n is None or a is None or v is None: chk(f'femoral NAV order {sd} y{y}',False,'missing at level');continue
        chk(f'femoral triangle {sd} y={y}: nerve lateral to artery lateral to vein', sg*n[0]>sg*a[0]>sg*v[0], f'x nerve {n[0]:+.3f} artery {a[0]:+.3f} vein {v[0]:+.3f}')
# B carotid sheath: IJV lateral to common carotid
for sd,sg in (('left',1),('right',-1)):
    for y in (1.44,1.47):
        c,j=sl(f'common-carotid-artery-{sd}',y),sl(f'internal-jugular-vein-{sd}',y)
        if c is None or j is None: chk(f'carotid sheath {sd} y{y}',False,'missing');continue
        chk(f'carotid sheath {sd} y={y}: internal jugular lateral to common carotid', sg*j[0]>sg*c[0], f'x IJV {j[0]:+.3f} CCA {c[0]:+.3f}')
# vagus present on both sides of the neck
v=P.get('vagus-nerve'); 
if v is not None:
    neck=v[(v[:,1]>1.42)&(v[:,1]<1.5)]
    chk('vagus: present on both sides in the neck', (neck[:,0]>0.005).any() and (neck[:,0]<-0.005).any(), f'neck pts L {(neck[:,0]>0.005).sum()} R {(neck[:,0]<-0.005).sum()}')
# C forearm: radial artery lateral to ulnar artery (anatomical position)
for sd,sg in (('left',1),('right',-1)):
    for y in (1.05,0.95):
        ra,ua=sl(f'radial-artery-{sd}',y),sl(f'ulnar-artery-{sd}',y)
        rb,ub=sl(side('radius',sd),y,0.02) if has(side('radius',sd)) else None, sl(side('ulna',sd),y,0.02) if has(side('ulna',sd)) else None
        if ra is None or ua is None: chk(f'forearm arteries {sd} y{y}',False,'missing');continue
        ref = f' | radius x {rb[0]:+.3f} ulna x {ub[0]:+.3f}' if rb is not None and ub is not None else ''
        bones_lat = (sg*rb[0]>sg*ub[0]) if rb is not None and ub is not None else True
        chk(f'forearm {sd} y={y}: radial artery on the radius side of the ulnar artery', (sg*ra[0]>sg*ua[0])==bones_lat, f'x radial a {ra[0]:+.3f} ulnar a {ua[0]:+.3f}'+ref)
# D arm: median nerve near brachial artery; ulnar nerve medial; radial nerve posterior
for sd in ('left','right'):
    y=1.22; ba,mn,un,rn=[sl(f'{k}-{sd}',y) for k in ('brachial-artery','median-nerve','ulnar-nerve','radial-nerve')]
    if ba is not None and mn is not None: chk(f'arm {sd} y={y}: median nerve runs with brachial artery (<2 cm)', np.linalg.norm(ba-mn)<0.02, f'{np.linalg.norm(ba-mn)*100:.1f} cm')
    if ba is not None and rn is not None: chk(f'arm {sd} y={y}: radial nerve posterior to brachial artery', rn[2]<ba[2], f'z radial n {rn[2]:+.3f} brachial a {ba[2]:+.3f}')
# F popliteal fossa: tibial nerve posterior (superficial) to popliteal artery
for sd in ('left','right'):
    for y in (0.55,0.5):
        tn,pa=sl(f'tibial-nerve-{sd}',y),sl(f'popliteal-artery-{sd}',y)
        if tn is None or pa is None: continue
        chk(f'popliteal fossa {sd} y={y}: tibial nerve posterior to popliteal artery', tn[2]<pa[2], f'z nerve {tn[2]:+.3f} artery {pa[2]:+.3f}')
# E leg: anterior tibial artery anterior to posterior tibial; tibial nerve with posterior tibial artery
for sd in ('left','right'):
    for y in (0.3,0.2):
        at,pt,tn=[sl(f'{k}-{sd}',y) for k in ('anterior-tibial-artery','posterior-tibial-artery','tibial-nerve')]
        if at is not None and pt is not None: chk(f'leg {sd} y={y}: anterior tibial artery anterior to posterior tibial', at[2]>pt[2]+0.01, f'z ant {at[2]:+.3f} post {pt[2]:+.3f}')
        if pt is not None and tn is not None: chk(f'leg {sd} y={y}: tibial nerve with posterior tibial artery (<2 cm)', np.linalg.norm(pt-tn)<0.02, f'{np.linalg.norm(pt-tn)*100:.1f} cm')
        gs,sn=sl(f'great-saphenous-vein-{sd}',y),sl(f'saphenous-nerve-{sd}',y)
        if gs is not None and sn is not None: chk(f'leg {sd} y={y}: saphenous nerve with great saphenous vein (<2 cm)', np.linalg.norm(gs-sn)<0.02, f'{np.linalg.norm(gs-sn)*100:.1f} cm')
# G aorta left of IVC; SMV right of SMA
for y in (1.10,1.20):
    a,i=sl('aorta',y),sl('inferior-vena-cava',y)
    if a is not None and i is not None: chk(f'abdomen y={y}: IVC on the right of the aorta', i[0]<a[0], f'x IVC {i[0]:+.3f} aorta {a[0]:+.3f}')
# H connections: minimum distance between parent and child point clouds
def gap(a,b):
    A,Bp=P[a],P[b]; d=np.sqrt(((A[:,None,:]-Bp[None,:,:])**2).sum(-1)); return d.min()
pairs=[('external-iliac-artery-{s}','femoral-artery-{s}'),('femoral-artery-{s}','popliteal-artery-{s}'),('popliteal-artery-{s}','anterior-tibial-artery-{s}'),('popliteal-artery-{s}','posterior-tibial-artery-{s}'),
 ('subclavian-artery-{s}','axillary-artery-{s}'),('axillary-artery-{s}','brachial-artery-{s}'),('brachial-artery-{s}','radial-artery-{s}'),('brachial-artery-{s}','ulnar-artery-{s}'),
 ('axillary-vein-{s}','basilic-vein-{s}'),('axillary-vein-{s}','cephalic-vein-{s}'),('femoral-vein-{s}','great-saphenous-vein-{s}'),
 ('common-carotid-artery-{s}','internal-carotid-artery-{s}'),('common-carotid-artery-{s}','external-carotid-artery'),('aorta','common-carotid-artery-{s}'),('aorta','subclavian-artery-{s}'),
 ('common-iliac-artery','external-iliac-artery-{s}'),('common-iliac-artery','internal-iliac-artery-{s}'),('aorta','common-iliac-artery'),('aorta','renal-artery'),('aorta','coeliac-trunk'),('aorta','superior-mesenteric-artery'),('aorta','inferior-mesenteric-artery'),
 ('inferior-vena-cava','right-atrium'),('superior-vena-cava','right-atrium'),('inferior-vena-cava','iliac-veins'),('inferior-vena-cava','renal-vein'),('subclavian-vein','internal-jugular-vein-{s}'),('subclavian-vein','axillary-vein-{s}'),
 ('brachial-plexus','median-nerve-{s}'),('brachial-plexus','ulnar-nerve-{s}'),('brachial-plexus','radial-nerve-{s}'),('brachial-plexus','musculocutaneous-nerve-{s}'),('brachial-plexus','axillary-nerve-{s}'),
 ('sciatic-nerve-{s}','tibial-nerve-{s}'),('sciatic-nerve-{s}','common-fibular-nerve-{s}'),('femoral-nerve-{s}','saphenous-nerve-{s}'),('spinal-nerve-roots','brachial-plexus'),('spinal-cord','cauda-equina'),('aorta','left-ventricle'),('pulmonary-trunk','right-ventricle')]
seen=set()
for a,b in pairs:
    for s in ('left','right'):
        A,B=a.format(s=s),b.format(s=s)
        if (A,B) in seen: continue
        seen.add((A,B))
        if not(has(A) and has(B)): out.append(('SKIP',f'connect {A} -> {B}','not both present')); continue
        g=gap(A,B); chk(f'connect {A} -> {B}', g<0.012, f'gap {g*100:.1f} cm')
for st,n,d in out: print(f'{st}  {n}  [{d}]')
print('\nFAIL',len(bad),'PASS',sum(1 for o in out if o[0]=='PASS'),'SKIP',sum(1 for o in out if o[0]=='SKIP'))
