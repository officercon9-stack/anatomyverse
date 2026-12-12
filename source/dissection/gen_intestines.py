#!/usr/bin/env python3
"""Hollow intestinal walls for the Dissection screens, built on the HuBMAP (CC BY 4.0) gut surfaces.
HuBMAP's small and large intestine segments are closed outer surfaces. Each is given a wall: an outer layer
(serosa + muscularis + submucosa) and a mucosal layer, offset inwards along the surface normals, so a cut shows
the lumen. Wall thickness from standard values (small intestine ~2 mm, colon ~3 mm), drawn slightly thicker.
  python3 gen_intestines.py gut_nodes.json data/intestines.json"""
import json, sys
import numpy as np
src, out = sys.argv[1:3]
H = json.load(open(src)); res = {}
WALL = {'colon': (0.0022, 0.0012), 'small': (0.0013, 0.0008), 'appendix': (0.0010, 0.0006)}
def kind(n):
    if 'appendix' in n: return 'appendix'
    if any(k in n for k in ('duoden', 'jejun', 'ileum')) and 'cecal' not in n: return 'small'
    return 'colon'
for name, m in H.items():
    if 'ampulla' in name or 'sphincter' in name or 'santorini' in name: continue
    V = np.array(m['v']).reshape(-1, 3); T = np.array(m['t']).reshape(-1, 3)
    key = {}; idx = np.array([key.setdefault(tuple(np.round(v, 6)), len(key)) for v in V]); W = np.zeros((len(key), 3)); W[idx] = V; T = idx[T]
    # make the triangle winding consistent across the surface (breadth-first over shared edges)
    from collections import deque
    edge_tris = {}
    for ti, t in enumerate(T):
        for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): edge_tris.setdefault((min(a, b), max(a, b)), []).append(ti)
    done = np.zeros(len(T), bool); T = T.copy(); flips = 0
    for seed in range(len(T)):
        if done[seed]: continue
        done[seed] = True; q = deque([seed])
        while q:
            ti = q.popleft(); t = T[ti]
            for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                for tj in edge_tris[(min(a, b), max(a, b))]:
                    if done[tj]: continue
                    u = T[tj]; same = any(u[i] == a and u[(i + 1) % 3] == b for i in range(3))
                    if same: T[tj] = u[::-1]; flips += 1
                    done[tj] = True; q.append(tj)
    # each connected piece faces outwards on its own (signed volume per piece)
    comp = np.full(len(T), -1); cid = 0
    for seed in range(len(T)):
        if comp[seed] >= 0: continue
        comp[seed] = cid; q = deque([seed])
        while q:
            ti = q.popleft(); t = T[ti]
            for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                for tj in edge_tris[(min(a, b), max(a, b))]:
                    if comp[tj] < 0: comp[tj] = cid; q.append(tj)
        cid += 1
    cvol = np.zeros(cid); np.add.at(cvol, comp, np.einsum('ij,ij->i', W[T[:, 0]], np.cross(W[T[:, 1]], W[T[:, 2]])) / 6)
    if cvol.sum() < 0: T = T[:, ::-1]; cvol = -cvol
    if cid > 1 and (cvol < 0).any() and 'ileocecal' not in name:
        # already a hollow wall (outer surface + inner lumen surface): keep it, and lay the mucosa on the lumen side
        res['wall:' + name] = {'v': W.round(6).ravel().tolist(), 't': T.ravel().tolist()}
        inner = T[cvol[comp] < 0]
        FN = np.cross(W[inner[:, 1]] - W[inner[:, 0]], W[inner[:, 2]] - W[inner[:, 0]]); Ni = np.zeros_like(W)
        for k in range(3): np.add.at(Ni, inner[:, k], FN)
        Ni /= np.linalg.norm(Ni, axis=1, keepdims=True) + 1e-12      # points into the lumen
        w, mu = WALL[kind(name)]; k = len(W)
        P = np.concatenate([W, W + Ni * mu]); F = np.concatenate([inner[:, ::-1], inner + k])
        res['mucosa:' + name] = {'v': P.round(6).ravel().tolist(), 't': F.ravel().tolist()}
        print(f'{name}: hollow in the source (wall kept, mucosa added inside)'); continue
    FN = np.cross(W[T[:, 1]] - W[T[:, 0]], W[T[:, 2]] - W[T[:, 0]]); N = np.zeros_like(W)
    for k in range(3): np.add.at(N, T[:, k], FN)
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    # smooth the normals a little (coarse meshes)
    for _ in range(2):
        acc = np.zeros_like(N); cnt = np.zeros(len(N))
        for k in range(3):
            for j in range(3): np.add.at(acc, T[:, k], N[T[:, j]]); np.add.at(cnt, T[:, k], 1)
        N = acc / cnt[:, None]; N /= np.linalg.norm(N, axis=1, keepdims=True)
    if flips: print(f'{name}: {flips} triangles re-oriented')
    w, mu = WALL[kind(name)]
    if 'ileocecal' in name:   # the valve is a small solid lip: keep it solid
        res['valve:' + name] = {'v': W.round(6).ravel().tolist(), 't': T.ravel().tolist()}; continue
    S0, S1, S2 = W, W - N * w, W - N * (w + mu)
    k = len(W)
    def shell(A, B):
        P = np.concatenate([A, B]); F = np.concatenate([T, T[:, ::-1] + k]); return P, F
    P, F = shell(S0, S1); res['wall:' + name] = {'v': P.round(6).ravel().tolist(), 't': F.ravel().tolist()}
    P, F = shell(S1, S2); res['mucosa:' + name] = {'v': P.round(6).ravel().tolist(), 't': F.ravel().tolist()}
json.dump(res, open(out, 'w')); print(len(res), 'meshes')
