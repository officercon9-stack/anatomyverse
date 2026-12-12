#!/usr/bin/env python3
"""Magnified vocal fold layers, drawn by 3D Anatomy (schematic, pending expert review).
A short length of one vocal fold cut across: stratified squamous epithelium, superficial lamina propria
(Reinke's space), intermediate and deep lamina propria (together the vocal ligament), and the vocalis
(thyroarytenoid) muscle with its fibre bundles; elastic fibres in the intermediate layer and collagen fibres in
the deep layer. Units: millimetres.   python3 gen_vocalfold.py  -> data/vocalfold.json"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
U = 0.001
def profile(n=60):
    # cross-section of a vocal fold (x lateral, y up): flat top, rounded free edge at x=0, sloping underside
    pts = []
    for a in np.linspace(np.pi / 2, np.pi * 1.35, 18): pts.append([0.9 + 0.9 * np.cos(a), 0.9 * np.sin(a) - 0.4])
    last = pts[-1]
    for t in np.linspace(0, 1, 16)[1:]: pts.append([last[0] + (7.0 - last[0]) * t, last[1] + (-5.2 - last[1]) * t])
    pts.append([7.0, 0.5]);
    for t in np.linspace(0, 1, 16)[1:-1]: pts.append([7.0 - 6.1 * t, 0.5])
    return np.array(pts)
P0 = profile(); BASE = np.array([7.0, -1.8])
def extrude(poly, z0, z1, nz=2):
    m = len(poly); V = []
    for z in np.linspace(z0, z1, nz):
        for x, y in poly: V.append([x, y, z])
    F = []
    for i in range(nz - 1):
        for k in range(m):
            a, b = i * m + k, i * m + (k + 1) % m; F += [a, b, a + m, b, b + m, a + m]
    c0 = len(V); V.append([*poly.mean(0), z0]); c1 = len(V); V.append([*poly.mean(0), z1])
    for k in range(m): F += [c0, k, (k + 1) % m, c1, (nz - 1) * m + (k + 1) % m, (nz - 1) * m + k]
    return np.array(V), F
def tube(P, r, sides=8):
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
    a = np.array([0, 1.0, 0]) if abs(T[0][1]) < 0.9 else np.array([1.0, 0, 0]); N = np.cross(T[0], a); N /= np.linalg.norm(N); V, F = [], []
    for i in range(n):
        if i: N = N - T[i] * np.dot(N, T[i]); N /= np.linalg.norm(N)
        B = np.cross(T[i], N)
        for k in range(sides): ang = 2 * np.pi * k / sides; V.append(P[i] + r * (np.cos(ang) * N + np.sin(ang) * B))
    for i in range(n - 1):
        for k in range(sides): x, y = i * sides + k, i * sides + (k + 1) % sides; F += [x, x + sides, y, y, x + sides, y + sides]
    c0 = len(V); V.append(P[0]); c1 = len(V); V.append(P[-1]); e = (n - 1) * sides
    for k in range(sides): F += [c0, (k + 1) % sides, k, c1, e + k, e + (k + 1) % sides]
    return np.array(V), F
L0, L1 = -2.5, 2.5
layers = [('epithelium', 1.0), ('superficial-lamina-propria', 0.975), ('intermediate-lamina-propria', 0.885), ('deep-lamina-propria', 0.82), ('vocalis-muscle', 0.74)]
out = {}
for name, s in layers:
    poly = BASE + (P0 - BASE) * s; V, F = extrude(poly, L0, L1)
    out[name] = {'v': (V * U).round(8).ravel().tolist(), 't': F}
rng = np.random.default_rng(3)
def inside(poly, x, y):
    c = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c
def band(s_out, s_in, k, tries=4000):
    po, pi = BASE + (P0 - BASE) * s_out, BASE + (P0 - BASE) * s_in; pts = []
    for _ in range(tries):
        x, y = rng.uniform(0, 7), rng.uniform(-5, 0.6)
        if inside(po, x, y) and not inside(pi, x, y): pts.append((x, y))
        if len(pts) >= k: break
    return pts
fib = {'elastic-fibres': [], 'collagen-fibres': [], 'muscle-fibres': []}
for name, (so, si, k, r, wav) in {'elastic-fibres': (0.88, 0.83, 22, 0.035, 0.12), 'collagen-fibres': (0.815, 0.75, 22, 0.05, 0.05), 'muscle-fibres': (0.72, 0.0, 40, 0.16, 0.0)}.items():
    Vs, Fs = [], []
    for x, y in band(so, si, k):
        ph = rng.uniform(0, 6.3); zs = np.linspace(L0 + 0.05, L1 - 0.05, 30)
        P = np.stack([x + wav * np.sin(zs * 2.4 + ph), y + wav * np.cos(zs * 1.7 + ph), zs], 1)
        V, F = tube(P, r); o = sum(len(v) for v in Vs); Vs.append(V); Fs += [i + o for i in F]
    out[name] = {'v': (np.concatenate(Vs) * U).round(8).ravel().tolist(), 't': Fs}
json.dump(out, open(os.path.join(HERE, 'data', 'vocalfold.json'), 'w'))
print({k: len(v['t']) // 3 for k, v in out.items()})
