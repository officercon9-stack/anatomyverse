#!/usr/bin/env python3
"""Register models/anatomyverse-vulva2.glb (asset entry + overlay line) and retire the
four superseded meshes of anatomyverse-vulva behind a switch.

Pure insertion plus one filter clause; no existing record or objectMap entry is changed.
Rollback: run with --off (removes the entry, the overlay line and the filter).

usage: python3 source/add_vulva2_asset.py <root> [--write|--off]
"""
import glob, json, re, sys

root = sys.argv[1]
WRITE = "--write" in sys.argv
OFF = "--off" in sys.argv
ASSET_ID = "anatomyverse-vulva2"

OBJMAP = {
    "v2_labium_majus_L": "labia-majora", "v2_labium_majus_R": "labia-majora",
    "v2_labium_minus_L": "labia-minora", "v2_labium_minus_R": "labia-minora",
    "v2_clitoral_glans": "clitoris", "v2_clitoral_prepuce": "clitoris",
    "v2_clitoral_body": "body-of-clitoris",
    "v2_crus_L": "crus-of-clitoris-left", "v2_crus_R": "crus-of-clitoris-right",
    "v2_bulb_L": "bulb-of-vestibule-left", "v2_bulb_R": "bulb-of-vestibule-right",
    "v2_gv_gland_L": "greater-vestibular-gland-left",
    "v2_gv_gland_R": "greater-vestibular-gland-right",
    "v2_vestibule": "vaginal-vestibule", "v2_perineal_body": "perineal-body",
}

ENTRY = {
    "id": ASSET_ID,
    "name": "Female external genital structures (schematic, built from published measurements)",
    "kind": "gltf",
    "url": "./models/anatomyverse-vulva2.glb",
    "fidelity": "schematic",
    "license": "Original generated geometry - 3D Anatomy (MIT)",
    "attribution": "3D Anatomy. Schematic model, not scan-derived. Surfaces are swept along anatomical paths and sized from published morphometry: clitoral body 25.5 x 9.0 mm, glans 6.4 x 5.1 mm, crura 52.4 mm, bulbs of the vestibule 52.0 mm (Longhurst et al. 2024, Clinical Anatomy, meta-analysis of 21 studies); labia minora 55 x 21 mm within the 20-100 x 7-50 mm range of Lloyd et al. 2005, BJOG. Placement uses landmarks measured from this app's own female pelvis. Pending expert review.",
    "description": "Labia majora and minora, clitoral glans, prepuce, body and crura, bulbs of the vestibule, greater vestibular glands, vaginal vestibule and perineal body.",
    "objectMap": OBJMAP,
}

# the structures this replaces in the older asset; its mons stays
RETIRED = ("labia-majora", "labia-minora", "clitoris")

VIEWER = glob.glob(root + "/assets/AnatomyViewer-*.js")[0]
MANIFEST = glob.glob(root + "/assets/assetManifest-*.js")[0]

FLAG = ("function _avLegacyVulva(){try{return localStorage.getItem(`av.legacyVulva`)===`1`}catch{return!1}}")
FILTER = (".filter(_v2=>!(e.id===`anatomyverse-vulva`&&/^(labia-majora|labia-minora|clitoris)$/.test(_v2.structureId??``)&&!_avLegacyVulva()))")


def ok(c, m):
    print(("PASS  " if c else "FAIL  ") + m)
    if not c:
        sys.exit(1)


man = open(MANIFEST, encoding="utf-8").read()
vw = open(VIEWER, encoding="utf-8").read()

ANCH_ENTRY = ',{"id": "zanatomy-pelvic-floor"'
if ANCH_ENTRY not in man:
    ANCH_ENTRY = ',{"id": "zanatomy-oral", "name"'
OV_ANCHOR = "{assetId:`zanatomy-pelvic-floor`,replacesParts:[]}"
OV_LINE = "{assetId:`%s`,replacesParts:[]}," % ASSET_ID

if OFF:
    man2 = man.replace("," + json.dumps(ENTRY, ensure_ascii=True), "").replace(OV_LINE, "")
    vw2 = vw.replace(FILTER, "").replace(FLAG, "")
    ok(man2 != man or vw2 != vw, "something to remove")
else:
    ok(man.count(ANCH_ENTRY) == 1, "asset-entry anchor occurs once")
    ok(man.count(OV_ANCHOR) == 1, "overlay anchor occurs once")
    ok(ASSET_ID not in man, "asset is not already registered")
    man2 = man.replace(ANCH_ENTRY, "," + json.dumps(ENTRY, ensure_ascii=True) + ANCH_ENTRY, 1)
    man2 = man2.replace(OV_ANCHOR, OV_LINE + OV_ANCHOR, 1)
    hook = "function jt({asset:e,onLoaded:t}){"
    ok(vw.count(hook) == 1, "viewer overlay hook occurs once")
    ok(FILTER not in vw, "filter not already present")
    vw2 = vw.replace(hook, FLAG + hook, 1)
    # attach the filter to the same chain the other retirements use
    m = re.search(r"\.filter\(_p=>![^;]{0,400}?\)\)", vw2)
    ok(bool(m), "found the existing part filter chain")
    vw2 = vw2[:m.end()] + FILTER + vw2[m.end():]

ok(len(man2) != len(man) or len(vw2) != len(vw), "files would change")
print("manifest %+d bytes, viewer %+d bytes" % (len(man2) - len(man), len(vw2) - len(vw)))
if WRITE or OFF:
    open(MANIFEST, "w", encoding="utf-8").write(man2)
    open(VIEWER, "w", encoding="utf-8").write(vw2)
    print("written")
else:
    print("dry run only; pass --write to apply")
