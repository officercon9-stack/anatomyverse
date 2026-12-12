#!/usr/bin/env python3
"""Register models/anatomyverse-penis2-r2.glb (asset entry + overlay line) and retire the
procedural `penis` primitive behind a switch, same spirit as add_vulva2_asset.py.

This does not touch corpora-cavernosa, corpus-spongiosum or glans-penis: those
ids are already mapped (via the zanatomy-organs2 overlay) to an erect Z-Anatomy
model, used when a person drills into that internal anatomy specifically. This
asset only replaces the external, resting-state `penis` silhouette, and adds
four new ids for the root structures (crura, bulb, bulbourethral glands) that
had no 3D representation before.

Also registers `replacesParts:['penis']` the normal way, in case the existing
generic mechanism is what is meant to retire it; the explicit filter below is
the one actually verified to hide the old primitive, so retirement does not
depend on that mechanism working.

Pure insertion plus one filter clause; no existing record or objectMap entry is
changed. Rollback: run with --off (removes the entry, the overlay line and the filter).

usage: python3 source/add_penis2_asset.py <root> [--write|--off]
"""
import glob, json, sys

root = sys.argv[1]
WRITE = "--write" in sys.argv
OFF = "--off" in sys.argv
ASSET_ID = "anatomyverse-penis2"

OBJMAP = {
    "m2_corpora_cavernosa": "penis", "m2_corpus_spongiosum": "penis", "m2_glans": "penis",
    "m2_crus_L": "crus-of-penis-left", "m2_crus_R": "crus-of-penis-right",
    "m2_bulb": "bulb-of-penis",
    "m2_bulbourethral_gland_L": "bulbourethral-gland-left",
    "m2_bulbourethral_gland_R": "bulbourethral-gland-right",
}

ENTRY = {
    "id": ASSET_ID,
    "name": "Male external genital structures (schematic, built from published measurements)",
    "kind": "gltf",
    "url": "./models/anatomyverse-penis2-r3.glb",
    "fidelity": "schematic",
    "license": "Original generated geometry - 3D Anatomy (MIT)",
    "attribution": "3D Anatomy. Schematic model, not scan-derived. Surfaces are swept along anatomical paths and sized from published morphometry: flaccid pendulous length 91.6 mm, flaccid circumference 93.1 mm (Veale et al. 2015, BJU International, meta-analysis up to 15,521 men); glans 22.0 mm long, 30.0 mm diameter at the corona (Schneider et al. 2001, Urology, 143 adult men). The crura and bulb are proportioned from the standard description of the root as roughly a third to a half of the organ, not from a dedicated morphometric study. Placement uses landmarks measured from this app's own male model. Pending expert review.",
    "description": "Corpora cavernosa, corpus spongiosum and glans forming the external shaft and tip (replacing the old placeholder), plus the crura, the bulb of the penis and the bulbourethral glands, none of which existed before.",
    "objectMap": OBJMAP,
    "replacesParts": ["penis"],
}

VIEWER = glob.glob(root + "/assets/AnatomyViewer-*.js")[0]
MANIFEST = glob.glob(root + "/assets/assetManifest-*.js")[0]

FLAG = "function _avLegacyPenis(){try{return localStorage.getItem(`av.legacyPenis`)===`1`}catch{return!1}}"
TARGET = "r.filter(e=>!l.has(e.spec.name)&&(!e.spec.sex||e.spec.sex===_sx)&&_lmOk(e.spec))"
PATCHED = "r.filter(e=>!l.has(e.spec.name)&&!(e.spec.name===`penis`&&!_avLegacyPenis())&&(!e.spec.sex||e.spec.sex===_sx)&&_lmOk(e.spec))"

ANCH_ENTRY = ',{"id": "anatomyverse-vulva2"'
OV_ANCHOR = "{assetId:`anatomyverse-vulva2`,replacesParts:[]}"
OV_LINE = "{assetId:`%s`,replacesParts:[]}," % ASSET_ID


def ok(c, m):
    print(("PASS  " if c else "FAIL  ") + m)
    if not c:
        sys.exit(1)


man = open(MANIFEST, encoding="utf-8").read()
vw = open(VIEWER, encoding="utf-8").read()

if OFF:
    man2 = man.replace("," + json.dumps(ENTRY, ensure_ascii=True), "").replace(OV_LINE, "")
    vw2 = vw.replace(PATCHED, TARGET).replace(FLAG, "")
    ok(man2 != man or vw2 != vw, "something to remove")
else:
    ok(man.count(ANCH_ENTRY) == 1, "asset-entry anchor occurs once")
    ok(man.count(OV_ANCHOR) == 1, "overlay anchor occurs once")
    ok(ASSET_ID not in man, "asset is not already registered")
    man2 = man.replace(ANCH_ENTRY, "," + json.dumps(ENTRY, ensure_ascii=True) + ANCH_ENTRY, 1)
    man2 = man2.replace(OV_ANCHOR, OV_LINE + OV_ANCHOR, 1)
    hook = "function jt({asset:e,onLoaded:t}){"
    ok(vw.count(hook) == 1, "viewer overlay hook occurs once")
    ok(vw.count(TARGET) == 1, "procedural-filter target occurs exactly once")
    ok(PATCHED not in vw, "patched filter not already present")
    vw2 = vw.replace(hook, FLAG + hook, 1)
    vw2 = vw2.replace(TARGET, PATCHED, 1)

ok(len(man2) != len(man) or len(vw2) != len(vw), "files would change")
print("manifest %+d bytes, viewer %+d bytes" % (len(man2) - len(man), len(vw2) - len(vw)))
if WRITE or OFF:
    open(MANIFEST, "w", encoding="utf-8").write(man2)
    open(VIEWER, "w", encoding="utf-8").write(vw2)
    print("written")
else:
    print("dry run only; pass --write to apply")
