#!/usr/bin/env python3
"""Magnified urinary and reproductive views drawn by 3D Anatomy (schematic, pending expert review).
data/testis_section.json   - testis and its coverings (mm, about life size): scrotal skin, dartos, external spermatic
                             fascia, cremaster, internal spermatic fascia, tunica vaginalis (parietal + cavity +
                             visceral), tunica albuginea, septa and lobules with coiled seminiferous tubules,
                             mediastinum with rete testis, efferent ductules, epididymis (head, body, tail), vas.
data/seminiferous.json     - one seminiferous tubule in cross-section (units 10 um): basement membrane, myoid cells,
                             Sertoli cells, spermatogonia, primary spermatocytes, spermatids, spermatozoa in the lumen,
                             Leydig cells and a capillary in the interstitium.
data/ovary_section.json    - ovary (mm, magnified ~x4): tunica albuginea, cortex, medulla with vessels, follicles at
                             each stage (primordial, primary, secondary, mature/Graafian with antrum and oocyte),
                             corpus luteum, corpus albicans.
data/urinary_wall.json     - block of bladder wall and a ureter in cross-section (mm): urothelium, lamina propria,
                             detrusor (inner longitudinal, middle circular, outer longitudinal), adventitia/serosa.
  python3 gen_repro_micro.py"""
import json, os
import numpy as np
from micro_helpers import M, tube, ell, prism
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(9)
def box(lo, hi): return prism([[lo[0], lo[2]], [hi[0], lo[2]], [hi[0], hi[2]], [lo[0], hi[2]]], lo[1], hi[1])
def cut_ellipsoid_shell(c, r_out, r_in, n=(18, 26), frac=1.0):
    """closed solid between two concentric ellipsoids (frac<1 keeps the back part only, open front capped)"""
    Vo, Fo = ell(c, r_out, *n); Vi, Fi = ell(c, r_in, *n); k = len(Vo)
    return np.concatenate([Vo, Vi]), list(Fo) + [k + i for i in np.array(Fi).reshape(-1, 3)[:, ::-1].ravel()]

# ---------------- testis and coverings (mm). Testis 45 x 30 x 25; long axis vertical
T = {k: M() for k in ['scrotal-skin', 'dartos', 'external-spermatic-fascia', 'cremaster', 'internal-spermatic-fascia', 'tunica-vaginalis', 'tunica-albuginea',
                      'lobules', 'seminiferous-tubules', 'septa', 'mediastinum-rete', 'efferent-ductules', 'epididymis', 'vas-deferens']}
c = np.array([0.0, 0.0, 0.0]); R = np.array([15.0, 22.5, 12.5])
layers = [('scrotal-skin', 9.5, 8.6), ('dartos', 8.6, 7.6), ('external-spermatic-fascia', 7.6, 6.9), ('cremaster', 6.9, 5.7), ('internal-spermatic-fascia', 5.7, 5.0), ('tunica-vaginalis', 5.0, 4.4)]
for name, a, b in layers:
    V, F = cut_ellipsoid_shell(c + np.array([-2, 0, 0]), R + a, R + b); T[name].add(V, F)
V, F = cut_ellipsoid_shell(c, R + 0.0, R - 0.9); T['tunica-albuginea'].add(V, F)
V, F = ell(c, R - 0.9, 18, 26); T['lobules'].add(V, F)
med = np.array([-11.0, 0, 0])   # mediastinum at the back (-x), where the epididymis lies
for k in range(14):  # septa radiating from the mediastinum
    a = np.pi * (k / 13.0 - 0.5) * 1.6; d = np.array([np.cos(a), 0, np.sin(a)])
    for yy in (-12, 0, 12):
        P = [med + np.array([0, yy * 0.7, 0]) + d * s * np.array([R[0], 1, R[2]]) * 1.6 + np.array([0, yy * s * 0.4, 0]) for s in np.linspace(0.05, 0.92, 6)]
        P = [p for p in P if ((p - c) ** 2 / (R - 1.2) ** 2).sum() < 1]
        if len(P) > 1: T['septa'].add(*tube(P, 0.25, 6))
    for yy in (-14, -5, 5, 14):   # a coiled seminiferous tubule in each wedge
        base = med + d * 2 + np.array([0, yy * 0.8, 0]); P = []
        for s in np.linspace(0, 1, 70):
            r = 2 + s * 10; ph = s * 26
            p = base + d * r + np.array([0, np.sin(ph) * 1.4, 0]) + np.cross(d, [0, 1, 0]) * np.cos(ph) * 1.4
            if ((p - c) ** 2 / (R - 1.6) ** 2).sum() < 1: P.append(p)
        if len(P) > 3: T['seminiferous-tubules'].add(*tube(P, 0.35, 6))
T['mediastinum-rete'].add(*ell(med, (2.2, 13, 3.5), 10, 12))
for k in range(8):   # efferent ductules from the rete to the head of the epididymis
    y0 = 6 + k * 1.6; P = [med + np.array([-1.5 - s * 4, y0 + 8 * s, (k - 4) * 0.6 + 1.5 * np.sin(s * 9)]) for s in np.linspace(0, 1, 14)]
    T['efferent-ductules'].add(*tube(P, 0.35, 6))
epi = [np.array([-17.0 + 2 * np.sin(t / 8), 21 - t * 1.0, 0]) for t in np.linspace(0, 44, 30)]
T['epididymis'].add(*tube(epi, np.array([5.5 if p[1] > 14 else (3.0 if p[1] > -14 else 4.0) for p in epi]), 14))
vas = [epi[-1] + np.array([-1.5 * s, 0 if s < 0.3 else (s - 0.3) * 60, -2 * s]) for s in np.linspace(0, 1, 16)]
T['vas-deferens'].add(*tube(vas, 1.6, 10))
json.dump({k: m.out(0.001) for k, m in T.items() if m.V}, open(os.path.join(HERE, 'data', 'testis_section.json'), 'w'))

# ---------------- seminiferous tubule cross-section (units 10 um): outer radius 10 (200 um diameter), lumen ~3
S = {k: M() for k in ['basement-membrane', 'myoid-cells', 'sertoli-cells', 'spermatogonia', 'spermatocytes', 'spermatids', 'spermatozoa', 'leydig-cells', 'interstitial-capillary']}
L = 6.0
def ring_shell(r0, r1, z0, z1, n=48):
    poly_o = [[r0 * np.cos(a), r0 * np.sin(a)] for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    V = []; F = []
    for r in (r0, r1):
        for z in (z0, z1):
            for a in np.linspace(0, 2 * np.pi, n, endpoint=False): V.append([r * np.cos(a), r * np.sin(a), z])
    o = lambda ri, zi, k: (ri * 2 + zi) * n + k % n
    for k in range(n):
        F += [o(0, 0, k), o(0, 1, k), o(0, 0, k + 1), o(0, 0, k + 1), o(0, 1, k), o(0, 1, k + 1)]
        F += [o(1, 0, k), o(1, 0, k + 1), o(1, 1, k), o(1, 0, k + 1), o(1, 1, k + 1), o(1, 1, k)]
        F += [o(0, 0, k), o(0, 0, k + 1), o(1, 0, k), o(0, 0, k + 1), o(1, 0, k + 1), o(1, 0, k)]
        F += [o(0, 1, k), o(1, 1, k), o(0, 1, k + 1), o(0, 1, k + 1), o(1, 1, k), o(1, 1, k + 1)]
    return np.array(V), F
S['basement-membrane'].add(*ring_shell(10.0, 9.7, -L / 2, L / 2))
S['myoid-cells'].add(*ring_shell(10.6, 10.05, -L / 2, L / 2))
def cells(kind, r, n, size, zs):
    for z in zs:
        for k in range(n):
            a = 2 * np.pi * (k + rng.uniform(-0.2, 0.2)) / n; d = np.array([np.cos(a), np.sin(a), 0])
            S[kind].add(*ell(d * r + np.array([0, 0, z]), size, 6, 8, axis=[0, 0, 1]))
cells('spermatogonia', 9.0, 26, (0.75, 0.6, 0.75), np.linspace(-2.2, 2.2, 3))
cells('spermatocytes', 7.4, 20, (1.0, 0.95, 1.0), np.linspace(-2, 2, 3))
cells('spermatids', 5.4, 22, (0.55, 0.55, 0.55), np.linspace(-2.3, 2.3, 4))
for k in range(9):   # Sertoli cells: tall columns from the basement membrane to the lumen
    a = 2 * np.pi * k / 9 + 0.17; d = np.array([np.cos(a), np.sin(a), 0])
    S['sertoli-cells'].add(*tube([d * 9.4, d * 6.5, d * 3.8], np.array([0.7, 0.55, 0.35]), 8))
for k in range(30):  # spermatozoa: heads near the lumen with tails into it
    a = rng.uniform(0, 2 * np.pi); d = np.array([np.cos(a), np.sin(a), 0]); z = rng.uniform(-2.5, 2.5)
    h = d * 3.6 + np.array([0, 0, z]); S['spermatozoa'].add(*ell(h, (0.22, 0.32, 0.22), 5, 6, axis=d))
    S['spermatozoa'].add(*tube([h - d * 0.2 - d * s * 2.8 + np.array([0, 0, 0.3 * np.sin(s * 6)]) for s in np.linspace(0, 1, 8)], 0.05, 4))
for p in ([13.5, 4, 0], [12.5, -6, 1], [-13, 3, -1], [-3, 13.4, 0.5], [4, -13.6, -0.5]):   # Leydig cells in the interstitium
    S['leydig-cells'].add(*ell(np.array(p, float), (1.0, 0.9, 1.0), 7, 9))
S['interstitial-capillary'].add(*tube([[12, 9, -L / 2], [12.5, 9.5, L / 2]], 0.9, 10))
json.dump({k: m.out(1e-5) for k, m in S.items() if m.V}, open(os.path.join(HERE, 'data', 'seminiferous.json'), 'w'))

# ---------------- ovary (mm, about 30 x 15 x 10), cut through
O = {k: M() for k in ['ovarian-surface', 'ovarian-cortex', 'ovarian-medulla', 'ovarian-vessels', 'primordial-follicles', 'primary-follicles', 'secondary-follicles', 'graafian-follicle', 'oocyte', 'corpus-luteum', 'corpus-albicans']}
Ro = np.array([15.0, 7.5, 5.0])
V, F = cut_ellipsoid_shell(np.zeros(3), Ro, Ro - 0.25); O['ovarian-surface'].add(V, F)
V, F = cut_ellipsoid_shell(np.zeros(3), Ro - 0.25, Ro * 0.55); O['ovarian-cortex'].add(V, F)
V, F = ell(np.zeros(3), Ro * 0.55, 14, 20); O['ovarian-medulla'].add(V, F)
for k in range(5):
    O['ovarian-vessels'].add(*tube([[-14 + s * 22, (k - 2) * 0.9 + np.sin(s * 7 + k) * 0.6, np.cos(s * 5 + k) * 1.2] for s in np.linspace(0, 1, 18)], 0.35, 6))
def in_cortex(p): q = (p ** 2 / (Ro - 0.6) ** 2).sum(); return 0.6 ** 2 < (p ** 2 / Ro ** 2).sum() and q < 1 and (p ** 2 / (Ro * 0.6) ** 2).sum() > 1
pts = []
while len(pts) < 70:
    p = rng.uniform(-Ro, Ro)
    if in_cortex(p): pts.append(p)
for p in pts[:45]: O['primordial-follicles'].add(*ell(p, (0.22, 0.22, 0.22), 5, 6))
for p in pts[45:62]: O['primary-follicles'].add(*ell(p, (0.45, 0.45, 0.45), 6, 8))
for p in pts[62:70]: O['secondary-follicles'].add(*ell(p, (0.9, 0.9, 0.9), 8, 10))
g = np.array([8.0, 2.5, 0.5])   # mature (Graafian) follicle bulging at the surface, with antrum and oocyte on the cumulus
V, F = cut_ellipsoid_shell(g, (4.2, 4.2, 3.6), (3.4, 3.4, 2.9)); O['graafian-follicle'].add(V, F)
O['oocyte'].add(*ell(g + np.array([-2.6, -0.8, 0]), (0.6, 0.6, 0.6), 8, 10))
O['corpus-luteum'].add(*ell(np.array([-6.5, -2.0, 0.6]), (3.6, 3.2, 2.9), 12, 16))
O['corpus-albicans'].add(*ell(np.array([1.0, -3.5, -0.8]), (1.6, 1.2, 1.2), 8, 10))
json.dump({k: m.out(0.001) for k, m in O.items() if m.V}, open(os.path.join(HERE, 'data', 'ovary_section.json'), 'w'))

# ---------------- bladder wall block and ureter cross-section (mm)
U = {k: M() for k in ['urothelium', 'lamina-propria', 'detrusor-inner-longitudinal', 'detrusor-circular', 'detrusor-outer-longitudinal', 'adventitia-serosa',
                      'ureter-mucosa', 'ureter-muscle', 'ureter-adventitia']}
Lz = 3.0
for name, y0, y1, xe in [('adventitia-serosa', 0, 0.3, 7.0), ('detrusor-outer-longitudinal', 0.3, 1.3, 6.4), ('detrusor-circular', 1.3, 2.6, 5.8), ('detrusor-inner-longitudinal', 2.6, 3.4, 5.2), ('lamina-propria', 3.4, 4.0, 4.6)]:
    U[name].add(*box((0, y0, 0), (xe, y1, Lz)))
# urothelium: thicker, folded (empty bladder)
prof = [[x, 4.0 + 0.35 + 0.25 * np.sin(x * 4.2)] for x in np.linspace(0, 4.0, 40)]
poly = np.array(prof + [[4.0, 4.0], [0, 4.0]])
V = [[x, y, 0.02] for x, y in poly] + [[x, y, Lz - 0.02] for x, y in poly]; m = len(poly); F = []
for k in range(m): a, b = k, (k + 1) % m; F += [a, b, a + m, b, b + m, a + m]
c0 = len(V); V.append([2, 4.1, 0.02]); c1 = len(V); V.append([2, 4.1, Lz - 0.02])
for k in range(m): F += [c0, (k + 1) % m, k, c1, m + k, m + (k + 1) % m]
U['urothelium'].add(np.array(V), F)
uc = np.array([10.5, 2.5, 0])  # ureter, about 5 mm across, star-shaped lumen
def star(r0, amp, n=48, lobes=5): return [[uc[0] + (r0 + amp * np.cos(lobes * a)) * np.cos(a), uc[1] + (r0 + amp * np.cos(lobes * a)) * np.sin(a)] for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
def ringz(outer, inner):
    n = len(outer); V = []
    for ring in (outer, inner):
        for z in (0.0, Lz):
            for x, y in ring: V.append([x, y, z])
    o = lambda ri, zi, k: (ri * 2 + zi) * n + k % n; F = []
    for k in range(n):
        F += [o(0, 0, k), o(0, 1, k), o(0, 0, k + 1), o(0, 0, k + 1), o(0, 1, k), o(0, 1, k + 1)]
        F += [o(1, 0, k), o(1, 0, k + 1), o(1, 1, k), o(1, 0, k + 1), o(1, 1, k + 1), o(1, 1, k)]
        F += [o(0, 0, k), o(0, 0, k + 1), o(1, 0, k), o(0, 0, k + 1), o(1, 0, k + 1), o(1, 0, k)]
        F += [o(0, 1, k), o(1, 1, k), o(0, 1, k + 1), o(0, 1, k + 1), o(1, 1, k), o(1, 1, k + 1)]
    return np.array(V), F
U['ureter-adventitia'].add(*ringz(star(2.6, 0), star(2.25, 0)))
U['ureter-muscle'].add(*ringz(star(2.25, 0), star(1.1, 0.18)))
U['ureter-mucosa'].add(*ringz(star(1.1, 0.18), star(0.55, 0.3)))
json.dump({k: m.out(0.001) for k, m in U.items() if m.V}, open(os.path.join(HERE, 'data', 'urinary_wall.json'), 'w'))
for nm, D in (('testis', T), ('seminiferous', S), ('ovary', O), ('urinary', U)): print(nm, sum(len(m.F) // 3 for m in D.values()))
