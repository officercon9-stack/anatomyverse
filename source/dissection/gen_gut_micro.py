#!/usr/bin/env python3
"""Magnified intestine views drawn by 3D Anatomy (schematic, pending expert review).
data/intestinal_wall.json - stepped block of small-intestine wall (mm): villi on a circular fold (plica), crypts,
                            muscularis mucosae, submucosa with vessels and plexus, circular and longitudinal muscle
                            with the myenteric plexus between them, serosa.
data/villus.json          - one villus and its crypt (units 10 um): enterocytes with a brush border, goblet cells,
                            central lacteal, capillary loop with arteriole and venule, crypt with Paneth and stem cells.
data/colon_segment.json   - a short length of colon (mm, not magnified): haustra, three taeniae coli, semilunar
                            folds inside, epiploic appendages, mucosa.
  python3 gen_gut_micro.py"""
import json, os
import numpy as np
from micro_helpers import M, tube, ell, prism
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(21)
def box(lo, hi): return prism([[lo[0], lo[2]], [hi[0], lo[2]], [hi[0], hi[2]], [lo[0], hi[2]]], lo[1], hi[1])

# ---------------- intestinal wall block (mm)
Lz = 2.4
W = {k: M() for k in ['serosa', 'longitudinal-muscle', 'circular-muscle', 'myenteric-plexus', 'submucosa', 'submucosal-vessels', 'muscularis-mucosae', 'lamina-propria', 'villi', 'crypts', 'plica-core']}
for name, y0, y1, xe in [('serosa', 0, 0.06, 6.0), ('longitudinal-muscle', 0.06, 0.32, 5.6), ('circular-muscle', 0.32, 0.85, 5.2), ('submucosa', 0.85, 1.35, 4.8), ('muscularis-mucosae', 1.35, 1.40, 4.4), ('lamina-propria', 1.40, 1.75, 4.4)]:
    W[name].add(*box((0, y0, 0), (xe, y1, Lz)))
for z in np.arange(0.3, Lz, 0.5): W['myenteric-plexus'].add(*tube([[x, 0.325 + 0.02 * np.sin(x * 6), z + 0.1 * np.sin(x * 2)] for x in np.linspace(0.3, 5.4, 24)], 0.025, 6))
W['submucosal-vessels'].add(*tube([[0.05, 1.05, z] for z in np.linspace(0.05, Lz - 0.05, 6)], 0.1, 10))
W['submucosal-vessels'].add(*tube([[0.4, 1.12, z] for z in np.linspace(0.05, Lz - 0.05, 6)], 0.12, 10))
# a circular fold (plica circularis): a ridge of submucosa covered with mucosa, running across the block
plica = lambda x: 0.9 * np.exp(-((x - 2.6) / 0.55) ** 2)
pts = []
for x in np.linspace(1.2, 4.0, 30): pts.append([x, 1.4 + plica(x)])
poly2 = [[x, 1.4] for x in (4.0, 1.2)] + [[x, 1.4] for x in ()]
# plica core as an extruded profile in x-y, along z
prof = np.array([[x, 1.40 + plica(x)] for x in np.linspace(1.2, 4.0, 30)] + [[4.0, 1.40], [1.2, 1.40]])
V = [[x, y, 0.02] for x, y in prof] + [[x, y, Lz - 0.02] for x, y in prof]; m = len(prof); F = []
for k in range(m): a, b = k, (k + 1) % m; F += [a, b, a + m, b, b + m, a + m]
c0 = len(V); V.append([2.6, 1.6, 0.02]); c1 = len(V); V.append([2.6, 1.6, Lz - 0.02])
for k in range(m): F += [c0, (k + 1) % m, k, c1, m + k, m + (k + 1) % m]
W['plica-core'].add(np.array(V), F)
top = lambda x: 1.75 + plica(x)
for x in np.arange(0.12, 4.35, 0.17):
    for z in np.arange(0.1, Lz, 0.17):
        xx, zz = x + rng.uniform(-0.03, 0.03), z + rng.uniform(-0.03, 0.03); b = top(xx)
        W['villi'].add(*tube([[xx, b - 0.05, zz], [xx, b + 0.25, zz], [xx + 0.01, b + 0.5, zz]], np.array([0.055, 0.05, 0.045]), 8))
        W['crypts'].add(*tube([[xx + 0.08, b - 0.33, zz + 0.08], [xx + 0.08, b - 0.02, zz + 0.08]], 0.03, 6))
json.dump({k: m.out(0.01) for k, m in W.items() if m.V}, open(os.path.join(HERE, 'data', 'intestinal_wall.json'), 'w'))

# ---------------- villus (units 10 um): about 0.5-1 mm tall, 0.1 mm wide
Vl = {k: M() for k in ['enterocytes', 'goblet-cells', 'brush-border', 'lacteal', 'villus-capillaries', 'arteriole', 'venule', 'crypt-cells', 'paneth-cells', 'villus-core']}
Hh, Rv = 60.0, 6.0
Vl['villus-core'].add(*tube([[0, -2, 0], [0, Hh * 0.5, 0], [0, Hh - 3, 0]], np.array([Rv - 1.6, Rv - 1.7, Rv - 2.6]), 18))
for y in np.arange(1.0, Hh - 4, 1.9):
    r = Rv - 0.4 - (1.3 if y > Hh - 10 else 0)
    n = 12
    for k in range(n):
        a = 2 * np.pi * (k + 0.5 * (int(y) % 2)) / n; d = np.array([np.cos(a), 0, np.sin(a)])
        kind = 'goblet-cells' if rng.random() < 0.13 else 'enterocytes'
        size = (0.75, 0.95, 0.75) if kind == 'enterocytes' else (0.9, 1.0, 0.9)
        Vl[kind].add(*ell(d * r, size, 7, 9, axis=d) if False else ell(d * r + np.array([0, y, 0]), size, 7, 9, axis=d))
        Vl['brush-border'].add(*ell(d * (r + 1.0) + np.array([0, y, 0]), (0.25, 0.85, 0.75), 4, 6, axis=d))
Vl['lacteal'].add(*tube([[0, -6, 0], [0, Hh * 0.6, 0], [0, Hh - 6, 0]], 0.9, 12))
for k in range(4):   # capillary loops under the epithelium
    a = k * np.pi / 2 + 0.3; d = np.array([np.cos(a), 0, np.sin(a)]); d2 = np.array([np.cos(a + 0.8), 0, np.sin(a + 0.8)])
    up = [d * (Rv - 2.1) + np.array([0, y, 0]) for y in np.linspace(-6, Hh - 6, 18)]
    down = [d2 * (Rv - 2.1) + np.array([0, y, 0]) for y in np.linspace(Hh - 6, -6, 18)]
    Vl['villus-capillaries'].add(*tube(up + down[1:], 0.35, 6))
Vl['arteriole'].add(*tube([[-12, -7, 2], [0, -6.5, 2], [8, -7.5, 2]], 0.8, 10))
Vl['venule'].add(*tube([[-12, -8.5, -2], [0, -8, -2], [8, -9, -2]], 1.0, 10))
for y in np.arange(-10, -34, -1.8):   # crypt of Lieberkuhn below the villus base, opening between villi
    n = 9
    for k in range(n):
        a = 2 * np.pi * (k + 0.5 * (int(-y) % 2)) / n; d = np.array([np.cos(a), 0, np.sin(a)]); c = d * 2.6 + np.array([8, y, 0])
        kind = 'paneth-cells' if y < -29 and rng.random() < 0.6 else 'crypt-cells'
        Vl[kind].add(*ell(c, (0.85, 0.8, 0.8), 6, 8, axis=d))
json.dump({k: m.out(1e-5) for k, m in Vl.items() if m.V}, open(os.path.join(HERE, 'data', 'villus.json'), 'w'))

# ---------------- colon segment (mm, true size): radius ~25, length 120
C = {k: M() for k in ['colon-wall', 'taeniae-coli', 'semilunar-folds', 'epiploic-appendages', 'colon-mucosa']}
Lc, R0 = 120.0, 24.0
nu, nv = 160, 48
def radius(u, th):
    hstr = 0.5 + 0.5 * np.cos(2 * np.pi * u / 30.0)                  # haustra every ~30 mm, constricted at the folds
    tae = sum(np.exp(-((np.angle(np.exp(1j * (th - t)))) / 0.12) ** 2) for t in (np.pi / 2, np.pi / 2 + 2.094, np.pi / 2 + 4.189))
    return R0 * (0.82 + 0.22 * hstr) * (1 - 0.13 * tae * hstr)
def surf(off):
    P = []
    for i in range(nu + 1):
        u = Lc * i / nu
        for k in range(nv):
            th = 2 * np.pi * k / nv; r = radius(u, th) + off; P.append([r * np.cos(th), r * np.sin(th), u])
    return np.array(P)
def shell(Po, Pi):
    k = len(Po); F = []
    for i in range(nu):
        for j in range(nv):
            a, b = i * nv + j, i * nv + (j + 1) % nv; F += [a, b, a + nv, b, b + nv, a + nv]
            F += [k + a, k + a + nv, k + b, k + b, k + a + nv, k + b + nv]
    for i, flip in ((0, True), (nu, False)):
        for j in range(nv):
            a, b = i * nv + j, i * nv + (j + 1) % nv
            F += ([a, k + a, b, b, k + a, k + b] if flip else [a, b, k + a, b, k + b, k + a])
    return np.concatenate([Po, Pi]), F
Po, Pm, Pi = surf(0), surf(-2.2), surf(-3.4)
C['colon-wall'].add(*shell(Po, Pm)); C['colon-mucosa'].add(*shell(Pm, Pi))
for t in (np.pi / 2, np.pi / 2 + 2.094, np.pi / 2 + 4.189):   # three taeniae coli: flat bands of longitudinal muscle
    P = [[(radius(u, t) + 0.6) * np.cos(t), (radius(u, t) + 0.6) * np.sin(t), u] for u in np.linspace(0, Lc, 120)]
    C['taeniae-coli'].add(*tube(P, 1.6, 8))
for u0 in np.arange(15, Lc, 30):  # semilunar folds inside, between haustra
    ring = [[(radius(u0, th) - 4.5) * np.cos(th), (radius(u0, th) - 4.5) * np.sin(th), u0] for th in np.linspace(0, 2 * np.pi, 49)]
    C['semilunar-folds'].add(*tube(ring, 1.4, 8))
for i in range(14):   # fat-filled epiploic appendages along the free and omental taeniae
    t = (np.pi / 2 + 2.094) if i % 2 else (np.pi / 2 + 4.189); u = 6 + i * 8.3
    d = np.array([np.cos(t), np.sin(t), 0]); base = d * (radius(u, t) + 1.5) + np.array([0, 0, u])
    C['epiploic-appendages'].add(*ell(base + d * 5, (3.2, 6.5, 3.2), 8, 10, axis=d + np.array([0, 0, 0.3])))
json.dump({k: m.out(0.001) for k, m in C.items() if m.V}, open(os.path.join(HERE, 'data', 'colon_segment.json'), 'w'))
print('wall', {k: len(m.F) // 3 for k, m in W.items()}); print('villus', {k: len(m.F) // 3 for k, m in Vl.items()}); print('colon', {k: len(m.F) // 3 for k, m in C.items()})
