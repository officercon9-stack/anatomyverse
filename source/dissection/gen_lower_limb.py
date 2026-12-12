#!/usr/bin/env python3
"""Prepare the skin of the right lower limb for its dissection: the MakeHuman body skin (CC0) cut down to the
triangles within 3 cm of the limb's own muscles and bones (gluteal region to the toes), right of the midline,
leaving out the perineum and external genitalia (x > -3 cm below the pubic level).

Run from this folder (needs node_modules, see build_viewer.sh):
  node dump_nodes.mjs '^(skin_body_male|m_(gluteus-.*|tensor-fasciae-latae|piriformis|sartorius|rectus-femoris|vastus-.*|adductor-(longus|brevis|magnus)|gracilis|pectineus|biceps-femoris|semitendinosus|semimembranosus|tibialis-.*|extensor-(digitorum|hallucis)-.*|fibularis-.*|gastrocnemius|soleus|calcaneal-tendon|.*foot|abductor-hallucis|flexor-digitorum-(longus|brevis)|flexor-hallucis-.*)_R|b_(hip-bone|patella|tibia|fibula|foot-bones)_R.*|za_femur_2__.*)$' /tmp/ll_src.json ../../models/mh-skin-male.glb ../../models/anatomyverse-limbs.glb ../../models/zanatomy-limbbones.glb
  python3 gen_lower_limb.py /tmp/ll_src.json
Writes data/lower_limb.json ({name: {v, t}}, world space, app frame: x body left, y up, z anterior).
"""
import json, sys, os
import numpy as np
from scipy.spatial import cKDTree

src = json.load(open(sys.argv[1]))
def arr(m): return np.array(m['v'], float).reshape(-1, 3), np.array(m['t'], int).reshape(-1, 3)
def keep(V, T, mask):
    T = T[mask]; used = np.unique(T); remap = -np.ones(len(V), int); remap[used] = np.arange(len(used))
    return {'v': np.round(V[used], 5).ravel().tolist(), 't': remap[T].ravel().tolist()}

limb = np.vstack([arr(m)[0] for k, m in src.items() if k != 'skin_body_male'])
assert limb[:, 1].max() < 1.12, 'arm geometry leaked into the leg set'
V, T = arr(src['skin_body_male']); C = V[T].mean(1)
d, _ = cKDTree(limb).query(C)
perineum = (C[:, 0] > -0.03) & (C[:, 1] < 0.93)
mask = (d < 0.03) & (C[:, 0] < -0.004) & ~perineum
out = {'ll_skin_R': keep(V, T, mask)}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'lower_limb.json')
json.dump(out, open(p, 'w'), separators=(',', ':'))
print({k: len(m['t']) // 3 for k, m in out.items()}, os.path.getsize(p))
