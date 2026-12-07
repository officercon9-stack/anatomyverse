#!/usr/bin/env python3
"""Stage 5: re-parent the ten sided Stage 4 pelvic-floor DRAFT records under the existing side records.

  pubococcygeus / iliococcygeus / coccygeus / puboanalis / tendinous-arch-of-levator-ani  (-left, -right)
      parentId  pelvic-floor-muscles  ->  pelvic-floor-muscles-left | pelvic-floor-muscles-right

Why: once the old aggregate mesh is retired from the default scene, the legacy ids `pelvic-floor-muscles-left/right` have no
mesh of their own. As parents of the new records they expand to the new meshes (select, focus, isolate), and the parent id
`pelvic-floor-muscles` still reaches them through the existing parent chain. Only the `parentId` value of these ten Stage 4
records changes. Existing (pre-Stage-4) records are not touched. `external-anal-sphincter-*` has no parent and is unchanged.

  python3 source/reparent_pelvic_floor_records.py <root> forward [--write]     (default: dry run)
  python3 source/reparent_pelvic_floor_records.py <root> back    [--write]     (exact inverse)
"""
import glob, os, re, subprocess, sys, tempfile
root, mode = sys.argv[1], sys.argv[2]
WRITE = "--write" in sys.argv
PARTS = ["pubococcygeus", "iliococcygeus", "coccygeus", "puboanalis", "tendinous-arch-of-levator-ani"]
chunk = glob.glob(os.path.join(root, "assets", "assetManifest-*.js"))[0]
src = open(chunk, encoding="utf-8").read()


def match_end(s, j):
    depth, i, q = 0, j, None
    while i < len(s):
        c = s[i]
        if q:
            if c == "\\":
                i += 1
            elif c == q:
                q = None
        elif c in "`'\"":
            q = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1


out = src
n = 0
for p in PARTS:
    for side in ("left", "right"):
        rid = "%s-%s" % (p, side)
        a, b = "parentId:`pelvic-floor-muscles`", "parentId:`pelvic-floor-muscles-%s`" % side
        if mode == "back":
            a, b = b, a
        st = out.index("{id:`%s`," % rid)
        en = match_end(out, st)
        rec = out[st:en]
        assert rec.count(a) == 1, (rid, a)
        out = out[:st] + rec.replace(a, b) + out[en:]
        n += 1
for side in ("left", "right"):
    assert out.count("{id:`pelvic-floor-muscles-%s`," % side) == 1
tmp = tempfile.mktemp(suffix=".mjs"); open(tmp, "w", encoding="utf-8").write(out)
assert subprocess.run(["node", "--check", tmp], capture_output=True).returncode == 0, "syntax"
os.unlink(tmp)
print("%s: %d records re-parented (%s); only parentId changed: %d bytes delta; syntax OK" % (mode, n, os.path.basename(chunk), len(out) - len(src)))
if WRITE:
    open(chunk, "w", encoding="utf-8").write(out); print("written")
else:
    print("dry run only")
