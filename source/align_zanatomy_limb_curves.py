#!/usr/bin/env python3
"""Rebuild limb vessels and nerves from Z-Anatomy centre lines, aligned to this app's bones.

Why (audit 12 Dec 2026): the schematic popliteal and anterior tibial arteries ran through
the femur and tibia, the femoral vessels sat lateral to the adductor canal, and the re-posed
Z-Anatomy tibial and common fibular nerves lay in front of the popliteal artery / through
the fibula. Z-Anatomy's own courses for these six structures pass all of those checks once
aligned to the app's skeleton.

Pipeline (three steps, each writes a file the next one reads):

  1. Centre lines out of Z-Anatomy (needs the `bpy` module and Startup.blend):
       python3 source/align_zanatomy_limb_curves.py export Startup.blend zcl.json
  2. The app's own bones as drawn (needs playwright + Chrome):
       node source/dump_scene_points.cjs . 8500 scene_male.json male
  3. Align and build tubes, then swap them into the GLBs:
       python3 source/align_zanatomy_limb_curves.py build zcl.json zbones.json scene_male.json outdir
       node source/replace_glb_nodes.mjs replace models/anatomyverse-limbsupply.glb models/anatomyverse-limbsupply-r2.glb outdir/parts_supply.json
       node source/replace_glb_nodes.mjs replace models/zanatomy-nerves.glb models/zanatomy-nerves-r2.glb outdir/parts_nerves.json
     (same for models/lite/). zbones.json is written by step 1 next to zcl.json.

Alignment: Blender frame (Z up, anterior -Y) -> app frame, then the documented Z-Anatomy
pelvis fit (x' = 1.067x, y' = 0.967y + 0.0581, z' = 1.067z + 0.0136), then a height-dependent
x/z shift = (app bone centre - Z-Anatomy bone centre) at that height, from the femur (y
0.50-0.90) and the tibia + fibula (y 0.10-0.44), zero at and above the hip (y >= 0.97, where
the pelvis fit already matches), interpolated between and smoothed over 5 cm. Translation
only: no rotation or scaling is invented. Tube radii are the ones these structures already
had in the app, so their look does not change, only their course.
"""
import json
import sys

import numpy as np

CURVES = ('Femoral artery', 'Femoral vein', 'Popliteal artery', 'Anterior tibial artery',
          'Dorsalis pedis artery', 'Posterior tibial artery', 'Tibial nerve', 'Common fibular nerve')
BONES = ('Femur', 'Tibia', 'Fibula')
# Curves appended to another: the dorsalis pedis artery is the anterior tibial artery's continuation on the
# dorsum of the foot, and the app's anterior-tibial-artery part always included it.
CHAIN = {'Anterior tibial artery': ['Dorsalis pedis artery']}
# Z-Anatomy object -> (target GLB, node prefix, tube radius in metres, as in the app before)
SPEC = {
    'Femoral artery': ('supply', 'femoral_artery', .0044),
    'Femoral vein': ('supply', 'femoral_vein', .0050),
    'Popliteal artery': ('supply', 'popliteal_artery', .0038),
    'Anterior tibial artery': ('supply', 'anterior_tibial_artery', .0026),
    'Posterior tibial artery': ('supply', 'posterior_tibial_artery', .0030),
    'Tibial nerve': ('nerves', 'zn_tibial', .0014),
    'Common fibular nerve': ('nerves', 'zn_common_fibular', .0010),
}


def export(blend, out):
    import bpy
    from mathutils.geometry import interpolate_bezier
    bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False)   # read-only, never saved
    dg = bpy.context.evaluated_depsgraph_get()
    cl, bones = {}, {}
    for s in ('l', 'r'):
        for n in CURVES:
            o = bpy.data.objects[f'{n}.{s}']
            M, lines = o.matrix_world, []
            for sp in o.data.splines:
                if sp.type == 'BEZIER':
                    bp, P = sp.bezier_points, []
                    for i in range(len(bp) - 1):
                        seg = interpolate_bezier(bp[i].co, bp[i].handle_right, bp[i + 1].handle_left, bp[i + 1].co, 24)
                        P += [list(M @ v) for v in (seg if i == 0 else seg[1:])]
                else:
                    P = [list(M @ p.co.to_3d()) for p in sp.points]
                lines.append(P)
            cl[f'{n}.{s}'] = lines
        for n in BONES:
            o = bpy.data.objects[f'{n}.{s}']
            ev = o.evaluated_get(dg); me = ev.to_mesh(); M = o.matrix_world
            bones[f'{n}.{s}'] = [list(M @ v.co) for v in me.vertices]
            ev.to_mesh_clear()
    json.dump(cl, open(out, 'w'))
    import os
    json.dump(bones, open(os.path.join(os.path.dirname(os.path.abspath(out)), 'zbones.json'), 'w'))


def fit(v):
    v = np.asarray(v, float)
    x, y, z = v[:, 0], v[:, 2], -v[:, 1]
    return np.c_[1.067 * x, 0.967 * y + 0.0581, 1.067 * z + 0.0136]


def centre(P, y, h=0.012):
    s = P[np.abs(P[:, 1] - y) < h]
    return s.mean(0) if len(s) > 3 else None


def field(app, zb, side):
    S = 'left' if side == 'l' else 'right'
    fem_a = np.concatenate([v for k, v in app.items() if k.endswith('femur-' + S)])
    tib_a = np.concatenate([v for k, v in app.items() if ('tibia' in k or 'fibula' in k) and k.endswith('-' + S)])
    fem_z = fit(zb[f'Femur.{side}'])
    tib_z = np.concatenate([fit(zb[f'Tibia.{side}']), fit(zb[f'Fibula.{side}'])])
    ys = np.arange(0.02, 1.02, 0.01)
    D = np.full((len(ys), 2), np.nan)
    for i, y in enumerate(ys):
        pair = (fem_a, fem_z) if 0.50 <= y <= 0.90 else (tib_a, tib_z) if 0.10 <= y <= 0.44 else None
        if pair is None:
            continue
        a, b = centre(pair[0], y), centre(pair[1], y)
        if a is not None and b is not None:
            D[i] = [a[0] - b[0], a[2] - b[2]]
    D[ys >= 0.97] = 0
    ok = ~np.isnan(D[:, 0])
    for k in range(2):
        D[:, k] = np.interp(ys, ys[ok], D[ok, k])
        D[:, k] = np.convolve(np.pad(D[:, k], 2, mode='edge'), np.ones(5) / 5, 'valid')
    return ys, D


def warp(P, ys, D):
    P = P.copy()
    P[:, 0] += np.interp(P[:, 1], ys, D[:, 0])
    P[:, 2] += np.interp(P[:, 1], ys, D[:, 1])
    return P


def joined(ZC, zn, side):
    P = np.array(max(ZC[f'{zn}.{side}'], key=len))
    for nxt in CHAIN.get(zn, []):
        Q = np.array(max(ZC[f'{nxt}.{side}'], key=len))
        ends = [(np.linalg.norm(P[i] - Q[j]), i, j) for i in (0, -1) for j in (0, -1)]
        d, i, j = min(ends)
        if d > 0.01:
            raise SystemExit(f'{nxt} does not start at the end of {zn} ({d * 100:.1f} cm apart)')
        if i == 0: P = P[::-1]
        if j == -1: Q = Q[::-1]
        P = np.vstack([P, Q[1:]])
    return P


def resample(P, step=0.004):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    t = np.linspace(0, d[-1], max(4, int(d[-1] / step) + 1))
    Q = np.c_[[np.interp(t, d, P[:, i]) for i in range(3)]].T
    for _ in range(2):
        Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    return Q


def loft(path, r, seg=10):
    n = len(path)
    T = np.gradient(path, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    u = np.cross(T[0], [0, 0, 1.0]); u /= np.linalg.norm(u)
    V, F = [], []
    for i in range(n):
        u = u - T[i] * np.dot(u, T[i]); u /= np.linalg.norm(u); w = np.cross(T[i], u)   # parallel transport
        rr = r * (0.6 if i in (0, n - 1) else 1.0)
        for k in range(seg):
            a = 2 * np.pi * k / seg
            V.append(path[i] + rr * (np.cos(a) * u + np.sin(a) * w))
    for i in range(n - 1):
        for k in range(seg):
            a, b, c, d = i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + k, (i + 1) * seg + (k + 1) % seg
            F += [a, c, b, b, c, d]
    for end, off in ((0, 0), (n - 1, (n - 1) * seg)):
        ci = len(V); V.append(path[end])
        for k in range(seg):
            a, b = off + k, off + (k + 1) % seg
            F += [ci, b, a] if end == 0 else [ci, a, b]
    return np.array(V), np.array(F)


def build(zcl, zbones, scene, outdir):
    import collections, os
    ZC, ZB = json.load(open(zcl)), json.load(open(zbones))
    by = collections.defaultdict(list)
    for r in json.load(open(scene)):
        by[r['sid']].append(np.array(r['P']).reshape(-1, 3))
    app = {k: np.concatenate(v) for k, v in by.items()}
    out = {'supply': {}, 'nerves': {}}
    for side in ('l', 'r'):
        ys, D = field(app, ZB, side)
        for zn, (g, pref, r) in SPEC.items():
            C = resample(warp(fit(joined(ZC, zn, side)), ys, D))
            V, F = loft(C, r)
            node = f'{pref}_{side.upper()}' if g == 'supply' else f'{pref}_{side}'
            out[g][node] = {'positions': V.round(6).ravel().tolist(), 'indices': F.astype(int).tolist()}
            print(f'{node:26s} {len(C):3d} path points, y {C[:, 1].min():.3f}-{C[:, 1].max():.3f}')
    os.makedirs(outdir, exist_ok=True)
    for g in out:
        json.dump(out[g], open(os.path.join(outdir, f'parts_{g}.json'), 'w'))


if __name__ == '__main__':
    if sys.argv[1] == 'export':
        export(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'build':
        build(*sys.argv[2:6])
    else:
        sys.exit(__doc__)
