#!/usr/bin/env python3
"""Prepare the two meshes the upper limb dissection cannot take straight from the app models.

1. Skin of the right upper limb and shoulder region: the MakeHuman body skin (CC0) cut down to the triangles within
   3 cm of the limb's muscles and bones (including the trunk-to-limb muscles), right of the midline only.
2. Right brachial plexus: the Z-Anatomy plexus node holds both sides; keep the right half (x < 0).

Run from this folder (needs node_modules, see build_viewer.sh):
  node dump_nodes.mjs '^(skin_body_male|zn_brachial_plexus|m_(deltoid|trapezius|latissimus-dorsi|pectoralis-major|pectoralis-minor|serratus-anterior|rhomboid-major|rhomboid-minor|levator-scapulae|biceps-brachii|triceps-brachii|brachialis|brachioradialis|flexor-.*|extensor-.*|palmaris-longus|pronator-teres|abductor-pollicis-.*|opponens-.*|adductor-pollicis|abductor-digiti-minimi-hand|.*interossei-hand|lumbricals-hand)_R|b_(humerus|radius|ulna|scapula|clavicle|hand-bones)_R.*)$' /tmp/ul_src.json ../../models/mh-skin-male.glb ../../models/zanatomy-nerves-r2.glb ../../models/anatomyverse-limbs.glb
  python3 gen_upper_limb.py /tmp/ul_src.json
Writes data/upper_limb.json ({name: {v, t}}, world space, app frame: x body left, y up, z anterior).
"""
import json, sys, os
import numpy as np
from scipy.spatial import cKDTree

src = json.load(open(sys.argv[1]))
def arr(m): return np.array(m['v'], float).reshape(-1, 3), np.array(m['t'], int).reshape(-1, 3)
def keep(V, T, mask):
    T = T[mask]; used = np.unique(T); remap = -np.ones(len(V), int); remap[used] = np.arange(len(used))
    return {'v': np.round(V[used], 5).ravel().tolist(), 't': remap[T].ravel().tolist()}

LEG = ('hallucis', 'digitorum-longus', 'digitorum-brevis', 'accessorius', 'foot')   # leg muscles the regex also catches
arm = np.vstack([arr(m)[0] for k, m in src.items() if k.startswith(('m_', 'b_')) and not any(w in k for w in LEG)])
assert arm[:, 1].min() > 0.6, 'leg geometry leaked into the arm set'
tree = cKDTree(arm)
out = {}
V, T = arr(src['skin_body_male']); C = V[T].mean(1)
d, _ = tree.query(C)
mask = (d < 0.03) & (C[:, 0] < -0.004)
out['ul_skin_R'] = keep(V, T, mask)
V, T = arr(src['zn_brachial_plexus']); C = V[T].mean(1)
out['ul_brachial_plexus_R'] = keep(V, T, C[:, 0] < -0.004)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'upper_limb.json')
json.dump(out, open(p, 'w'), separators=(',', ':'))
print({k: len(m['t']) // 3 for k, m in out.items()}, os.path.getsize(p))
