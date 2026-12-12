#!/usr/bin/env python3
"""Put the brachial plexus in the same frame as the skeleton, keeping the arm nerves attached.

Cause (audit 12 Dec 2026): zn_brachial_plexus in zanatomy-nerves was exported in Z-Anatomy's raw
frame (it matched the raw atlas to 1 mm) while the app's clavicle and scapula follow the
documented Z-Anatomy pelvis fit (0.3 / 0.15 cm). Same cause as the cauda equina and spinal roots.

What this does, per GLB (full and lite, each from its own geometry):
  - zn_brachial_plexus: the original plexus with the fit applied
      x' = 1.067x, y' = 0.967y + 0.0581, z' = 1.067z + 0.0136,
    plus the drawn lateral cords rebuilt from the fitted anatomical divisions (see
    source/fix_nerve_vessel_gaps.py for why the lateral cord is drawn).
  - zn_musculocutaneous_l/r: the original nerve plus the rebuilt first segment of the bridge.
  - zn_median, zn_ulnar, zn_radial, zn_axillary (l/r): their proximal ends were attached to the raw
    plexus. Each vertex is moved by the same fit displacement, weighted by its distance to the
    original plexus: full within 1 cm, fading smoothly to none at 6 cm. The joins stay exact
    and the course down the arm is unchanged.

  python3 source/align_brachial_plexus.py original_nerves.json z2.json scene.json axillary_arteries.json outdir
    axillary_arteries.json: replace_glb_nodes.mjs dump of axillary_artery_L,axillary_artery_R from
      models/anatomyverse-limbsupply-r2.glb (the bridge is kept clear of them)
    original_nerves.json: replace_glb_nodes.mjs dump of the ORIGINAL models/zanatomy-nerves.glb
      (zn_brachial_plexus, zn_musculocutaneous_*, zn_median_*, zn_ulnar_*, zn_radial_*, zn_axillary_*)
    z2.json: fix_nerve_vessel_gaps.py export; scene.json: dump_scene_points.cjs
  then replace_glb_nodes.mjs replace <models/zanatomy-nerves-r2.glb> ... outdir/parts_nerves.json
"""
import collections
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fix_nerve_vessel_gaps as fg   # noqa: E402

FIT = fg.FIT
NEAR, FAR = 0.01, 0.06
R_ARTERY = .0042
CLEAR = R_ARTERY + fg.R_CORD + 0.0015      # axis-to-axis minimum between artery and lateral cord


def keep_clear(B, axis):
    """push bridge points out of the artery: any point closer to its axis than CLEAR moves along the
    perpendicular to exactly CLEAR; repeat with light smoothing (ends fixed) until nothing is closer."""
    B = B.copy()
    t = cKDTree(axis)
    for _ in range(60):
        d, i = t.query(B)
        bad = d < CLEAR
        bad[[0, -1]] = False
        if not bad.any():
            break
        for k in np.where(bad)[0]:
            j = i[k]
            a = axis[max(j - 1, 0)]; b = axis[min(j + 1, len(axis) - 1)]
            u = fg.unit(b - a); v = B[k] - axis[j]; v = v - u * np.dot(v, u)
            n = fg.unit(v) if np.linalg.norm(v) > 1e-6 else fg.unit(np.cross(u, [0, 0, 1.0]))
            B[k] = axis[j] + u * np.dot(B[k] - axis[j], u) + n * CLEAR * 1.02
        B[1:-1] = 0.75 * B[1:-1] + 0.125 * (B[:-2] + B[2:])
    return B, float(t.query(B)[0].min())


def main(orig, z2, scene, arteries, outdir):
    D = json.load(open(orig))
    Z = json.load(open(z2))['cl']
    AA = json.load(open(arteries))
    by = collections.defaultdict(list)
    for r in json.load(open(scene)):
        by[r['sid']].append(np.array(r['P']).reshape(-1, 3))
    app = {k: np.concatenate(v) for k, v in by.items()}
    G = lambda n: np.array(D[n]['positions']).reshape(-1, 3)
    plex_raw = G('zn_brachial_plexus')
    tree = cKDTree(plex_raw)
    parts, log = {}, []

    # arm nerves: faded fit displacement near the plexus
    for base in ('zn_median', 'zn_ulnar', 'zn_radial', 'zn_axillary'):
        for s in ('l', 'r'):
            n = f'{base}_{s}'
            P = G(n)
            d = tree.query(P)[0]
            t = np.clip((FAR - d) / (FAR - NEAR), 0, 1)
            w = (t * t * (3 - 2 * t))[:, None]
            Q = P + w * (FIT(P) - P)
            parts[n] = {'positions': Q.round(6).ravel().tolist(), 'indices': D[n]['indices']}
            log.append(f'{n:14s} moved {int((w[:, 0] > 0).sum()):3d}/{len(P)} vertices, max {np.linalg.norm(Q - P, axis=1).max() * 100:.2f} cm')

    # plexus (fitted) + rebuilt lateral cords; musculocutaneous + rebuilt bridge end
    cords = []
    for side in ('l', 'r'):
        sg, Sn = (1 if side == 'l' else -1), ('left' if side == 'l' else 'right')
        ends, tans = [], []
        for k in ('superior', 'middle'):
            L = FIT(fg.raw(max(Z[f'Anterior division of {k} trunk of brachial plexus.{side}'], key=len)))
            i = int(np.argmax(sg * L[:, 0])); j = i - 6 if i == len(L) - 1 else i + 6
            ends.append(L[i]); tans.append(fg.unit(L[i] - L[j]))
        mcn = f'zn_musculocutaneous_{side}'
        mc = fg.top_first(fg.tube_centreline(G(mcn), fg.R_MC))
        B = fg.bez(np.mean(ends, 0), fg.unit(np.mean(tans, 0)), mc[0], fg.unit(mc[4] - mc[0]))
        axis = fg.tube_centreline(np.array(AA[f'axillary_artery_{side.upper()}']['positions']).reshape(-1, 3), R_ARTERY)
        d0 = float(cKDTree(axis).query(B)[0].min())
        B, d1 = keep_clear(B, axis)
        k = int(np.argmax(np.abs(B[:, 0]) >= fg.PEC_MINOR_LATERAL_X))
        cords.append(fg.tube(B[:k + 1], fg.R_CORD))
        parts[mcn] = fg.merged(D[mcn], [fg.tube(B[k:], fg.R_MC)])
        log.append(f'{side} lateral cord + musculocutaneous bridge {np.linalg.norm(np.diff(B, axis=0), axis=1).sum() * 100:.1f} cm; axis-to-artery-axis {d0 * 1000:.1f} -> {d1 * 1000:.1f} mm (needed {CLEAR * 1000:.1f})')
    parts['zn_brachial_plexus'] = fg.merged({'positions': FIT(plex_raw).round(6).ravel().tolist(),
                                            'indices': D['zn_brachial_plexus']['indices']}, cords)
    os.makedirs(outdir, exist_ok=True)
    json.dump(parts, open(os.path.join(outdir, 'parts_nerves.json'), 'w'))
    print('\n'.join(log))


if __name__ == '__main__':
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(*sys.argv[1:6])
