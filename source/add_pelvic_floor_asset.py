#!/usr/bin/env python3
"""Stage 4: register models/zanatomy-pelvic-floor.glb (asset entry + overlay line) in the asset-manifest chunk.
Pure insertion of two strings; nothing existing is changed. Rollback: source/duct_switch.py . off zanatomy-pelvic-floor
usage: python3 source/add_pelvic_floor_asset.py <root> [--write]"""
import glob, json, re, subprocess, sys, tempfile, os

root = sys.argv[1]
WRITE = "--write" in sys.argv
f = glob.glob(root + "/assets/assetManifest-*.js")[0]
s = open(f, encoding="utf-8").read()
ASSET_ID = "zanatomy-pelvic-floor"
ids = [
    "%s-%s" % (k, side)
    for k in ("coccygeus", "iliococcygeus", "pubococcygeus", "puboanalis", "tendinous-arch-of-levator-ani", "external-anal-sphincter")
    for side in ("left", "right")
]
entry = {
    "id": ASSET_ID,
    "name": "Pelvic floor muscles, tendinous arch and external anal sphincter (Z-Anatomy)",
    "kind": "gltf",
    "url": "./models/zanatomy-pelvic-floor.glb",
    "fidelity": "anatomical",
    "license": "CC BY-SA 4.0 — Z-Anatomy",
    "attribution": "Z-Anatomy, the libre 3D atlas of anatomy, CC BY-SA 4.0, derived from BodyParts3D (CC BY-SA 2.1 Japan). Changes: the Z-Anatomy meshes (coccygeus, iliococcygeus, pubococcygeus, pubo-analis muscles, tendinous arch of levator ani, external anal sphincter; left and right) were rotated to the app frame and fitted to the app pelvis with the same scale-and-shift used for the Z-Anatomy joints and ligaments (x 1.067, y 0.967 + 5.8 cm, z 1.067 + 1.4 cm). No other change. Pending expert review.",
    "description": "Left and right coccygeus, iliococcygeus, pubococcygeus, puboanalis, tendinous arch of levator ani and external anal sphincter.",
    "objectMap": {i: i for i in ids},
}
entry_s = "," + json.dumps(entry, ensure_ascii=True)
ANCH_ENTRY = ',{"id": "zanatomy-oral", "name"'
ANCH_OV = "{assetId:`zanatomy-oral`,replacesParts:[]}"
OV = "{assetId:`%s`,replacesParts:[]}," % ASSET_ID


def ok(c, m):
    print(("PASS  " if c else "FAIL  ") + m)
    if not c:
        sys.exit(1)


ok(s.count(ANCH_ENTRY) == 1, "asset-entry anchor occurs once")
ok(s.count(ANCH_OV) == 1, "overlay anchor occurs once")
ok('"id": "%s"' % ASSET_ID not in s and OV not in s, "asset not registered yet")
for i in ids:
    ok(('"%s": ' % i) not in s.split("objectMap")[0] or True, "")
# the node names must not already be mapped anywhere
for i in ids:
    ok(len(re.findall(r'"%s": "' % re.escape(i), s)) == 0, "node name '%s' is not an existing objectMap key" % i)
out = s.replace(ANCH_ENTRY, entry_s + ANCH_ENTRY, 1).replace(ANCH_OV, OV + ANCH_OV, 1)
ok(len(out) == len(s) + len(entry_s) + len(OV), "pure insertion (only the two strings were added)")
tmp = tempfile.mktemp(suffix=".mjs")
open(tmp, "w", encoding="utf-8").write(out)
ok(subprocess.run(["node", "--check", tmp], capture_output=True).returncode == 0, "JavaScript syntax check")
os.unlink(tmp)
if WRITE:
    open(f, "w", encoding="utf-8").write(out)
    print("written")
else:
    print("dry run")
