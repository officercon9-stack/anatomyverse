#!/usr/bin/env python3
"""Close the four nerve/vessel gaps left by the 12 Dec 2026 audit (tests/nerve_vessel_audit.py).

1. Spinal cord / cauda equina (1.3 cm apart). Cause: zn_cauda_equina and zn_spinal_roots
   were exported in Z-Anatomy's raw frame, without the documented pelvis fit that every other
   Z-Anatomy import and the app's skeleton use (they matched the raw atlas to 0.7 mm; the
   app's HuBMAP cord matches the fitted atlas cord to 0.7 cm). Fix: apply the fit
   x' = 1.067x, y' = 0.967y + 0.0581, z' = 1.067z + 0.0136 to those two nodes.
2. Musculocutaneous nerve, first ~10 cm missing. Cause: the plexus import stops at the
   posterior cord; Z-Anatomy has no lateral or medial cord curve and its own
   musculocutaneous curve also starts in the arm, so no scan-derived source exists. Fix: a
   drawn bridge (cubic Bezier) from the meeting point of the anterior divisions of the
   superior and middle trunks (the start of the lateral cord) to the start of the existing
   nerve, leaving each end along its own direction; split at the lateral border of
   pectoralis minor (|x| = 0.160 m): medial part -> brachial plexus (lateral cord), lateral
   part -> musculocutaneous nerve. Checked clear of the axillary artery and bones.
3. Cephalic vein ending 3.6 cm short of the axillary vein. Fix: Z-Anatomy's terminal
   segment of the cephalic vein (from the level of the app vein's end to its junction with
   the axillary vein), placed by a similarity transform (rotation, uniform scale, shift)
   whose ends are the app cephalic vein's end and the nearest point of the app axillary vein.
4. Saphenous nerve starting 3 cm from the femoral nerve. Fix: Z-Anatomy's saphenous nerve
   from its origin at the femoral nerve (femoral-nerve frame at the top, blended into the
   same bone alignment as the femoral vessels by mid-thigh, so it runs with the artery in
   the adductor canal) down to y 0.62, the existing course below y 0.50 (clear of the
   tibia), and a tangent-matched curve between.

Inputs: Z-Anatomy Startup.blend (step `export`, needs bpy), the app scene dump
(source/dump_scene_points.cjs), zbones.json from source/align_zanatomy_limb_curves.py,
and per-GLB node dumps from source/replace_glb_nodes.mjs:

  python3 source/fix_nerve_vessel_gaps.py export Startup.blend z2.json
  node source/replace_glb_nodes.mjs dump models/zanatomy-nerves-r2.glb nerves.json \
      zn_brachial_plexus,zn_cauda_equina,zn_spinal_roots,zn_musculocutaneous_l,zn_musculocutaneous_r,zn_femoral_l,zn_femoral_r
  node source/replace_glb_nodes.mjs dump models/anatomyverse-limbsupply-r2.glb supply.json \
      cephalic_vein_L,cephalic_vein_R,saphenous_nerve_L,saphenous_nerve_R,axillary_vein_L,axillary_vein_R
  python3 source/fix_nerve_vessel_gaps.py build z2.json zbones.json scene.json nerves.json supply.json outdir
  node source/replace_glb_nodes.mjs replace <glb> <glb> outdir/parts_nerves.json   (and parts_supply.json)

Run `build` once per file pair (full and models/lite/), each from that file's own dump.
"""
import collections
import json
import os
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree, shortest_path
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
FIT = lambda P: np.c_[1.067 * P[:, 0], 0.967 * P[:, 1] + 0.0581, 1.067 * P[:, 2] + 0.0136]
R_CORD, R_MC, R_CEPH, R_SAPH = .0010, .0012, .0032, .0020   # radii the neighbouring parts already have
PEC_MINOR_LATERAL_X = 0.160


def export(blend, out):
    import bpy
    from mathutils.geometry import interpolate_bezier
    bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False)   # read-only, never saved

    def curve(o):
        M, L = o.matrix_world, []
        for sp in o.data.splines:
            if sp.type == 'BEZIER':
                bp, P = sp.bezier_points, []
                for i in range(len(bp) - 1):
                    seg = interpolate_bezier(bp[i].co, bp[i].handle_right, bp[i + 1].handle_left, bp[i + 1].co, 24)
                    P += [list(M @ v) for v in (seg if i == 0 else seg[1:])]
            else:
                P = [list(M @ p.co.to_3d()) for p in sp.points]
            L.append(P)
        return L
    cl = {}
    for s in ('l', 'r'):
        for n in ('Cephalic vein', 'Axillary vein', 'Saphenous nerve',
                  'Anterior division of superior trunk of brachial plexus',
                  'Anterior division of middle trunk of brachial plexus'):
            cl[f'{n}.{s}'] = curve(bpy.data.objects[f'{n}.{s}'])
    json.dump({'cl': cl}, open(out, 'w'))


def raw(v):
    a = np.asarray(v, float).reshape(-1, 3)
    return np.c_[a[:, 0], a[:, 2], -a[:, 1]]


def unit(v):
    return v / np.linalg.norm(v)


def tube_centreline(P, r, step=0.003):
    """Centre line of a tube point cloud (vertex order not needed): shrink points onto the axis,
    thin, then take the longest path through a k-nearest-neighbour minimum spanning tree."""
    Q = np.unique(np.asarray(P, float).round(6), axis=0)
    for _ in range(4):
        t = cKDTree(Q)
        Q = np.array([Q[i].mean(0) for i in t.query_ball_point(Q, 2.5 * r)])
    _, idx = np.unique(np.floor(Q / step).astype(int), axis=0, return_index=True)
    S = Q[np.sort(idx)]
    k = min(10, len(S))
    dd, ii = cKDTree(S).query(S, k=k)
    G = coo_matrix((dd[:, 1:].ravel() + 1e-9, (np.repeat(np.arange(len(S)), k - 1), ii[:, 1:].ravel())), shape=(len(S),) * 2)
    T = minimum_spanning_tree(G); T = T + T.T
    D0 = shortest_path(T, indices=0)
    a = int(np.argmax(np.where(np.isinf(D0), -1, D0)))
    Da, pred = shortest_path(T, indices=a, return_predecessors=True)
    b = int(np.argmax(np.where(np.isinf(Da), -1, Da)))
    path = [b]
    while path[-1] != a:
        path.append(pred[path[-1]])
    C = S[path]
    for _ in range(3):
        C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
    return C


def top_first(C):
    return C if C[0, 1] >= C[-1, 1] else C[::-1]


def bez(P0, T0, P1, T1, n=40):
    L = np.linalg.norm(P1 - P0)
    c0, c1 = P0 + T0 * L / 3, P1 - T1 * L / 3
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * P0 + 3 * (1 - t) ** 2 * t * c0 + 3 * (1 - t) * t ** 2 * c1 + t ** 3 * P1


def similarity(a0, a1, b0, b1):
    u, v = a1 - a0, b1 - b0
    s = np.linalg.norm(v) / np.linalg.norm(u)
    u1, v1 = unit(u), unit(v)
    ax = np.cross(u1, v1); sn, cs = np.linalg.norm(ax), np.dot(u1, v1)
    if sn < 1e-9:
        Rm = np.eye(3)
    else:
        k = ax / sn
        K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        Rm = np.eye(3) + sn * K + (1 - cs) * K @ K
    return (lambda P: (P - a0) @ (s * Rm).T + b0), s, float(np.degrees(np.arctan2(sn, cs)))


def tube(path, r, step=0.003):
    sys.path.insert(0, HERE)
    from align_zanatomy_limb_curves import loft, resample
    return loft(resample(np.asarray(path, float), step), r)


def merged(base, extra):
    """existing node geometry + extra tubes, as one mesh"""
    P, I = list(base['positions']), list(base['indices'])
    for V, F in extra:
        off = len(P) // 3
        P += V.round(6).ravel().tolist()
        I += (F.astype(int) + off).tolist()
    return {'positions': P, 'indices': I}


def build(z2, zbones, scene, nerves, supply, outdir):
    sys.path.insert(0, HERE)
    import align_zanatomy_limb_curves as al
    Z = json.load(open(z2))['cl']; ZB = json.load(open(zbones))
    N, S = json.load(open(nerves)), json.load(open(supply))
    by = collections.defaultdict(list)
    for r in json.load(open(scene)):
        by[r['sid']].append(np.array(r['P']).reshape(-1, 3))
    app = {k: np.concatenate(v) for k, v in by.items()}
    G = lambda D, n: np.array(D[n]['positions']).reshape(-1, 3)
    pn, ps, log = {}, {}, []

    # 1. cauda equina + spinal roots: apply the documented fit
    for n in ('zn_cauda_equina', 'zn_spinal_roots'):
        pn[n] = {'positions': FIT(G(N, n)).round(6).ravel().tolist(), 'indices': N[n]['indices']}

    cords = []
    for side in ('l', 'r'):
        sg, Sn, cs = (1 if side == 'l' else -1), ('left' if side == 'l' else 'right'), side.upper()
        # 2. lateral cord + first part of the musculocutaneous nerve
        ends, tans = [], []
        for k in ('superior', 'middle'):
            L = raw(max(Z[f'Anterior division of {k} trunk of brachial plexus.{side}'], key=len))
            i = int(np.argmax(sg * L[:, 0])); j = i - 6 if i == len(L) - 1 else i + 6
            ends.append(L[i]); tans.append(unit(L[i] - L[j]))
        mc = top_first(tube_centreline(G(N, f'zn_musculocutaneous_{side}'), R_MC))
        B = bez(np.mean(ends, 0), unit(np.mean(tans, 0)), mc[0], unit(mc[4] - mc[0]))
        k = int(np.argmax(np.abs(B[:, 0]) >= PEC_MINOR_LATERAL_X))
        cords.append(tube(B[:k + 1], R_CORD))
        pn[f'zn_musculocutaneous_{side}'] = merged(N[f'zn_musculocutaneous_{side}'], [tube(B[k:], R_MC)])
        da = cKDTree(app[f'axillary-artery-{Sn}']).query(B)[0].min()
        log.append(f'{side} lateral cord + musculocutaneous bridge {np.linalg.norm(np.diff(B, axis=0), axis=1).sum() * 100:.1f} cm, split at point {k}/{len(B)}, nearest axillary artery sample {da * 1000:.1f} mm')

        # 3. cephalic vein terminal segment
        ceph = top_first(tube_centreline(G(S, f'cephalic_vein_{cs}'), R_CEPH))
        axv = tube_centreline(G(S, f'axillary_vein_{cs}'), .0050)
        Zc = top_first(al.fit(max(Z[f'Cephalic vein.{side}'], key=len)))
        j = int(np.argmin(np.linalg.norm(Zc - ceph[0], axis=1)))
        seg = Zc[:j + 1][::-1]
        T, sc, ang = similarity(seg[0], seg[-1], ceph[0], axv[int(np.argmin(np.linalg.norm(axv - seg[-1], axis=1)))])
        Bc = T(seg)
        ps[f'cephalic_vein_{cs}'] = merged(S[f'cephalic_vein_{cs}'], [tube(Bc, R_CEPH)])
        log.append(f'{side} cephalic terminal segment {np.linalg.norm(np.diff(Bc, axis=0), axis=1).sum() * 100:.1f} cm (scale {sc:.2f}, turned {ang:.0f} deg)')

        # 4. saphenous nerve
        Zs = np.array(max(Z[f'Saphenous nerve.{side}'], key=len))
        Zs = Zs if Zs[0, 2] > Zs[-1, 2] else Zs[::-1]
        ys, D = al.field(app, ZB, side)
        r_, w_ = raw(Zs), al.warp(al.fit(Zs), ys, D)
        t = np.clip((0.86 - w_[:, 1]) / (0.86 - 0.74), 0, 1)[:, None]; t = t * t * (3 - 2 * t)
        Bz = (1 - t) * r_ + t * w_
        old = top_first(tube_centreline(G(S, f'saphenous_nerve_{cs}'), R_SAPH))
        up, dn = top_first(Bz[Bz[:, 1] >= 0.62]), top_first(old[old[:, 1] <= 0.50])
        mid = bez(up[-1], unit(up[-1] - up[-4]), dn[0], unit(dn[3] - dn[0]), 30)
        F = np.vstack([up, mid[1:-1], dn])
        V, Fi = tube(F, R_SAPH)
        ps[f'saphenous_nerve_{cs}'] = {'positions': V.round(6).ravel().tolist(), 'indices': Fi.astype(int).tolist()}
        dfn = cKDTree(G(N, f'zn_femoral_{side}')).query(F[0])[0]
        log.append(f'{side} saphenous {np.linalg.norm(np.diff(F, axis=0), axis=1).sum() * 100:.1f} cm, starts {dfn * 1000:.1f} mm from the femoral nerve')
    pn['zn_brachial_plexus'] = merged(N['zn_brachial_plexus'], cords)
    os.makedirs(outdir, exist_ok=True)
    json.dump(pn, open(os.path.join(outdir, 'parts_nerves.json'), 'w'))
    json.dump(ps, open(os.path.join(outdir, 'parts_supply.json'), 'w'))
    print('\n'.join(log))


if __name__ == '__main__':
    if sys.argv[1] == 'export':
        export(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'build':
        build(*sys.argv[2:8])
    else:
        sys.exit(__doc__)
