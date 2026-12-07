#!/usr/bin/env python3
"""Retire the old aggregate BodyParts3D levator ani/coccygeus meshes from the DEFAULT scene (reversible).

The old meshes are the nodes m_/t_pelvic-floor-muscles_{L,R} inside models/anatomyverse-limbs.glb, mapped by objectMap
to the records `pelvic-floor-muscles-left` and `pelvic-floor-muscles-right` (the left tendon t_pelvic-floor-muscles_L is
mapped to the parent id `pelvic-floor-muscles`, an existing quirk that is left as it is). Stage 4 added twelve individual Z-Anatomy
structures for the same region, so drawing both duplicates and overlaps them.

What this script changes (and nothing else): ONE display filter in the overlay renderer `jt` of the AnatomyViewer chunk,
plus one tiny helper function:
  * the three structure ids above (-left, -right and the parent id) are not drawn when they come from asset `anatomyverse-limbs`;
  * unless the hidden legacy switch is on: localStorage key  av.legacyPelvicFloor = "1"  (developer/QA fallback).
NOT touched: models/anatomyverse-limbs.glb (and models/lite/), the objectMap, the records, every id, lessons, quizzes.

  python3 source/retire_legacy_levator_ani.py <root> status
  python3 source/retire_legacy_levator_ani.py <root> on      # retire the old mesh (default scene)
  python3 source/retire_legacy_levator_ani.py <root> off     # exact inverse; the old mesh is drawn again
then cache-bust:  python3 source/bump.py <root> <suffix> <AnatomyViewer chunk>   and raise sw.js const V.
"""
import glob, os, subprocess, sys, tempfile

root, cmd = sys.argv[1], sys.argv[2]
chunks = glob.glob(os.path.join(root, "assets", "AnatomyViewer-*.js"))
assert len(chunks) == 1, chunks
path = chunks[0]
src = open(path, encoding="utf-8").read()

HELPER = "function _avLegacyPF(){try{return localStorage.getItem(`av.legacyPelvicFloor`)===`1`}catch{return!1}}\n"
FILTER = ".filter(_p=>!(e.id===`anatomyverse-limbs`&&/^pelvic-floor-muscles(-left|-right)?$/.test(_p.structureId??``)&&!_avLegacyPF()))"
HELPER_ANCHOR = "function jt({asset:e,onLoaded:t}){"
FILTER_ANCHOR = ".filter(_p=>!(e.id===`anatomyverse-scrotum`&&_p.structureId===`scrotum`))"


def syntax_ok(text):
    tmp = tempfile.mktemp(suffix=".mjs")
    open(tmp, "w", encoding="utf-8").write(text)
    ok = subprocess.run(["node", "--check", tmp], capture_output=True).returncode == 0
    os.unlink(tmp)
    return ok


on = FILTER in src
print("%s: legacy levator ani %s" % (os.path.basename(path), "RETIRED (hidden by default)" if on else "DRAWN (original behaviour)"))
if cmd == "status":
    sys.exit(0)
if cmd == "on":
    assert not on and HELPER not in src, "already on"
    assert src.count(HELPER_ANCHOR) == 1 and src.count(FILTER_ANCHOR) == 1, "anchors not unique"
    out = src.replace(HELPER_ANCHOR, HELPER + HELPER_ANCHOR).replace(FILTER_ANCHOR, FILTER_ANCHOR + FILTER)
elif cmd == "off":
    assert on, "already off"
    out = src.replace(FILTER, "").replace(HELPER, "")
else:
    sys.exit("usage: <root> status|on|off")
assert syntax_ok(out), "syntax check failed"
if cmd == "off":
    assert FILTER not in out and HELPER not in out
open(path, "w", encoding="utf-8").write(out)
print("now:", "RETIRED" if cmd == "on" else "DRAWN", "| %+d bytes | syntax OK" % (len(out) - len(src)))
