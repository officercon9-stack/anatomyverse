#!/usr/bin/env python3
"""Larynx for the Dissection screens.
Z-Anatomy meshes (CC BY-SA 4.0, exported by export_zanatomy_meshes.py) plus three structures Z-Anatomy does not have,
drawn by 3D Anatomy between real landmarks on the Z-Anatomy cartilages:
  vocal folds   - vocal ligament from the vocal process of each arytenoid to the inner angle of the thyroid cartilage,
                  with the vocal fold (vocalis + mucosa) as a wedge lateral to it;
  vestibular folds - parallel to and above the vocal folds, from the arytenoid to the thyroid angle, leaving the
                  laryngeal ventricle between them;
  conus elasticus - membrane from the vocal ligament down to the upper border of the cricoid arch.
  python3 gen_larynx.py z_larynx.json data/larynx.json
"""
import json, sys
import numpy as np

zin, out = sys.argv[1:3]
Z = json.load(open(zin))
A = lambda k: np.array(Z[k]['v']).reshape(-1, 3)
res = {}
for k, m in Z.items():
    if k == 'Trachea':   # keep the upper part only (about 4 cm below the cricoid)
        V = A(k); T = np.array(m['t']).reshape(-1, 3); c = V[T].mean(1)[:, 1]; T = T[c > 1.43]
        res[k] = {'v': m['v'], 't': T.ravel().tolist()}
    else:
        res[k] = m

def prism(sections):
    """closed tube through a list of equal-length point rings"""
    S = np.array(sections); n, m, _ = S.shape; V = S.reshape(-1, 3).tolist(); F = []
    for i in range(n - 1):
        for k in range(m):
            a, b = i * m + k, i * m + (k + 1) % m; F += [a, a + m, b, b, a + m, b + m]
    c0 = len(V); V.append(S[0].mean(0).tolist()); c1 = len(V); V.append(S[-1].mean(0).tolist())
    for k in range(m): F += [c0, (k + 1) % m, k, c1, (n - 1) * m + k, (n - 1) * m + (k + 1) % m]
    return V, F

def add(name, V, F):
    res[name] = {'v': np.round(np.array(V), 6).ravel().tolist(), 't': F}

th = A('Thyroid cartilage'); cr = A('Cricoid cartilage')
mid = th[np.abs(th[:, 0]) < 0.0025]
report = {}
for side, sgn in (('l', 1), ('r', -1)):
    ar = A(f'Arytenoid cartilage.{side}')
    vp = ar[ar[:, 2].argmax()]                                   # vocal process: most anterior point of the arytenoid
    band = mid[np.abs(mid[:, 1] - (vp[1] - 0.0008)) < 0.002]
    ia = band[band[:, 2].argmin()].copy(); ia[0] = sgn * 0.0009   # inner angle of the thyroid (anterior commissure)
    n = 14
    lig = [vp + (ia - vp) * t for t in np.linspace(0, 1, n)]
    # vocal fold: wedge with its free edge on the ligament, 4 mm wide, 3.5 mm deep, tapering at both ends
    secs = []
    for i, p in enumerate(lig):
        t = i / (n - 1); w = 0.0042 * (0.55 + 0.45 * np.sin(np.pi * min(1, t * 1.15)))
        out_ = np.array([sgn, 0, 0.0])
        secs.append([p + out_ * 0.0003 + [0, 0.0006, 0], p + out_ * w + [0, 0.0004, 0], p + out_ * w + [0, -0.0032, 0], p + out_ * 0.0012 + [0, -0.0016, 0]])
    V, F = prism(secs); add(f'Vocal fold.{side}', V, F)
    V, F = prism([[p + [0.0, 0.00025 * np.cos(a), 0.00025 * np.sin(a)] + np.array([sgn * 0.00045, 0, 0]) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)] for p in lig])
    add(f'Vocal ligament.{side}', V, F)
    # vestibular fold: 4 mm higher, starting 1.5 mm more laterally (wider rima vestibuli)
    vp2 = vp + np.array([sgn * 0.0016, 0.0042, -0.0008]); ia2 = ia + np.array([sgn * 0.0012, 0.0040, -0.0004])
    secs = []
    for i in range(n):
        t = i / (n - 1); p = vp2 + (ia2 - vp2) * t; r = 0.0011 * (0.6 + 0.4 * np.sin(np.pi * min(1, t * 1.1)))
        out_ = np.array([sgn, 0, 0.0])
        secs.append([p + [0, r, 0], p + out_ * 0.0040 + [0, r * 1.2, 0], p + out_ * 0.0040 + [0, -r * 1.2, 0], p + [0, -r, 0], p - out_ * r * 0.6])
    V, F = prism(secs); add(f'Vestibular fold.{side}', V, F)
    # conus elasticus: from the vocal ligament down and outwards to the upper border of the cricoid arch
    rings = []
    for i, p in enumerate(lig):
        s = cr[np.abs(cr[:, 2] - p[2]) < 0.0015]; s = s[s[:, 0] * sgn > 0] if len(s) else s
        if len(s): low = np.array([sgn * min(np.abs(s[:, 0]).max() - 0.0032, 0.0085), s[:, 1].max() - 0.0008, p[2]])   # inner surface of the cricoid ring
        else: low = np.array([sgn * 0.009, p[1] - 0.008, p[2]])
        top = p + np.array([sgn * 0.0004, -0.0012, 0])
        rings.append([top + (low - top) * u for u in np.linspace(0, 1, 7)])
    R = np.array(rings); nr, nc, _ = R.shape; th_ = 0.0005
    V = np.concatenate([R.reshape(-1, 3), (R + np.array([sgn * th_, 0, 0])).reshape(-1, 3)]).tolist(); L = nr * nc; F = []
    for i in range(nr - 1):
        for j in range(nc - 1):
            a, b, c, d = i * nc + j, i * nc + j + 1, (i + 1) * nc + j, (i + 1) * nc + j + 1
            F += [a, c, b, b, c, d, a + L, b + L, c + L, b + L, d + L, c + L]
    for i in range(nr - 1):
        for j in (0, nc - 1):
            a, c = i * nc + j, (i + 1) * nc + j; F += [a, a + L, c, c, a + L, c + L]
    for j in range(nc - 1):
        for i in (0, nr - 1):
            a, b = i * nc + j, i * nc + j + 1; F += [a, b, a + L, b, b + L, a + L]
    add(f'Conus elasticus.{side}', V, F)
    report[side] = {'vocal_process': vp.round(4).tolist(), 'anterior_commissure': ia.round(4).tolist(), 'vocal_fold_length_mm': round(float(np.linalg.norm(ia - vp)) * 1000, 1)}
json.dump(res, open(out, 'w'))
print(json.dumps(report))
