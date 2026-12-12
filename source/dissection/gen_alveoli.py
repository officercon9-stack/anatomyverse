#!/usr/bin/env python3
"""Original magnified models drawn by 3D Anatomy (schematic, pending expert review):
  data/alveoli.json  - terminal bronchiole -> respiratory bronchiole -> alveolar duct -> alveolar sacs, with the
                       pulmonary arteriole, capillary network on the alveolar walls, and venule.
  data/barrier.json  - blood-air barrier: alveolar air, surfactant, type I cell, fused basement membrane,
                       capillary endothelium, red blood cell, type II cell, alveolar macrophage.
Sizes follow standard histology values (units: millimetres for the alveoli view, micrometres for the barrier view);
the viewer frames each view on its own, and both are labelled as magnified.
  python3 gen_alveoli.py
"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)
U = 0.001  # scene metres per model unit (the viewer only cares about proportions)

class Mesh:
    def __init__(self): self.V = []; self.F = []
    def add(self, V, F):
        o = len(self.V); self.V.extend(map(tuple, V)); self.F.extend(int(i) + o for i in F)
    def out(self, s=U): return {'v': (np.array(self.V) * s).round(7).ravel().tolist(), 't': self.F}

def frame(t):
    t = t / np.linalg.norm(t); a = np.array([0, 0, 1.0]) if abs(t[2]) < 0.9 else np.array([1.0, 0, 0])
    n = np.cross(t, a); n /= np.linalg.norm(n); return n, np.cross(t, n)

def tube(P, r, sides=12, cap=True):
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
    N, _ = frame(T[0]); V, F = [], []
    rr = np.broadcast_to(np.asarray(r, float), (n,))
    for i in range(n):
        if i: N = N - T[i] * np.dot(N, T[i]); N /= np.linalg.norm(N)
        B = np.cross(T[i], N)
        for k in range(sides):
            a = 2 * np.pi * k / sides; V.append(P[i] + rr[i] * (np.cos(a) * N + np.sin(a) * B))
    for i in range(n - 1):
        for k in range(sides):
            a, b = i * sides + k, i * sides + (k + 1) % sides; F += [a, a + sides, b, b, a + sides, b + sides]
    if cap:
        c0 = len(V); V.append(P[0]); c1 = len(V); V.append(P[-1]); e = (n - 1) * sides
        for k in range(sides): F += [c0, (k + 1) % sides, k, c1, e + k, e + (k + 1) % sides]
    return np.array(V), F

def hollow_tube(P, r_out, wall, sides=24):
    """thick-walled open tube (closed solid wall: outer, inner and two end rings)"""
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
    N, _ = frame(T[0]); V = []
    ro = np.broadcast_to(np.asarray(r_out, float), (n,))
    for i in range(n):
        if i: N = N - T[i] * np.dot(N, T[i]); N /= np.linalg.norm(N)
        B = np.cross(T[i], N)
        for rad in (ro[i], ro[i] - wall):
            for k in range(sides):
                a = 2 * np.pi * k / sides; V.append(P[i] + rad * (np.cos(a) * N + np.sin(a) * B))
    F = []; S = sides
    def o(i, layer, k): return i * 2 * S + layer * S + k % S
    for i in range(n - 1):
        for k in range(S):
            F += [o(i, 0, k), o(i + 1, 0, k), o(i, 0, k + 1), o(i, 0, k + 1), o(i + 1, 0, k), o(i + 1, 0, k + 1)]
            F += [o(i, 1, k), o(i, 1, k + 1), o(i + 1, 1, k), o(i, 1, k + 1), o(i + 1, 1, k + 1), o(i + 1, 1, k)]
    for i, flip in ((0, True), (n - 1, False)):
        for k in range(S):
            a, b, c, d = o(i, 0, k), o(i, 0, k + 1), o(i, 1, k), o(i, 1, k + 1)
            F += ([a, b, c, b, d, c] if flip else [a, c, b, b, c, d])
    return np.array(V), F

def cup(c, axis, R, wall, open_deg=62, nu=11, nv=18):
    """alveolus: a spherical shell open on one side (towards the duct), with real wall thickness"""
    axis = axis / np.linalg.norm(axis); n1, n2 = frame(axis)
    th_max = np.pi - np.radians(open_deg)  # polar angle from the closed pole (-axis) to the rim
    V = []
    for rad in (R, R - wall):
        for i in range(nu + 1):
            th = th_max * i / nu
            for k in range(nv):
                ph = 2 * np.pi * k / nv
                d = -np.cos(th) * axis + np.sin(th) * (np.cos(ph) * n1 + np.sin(ph) * n2)
                V.append(c + rad * d)
    F = []; L = (nu + 1) * nv
    def o(layer, i, k): return layer * L + i * nv + k % nv
    for i in range(nu):
        for k in range(nv):
            F += [o(0, i, k), o(0, i, k + 1), o(0, i + 1, k), o(0, i, k + 1), o(0, i + 1, k + 1), o(0, i + 1, k)]
            F += [o(1, i, k), o(1, i + 1, k), o(1, i, k + 1), o(1, i, k + 1), o(1, i + 1, k), o(1, i + 1, k + 1)]
    for k in range(nv):  # rim
        a, b, c2, d = o(0, nu, k), o(0, nu, k + 1), o(1, nu, k), o(1, nu, k + 1); F += [a, b, c2, b, d, c2]
    return np.array(V), F

def ellipsoid(c, r, nu=14, nv=20, rot=None):
    V = []
    for i in range(nu + 1):
        th = np.pi * i / nu
        for k in range(nv):
            ph = 2 * np.pi * k / nv; V.append([np.sin(th) * np.cos(ph) * r[0], np.cos(th) * r[1], np.sin(th) * np.sin(ph) * r[2]])
    V = np.array(V)
    if rot is not None: V = V @ rot.T
    V = V + c; F = []
    for i in range(nu):
        for k in range(nv):
            a, b = i * nv + k, i * nv + (k + 1) % nv; F += [a, b, a + nv, b, b + nv, a + nv]
    return V, F

def box(lo, hi):
    x0, y0, z0 = lo; x1, y1, z1 = hi
    V = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])
    F = [0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 1, 5, 0, 5, 4, 2, 3, 7, 2, 7, 6, 1, 2, 6, 1, 6, 5, 0, 4, 7, 0, 7, 3]
    return V, F

def curved_sheet(x0, x1, z0, z1, ybot, ytop, bump=None, nx=60, nz=30):
    """slab between two height fields ybot(x,z) <= ytop(x,z) over a rectangle; closed solid"""
    xs = np.linspace(x0, x1, nx); zs = np.linspace(z0, z1, nz); V = []
    for f in (ybot, ytop):
        for z in zs:
            for x in xs: V.append([x, f(x, z), z])
    F = []; L = nx * nz
    def o(l, i, j): return l * L + j * nx + i
    for j in range(nz - 1):
        for i in range(nx - 1):
            F += [o(0, i, j), o(0, i + 1, j), o(0, i, j + 1), o(0, i + 1, j), o(0, i + 1, j + 1), o(0, i, j + 1)]
            F += [o(1, i, j), o(1, i, j + 1), o(1, i + 1, j), o(1, i + 1, j), o(1, i, j + 1), o(1, i + 1, j + 1)]
    for i in range(nx - 1):
        for j, fl in ((0, False), (nz - 1, True)):
            a, b, c, d = o(0, i, j), o(0, i + 1, j), o(1, i, j), o(1, i + 1, j); F += ([a, c, b, b, c, d] if not fl else [a, b, c, b, d, c])
    for j in range(nz - 1):
        for i, fl in ((0, True), (nx - 1, False)):
            a, b, c, d = o(0, i, j), o(0, i, j + 1), o(1, i, j), o(1, i, j + 1); F += ([a, c, b, b, c, d] if not fl else [a, b, c, b, d, c])
    return np.array(V), F

# ------------------------------------------------------------------ alveoli view (units: mm)
M = {k: Mesh() for k in ['terminal-bronchiole', 'smooth-muscle', 'respiratory-bronchiole', 'alveolar-duct', 'alveolar-sac',
                          'alveoli', 'pulmonary-arteriole', 'capillaries', 'pulmonary-venule']}
R_ALV, WALL = 0.11, 0.012       # alveolus about 0.2-0.25 mm across; wall drawn thicker than life so it can be seen
# airway centre line: terminal bronchiole (0 -> 0.8 mm), respiratory bronchiole (0.8 -> 1.6), duct (1.6 -> 2.6), branching into two sacs
ax = lambda t: np.array([0.0, -t, 0.0])
P_tb = [ax(t) for t in np.linspace(0.35, 0.8, 8)]
V, F = hollow_tube(P_tb, 0.25, 0.04); M['terminal-bronchiole'].add(V, F)
for t in np.linspace(0.42, 0.74, 4):  # circular smooth muscle bundles, no cartilage
    ring = [ax(t) + 0.255 * np.array([np.cos(a), 0, np.sin(a)]) for a in np.linspace(0, 2 * np.pi, 33)]
    V, F = tube(ring, 0.018, 6); M['smooth-muscle'].add(V, F)
P_rb = [ax(t) for t in np.linspace(0.8, 1.6, 12)]
V, F = hollow_tube(P_rb, np.linspace(0.24, 0.2, 12), 0.03); M['respiratory-bronchiole'].add(V, F)
alv_centres = []
for t in (1.0, 1.25, 1.45):  # a few alveoli bud from the respiratory bronchiole
    a = rng.uniform(0, 2 * np.pi); d = np.array([np.cos(a), 0, np.sin(a)])
    c = ax(t) + d * (0.2 + R_ALV * 0.75); alv_centres.append((c, -d, 'alveoli'))
# alveolar duct: ring after ring of alveoli opening into it
duct = [ax(t) for t in np.linspace(1.6, 2.6, 14)]
V, F = hollow_tube(duct, 0.17, 0.02, sides=20); M['alveolar-duct'].add(V, F)
for j, t in enumerate(np.linspace(1.72, 2.48, 4)):
    for k in range(6):
        a = 2 * np.pi * (k + 0.5 * (j % 2)) / 6; d = np.array([np.cos(a), 0, np.sin(a)])
        alv_centres.append((ax(t) + d * (0.17 + R_ALV * 0.8), -d, 'alveoli'))
# two alveolar sacs: clusters of alveoli round a common space at the end of the duct
for side in (-1, 1):
    base = ax(2.6); tip = base + np.array([0.42 * side, -0.5, 0.0]); C = (base + tip) / 2
    V, F = hollow_tube([base + (tip - base) * s for s in np.linspace(0, 0.55, 6)], 0.15, 0.02, sides=18); M['alveolar-sac'].add(V, F)
    dirs = rng.normal(size=(40, 3)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    picked = []
    for d in dirs:
        if np.dot(d, (base - tip) / np.linalg.norm(base - tip)) > 0.55: continue
        if all(np.dot(d, q) < 0.82 for q in picked): picked.append(d)
    for d in picked[:16]:
        alv_centres.append((tip + d * 0.24, -d, 'alveolar-sac-alv'))
alv_cups = []
for c, toward_lumen, kind in alv_centres:
    V, F = cup(c, toward_lumen, R_ALV, WALL); M['alveoli'].add(V, F); alv_cups.append((c, toward_lumen))
# pulmonary arteriole beside the bronchiole, branching to the alveoli; venule leaving from the far side
art = [np.array([0.38, -0.35, 0.12]) + np.array([0, -t, 0]) for t in np.linspace(0, 2.1, 20)]
V, F = tube(art, np.linspace(0.07, 0.04, 20)); M['pulmonary-arteriole'].add(V, F)
ven = [np.array([-0.4, -2.9, -0.15]) + np.array([0.05 * np.sin(t * 2), t, 0]) for t in np.linspace(0, 2.5, 20)]
V, F = tube(ven, np.linspace(0.05, 0.08, 20)); M['pulmonary-venule'].add(V, F)
# capillary network: loops of 8 um vessels hugging the outer surface of every alveolus (drawn at 0.012 mm)
R_CAP = 0.009
for c, toward in alv_cups:
    n1, n2 = frame(toward)
    for k in range(4):
        tilt = rng.uniform(0, np.pi); w = np.cos(tilt) * n1 + np.sin(tilt) * n2
        pts = []
        for a in np.linspace(-1.9, 1.9, 14):  # arc over the closed side of the cup
            d = -np.cos(a) * toward + np.sin(a) * w; pts.append(c + (R_ALV + R_CAP * 1.2) * d)
        V, F = tube(pts, R_CAP, 6); M['capillaries'].add(V, F)
json.dump({k: m.out() for k, m in M.items() if m.V}, open(os.path.join(HERE, 'data', 'alveoli.json'), 'w'))

# ------------------------------------------------------------------ blood-air barrier view (units: micrometres)
B = {k: Mesh() for k in ['surfactant', 'type-1-pneumocyte', 'basement-membrane', 'endothelium', 'capillary-lumen',
                          'red-blood-cell', 'type-2-pneumocyte', 'lamellar-bodies', 'alveolar-macrophage', 'interstitium']}
X0, X1, Z0, Z1 = -5.0, 5.0, -2.0, 2.0
wave = lambda x, z: 0.08 * np.sin(x * 1.3) * np.cos(z * 0.9)
y_bm = lambda x, z: 0.0 + wave(x, z)
# thicknesses (um): endothelium ~0.1-0.2, fused basement membrane ~0.1, type I cell ~0.1-0.2, surfactant ~0.02-0.05
# (drawn about 2-3 times thicker than life so each layer can be seen: 0.45 / 0.28 / 0.4 / 0.14)
y_end0 = lambda x, z: y_bm(x, z) - 0.45
y_bm1 = lambda x, z: y_bm(x, z) + 0.28
y_t1 = lambda x, z: y_bm1(x, z) + 0.4 + 0.9 * np.exp(-((x - 2.2) ** 2 + z ** 2) / 1.0)   # nucleus bulge of the type I cell
y_sf = lambda x, z: y_t1(x, z) + 0.14
V, F = curved_sheet(X0, X1, Z0, Z1, y_end0, y_bm); B['endothelium'].add(V, F)
V, F = curved_sheet(X0, X1, Z0, Z1, y_bm, y_bm1); B['basement-membrane'].add(V, F)
V, F = curved_sheet(X0 + 1.9, X1, Z0, Z1, y_bm1, y_t1); B['type-1-pneumocyte'].add(V, F)
V, F = curved_sheet(X0, X1, Z0, Z1, lambda x, z: (y_t1(x, z) if x > X0 + 1.9 else y_bm1(x, z) + 0.2), lambda x, z: (y_sf(x, z) if x > X0 + 1.9 else y_bm1(x, z) + 0.34)); B['surfactant'].add(V, F)
# capillary lumen: half-cylinder of plasma under the endothelium, with a red blood cell (7.5 um disc, here squeezed)
V, F = curved_sheet(X0, X1, Z0, Z1, lambda x, z: y_end0(x, z) - 2.6, lambda x, z: y_end0(x, z) - 0.001, nx=40, nz=20); B['capillary-lumen'].add(V, F)
theta = np.linspace(0, 2 * np.pi, 40)
def rbc(c, R=3.6):
    # biconcave disc (Evans-Fung profile), lying flat in the capillary
    V, F = [], []; nr, nt = 14, 36
    for side in (1, -1):
        for i in range(nr + 1):
            rho = R * i / nr; x2 = (rho / R) ** 2
            h = 0.5 * np.sqrt(max(1 - x2, 0)) * (0.21 + 2.0 * x2 - 1.12 * x2 * x2) * 1.0
            for k in range(nt):
                a = 2 * np.pi * k / nt; V.append(c + np.array([rho * np.cos(a), side * max(h, 0.02), rho * np.sin(a)]))
    L = (nr + 1) * nt
    for l in (0, 1):
        for i in range(nr):
            for k in range(nt):
                a, b = l * L + i * nt + k, l * L + i * nt + (k + 1) % nt; c2, d = a + nt, b + nt
                F += ([a, c2, b, b, c2, d] if l == 0 else [a, b, c2, b, d, c2])
    return np.array(V), F
V, F = rbc(np.array([0.3, -1.55, 0.0]), R=3.4); B['red-blood-cell'].add(V, F)
# type II pneumocyte at the corner of the alveolus: cuboidal cell with lamellar bodies (surfactant stores)
V, F = ellipsoid(np.array([-4.1, 1.35, 0.0]), [1.1, 1.0, 1.3]); B['type-2-pneumocyte'].add(V, F)
for c in ([-4.4, 1.6, 0.4], [-3.8, 1.4, -0.4], [-4.2, 1.0, -0.2], [-3.9, 1.8, 0.3]):
    V, F = ellipsoid(np.array(c), [0.28, 0.24, 0.28], 8, 12); B['lamellar-bodies'].add(V, F)
# alveolar macrophage resting on the surface, with pseudopods
V, F = ellipsoid(np.array([0.2, 2.3, -1.0]), [1.0, 0.6, 0.8]); B['alveolar-macrophage'].add(V, F)
for d in ([1.5, -0.2, 0.6], [-1.4, -0.3, 0.3], [0.2, -0.3, -1.3]):
    p0 = np.array([0.2, 2.3, -1.0]); pts = [p0 + np.array(d) * s for s in np.linspace(0.3, 1.0, 8)]
    V, F = tube(pts, np.linspace(0.3, 0.12, 8), 8); B['alveolar-macrophage'].add(V, F)
# a little interstitium (thick side of the septum) where the cells are not fused, near the type II cell
V, F = curved_sheet(X0, X0 + 1.9, Z0, Z1, y_bm1, lambda x, z: y_bm1(x, z) + 0.2); B['interstitium'].add(V, F)
json.dump({k: m.out(1e-5) for k, m in B.items() if m.V}, open(os.path.join(HERE, 'data', 'barrier.json'), 'w'))
print('alveoli parts', {k: len(m.F) // 3 for k, m in M.items()}); print('barrier parts', {k: len(m.F) // 3 for k, m in B.items()})
