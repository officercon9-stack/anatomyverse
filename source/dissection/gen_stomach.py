#!/usr/bin/env python3
"""Stomach for the Dissection screens, built from the Z-Anatomy stomach surface (CC BY-SA 4.0).

Z-Anatomy's stomach is one open surface (openings at the cardia and pylorus) with a smooth 1 mm inner copy as its
'mucosa'. Here, on that exact shape:
  * a harmonic coordinate phi (0 at the cardiac orifice, 1 at the pylorus) splits the wall into cardia, fundus,
    body, pyloric antrum and pylorus;
  * the wall is built as solid layers offset inwards along the surface normals: serosa + muscularis externa,
    submucosa, mucosa (thickness from standard values; the circular muscle thickens at the pylorus);
  * rugae (longitudinal mucosal folds) are added to the inner mucosal surface, highest in the body, low in the antrum.
Gastric vessels, the abdominal oesophagus and duodenum, and the omenta are Z-Anatomy's own, placed as published.
  python3 gen_stomach.py z_meshes.json z_curves.json data/stomach.json
"""
import json, sys
import numpy as np
from scipy.spatial import cKDTree

mz, cz, out = sys.argv[1:4]
Z = json.load(open(mz)); C = json.load(open(cz))

def weld(k):
    V = np.array(Z[k]['v']).reshape(-1, 3); T = np.array(Z[k]['t']).reshape(-1, 3)
    key = {}; idx = np.array([key.setdefault(tuple(np.round(v, 6)), len(key)) for v in V])
    W = np.zeros((len(key), 3)); W[idx] = V
    return W, idx[T]

V, T = weld('Stomach'); n = len(V)
# boundary loops
E = {}
for t in T:
    for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
        E.setdefault((min(a, b), max(a, b)), []).append(1)
bd = [e for e, c in E.items() if len(c) == 1]
adj = {}
for a, b in bd: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
loops, seen = [], set()
for s in adj:
    if s in seen: continue
    loop, stack = [], [s]
    while stack:
        u = stack.pop()
        if u in seen: continue
        seen.add(u); loop.append(u); stack += adj[u]
    loops.append(loop)
oes = np.array(C['Oesophagus']['lines'][0]); duo, _ = weld('Duodenum'); tduo = cKDTree(duo)
cardia_loop = min(loops, key=lambda L: np.linalg.norm(V[L].mean(0) - oes[-1]))
pylorus_loop = min([L for L in loops if L is not cardia_loop], key=lambda L: tduo.query(V[L].mean(0))[0])
holes = [L for L in loops if L is not cardia_loop and L is not pylorus_loop]

def order_loop(L):
    Ls = set(L); start = L[0]; seq = [start]; prev = None; cur = start
    while True:
        nxt = [b for b in adj[cur] if b in Ls and b != prev and (b != start or len(seq) > 2)]
        if not nxt or nxt[0] == start: break
        prev, cur = cur, nxt[0]; seq.append(cur)
    return seq
# Z-Anatomy cut a viewing window in the front wall: close it with a patch following a sphere fitted to the wall round it
for L in holes:
    ring = np.array(order_loop(L)); P = V[ring]; c = P.mean(0)
    near = V[np.linalg.norm(V - c, axis=1) < np.linalg.norm(P - c, axis=1).max() * 1.8]
    A_ = np.hstack([2 * near, np.ones((len(near), 1))]); b_ = (near ** 2).sum(1)
    sol, *_ = np.linalg.lstsq(A_, b_, rcond=None); sc = sol[:3]; sr = np.sqrt(sol[3] + sc @ sc)
    rings = [ring]; base = len(V); newV = []
    K = 6
    for k in range(1, K):
        f = 1 - k / K; Q = c + (P - c) * f
        Q = sc + (Q - sc) / np.linalg.norm(Q - sc, axis=1, keepdims=True) * sr     # onto the fitted sphere
        idxs = np.arange(len(newV), len(newV) + len(Q)) + base; newV += list(Q); rings.append(idxs)
    cc = sc + (c - sc) / np.linalg.norm(c - sc) * sr; ci = base + len(newV); newV.append(cc)
    V = np.vstack([V, np.array(newV)]); newT = []
    for a, b in zip(rings[:-1], rings[1:]):
        m = len(a)
        for i in range(m):
            newT += [[a[i], b[i], a[(i + 1) % m]], [a[(i + 1) % m], b[i], b[(i + 1) % m]]]
    last = rings[-1]
    for i in range(len(last)): newT.append([last[i], ci, last[(i + 1) % len(last)]])
    newT = np.array(newT)
    # face the patch outwards (away from the centre of the fitted sphere, which lies inside the stomach)
    fn = np.cross(V[newT[:, 1]] - V[newT[:, 0]], V[newT[:, 2]] - V[newT[:, 0]])
    if np.mean(np.einsum('ij,ij->i', fn, V[newT].mean(1) - sc)) < 0: newT = newT[:, ::-1]
    T = np.vstack([T, newT])
n = len(V)
E = {}
for t in T:
    for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): E.setdefault((min(a, b), max(a, b)), []).append(1)
# phi: relative geodesic position between the cardiac orifice (0) and the pylorus (1), along the surface
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
ei = np.array(list(E.keys())); w = np.linalg.norm(V[ei[:, 0]] - V[ei[:, 1]], axis=1)
G = csr_matrix((np.concatenate([w, w]), (np.concatenate([ei[:, 0], ei[:, 1]]), np.concatenate([ei[:, 1], ei[:, 0]]))), shape=(n, n))
dc = dijkstra(G, indices=cardia_loop, min_only=True); dp = dijkstra(G, indices=pylorus_loop, min_only=True)
phi = dc / (dc + dp + 1e-12)
# outward vertex normals
FN = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
N = np.zeros_like(V)
for k in range(3): np.add.at(N, T[:, k], FN)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
if np.mean(np.einsum('ij,ij->i', N, V - V.mean(0))) < 0: N = -N; T = T[:, ::-1]
# regions: cardia (phi<0.07), fundus (above the cardiac orifice, phi<0.35), pylorus (phi>0.93), antrum (phi>0.72), body
cy = V[cardia_loop][:, 1].mean(); cx = V[cardia_loop][:, 0].mean()
tc = T.mean(1).astype(int)
cent = V[T].mean(1); phit = phi[T].mean(1)
region = np.full(len(T), 'body', dtype=object)
region[(phit < 0.45) & (cent[:, 1] > cy) & (cent[:, 0] > cx - 0.005)] = 'fundus'
region[phit < 0.06] = 'cardia'
region[phit > 0.70] = 'pyloric-antrum'
region[phit > 0.94] = 'pylorus'
# rugae on the inner mucosal surface: circumferential angle around a centre line built from phi bins
nb = 40; bins = np.clip((phi * nb).astype(int), 0, nb - 1)
cen = np.array([V[bins == b].mean(0) if np.any(bins == b) else np.nan * np.ones(3) for b in range(nb)])
for b in range(nb):
    if np.isnan(cen[b, 0]): cen[b] = cen[b - 1]
tan = np.gradient(cen, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True)
ref = np.array([0, -1.0, 0]); b1 = []
for b in range(nb):
    r = ref - tan[b] * np.dot(ref, tan[b]); r /= np.linalg.norm(r); b1.append(r); ref = r
b1 = np.array(b1); b2 = np.cross(tan, b1)
rel = V - cen[bins]; psi = np.arctan2(np.einsum('ij,ij->i', rel, b2[bins]), np.einsum('ij,ij->i', rel, b1[bins]))
smooth = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
amp = 0.0026 * smooth(phi, 0.04, 0.16) * (1 - 0.6 * smooth(phi, 0.62, 0.8)) * (1 - smooth(phi, 0.9, 0.97))
rug = amp * (0.5 + 0.5 * np.cos(11 * psi + 0.8 * np.sin(9 * phi * np.pi))) ** 3
# layer boundaries (inward offsets, metres); the pylorus wall thickens (pyloric sphincter)
sph = 1 + 1.6 * smooth(phi, 0.9, 0.98) * (1 - smooth(phi, 0.995, 1.0))
d_musc = 0.0032 * sph
d_sub = d_musc + 0.0009
d_muc = d_sub + 0.0010
S0 = V; S1 = V - N * d_musc[:, None]; S2 = V - N * d_sub[:, None]; S3 = V - N * (d_muc + rug)[:, None]

def shell(A, B, tris):
    """closed solid between offset surfaces A (outer) and B (inner) over a subset of triangles"""
    used = np.unique(tris); m = {v: i for i, v in enumerate(used)}; k = len(used)
    P = np.concatenate([A[used], B[used]]); F = []
    for t in tris:
        a, b, c = m[t[0]], m[t[1]], m[t[2]]; F += [a, b, c, k + a, k + c, k + b]
    cnt = {}
    for t in tris:
        for x, y in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): cnt[(min(x, y), max(x, y))] = cnt.get((min(x, y), max(x, y)), 0) + 1
    for t in tris:
        for x, y in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            if cnt[(min(x, y), max(x, y))] == 1:
                a, b = m[x], m[y]; F += [a, k + a, b, b, k + a, k + b]
    return P, F

res = {}
def add(name, P, F): res[name] = {'v': np.round(np.asarray(P), 6).ravel().tolist(), 't': [int(i) for i in F]}
for reg in ['cardia', 'fundus', 'body', 'pyloric-antrum', 'pylorus']:
    tr = T[region == reg]
    P, F = shell(S0, S1, tr); add(f'wall:{reg}', P, F)
P, F = shell(S1, S2, T); add('submucosa', P, F)
# mucosa on a once-subdivided copy of the surface, so the rugae are smooth folds rather than facets
mid = {}; V4 = list(V); N4 = list(N); T4 = []
def midpt(a, b):
    k = (min(a, b), max(a, b))
    if k not in mid:
        mid[k] = len(V4); V4.append((V[a] + V[b]) / 2); nn = N[a] + N[b]; N4.append(nn / np.linalg.norm(nn))
    return mid[k]
for a, b, c in T:
    ab, bc, ca = midpt(a, b), midpt(b, c), midpt(c, a)
    T4 += [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]
V4 = np.array(V4); N4 = np.array(N4); T4 = np.array(T4)
phi4 = np.concatenate([phi, [(phi[a] + phi[b]) / 2 for (a, b) in mid]])
bins4 = np.clip((phi4 * nb).astype(int), 0, nb - 1); rel4 = V4 - cen[bins4]
psi4 = np.arctan2(np.einsum('ij,ij->i', rel4, b2[bins4]), np.einsum('ij,ij->i', rel4, b1[bins4]))
amp4 = 0.0042 * smooth(phi4, 0.04, 0.16) * (1 - 0.6 * smooth(phi4, 0.62, 0.8)) * (1 - smooth(phi4, 0.9, 0.97))
rug4 = amp4 * (0.5 + 0.5 * np.cos(10 * psi4 + 0.7 * np.sin(7 * phi4 * np.pi))) ** 2
sph4 = 1 + 1.6 * smooth(phi4, 0.9, 0.98) * (1 - smooth(phi4, 0.995, 1.0))
d_sub4 = 0.0032 * sph4 + 0.0009
P, F = shell(V4 - N4 * d_sub4[:, None], V4 - N4 * (d_sub4 + 0.0010 + rug4)[:, None], T4); add('mucosa', P, F)

def tube(P, r0, r1, sides=10):
    P = np.asarray(P, float); n_ = len(P); Tg = np.gradient(P, axis=0); Tg /= np.linalg.norm(Tg, axis=1, keepdims=True) + 1e-12
    a = np.array([0, 0, 1.0]) if abs(Tg[0][2]) < 0.9 else np.array([1.0, 0, 0]); Nn = np.cross(Tg[0], a); Nn /= np.linalg.norm(Nn); Vv, F = [], []
    for i in range(n_):
        if i: Nn = Nn - Tg[i] * np.dot(Nn, Tg[i]); Nn /= np.linalg.norm(Nn) + 1e-12
        Bb = np.cross(Tg[i], Nn); r = r0 + (r1 - r0) * i / max(1, n_ - 1)
        for k in range(sides): ang = 2 * np.pi * k / sides; Vv.append(P[i] + r * (np.cos(ang) * Nn + np.sin(ang) * Bb))
    for i in range(n_ - 1):
        for k in range(sides): x, y = i * sides + k, i * sides + (k + 1) % sides; F += [x, x + sides, y, y, x + sides, y + sides]
    c0 = len(Vv); Vv.append(P[0]); c1 = len(Vv); Vv.append(P[-1]); e = (n_ - 1) * sides
    for k in range(sides): F += [c0, (k + 1) % sides, k, c1, e + k, e + (k + 1) % sides]
    return np.array(Vv), F
def resample(P, step=0.002):
    P = np.asarray(P); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    if s[-1] < 1e-6: return P
    u = np.linspace(0, s[-1], max(2, int(s[-1] / step))); return np.stack([np.interp(u, s, P[:, j]) for j in range(3)], 1)
box_lo = V.min(0) - 0.04; box_hi = V.max(0) + 0.04
inbox = lambda P: P[np.all((P > box_lo) & (P < box_hi), axis=1)]
RAD = {'Coeliac trunk': (0.0035, 0.0032), 'Left gastric artery': (0.0016, 0.0011), 'Splenic artery': (0.0025, 0.0022), 'Common hepatic artery': (0.0022, 0.002),
       'Gastroduodenal artery': (0.0016, 0.0014), 'Right gastro-omental vein': (0.0016, 0.0013), 'Left gastro-omental vein': (0.0015, 0.0012), 'Abdominal aorta': (0.009, 0.009)}
for k, (r0, r1) in RAD.items():
    if k not in C: continue
    Vs, Fs = [], []
    for line in C[k]['lines']:
        P = inbox(resample(line))
        if len(P) < 2: continue
        v, f = tube(P, r0, r1); o = sum(len(x) for x in Vs); Vs.append(v); Fs += [i + o for i in f]
    if Vs: add(k, np.concatenate(Vs), Fs)
# abdominal oesophagus: Z-Anatomy's oesophagus curve ends ~3 cm above the cardiac orifice, so the last 3 cm of the
# curve are joined to the orifice by a cubic bridge (drawn; radius as in Z-Anatomy, about 8 mm)
P = resample(oes); end = P[-1]; tdir = (P[-1] - P[-4]) / np.linalg.norm(P[-1] - P[-4])
co = V[cardia_loop].mean(0); cn = N[cardia_loop].mean(0); cn /= np.linalg.norm(cn)   # orifice centre, outward axis
gap = np.linalg.norm(co - end)
B = [((1 - u) ** 3) * end + 3 * u * (1 - u) ** 2 * (end + tdir * gap * 0.4) + 3 * u * u * (1 - u) * (co + cn * gap * 0.4) + u ** 3 * co for u in np.linspace(0, 1, 14)]
P = np.concatenate([P[P[:, 1] < end[1] + 0.03], np.array(B)[1:]])
v, f = tube(P, 0.0075, 0.0075 * 0.85, 16); add('Oesophagus', v, f)
for k in ('Duodenum', 'Lesser omentum', 'Greater omentum'):
    W, TT = weld(k); add(k, W, TT.ravel())
json.dump(res, open(out, 'w'))
print({k: len(v['t']) // 3 for k, v in res.items()}, 'cardia loop', len(cardia_loop), 'pylorus loop', len(pylorus_loop), 'windows closed', len(holes))
