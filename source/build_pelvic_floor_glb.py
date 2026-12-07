#!/usr/bin/env python3
"""Stage 4: build models/zanatomy-pelvic-floor.glb from Z-Anatomy pelvic floor meshes.

Input : zpelvic.json, written by Blender from Z-Anatomy Startup.blend (CC BY-SA 4.0);
        evaluated meshes in the Blender world frame (Z up, anterior = -y).
Frame : blend -> app is (x, z, -y), a proper rotation. Then the same pelvis fit that
        was used for the Z-Anatomy joints and ligaments (THIRD_PARTY_ASSETS.md, 'Joints and
        ligaments'): x' = 1.067 x, y' = 0.967 y + 0.0581, z' = 1.067 z + 0.0136. That fit
        places the Z-Anatomy pelvis on the app's hip bones to about 1 mm.
Output: one named mesh per structure, node name = record id, no scaling beyond the fit.
usage : build_pelvic_floor_glb.py zpelvic.json out.glb [report.json]
"""
import json, sys
import numpy as np
import trimesh

SRC = sys.argv[1]
OUT = sys.argv[2]
REP = sys.argv[3] if len(sys.argv) > 3 else None

NAMES = {
    'Coccygeus muscle': 'coccygeus',
    'Iliococcygeus muscle': 'iliococcygeus',
    'Pubococcygeus muscle': 'pubococcygeus',
    'Pubo-analis muscle': 'puboanalis',
    'Tendinous arch of levator ani': 'tendinous-arch-of-levator-ani',
    'External anal sphincter': 'external-anal-sphincter',
}
SIDE = {'.l': 'left', '.r': 'right'}


def to_app(v):
    v = np.asarray(v, dtype=float)
    a = np.column_stack([v[:, 0], v[:, 2], -v[:, 1]])  # (x, z, -y)
    a[:, 0] = 1.067 * a[:, 0]
    a[:, 1] = 0.967 * a[:, 1] + 0.0581
    a[:, 2] = 1.067 * a[:, 2] + 0.0136
    return a


Z = json.load(open(SRC))
scene = trimesh.Scene()
rep = {}
for zname, d in Z.items():
    base, side = zname[:-2], zname[-2:]
    if base not in NAMES or side not in SIDE:
        continue
    rid = NAMES[base] + '-' + SIDE[side]
    v = to_app(d['v'])
    f = np.asarray(d['f'])
    m = trimesh.Trimesh(v, f, process=False)
    # the fit has positive determinant (all three scale factors are positive), so winding is kept
    m.fix_normals()
    scene.add_geometry(m, node_name=rid, geom_name=rid)
    comps = m.split(only_watertight=False)
    rep[rid] = {
        'source_object': zname,
        'vertices': int(len(m.vertices)),
        'triangles': int(len(m.faces)),
        'components': int(len(comps)),
        'watertight': bool(m.is_watertight),
        'volume_cm3': round(float(abs(m.volume)) * 1e6, 2) if m.is_watertight else None,
        'degenerate_faces': int((m.area_faces < 1e-14).sum()),
        'bounds_min': np.round(m.bounds[0], 4).tolist(),
        'bounds_max': np.round(m.bounds[1], 4).tolist(),
        'euler_number': int(m.euler_number),
    }
scene.export(OUT)
print('wrote', OUT, len(rep), 'meshes')
if REP:
    json.dump(rep, open(REP, 'w'), indent=1)
for k in sorted(rep):
    r = rep[k]
    print(k, r['vertices'], r['triangles'], 'wt' if r['watertight'] else 'open', r['components'], r['bounds_min'], r['bounds_max'])
