#!/usr/bin/env python3
"""Fit the Z-Anatomy segmental pulmonary arteries and veins (CC BY-SA 4.0) into the HuBMAP VH male lung
(CC BY 4.0), using the bronchi both models share by name as landmarks: arteries run beside the bronchi,
so a map that brings Z-Anatomy's bronchial tree onto HuBMAP's carries the vessels with it.

  python3 fit_lung_vessels.py z_curves.json h_nodes.json out_dir

1. per lung, a similarity map (rotation, uniform scale, shift) from matching bronchi, refined by matched-name ICP;
2. a thin-plate-spline correction through the matched bronchial landmarks (centroid + both ends);
3. tubes lofted along the mapped centre lines, written as world-space meshes (JSON) for build_organs.
Reports the residual distance of every mapped bronchus to its HuBMAP counterpart, and where the vessels lie.
"""
import json, sys, os
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import RBFInterpolator

zc, hn, outdir = sys.argv[1:4]
Z = json.load(open(zc)); H = json.load(open(hn))
os.makedirs(outdir, exist_ok=True)

def hv(name):
    d = H['VH_M_' + name]; return np.array(d['v']).reshape(-1, 3)

PAIRS = {  # Z-Anatomy bronchus  ->  HuBMAP node(s)
 'R': {
  'Right main bronchus': ['right_main_bronchus'], 'Right superior lobar bronchus': ['right_superior_lobar_bronchus'],
  'Intermediate bronchus.r': ['right_intermediate_bronchus'], 'Middle lobar bronchus.r': ['right_middle_lobar_bronchus'],
  'Right inferior lobar bronchus': ['right_lower_lobar_bronchus'],
  'Apical segmental bronchus of right lung (BI)': ['right_apical_bronchus'], 'Posterior segmental bronchus of right lung (BII)': ['right_posterior_bronchus'],
  'Anterior segmental bronchus of right lung (BIII)': ['right_anterior_bronchus'], 'Lateral segmental bronchus of right lung (BIV)': ['right_lateral_bronchus'],
  'Medial segmental bronchus of right lung (BV)': ['right_medial_bronchus'], 'Superior segmental bronchus of right lung (BVI)': ['right_superior_bronchus'],
  'Medial basal segmental bronchus of right lung (BVII)': ['right_medial_basal_bronchus'], 'Anterior basal segmental bronchus of right lung (BVIII)': ['right_anterior_basal_bronchus'],
  'Lateral basal segmental bronchus of right lung (BIX)': ['right_lateral_basal_bronchus'], 'Posterior basal segmental bronchus of right lung (BX)': ['right_posterior_basal'],
 },
 'L': {
  'Left main bronchus': ['left_main_bronchus'], 'Left superior lobar bronchus': ['left_superior_lobar_bronchus'], 'Left inferior lobar bronchus': ['left_inferior_lobar_bronchus'],
  'Apicoposterior segmental bronchus of left lung (BI+BII)': ['left_apical_bronchus'],
  'Anterior segmental bronchus of left lung (BIII)': ['left_anterior_bronchus'], 'Superior lingular segmental bronchus of left lung (BIV)': ['left_lingula_superior_bronchus'],
  'Inferior lingular segmental bronchus of left lung (BV)': ['left_lingula_inferior_bronchus'], 'Superior segmental bronchus of left lung (BVI)': ['left_superior_bronchus'],
  'Medial basal segmental bronchus of left lung (BVII)': ['left_medial_basal_bronchus'], 'Anterior basal segmental bronchus of left lung (BVIII)': ['left_anterior_basal_bronchus'],
  'Lateral basal segmental bronchus of left lung (BIX)': ['left_lateral_basal_bronchus'], 'Posterior basal segmental bronchus of left lung (BX)': ['left_posterior_basal_bronchus'],
 }}

def zpts(name): return np.concatenate([np.array(l) for l in Z[name]['lines']])
def side_of(name):
    n = name.lower()
    if 'right' in n or n.endswith('.r'): return 'R'
    if 'left' in n or n.endswith('.l'): return 'L'
    return None

def affine_fit(A, B, w=None):
    """similarity (rotation, uniform scale, shift) B ~ s R A + t (Umeyama), as a 4x3 matrix; a free affine
    collapses towards the bronchial tree, so the shape is kept rigid here and local differences go to the TPS."""
    ma, mb = A.mean(0), B.mean(0); A0, B0 = A - ma, B - mb
    U, S, Vt = np.linalg.svd(B0.T @ A0 / len(A))
    D = np.eye(3); D[2, 2] = np.sign(np.linalg.det(U @ Vt))
    R = U @ D @ Vt; sc = np.trace(np.diag(S) @ D) / (A0 ** 2).sum(1).mean()
    L = (sc * R).T; return np.vstack([L, mb - ma @ L])
def apply(M, P): return np.hstack([P, np.ones((len(P), 1))]) @ M

def affine_free(A, B):
    Ah = np.hstack([A, np.ones((len(A), 1))]); M, *_ = np.linalg.lstsq(Ah, B, rcond=None); return M

report = {'sides': {}}
maps = {}
CARINA = np.concatenate([hv('carina')]).mean(0)
for side, pairs in PAIRS.items():
    # 1) global map from lung surface to lung surface (Z-Anatomy lobes -> HuBMAP segments), symmetric affine ICP
    zs = 'left lung' if side == 'L' else 'right lung'; hs_ = 'left_' if side == 'L' else 'right_'
    ZL = np.concatenate([np.array(v['verts']) for k, v in Z.items() if k.startswith('MESH') and zs in k])
    HL = np.concatenate([hv(k[5:]) for k in H if 'bronchopulmonary_segment' in k and k[5:].startswith(hs_)])
    sc = (HL.max(0) - HL.min(0)) / (ZL.max(0) - ZL.min(0))
    M = np.vstack([np.diag(sc), HL.mean(0) - ZL.mean(0) * sc])
    tH, tZ = cKDTree(HL), None
    for it in range(25):
        Q = apply(M, ZL); tZ = cKDTree(Q)
        d1, i1 = tH.query(Q); d2, i2 = tZ.query(HL)
        A = np.concatenate([ZL, ZL[i2]]); B = np.concatenate([HL[i1], HL])
        M = affine_free(A, B)
    surf = float(np.median(np.concatenate([tH.query(apply(M, ZL))[0], cKDTree(apply(M, ZL)).query(HL)[0]]))) * 1000
    # 2) thin-plate-spline correction through the proximal end of every matched bronchus
    trees = {z: cKDTree(np.concatenate([hv(h) for h in hs])) for z, hs in pairs.items()}
    src, dst = [], []
    for z, t in trees.items():
        for line in Z[z]['lines']:
            P = np.array(line); e = P[0] if np.linalg.norm(P[0] - P[-1]) < 1e-9 else (P[0] if np.linalg.norm(apply(M, P[:1])[0] - CARINA) < np.linalg.norm(apply(M, P[-1:])[0] - CARINA) else P[-1])
            q = apply(M, np.array([e]))[0]; dd, ii = t.query(q, k=16); src.append(q); dst.append(t.data[ii].mean(0))
    src, dst = np.array(src), np.array(dst)
    # anchor the lung surface so the correction stays local to the bronchial tree
    anc = HL[::max(1, len(HL) // 150)]
    src = np.concatenate([src, anc]); dst = np.concatenate([dst, anc])
    tps = RBFInterpolator(src, dst - src, kernel='thin_plate_spline', smoothing=1e-5)
    maps[side] = (M, tps)
    res = {}
    for z, t in trees.items():
        Q = apply(M, zpts(z)); Q = Q + tps(Q); d, _ = t.query(Q); res[z] = round(float(np.percentile(d, 25)) * 1000, 1)
    sv = np.linalg.svd(M[:3], compute_uv=False)
    report['sides'][side] = {'affine_singular_values': [round(float(x), 3) for x in sv], 'lung_surface_median_mm': round(surf, 1),
                             'bronchus_closest_quarter_mm': res, 'tps_max_shift_mm': round(float(np.abs(tps(src)).max()) * 1000, 1)}

def mapped(name):
    s = side_of(name); M, tps = maps[s]
    out = []
    for line in Z[name]['lines']:
        P = np.array(line); Q = apply(M, P); out.append(Q + tps(Q))
    return out

def resample(P, step=0.0015):
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1); L = np.concatenate([[0], np.cumsum(seg)])
    if L[-1] < 1e-6: return P
    n = max(2, int(L[-1] / step) + 1); s = np.linspace(0, L[-1], n)
    return np.stack([np.interp(s, L, P[:, j]) for j in range(3)], 1)

def smooth(P, k=2):
    Q = P.copy()
    for _ in range(k): Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    return Q

def loft(P, r0, r1, sides=8):
    n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    a = np.array([0, 0, 1.0]) if abs(T[0][2]) < 0.9 else np.array([1.0, 0, 0])
    N = np.cross(T[0], a); N /= np.linalg.norm(N); V, F = [], []
    for i in range(n):
        if i: N = N - T[i] * np.dot(N, T[i]); N /= np.linalg.norm(N) + 1e-12
        B = np.cross(T[i], N); r = r0 + (r1 - r0) * i / max(1, n - 1)
        for k in range(sides):
            a_ = 2 * np.pi * k / sides; V.append(P[i] + r * (np.cos(a_) * N + np.sin(a_) * B))
    for i in range(n - 1):
        for k in range(sides):
            a_, b_ = i * sides + k, i * sides + (k + 1) % sides; c_, d_ = a_ + sides, b_ + sides
            F += [a_, c_, b_, b_, c_, d_]
    # end caps (closed tubes give solid cut faces)
    c0 = len(V); V.append(P[0]); c1 = len(V); V.append(P[-1])
    for k in range(sides):
        F += [c0, (k + 1) % sides, k]; b = (n - 1) * sides; F += [c1, b + k, b + (k + 1) % sides]
    return np.array(V), F

# vessels to build: segmental arteries (and the lingular / lobar ones), segmental veins and their trunks
VESSELS = [k for k in Z if ('artery' in k or 'vein' in k) and side_of(k)]
RAD = {'artery': (0.0032, 0.0016), 'vein': (0.0030, 0.0014)}
meshes = {}
bron_all = cKDTree(np.concatenate([hv(n[5:]) for n in H if ('bronchus' in n or n.endswith('posterior_basal') or 'trachea' in n) and 'cartilage' not in n]))

vrep = {}
for k in VESSELS:
    kind = 'artery' if 'artery' in k else 'vein'
    if k in ('Left pulmonary artery', 'Right pulmonary artery', 'Left superior pulmonary vein', 'Left inferior pulmonary vein', 'Right superior pulmonary vein', 'Right inferior pulmonary vein'):
        continue  # the main pulmonary arteries and veins come from HuBMAP itself
    Vs, Fs = [], []; dists = []
    for Q in mapped(k):
        P = smooth(resample(Q))
        if len(P) < 2: continue
        r0, r1 = RAD[kind]
        if 'segmental' in k or 'lingular' in k: r0, r1 = r0 * 0.8, r1
        v, f = loft(P, r0, r1); o = sum(len(x) for x in Vs); Vs.append(v); Fs += [i + o for i in f]
        dists.append(bron_all.query(P)[0])
    if not Vs: continue
    V = np.concatenate(Vs); meshes[k] = {'v': V.round(5).ravel().tolist(), 't': Fs, 'kind': kind}
    d = np.concatenate(dists); vrep[k] = round(float(np.median(d)) * 1000, 1)
report['vessel_median_mm_to_nearest_bronchus_surface'] = vrep
json.dump(meshes, open(os.path.join(outdir, 'lung_vessels.json'), 'w'))
json.dump(report, open(os.path.join(outdir, 'fit_report.json'), 'w'), indent=1)
print(json.dumps(report['sides'], indent=1))
print('vessels', len(meshes), 'median distance to bronchi (mm):', sorted(vrep.values()))
