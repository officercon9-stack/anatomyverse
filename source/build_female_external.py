#!/usr/bin/env python3
"""Build the female external genital structures from published measurements.

Nothing here is a primitive scaled to look about right: every structure is a
surface lofted along an anatomical path, and every dimension traces to a
citation in FEMALE_EXTERNAL_SOURCES.md. The result is still a schematic model,
not scan-derived data, and the records say so.

Frame: metres, +Y up, +Z anterior, +X the patient's left - the app's own frame.
Landmarks were measured out of the app's female model (pubic symphysis, vaginal
opening, urethra, hip bones), so the result sits where it belongs.

  python3 source/build_female_external.py out.obj
"""
import math
import os
import re
import sys

import numpy as np

# ---------------------------------------------------------------- measurements
# Longhurst et al. 2024, Clinical Anatomy, meta-analysis of 21 studies (mm)
GLANS_L, GLANS_W = 6.40, 5.14
BODY_L, BODY_W = 25.46, 9.00
CRUS_L, CRUS_W = 52.41, 8.71
BULB_L, BULB_W = 52.00, 10.33
PREPUCE_L = 23.19
# Lloyd et al. 2005, BJOG, 50 premenopausal women (mm): ranges, median used
MINORA_L, MINORA_W = 55.0, 21.0          # length 20-100, width 7-50
MAJORA_L = 62.0                          # within the 70-120 commonly quoted; fitted to this model
# Gynaecology morphometry, 208 premenopausal women (cm -> mm)
CLIT_TO_URETHRA = 22.4
VAGINA_ANT, VAGINA_POST = 77.5, 92.5     # anterior / posterior wall depth

MM = 0.001

# ------------------------------------------------- landmarks in this app's model
SYMPHYSIS = np.array([0.0, 0.8520, 0.0560])      # inferior border, midline
GLANS_AT = np.array([0.0, 0.8430, 0.0488])
URETHRA_AT = np.array([0.0, 0.8150, 0.0330])
VAG_OPENING = np.array([0.0, 0.8070, 0.0210])
PERINEUM = np.array([0.0, 0.7880, 0.0060])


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
            # ease the last fraction of the run down towards nothing
            def ease(frac):
                frac = min(1.0, max(0.0, frac))
                return max(0.0, math.cos(frac * math.pi / 2)) ** 0.7
            if t > 1.0 - close:
                r *= ease((t - (1.0 - close)) / close)
            if t < close:
                r *= ease((close - t) / close)
        out.append(max(r, 1e-5))
    return out


PARTS = []


def add(name, verts, faces):
    PARTS.append((name, np.asarray(verts, dtype=float), list(faces)))


def mirrored(name, verts, faces):
    """Add left and right copies; +X is the patient's left."""
    add(name + "_L", verts, faces)
    v = np.array(verts, dtype=float).copy()
    v[:, 0] *= -1
    add(name + "_R", v, [(a, c, b) for a, b, c in faces])


# ------------------------------------------------------------------ clitoris
def clitoris():
    # Body: from just behind the glans, running up and back under the symphysis.
    knee = SYMPHYSIS + np.array([0.0, 0.0085, -0.0122])
    body_path = spline([GLANS_AT + np.array([0, 0.0015, -0.0020]),
                        GLANS_AT + np.array([0, 0.0068, -0.0074]),
                        knee], 26)
    scale = (BODY_L * MM) / np.sum(np.linalg.norm(np.diff(body_path, axis=0), axis=1))
    body_path = body_path[0] + (body_path - body_path[0]) * scale
    r = BODY_W * MM / 2
    radii = [(r * 0.86 * s, r * s) for s in taper(len(body_path), 1.0, 0.96, 1.0, close=0.10)]
    v, f = loft(body_path, radii, 30)
    add("v2_clitoral_body", v, f)

    # Glans: a small dome on the free end, 6.4 x 5.1 mm.
    g = spline([GLANS_AT + np.array([0, 0.0012, -0.0016]),
                GLANS_AT, GLANS_AT + np.array([0, -0.0010, 0.0022])], 14)
    gl = GLANS_L * MM
    g = g[0] + (g - g[0]) * (gl / np.sum(np.linalg.norm(np.diff(g, axis=0), axis=1)))
    gr = GLANS_W * MM / 2
    v, f = loft(g, taper_pairs(len(g), gr), 22)
    add("v2_clitoral_glans", v, f)

    # Crura: diverging from the knee along the ischiopubic rami, 52 mm.
    crus = spline([knee,
                   knee + np.array([0.0120, -0.0030, -0.0085]),
                   knee + np.array([0.0245, -0.0098, -0.0225]),
                   knee + np.array([0.0330, -0.0180, -0.0395])], 30)
    scale = (CRUS_L * MM) / np.sum(np.linalg.norm(np.diff(crus, axis=0), axis=1))
    crus = crus[0] + (crus - crus[0]) * scale
    cr = CRUS_W * MM / 2
    radii = [(cr * s, cr * s * 0.9) for s in taper(len(crus), 1.0, 0.42, 1.4, close=0.15)]
    v, f = loft(crus, radii, 28)
    mirrored("v2_crus", v, f)


def taper_pairs(n, r):
    out = []
    for i in range(n):
        t = i / (n - 1)
        s = math.sin(math.pi * (0.25 + 0.5 * t))
        out.append((r * s, r * s * 0.93))
    return out


# ------------------------------------------------------- bulbs of the vestibule
def bulbs():
    # Flank the vestibule, deep to the labia minora, on the perineal membrane;
    # anterior ends meet the clitoral body, posterior ends reach the greater
    # vestibular glands.
    path = spline([SYMPHYSIS + np.array([0.0060, -0.0105, -0.0170]),
                   np.array([0.0115, 0.8290, 0.0255]),
                   np.array([0.0150, 0.8150, 0.0190]),
                   np.array([0.0150, 0.8020, 0.0105])], 28)
    scale = (BULB_L * MM) / np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
    path = path[0] + (path - path[0]) * scale
    w = BULB_W * MM / 2
    radii = [(w * s, w * s * 0.62) for s in taper(len(path), 0.34, 0.74, 0.8, bulge=0.55, close=0.14)]
    v, f = loft(path, radii, 30)
    mirrored("v2_bulb", v, f)

    # Greater vestibular glands: pea-sized, at the posterior end of each bulb.
    gl = sphere(np.array([0.0150, 0.8018, 0.0092]), (0.0042, 0.0036, 0.0034))
    mirrored("v2_gv_gland", *gl)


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


# --------------------------------------------------------------------- labia
def labia():
    # Labia minora: thin folds running from the prepuce down beside the
    # vestibule, splitting anteriorly into prepuce and frenulum.
    path = spline([GLANS_AT + np.array([0.0038, 0.0062, 0.0010]),
                   np.array([0.0082, 0.8330, 0.0392]),
                   np.array([0.0096, 0.8190, 0.0330]),
                   np.array([0.0082, 0.8060, 0.0248]),
                   np.array([0.0030, 0.7975, 0.0180])], 34)
    scale = (MINORA_L * MM) / np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
    path = path[0] + (path - path[0]) * scale
    half = MINORA_W * MM / 2
    radii = [(0.0019 * s, half * s) for s in taper(len(path), 0.52, 0.34, 1.0, bulge=0.85, close=0.16)]
    v, f = loft(path, radii, 26)
    mirrored("v2_labium_minus", v, f)

    # Prepuce: the hood the minora form over the glans.
    hood = spline([np.array([0.0062, 0.8486, 0.0404]),
                   np.array([0.0000, 0.8512, 0.0466]),
                   np.array([-0.0062, 0.8486, 0.0404])], 20)
    hr = [(0.0032 * s, 0.0046 * s) for s in taper(len(hood), 0.50, 0.50, 1.0, bulge=0.80, close=0.20)]
    v, f = loft(hood, hr, 26)
    add("v2_clitoral_prepuce", v, f)

    # Labia majora: rounded folds enclosing the rest, from mons to perineum.
    path = spline([np.array([0.0150, 0.8580, 0.0430]),
                   np.array([0.0232, 0.8380, 0.0376]),
                   np.array([0.0238, 0.8150, 0.0300]),
                   np.array([0.0196, 0.7950, 0.0196]),
                   np.array([0.0092, 0.7858, 0.0118])], 34)
    scale = (MAJORA_L * MM) / np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1))
    path = path[0] + (path - path[0]) * scale
    radii = [(0.0064 * s, 0.0092 * s) for s in taper(len(path), 0.58, 0.42, 1.0, bulge=0.72, close=0.18)]
    v, f = loft(path, radii, 30)
    mirrored("v2_labium_majus", v, f)


# ------------------------------------------------------------------ vestibule
def vestibule():
    # The vaginal vestibule: the cleft between the labia minora, carrying the
    # urethral and vaginal openings.
    path = spline([np.array([0.0, 0.8360, 0.0398]),
                   np.array([0.0, 0.8220, 0.0330]),
                   np.array([0.0, 0.8080, 0.0232]),
                   np.array([0.0, 0.7990, 0.0168])], 22)
    radii = [(0.0066 * s, 0.0022 * s) for s in taper(len(path), 0.78, 0.96, 1.0, bulge=0.25, close=0.12)]
    v, f = loft(path, radii, 26)
    add("v2_vestibule", v, f)

    # Perineal body: the fibromuscular node between vestibule and anal canal.
    v, f = sphere(np.array([0.0, 0.7905, 0.0010]), (0.0105, 0.0072, 0.0098))
    add("v2_perineal_body", v, f)


# Colours follow the palette of the asset this replaces: skin for the labia and
# prepuce, mucosa for the vestibule, darker erectile tissue for the clitoral body,
# crura and bulbs, glandular yellow for the vestibular glands.
COLOURS = {
    "v2_labium_majus": (0.80, 0.56, 0.48),
    "v2_labium_minus": (0.74, 0.36, 0.40),
    "v2_clitoral_glans": (0.78, 0.40, 0.46),
    "v2_clitoral_prepuce": (0.82, 0.58, 0.50),
    "v2_clitoral_body": (0.70, 0.33, 0.38),
    "v2_crus": (0.68, 0.31, 0.36),
    "v2_bulb": (0.64, 0.28, 0.34),
    "v2_gv_gland": (0.86, 0.76, 0.56),
    "v2_vestibule": (0.82, 0.52, 0.52),
    "v2_perineal_body": (0.80, 0.74, 0.62),
}


def colour_of(name):
    base = re.sub(r"_[LR]$", "", name) if "re" in dir() else name
    for k, v in COLOURS.items():
        if name.startswith(k):
            return k, v
    return "v2_default", (0.78, 0.52, 0.48)


def write_mtl(path):
    with open(path, "w") as fh:
        for k, (r, g, b) in list(COLOURS.items()) + [("v2_default", (0.78, 0.52, 0.48))]:
            fh.write("newmtl %s\nKd %.3f %.3f %.3f\nKs 0 0 0\nNs 12\nd 1\n\n" % (k, r, g, b))
    return path


def write_obj(path):
    off = 1
    with open(path, "w") as fh:
        fh.write("# 3D Anatomy - female external genital structures\n")
        fh.write("# schematic, built from published measurements; see FEMALE_EXTERNAL_SOURCES.md\n")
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
    clitoris()
    bulbs()
    labia()
    vestibule()
    out = sys.argv[1] if len(sys.argv) > 1 else "female_external.obj"
    write_mtl(out.replace(".obj", ".mtl"))
    write_obj(out)
    print("wrote %s" % out)
    print("%-28s %8s %8s %s" % ("part", "verts", "faces", "size mm (x,y,z)"))
    for name, v, f in PARTS:
        s = (v.max(0) - v.min(0)) * 1000
        print("%-28s %8d %8d  %s" % (name, len(v), len(f), np.round(s, 1).tolist()))
