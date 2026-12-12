#!/usr/bin/env python3
"""Bladder for the Dissection screens: HuBMAP VH male bladder (CC BY 4.0) parts as published, plus a thin mucosa
(urothelium + lamina propria) laid on the lumen side of the dome and base walls, which in the source are hollow
(outer and inner surfaces). Drawn mucosa thickness 1.2 mm.   python3 gen_bladder.py bladder_nodes.json data/bladder.json"""
import json, sys
from collections import deque
import numpy as np
src, out = sys.argv[1:3]; H = json.load(open(src)); res = {}
ur = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
for name, m in H.items():
    V = np.array(m['v']).reshape(-1, 3); T = np.array(m['t']).reshape(-1, 3)
    key = {}; idx = np.array([key.setdefault(tuple(np.round(v, 6)), len(key)) for v in V]); W = np.zeros((len(key), 3)); W[idx] = V; T = idx[T]
    res[name] = {'v': W.round(6).ravel().tolist(), 't': T.ravel().tolist()}
    if 'fundus' not in name: continue
    E = {}
    for ti, t in enumerate(T):
        for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): E.setdefault((min(a, b), max(a, b)), []).append(ti)
    comp = np.full(len(T), -1); c = 0
    for s in range(len(T)):
        if comp[s] >= 0: continue
        comp[s] = c; q = deque([s])
        while q:
            ti = q.popleft(); t = T[ti]
            for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                for tj in E[(min(a, b), max(a, b))]:
                    if comp[tj] < 0: comp[tj] = c; q.append(tj)
        c += 1
    vol = np.zeros(c); np.add.at(vol, comp, np.einsum('ij,ij->i', W[T[:, 0]], np.cross(W[T[:, 1]], W[T[:, 2]])) / 6)
    inner = T[vol[comp] < -2e-7]
    if not len(inner): continue
    FN = np.cross(W[inner[:, 1]] - W[inner[:, 0]], W[inner[:, 2]] - W[inner[:, 0]]); N = np.zeros_like(W)
    for k in range(3): np.add.at(N, inner[:, k], FN)
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    k = len(W); P = np.concatenate([W, W + N * 0.0012]); F = np.concatenate([inner[:, ::-1], inner + k])
    res['mucosa:' + name] = {'v': P.round(6).ravel().tolist(), 't': F.ravel().tolist()}
# external urethral sphincter (not in the source): a sleeve of muscle round the membranous urethra, from just below
# the prostatic apex for about 1.2 cm, drawn by 3D Anatomy from the urethra centre line
if ur:
    U = np.array(ur['VH_M_other_urethra']['v']).reshape(-1, 3); ay = np.array(ur['VH_M_apex_of_prostate']['v']).reshape(-1, 3)[:, 1].min()
    cs = [U[np.abs(U[:, 1] - y) < 0.0015].mean(0) for y in np.linspace(ay - 0.0012, ay - 0.0130, 7)]
    sides = 20; rings = []
    for c in cs:
        rings.append([c + np.array([np.cos(a), 0, np.sin(a)]) * r for r in (0.0046, 0.0017) for a in np.linspace(0, 2 * np.pi, sides, endpoint=False)])
    R = np.array(rings); n = len(R); V = R.reshape(-1, 3); F = []
    o = lambda i, l, k: i * 2 * sides + l * sides + k % sides
    for i in range(n - 1):
        for k in range(sides):
            F += [o(i, 0, k), o(i + 1, 0, k), o(i, 0, k + 1), o(i, 0, k + 1), o(i + 1, 0, k), o(i + 1, 0, k + 1)]
            F += [o(i, 1, k), o(i, 1, k + 1), o(i + 1, 1, k), o(i, 1, k + 1), o(i + 1, 1, k + 1), o(i + 1, 1, k)]
    for i, fl in ((0, True), (n - 1, False)):
        for k in range(sides):
            a, b, c2, d = o(i, 0, k), o(i, 0, k + 1), o(i, 1, k), o(i, 1, k + 1); F += ([a, b, c2, b, d, c2] if fl else [a, c2, b, b, c2, d])
    res['drawn:external_urethral_sphincter'] = {'v': V.round(6).ravel().tolist(), 't': F}
json.dump(res, open(out, 'w')); print(sorted(res))
