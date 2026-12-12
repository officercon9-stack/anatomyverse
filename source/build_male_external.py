#!/usr/bin/env python3
"""Build the male external/root genital structures from published measurements.

Mirrors source/build_female_external.py: every structure is a surface lofted
along an anatomical path rather than a primitive scaled to look about right,
and every dimension traces to a citation in MALE_EXTERNAL_SOURCES.md. The
result is still a schematic model, not scan-derived data, and the new records
say so.

Frame: metres, +Y up, +Z anterior, +X the patient's left, WORLD space (what the
viewer actually draws). The structures are placed relative to a pelvic landmark
measured from the app's own hip-bone meshes (source/pelvis_landmarks.json, made
by source/measure_pelvis_landmarks.cjs): the crura attach at the apex of the
pubic arch. An earlier version copied coordinates out of the old procedural
penis primitive, which the viewer raises by 0.11 m at draw time (globalThis.
__avYMap); glTF assets bypass that map, so the rebuilt penis hung ~0.12 m too
low, from the underside of the scrotum instead of the pubis.

  python3 source/build_male_external.py out.obj
"""
import math
import os
import re
import sys

import numpy as np

# ---------------------------------------------------------------- measurements
# Veale et al. 2015, BJU International, systematic review/meta-analysis, up to
# 15,521 men (mm)
FLACCID_LEN = 91.6     # pendulous length, pubopenile skin junction to glans tip
FLACCID_CIRC = 93.1    # circumference at mid-shaft
SHAFT_DIAM = FLACCID_CIRC / math.pi   # ~29.6 mm, whole-organ cross-section
# Schneider et al. 2001, Urology 57:314-8 (the "pro familia" study, 143 adult
# men, Essen, Germany), flaccid-state means (mm)
GLANS_L = 22.0
GLANS_DIAM = 30.0      # at the corona
# The root (crura + bulb) is not covered by a dedicated morphometric study the
# way the shaft and glans are. Standard anatomical description puts roughly a
# third to a half of the organ internally as the root (e.g. "Root of penis",
# anatomical literature); CRUS_L and BULB_L below are proportioned from that
# description, not measured directly - flagged as such in the sources file.
SHAFT_L = FLACCID_LEN - GLANS_L        # ~69.6 mm, corpora cavernosa + spongiosum proper
CRUS_L = 45.0                          # proportioned, see note above
BULB_L = 28.0                          # proportioned, see note above

MM = 0.001

# ------------------------------------------------- landmarks in this app's model
import json as _json
_LM = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "pelvis_landmarks.json")))
SUBPUBIC_APEX_Y = _LM["subpubic_apex"]["y"]   # measured, world space

# Shape of the assembly, authored relative to the crus attachment height. These
# Y values are only used as differences from AUTHORED_ROOT_Y; the absolute
# height comes from the measured pelvis, not from a typed offset.
AUTHORED_ROOT_Y = 0.7350
_DY = SUBPUBIC_APEX_Y - AUTHORED_ROOT_Y

BASE = np.array([0.0, 0.700 + _DY, 0.0770])    # where the shaft leaves the body
TIP = np.array([0.0, 0.6260 + _DY, 0.0970])    # glans centre
ROOT_L = np.array([0.0255, 0.7350 + _DY, 0.0565])   # left crus attachment, ischiopubic ramus
ROOT_R = np.array([-0.0255, 0.7350 + _DY, 0.0565])  # right crus attachment
BULB_ROOT = np.array([0.0, 0.7230 + _DY, 0.0620])   # posterior end of the bulb, perineal membrane

# The default view now draws the scan-derived Z-Anatomy penis (corpora, spongiosum, glans,
# crura and bulb, refitted by source/refit_male_pelvis.mjs); the schematic shaft, glans, crura
# and bulb above are kept only for the legacy switch. The bulbourethral glands have no
# scan-derived source, so they stay schematic, but are seated on the measured posterior end
# of the scan-derived bulb (source/zp_landmarks.json), where they belong anatomically.
_ZP = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zp_landmarks.json")))
GLAND_ROOT = np.array(_ZP["bulb_root"], dtype=float)


def loft(path, radii, segments=28, cap=True, twist=None, rounded=True):
    """Sweep an ellipse of changing size along a path. radii is a list of
    (half-width, half-depth) pairs, one per path point. With rounded ends the
    surface closes to a point instead of a flat disc, which is what tissue
    does and a cylinder does not."""
    path = np.asarray(path, dtype=float)
    n = len(path)
    tangents = np.zeros_like(path)
    tangents[1:-1] = path[2:] - path[:-2]
    tangents[0] = path[1] - path[0]
    tangents[-1] = path[-1] - path[-2]
    tangents /= np.linalg.norm(tangents, axis=1)[:, None] + 1e-12

    up = np.array([0.0, 1.0, 0.0])
    verts, faces = [], []
    for i in range(n):
        t = tangents[i]
        ref = up if abs(np.dot(t, up)) < 0.9 else np.array([0.0, 0.0, 1.0])
        u = np.cross(ref, t)
        u /= np.linalg.norm(u) + 1e-12
        v = np.cross(t, u)
        rw, rd = radii[i]
        ang0 = 0.0 if twist is None else twist[i]
        for k in range(segments):
            a = 2 * math.pi * k / segments + ang0
            verts.append(path[i] + u * (rw * math.cos(a)) + v * (rd * math.sin(a)))
    for i in range(n - 1):
        for k in range(segments):
            a = i * segments + k
            b = i * segments + (k + 1) % segments
            c = (i + 1) * segments + (k + 1) % segments
            d = (i + 1) * segments + k
            faces.append((a, b, c))
            faces.append((a, c, d))
    if cap:
        for idx, ring in ((0, 0), (n - 1, (n - 1) * segments)):
            tip = path[idx] + tangents[idx] * (-1 if idx == 0 else 1) * \
                max(radii[idx][0], radii[idx][1]) * (0.9 if rounded else 0.0)
            centre = len(verts)
            verts.append(tip)
            for k in range(segments):
                a = ring + k
                b = ring + (k + 1) % segments
                faces.append((centre, b, a) if idx == 0 else (centre, a, b))
    return np.array(verts), faces


def spline(points, n=40):
    """Smooth a short polyline into n points (Catmull-Rom)."""
    p = np.asarray(points, dtype=float)
    if len(p) == 2:
        return np.linspace(p[0], p[1], n)
    ext = np.vstack([p[0] + (p[0] - p[1]), p, p[-1] + (p[-1] - p[-2])])
    out = []
    segs = len(p) - 1
    for i in range(segs):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        steps = max(2, n // segs)
        for s in range(steps):
            t = s / steps
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t +
                              (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 +
                              (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(p[-1])
    return np.array(out)


def taper(n, a, b, power=1.0, bulge=None, close=0.0):
    """Radii from a to b along n points, optionally fattest in the middle."""
    out = []
    for i in range(n):
        t = i / (n - 1)
        r = a + (b - a) * (t ** power)
        if bulge is not None:
            r = r * (1.0 + bulge * math.sin(math.pi * t))
        if close:
            def ease(frac):
                frac = min(1.0, max(0.0, frac))
                return max(0.0, math.cos(frac * math.pi / 2)) ** 0.7
            if t > 1.0 - close:
                r *= ease((t - (1.0 - close)) / close)
            if t < close:
                r *= ease((close - t) / close)
        out.append(max(r, 1e-5))
    return out


def taper_pairs(n, r):
    out = []
    for i in range(n):
        t = i / (n - 1)
        s = math.sin(math.pi * (0.25 + 0.5 * t))
        out.append((r * s, r * s * 0.93))
    return out


def sphere(centre, radii, rings=14, segs=20):
    verts, faces = [], []
    for i in range(rings + 1):
        phi = math.pi * i / rings
        for j in range(segs):
            th = 2 * math.pi * j / segs
            verts.append(centre + np.array([radii[0] * math.sin(phi) * math.cos(th),
                                            radii[1] * math.cos(phi),
                                            radii[2] * math.sin(phi) * math.sin(th)]))
    for i in range(rings):
        for j in range(segs):
            a = i * segs + j
            b = i * segs + (j + 1) % segs
            c = (i + 1) * segs + (j + 1) % segs
            d = (i + 1) * segs + j
            faces.append((a, b, c))
            faces.append((a, c, d))
    return np.array(verts), faces


PARTS = []


def add(name, verts, faces):
    PARTS.append((name, np.asarray(verts, dtype=float), list(faces)))


def mirrored(name, verts, faces):
    """Add left and right copies; +X is the patient's left."""
    add(name + "_L", verts, faces)
    v = np.array(verts, dtype=float).copy()
    v[:, 0] *= -1
    add(name + "_R", v, [(a, c, b) for a, b, c in faces])


# ------------------------------------------------------------- shaft (body)
def shaft():
    # Corpora cavernosa: the paired dorsal cylinders, fused side by side along
    # the shaft; modelled as one combined surface (this app's existing record
    # already treats the pair as one structure).
    path = spline([BASE, BASE + (TIP - BASE) * 0.5, TIP + (BASE - TIP) * 0.12], 30)
    scale = (SHAFT_L * MM) / np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
    path = path[0] + (path - path[0]) * scale
    r = SHAFT_DIAM * MM / 2 * 0.86   # cavernosa pair occupies most of the cross-section
    radii = [(r * s, r * s * 0.92) for s in taper(len(path), 1.0, 0.90, 1.0, close=0.06)]
    v, f = loft(path, radii, 30)
    add("m2_corpora_cavernosa", v, f)

    # Corpus spongiosum: the slimmer ventral tube carrying the urethra,
    # tucked beneath the cavernosal pair, widening into the glans distally.
    offset = np.array([0.0, 0.0, -0.0035])
    path2 = path + offset * np.linspace(1.0, 0.1, len(path))[:, None]
    r2 = SHAFT_DIAM * MM / 2 * 0.40
    radii2 = [(r2 * s, r2 * s * 0.85) for s in taper(len(path2), 0.62, 1.0, 1.1, close=0.05)]
    v, f = loft(path2, radii2, 24)
    add("m2_corpus_spongiosum", v, f)


# ------------------------------------------------------------------- glans
def glans():
    axis = (TIP - BASE)
    axis = axis / np.linalg.norm(axis)
    g = spline([TIP - axis * 0.004, TIP, TIP + axis * (GLANS_L * MM - 0.004)], 16)
    scale = (GLANS_L * MM) / np.sum(np.linalg.norm(np.diff(g, axis=0), axis=1))
    g = g[0] + (g - g[0]) * scale
    gr = GLANS_DIAM * MM / 2
    radii = taper_pairs(len(g), gr)
    v, f = loft(g, radii, 26)
    add("m2_glans", v, f)


# ------------------------------------------------------------- root: crura
def crura():
    # Each crus tapers from the point near the base where the cavernosal pair
    # separates, back along the ischiopubic ramus.
    knee = BASE + np.array([0.0, 0.004, -0.004])
    for side, root in (("_L", ROOT_L), ("_R", ROOT_R)):
        path = spline([knee, (knee + root) * 0.5 + np.array([0, -0.003, 0]), root], 26)
        scale = (CRUS_L * MM) / np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
        path = path[0] + (path - path[0]) * scale
        cr = SHAFT_DIAM * MM / 2 * 0.5
        radii = [(cr * s, cr * s * 0.9) for s in taper(len(path), 0.92, 0.18, 1.3, close=0.15)]
        v, f = loft(path, radii, 24)
        add("m2_crus" + side, v, f)


# -------------------------------------------------------------- root: bulb
def bulb():
    # The bulb of the penis: a single midline mass between the crura, on the
    # perineal membrane, continuous anteriorly with the corpus spongiosum.
    anterior = BASE + np.array([0.0, 0.006, -0.006])
    path = spline([BULB_ROOT, (BULB_ROOT + anterior) * 0.5, anterior], 22)
    scale = (BULB_L * MM) / np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
    path = path[0] + (path - path[0]) * scale
    w = SHAFT_DIAM * MM / 2 * 0.56
    radii = [(w * s, w * s * 0.72) for s in taper(len(path), 0.30, 0.85, 0.85, bulge=0.4, close=0.14)]
    v, f = loft(path, radii, 28)
    add("m2_bulb", v, f)

    # Bulbourethral (Cowper's) glands: pea-sized, flanking the membranous
    # urethra just proximal to the bulb - the male homologue of the greater
    # vestibular glands.
    gl = sphere(GLAND_ROOT + np.array([0.0, 0.006, -0.002]), (0.0040, 0.0034, 0.0032))
    mirrored("m2_bulbourethral_gland", *gl)
    # shift the mirrored pair apart in x so they flank rather than overlap
    for i, (name, v, f) in enumerate(PARTS):
        if name.startswith("m2_bulbourethral_gland"):
            sign = 1 if name.endswith("_L") else -1
            PARTS[i] = (name, v + np.array([sign * 0.006, 0.0, 0.0]), f)


COLOURS = {
    "m2_corpora_cavernosa": (0.72, 0.42, 0.40),
    "m2_corpus_spongiosum": (0.78, 0.48, 0.44),
    "m2_glans": (0.80, 0.52, 0.46),
    "m2_crus": (0.68, 0.33, 0.36),
    "m2_bulb": (0.70, 0.36, 0.38),
    "m2_bulbourethral_gland": (0.86, 0.76, 0.56),
}


def colour_of(name):
    for k, v in COLOURS.items():
        if name.startswith(k):
            return k, v
    return "m2_default", (0.78, 0.52, 0.48)


def write_mtl(path):
    with open(path, "w") as fh:
        for k, (r, g, b) in list(COLOURS.items()) + [("m2_default", (0.78, 0.52, 0.48))]:
            fh.write("newmtl %s\nKd %.3f %.3f %.3f\nKs 0 0 0\nNs 12\nd 1\n\n" % (k, r, g, b))
    return path


def write_obj(path):
    off = 1
    with open(path, "w") as fh:
        fh.write("# 3D Anatomy - male external/root genital structures\n")
        fh.write("# schematic, built from published measurements; see MALE_EXTERNAL_SOURCES.md\n")
        fh.write("mtllib %s\n" % os.path.basename(path).replace(".obj", ".mtl"))
        for name, verts, faces in PARTS:
            fh.write("o %s\n" % name)
            fh.write("usemtl %s\n" % colour_of(name)[0])
            for v in verts:
                fh.write("v %.6f %.6f %.6f\n" % (v[0], v[1], v[2]))
            for f in faces:
                fh.write("f %d %d %d\n" % (f[0] + off, f[1] + off, f[2] + off))
            off += len(verts)
    return path


if __name__ == "__main__":
    shaft()
    glans()
    crura()
    bulb()
    out = sys.argv[1] if len(sys.argv) > 1 else "male_external.obj"
    write_mtl(out.replace(".obj", ".mtl"))
    write_obj(out)
    print("wrote %s" % out)
    print("%-28s %8s %8s %s" % ("part", "verts", "faces", "size mm (x,y,z)"))
    for name, v, f in PARTS:
        s = (v.max(0) - v.min(0)) * 1000
        print("%-28s %8d %8d  %s" % (name, len(v), len(f), np.round(s, 1).tolist()))
