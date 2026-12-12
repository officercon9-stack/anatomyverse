#!/usr/bin/env python3
"""Magnified stomach views drawn by 3D Anatomy (schematic, pending expert review).
data/stomach_wall.json  - stepped block of the wall (mm): mucosa with gastric pits and glands, muscularis mucosae,
                          submucosa with artery, vein and submucosal plexus, muscularis externa (oblique, circular,
                          longitudinal) with the myenteric plexus between circular and longitudinal, serosa.
data/gastric_gland.json - one fundic gland (units of 10 um): gastric pit lined by surface mucous cells, neck with
                          mucous neck cells, body with parietal and chief cells, an enteroendocrine cell, lamina propria.
  python3 gen_stomach_micro.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(11)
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

def box(lo, hi):
    x0, y0, z0 = lo; x1, y1, z1 = hi
    V = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], float)
    return V, [0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 1, 5, 0, 5, 4, 2, 3, 7, 2, 7, 6, 1, 2, 6, 1, 6, 5, 0, 4, 7, 0, 7, 3]
def ell(c, r, nu=10, nv=14):
    V = []
    for i in range(nu + 1):
        th = np.pi * i / nu
        for k in range(nv): ph = 2 * np.pi * k / nv; V.append([c[0] + r[0] * np.sin(th) * np.cos(ph), c[1] + r[1] * np.cos(th), c[2] + r[2] * np.sin(th) * np.sin(ph)])
    F = []
    for i in range(nu):
        for k in range(nv): a, b = i * nv + k, i * nv + (k + 1) % nv; F += [a, b, a + nv, b, b + nv, a + nv]
    return np.array(V), F
class M:
    def __init__(s): s.V = []; s.F = []
    def add(s, V, F): o = len(s.V); s.V += list(map(list, V)); s.F += [i + o for i in F]
    def out(s, k): return {'v': (np.array(s.V) * k).round(8).ravel().tolist(), 't': s.F}

# ---------------- wall block (mm). y = 0 at the serosa, rising towards the lumen; each layer steps back in x
Lz = 2.4
layers = [  # name, y0, y1, x_end (stepped)
 ('serosa', 0.0, 0.08, 7.0), ('longitudinal-muscle', 0.08, 0.55, 6.3), ('circular-muscle', 0.55, 1.3, 5.6), ('oblique-muscle', 1.3, 1.65, 4.9),
 ('submucosa-block', 1.65, 2.35, 4.2), ('muscularis-mucosae', 2.35, 2.43, 3.5), ('mucosa-block', 2.43, 3.35, 3.5)]
W = {}
for name, y0, y1, xe in layers:
    m = M(); m.add(*box((0, y0, 0), (xe, y1, Lz))); W[name] = m
# gastric pits and glands: straight tubes down from the surface through the mucosa
gl = M(); pits = M()
for x in np.arange(0.18, 3.4, 0.28):
    for z in np.arange(0.18, Lz, 0.3):
        xx, zz = x + rng.uniform(-0.04, 0.04), z + rng.uniform(-0.04, 0.04)
        gl.add(*tube([[xx, 2.47, zz], [xx + 0.01, 2.9, zz], [xx, 3.12, zz]], 0.055, 8))
        pits.add(*tube([[xx, 3.1, zz], [xx, 3.37, zz]], 0.045, 8))
W['gastric-glands'] = gl; W['gastric-pits'] = pits
# submucosal vessels and plexus
art = M(); art.add(*tube([[0.05, 1.9, z] for z in np.linspace(0.05, Lz - 0.05, 6)], 0.12, 12)); W['submucosal-artery'] = art
vein = M(); vein.add(*tube([[0.5, 2.0, z] for z in np.linspace(0.05, Lz - 0.05, 6)], 0.15, 12)); W['submucosal-vein'] = vein
plex = M()
for z in np.arange(0.3, Lz, 0.6): plex.add(*tube([[x, 2.12 + 0.04 * np.sin(x * 5), z + 0.08 * np.sin(x * 3)] for x in np.linspace(1.0, 4.0, 18)], 0.025, 6))
myen = M()
for z in np.arange(0.3, Lz, 0.5): myen.add(*tube([[x, 0.555 + 0.02 * np.sin(x * 6), z + 0.1 * np.sin(x * 2)] for x in np.linspace(0.3, 6.0, 26)], 0.03, 6))
W['submucosal-plexus'] = plex; W['myenteric-plexus'] = myen
# fibre direction cues on the visible top of each muscle layer
for name, y0, y1, xe, kind in [('longitudinal-fibres', 0.08, 0.55, 6.3, 'x'), ('circular-fibres', 0.55, 1.3, 5.6, 'z'), ('oblique-fibres', 1.3, 1.65, 4.9, 'd')]:
    m = M(); y = y1 + 0.005
    if kind == 'x':
        for z in np.arange(0.12, Lz, 0.18): m.add(*tube([[xe - 0.68, y, z], [xe - 0.04, y, z]], 0.035, 6))
    elif kind == 'z':
        for x in np.arange(xe - 0.66, xe - 0.02, 0.13): m.add(*tube([[x, y, 0.05], [x, y, Lz - 0.05]], 0.035, 6))
    else:
        for o in np.arange(-0.6, 2.6, 0.2):
            P = np.array([[xe - 0.68 + t, y, o + t * 1.2] for t in np.linspace(0, 0.66, 8)]); P = P[(P[:, 2] > 0.03) & (P[:, 2] < Lz - 0.03)]
            if len(P) > 1: m.add(*tube(P, 0.035, 6))
    W[name] = m
json.dump({k: m.out(0.01) for k, m in W.items()}, open(os.path.join(HERE, 'data', 'stomach_wall.json'), 'w'))

# ---------------- gastric gland (units of 10 um): axis vertical, surface at the top (y = 0), base at y = -40
G = {k: M() for k in ['surface-mucous-cells', 'mucous-neck-cells', 'parietal-cells', 'chief-cells', 'enteroendocrine-cells', 'lamina-propria', 'gland-lumen']}
R_l = 0.9
def ring(y, kind, n, rad, size):
    for k in range(n):
        a = 2 * np.pi * (k + 0.5 * (int(y) % 2)) / n
        d = np.array([np.cos(a), 0, np.sin(a)]); c = np.array([0, y, 0]) + d * (R_l + rad)
        V, F = ell(np.zeros(3), size); rot = np.array([[d[0], 0, -d[2]], [0, 1, 0], [d[2], 0, d[0]]]).T
        G[kind].add(V @ rot.T + c, F)
for y in np.arange(-0.8, -9.0, -1.6): ring(y, 'surface-mucous-cells', 9, 1.0, (1.0, 0.75, 0.6))        # tall columnar cells lining the pit
for y in np.arange(-10.0, -15.0, -1.4): ring(y, 'mucous-neck-cells', 9, 0.9, (0.9, 0.65, 0.6))
for y in np.arange(-16.0, -40.0, -1.7):
    n = 8
    for k in range(n):
        a = 2 * np.pi * (k + 0.5 * (int(-y) % 2)) / n; d = np.array([np.cos(a), 0, np.sin(a)])
        frac = (-y - 16) / 24                                   # parietal cells mostly in the upper body, chief cells at the base
        kind = 'parietal-cells' if rng.random() > frac * 0.95 else 'chief-cells'
        if rng.random() < 0.04: kind = 'enteroendocrine-cells'
        size = (1.35, 1.2, 1.2) if kind == 'parietal-cells' else ((0.9, 0.75, 0.75) if kind == 'chief-cells' else (0.6, 0.55, 0.55))
        rad = 1.2 if kind == 'parietal-cells' else 0.9
        V, F = ell(np.zeros(3), size); rot = np.array([[d[0], 0, -d[2]], [0, 1, 0], [d[2], 0, d[0]]]).T
        G[kind].add(V @ rot.T + np.array([0, y, 0]) + d * (R_l + rad), F)
G['gland-lumen'].add(*tube([[0, 0.3, 0], [0, -20, 0], [0, -40.5, 0]], R_l * 0.7, 12))
# lamina propria: a block of connective tissue round the gland, open at the top
lp = M(); lp.add(*box((-5.5, -42, -5.5), (5.5, -0.2, 5.5))); G['lamina-propria'] = lp
json.dump({k: m.out(1e-5) for k, m in G.items()}, open(os.path.join(HERE, 'data', 'gastric_gland.json'), 'w'))
print('wall', {k: len(m.F) // 3 for k, m in W.items()}); print('gland', {k: len(m.F) // 3 for k, m in G.items()})
