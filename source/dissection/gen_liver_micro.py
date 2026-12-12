#!/usr/bin/env python3
"""Magnified liver and pancreas views drawn by 3D Anatomy (schematic, pending expert review).
data/hepatic_lobule.json - classic hexagonal lobule (units 0.1 mm): central vein, radiating hepatocyte plates with
                           sinusoids between them, portal triads at the six corners (portal venule, hepatic arteriole,
                           bile ductule), bile canaliculi inside the plates.
data/pancreas_micro.json - exocrine acini (acinar cells round a small lumen) with intercalated and intralobular ducts,
                           and one islet of Langerhans (beta cells in the core, alpha and delta cells at the edge,
                           capillaries). Units 10 um.
  python3 gen_liver_micro.py"""
import json, os
import numpy as np
from micro_helpers import M, tube, ell, prism
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(5)

# ---------------- hepatic lobule: radius 5 (0.5 mm), height 8
R, H = 5.0, 8.0
L = {k: M() for k in ['central-vein', 'hepatocyte-plates', 'sinusoids', 'portal-venules', 'hepatic-arterioles', 'bile-ductules', 'bile-canaliculi']}
L['central-vein'].add(*tube([[0, -0.1, 0], [0, H + 0.1, 0]], 0.55, 20))
corners = [R * np.array([np.cos(a), np.sin(a)]) for a in np.radians(np.arange(0, 360, 60))]
def hexr(theta):  # distance from centre to the hexagon edge along angle theta
    t = (theta % (np.pi / 3)) - np.pi / 6
    return R * np.cos(np.pi / 6) / np.cos(t)
n_rad = 36
for i in range(n_rad):
    a0 = 2 * np.pi * i / n_rad; a1 = 2 * np.pi * (i + 0.62) / n_rad; a2 = 2 * np.pi * (i + 1) / n_rad
    for (s, e, part, hh) in ((a0, a1, 'hepatocyte-plates', (0.25, H - 0.25)), (a1, a2, 'sinusoids', (0.35, H - 0.35))):
        poly = []
        for t in np.linspace(s, e, 4): poly.append([0.62 * np.cos(t), 0.62 * np.sin(t)])
        for t in np.linspace(e, s, 4): r = hexr(t) * 0.94; poly.append([r * np.cos(t), r * np.sin(t)])
        V, F = prism(np.array(poly)[:, [0, 1]], *hh); L[part].add(V, F)
    # bile canaliculi: thin channels in the middle of each plate, running outwards to the triads
    am = (a0 + a1) / 2; P = [[r * np.cos(am), H * 0.5 + 0.6 * np.sin(r), r * np.sin(am)] for r in np.linspace(0.9, hexr(am) * 0.9, 12)]
    L['bile-canaliculi'].add(*tube(P, 0.05, 6))
for c in corners:   # portal triads, running the full height at each corner
    for off, part, r in (((0.0, 0.0), 'portal-venules', 0.42), ((0.48, 0.25), 'hepatic-arterioles', 0.18), ((-0.3, 0.42), 'bile-ductules', 0.2)):
        x, z = c * 0.98 + np.array(off) * np.array([np.sign(c[0]) or 1, 1])
        L[part].add(*tube([[x, 0, z], [x, H, z]], r, 12))
json.dump({k: m.out(1e-4) for k, m in L.items() if m.V}, open(os.path.join(HERE, 'data', 'hepatic_lobule.json'), 'w'))

# ---------------- pancreas: acini round an islet (units 10 um)
Pn = {k: M() for k in ['acinar-cells', 'centroacinar-cells', 'intercalated-ducts', 'intralobular-duct', 'beta-cells', 'alpha-cells', 'delta-cells', 'islet-capillaries']}
duct = [np.array([-14.0, -2.0, -8.5]) + np.array([t, 1.5 * np.sin(t / 5), 0]) for t in np.linspace(0, 28, 20)]
Pn['intralobular-duct'].add(*tube(duct, 1.1, 14))
centres = []
while len(centres) < 44:
    c = rng.uniform([-13, -9, -9], [13, 9, 9])
    if np.linalg.norm(c) < 6.5: continue                   # leave room for the islet in the middle
    if all(np.linalg.norm(c - q) > 4.1 for q in centres) and abs(c[2] + 8.5) > 2.2: centres.append(c)
for c in centres:
    # an acinus: about 8 pyramidal acinar cells pointing at a tiny central lumen, centroacinar cell at the lumen
    for k in range(8):
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        Pn['acinar-cells'].add(*ell(c + d * 1.3, (0.9, 1.25, 0.9), 8, 10, axis=d))
    Pn['centroacinar-cells'].add(*ell(c, (0.45, 0.45, 0.45), 6, 8))
    # intercalated duct to the nearest point of the intralobular duct
    tgt = min(duct, key=lambda q: np.linalg.norm(q - c))
    Pn['intercalated-ducts'].add(*tube([c + (tgt - c) * u + np.array([0, 0.6 * np.sin(u * 3), 0]) for u in np.linspace(0.1, 0.95, 8)], 0.28, 6))
# islet of Langerhans (about 100-200 um): beta cells in the core, alpha and delta cells at the rim
for i in range(170):
    d = rng.normal(size=3); d /= np.linalg.norm(d); r = 5.6 * rng.random() ** (1 / 3); p = d * r
    kind = 'beta-cells' if r < 4.9 else ('alpha-cells' if rng.random() < 0.7 else 'delta-cells')
    if rng.random() < 0.04: kind = 'delta-cells'
    Pn[kind].add(*ell(p, (0.55, 0.55, 0.55), 6, 8))
for k in range(9):
    a = rng.uniform(0, 2 * np.pi); b = rng.uniform(-0.6, 0.6)
    P = [np.array([np.cos(a + t) * np.cos(b) * (6.2 - abs(t) * 2), np.sin(b) * 6 * np.cos(t), np.sin(a + t) * np.cos(b) * (6.2 - abs(t) * 2)]) for t in np.linspace(-1.2, 1.2, 14)]
    Pn['islet-capillaries'].add(*tube(P, 0.3, 6))
json.dump({k: m.out(1e-5) for k, m in Pn.items() if m.V}, open(os.path.join(HERE, 'data', 'pancreas_micro.json'), 'w'))
print('lobule', {k: len(m.F) // 3 for k, m in L.items()}); print('pancreas', {k: len(m.F) // 3 for k, m in Pn.items()})
