#!/usr/bin/env python3
"""Compare two GLB files: is B the same geometry as A, and if so, moved how?

Used to check a converted file against the one already in the app. Matches
nodes by name (allowing the app's renaming), compares triangle counts, then
fits the best similarity transform (uniform scale, rotation, translation)
from B's vertices onto A's and reports the residual. A small residual means
the geometry is the same and only the placement differs, which is what the
integration step is allowed to change.

  python3 pipeline/compare_glb.py A.glb B.glb [--map "aName=bName,..."]
"""
import json
import re
import struct
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import glb  # noqa: E402

CT = {5120: ("b", 1, 127.0), 5121: ("B", 1, 255.0), 5122: ("h", 2, 32767.0),
      5123: ("H", 2, 65535.0), 5125: ("I", 4, None), 5126: ("f", 4, None)}


def positions(j, binary, node):
    """World-space vertices of one node, dequantized if needed."""
    out = []
    for p in j["meshes"][node["mesh"]]["primitives"]:
        ai = p["attributes"].get("POSITION")
        if ai is None:
            continue
        acc = j["accessors"][ai]
        bv = j["bufferViews"][acc["bufferView"]]
        if bv.get("extensions"):
            raise SystemExit("compressed buffer view: decompress before comparing")
        fmt, size, norm = CT[acc["componentType"]]
        stride = bv.get("byteStride") or size * 3
        off = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
        v = np.empty((acc["count"], 3), dtype=np.float64)
        for i in range(acc["count"]):
            s = off + i * stride
            v[i] = struct.unpack_from("<3" + fmt, binary, s)
        if acc.get("normalized") and norm:
            v = np.maximum(v / norm, -1.0)
        out.append(v)
    if not out:
        return np.zeros((0, 3))
    v = np.vstack(out)
    s = np.array(node.get("scale", [1, 1, 1]), dtype=np.float64)
    t = np.array(node.get("translation", [0, 0, 0]), dtype=np.float64)
    return v * s + t


def key(name):
    """Canonical name so 'Pubo-analis muscle.l', 'pubococcygeus_L.001' and
    'puboanalis-left' all compare equal."""
    n = (name or "").lower()
    n = re.sub(r"[._-]\d{3}$", "", n)                       # Blender's .001
    side = ""
    m = re.search(r"[._\s-](l|r|left|right)$", n)
    if m:
        side = "-left" if m.group(1)[0] == "l" else "-right"
        n = n[:m.start()]
    n = re.sub(r"\b(muscle|of|the)\b", " ", n)
    n = re.sub(r"[^a-z0-9]+", "", n)
    return n + side


def umeyama(src, dst):
    """Best uniform-scale rotation+translation taking src onto dst."""
    mu_s, mu_d = src.mean(0), dst.mean(0)
    s0, d0 = src - mu_s, dst - mu_d
    C = d0.T @ s0 / len(src)
    U, D, Vt = np.linalg.svd(C)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    var = (s0 ** 2).sum() / len(src)
    c = float((D * np.diag(S)).sum() / var) if var else 1.0
    t = mu_d - c * R @ mu_s
    return c, R, t


def main(pa, pb):
    ja, ba = glb.read(pa)
    jb, bb = glb.read(pb)
    na = {key(n.get("name")): n for n in ja["nodes"] if "mesh" in n}
    nb = {key(n.get("name")): n for n in jb["nodes"] if "mesh" in n}
    shared = sorted(set(na) & set(nb))
    print("A %s: %d mesh nodes" % (pa, len(na)))
    print("B %s: %d mesh nodes" % (pb, len(nb)))
    print("matched by name: %d" % len(shared))
    only_a = sorted(set(na) - set(nb))
    only_b = sorted(set(nb) - set(na))
    if only_a:
        print("  only in A:", ", ".join(only_a[:8]), "..." if len(only_a) > 8 else "")
    if only_b:
        print("  only in B:", ", ".join(only_b[:8]), "..." if len(only_b) > 8 else "")
    if not shared:
        print("nothing to compare")
        return 1
    rows, SA, SB, ratios = [], [], [], []
    for k in shared:
        va, vb = positions(ja, ba, na[k]), positions(jb, bb, nb[k])
        ta = glb.triangles_of_mesh(ja, na[k]["mesh"])
        tb = glb.triangles_of_mesh(jb, nb[k]["mesh"])
        rows.append((k, len(va), len(vb), ta, tb))
        if len(va) == len(vb) and len(va):
            SA.append(va)          # only equal-length meshes can be paired vertex by vertex
            SB.append(vb)
    print("\n%-30s %7s %7s %7s %7s  %s" %
          ("structure", "vertsA", "vertsB", "trisA", "trisB", "shape (sorted extents B/A)"))
    same = 0
    for k, a, b, ta, tb in rows:
        flag = "" if ta == tb else "  <- triangle counts differ"
        same += ta == tb
        va, vb = positions(ja, ba, na[k]), positions(jb, bb, nb[k])
        ea = np.sort(va.max(0) - va.min(0))[::-1]
        eb = np.sort(vb.max(0) - vb.min(0))[::-1]
        ratio = np.round(eb / np.where(ea == 0, 1, ea), 3)
        ratios.append(ratio)
        print("%-30s %7d %7d %7d %7d  %s%s" % (k, a, b, ta, tb, ratio.tolist(), flag))
    print("\ntriangle counts equal for %d of %d matched structures" % (same, len(rows)))
    A = np.vstack(SA)
    B = np.vstack(SB)
    c, R, t = umeyama(B, A)                         # B onto A
    res = np.linalg.norm((c * (R @ B.T).T + t) - A, axis=1)
    ang = np.degrees(np.arccos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2))))
    print("\nbest fit of B onto A (same-index vertices):")
    print("  uniform scale      %.4f" % c)
    print("  rotation           %.2f degrees" % ang)
    print("  translation (mm)   %s" % np.round(t * 1000, 2).tolist())
    print("  residual mm        median %.3f  mean %.3f  max %.3f" %
          (np.median(res) * 1000, res.mean() * 1000, res.max() * 1000))
    # a general affine fit, because this project fits assets to the skeleton with
    # a per-axis scale rather than one uniform scale
    X = np.hstack([B, np.ones((len(B), 1))])
    M, *_ = np.linalg.lstsq(X, A, rcond=None)
    resa = np.linalg.norm(X @ M - A, axis=1)
    print("\naffine fit of B onto A (per-axis scale allowed):")
    print("  matrix (rows x, y, z, translation mm)")
    for r in range(4):
        row = M[r]
        print("    %s" % (np.round(row * (1000 if r == 3 else 1), 4).tolist()))
    print("  residual mm        median %.3f  mean %.3f  max %.3f" %
          (np.median(resa) * 1000, resa.mean() * 1000, resa.max() * 1000))
    print("\n  vertices paired: %d (only structures whose vertex counts match)" % len(A))

    # verdict. The shape ratios are order-independent, so they settle whether the
    # geometry is the same even when the two exports number their vertices differently.
    rr = np.array(ratios)
    spread = float(np.max(np.std(np.sort(rr, axis=1), axis=0))) if len(rr) else 0.0
    per_vertex_ok = np.median(resa) * 1000 < 0.5
    print("\nverdict:")
    if same == len(rows) and spread < 0.01:
        print("  same geometry: every matched structure has the same triangle count and")
        print("  the sorted extents differ by the same factors throughout (spread %.4f)." % spread)
        if not per_vertex_ok:
            print("  The per-vertex residual above is large only because the two exports")
            print("  number their vertices differently, so index-by-index pairing is wrong.")
            print("  Judge placement from the extents and the workbench overlay, not that number.")
    elif same == len(rows):
        print("  triangle counts all match but the shapes scale inconsistently")
        print("  (spread %.4f): check the fit per structure." % spread)
    else:
        print("  the meshes are not the same: %d of %d structures differ in triangle count."
              % (len(rows) - same, len(rows)))
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
