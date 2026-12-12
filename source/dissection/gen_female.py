#!/usr/bin/env python3
"""Drawn additions to the HuBMAP VH female pelvic organs (CC BY 4.0) for the Dissection screens:
  * endometrium: a 1.5 mm layer on the cavity surface of the HuBMAP uterine body (which is hollow in the source);
  * female urethra (about 3 cm in this body): from the bladder neck down and slightly forwards, about 8 mm in front of
    the anterior vaginal wall, to the external urethral orifice in front of the vaginal orifice; radius 3 mm;
  * external urethral sphincter: a sleeve round its middle third.
  python3 gen_female.py female_nodes.json data/female_drawn.json"""
import json, sys
from collections import deque
import numpy as np
src, out = sys.argv[1:3]; H = json.load(open(src)); res = {}
def weld(name):
    V = np.array(H[name]['v']).reshape(-1, 3); T = np.array(H[name]['t']).reshape(-1, 3)
    key = {}; idx = np.array([key.setdefault(tuple(np.round(v, 6)), len(key)) for v in V]); W = np.zeros((len(key), 3)); W[idx] = V
    return W, idx[T]
W, T = weld('VH_F_body_of_uterus')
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
inner = T[vol[comp] < 0]
FN = np.cross(W[inner[:, 1]] - W[inner[:, 0]], W[inner[:, 2]] - W[inner[:, 0]]); N = np.zeros_like(W)
for k in range(3): np.add.at(N, inner[:, k], FN)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
k = len(W); P = np.concatenate([W, W + N * 0.0015]); F = np.concatenate([inner[:, ::-1], inner + k])
res['drawn:endometrium'] = {'v': P.round(6).ravel().tolist(), 't': F.ravel().tolist()}

def tube(P, r, sides=14):
    P = np.asarray(P, float); n = len(P); Tg = np.gradient(P, axis=0); Tg /= np.linalg.norm(Tg, axis=1, keepdims=True)
    a = np.array([1.0, 0, 0]); Nn = np.cross(Tg[0], a); Nn /= np.linalg.norm(Nn); V, F = [], []
    rr = np.broadcast_to(np.asarray(r, float), (n,))
    for i in range(n):
        if i: Nn = Nn - Tg[i] * np.dot(Nn, Tg[i]); Nn /= np.linalg.norm(Nn)
        B = np.cross(Tg[i], Nn)
        for kk in range(sides): ang = 2 * np.pi * kk / sides; V.append(P[i] + rr[i] * (np.cos(ang) * Nn + np.sin(ang) * B))
    for i in range(n - 1):
        for kk in range(sides): x, y = i * sides + kk, i * sides + (kk + 1) % sides; F += [x, x + sides, y, y, x + sides, y + sides]
    c0 = len(V); V.append(P[0]); c1 = len(V); V.append(P[-1]); e = (n - 1) * sides
    for kk in range(sides): F += [c0, (kk + 1) % sides, kk, c1, e + kk, e + (kk + 1) % sides]
    return np.array(V), F
neck = np.array(H['VH_F_urinary_bladder_neck_smooth_muscle']['v']).reshape(-1, 3).mean(0)
Vg = np.array(H['VH_F_vagina']['v']).reshape(-1, 3); vy = Vg[:, 1].min()
pts = []
for u in np.linspace(0, 1, 16):
    y = neck[1] + (vy + 0.0025 - neck[1]) * u
    s = Vg[np.abs(Vg[:, 1] - y) < 0.002]; front = s[:, 2].max() if len(s) else neck[2]
    z = max(front + 0.008, neck[2] - 0.001) if u < 0.9 else front + 0.009 + 0.004 * (u - 0.9) / 0.1
    pts.append([neck[0] + (Vg[:, 0].mean() - neck[0]) * u, y, z])
pts = np.array(pts)
for _ in range(3): pts[1:-1] = (pts[:-2] + 2 * pts[1:-1] + pts[2:]) / 4
V, F = tube(pts, 0.003); res['drawn:female_urethra'] = {'v': V.round(6).ravel().tolist(), 't': F}
mid = pts[5:11]; Vo, Fo = tube(mid, 0.0055, 18)
res['drawn:female_external_sphincter'] = {'v': Vo.round(6).ravel().tolist(), 't': Fo}
json.dump(res, open(out, 'w'))
print('urethra length mm', round(float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()) * 1000, 1))
