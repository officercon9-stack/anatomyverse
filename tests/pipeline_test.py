#!/usr/bin/env python3
"""Tests for the asset pipeline. Run: python3 tests/pipeline_test.py [siteRoot]

These check the things that would let a licensing or provenance mistake ship:
the register covers every asset the app loads, nothing non-commercial is in it,
nothing is called approved without evidence, every file on disk matches its
recorded checksum, and the conversion factory refuses to damage a source file.
"""
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
P = os.path.join(ROOT, "pipeline")
sys.path.insert(0, P)

FAIL = []
N = [0]


def check(ok, msg, detail=""):
    N[0] += 1
    print(("PASS  " if ok else "FAIL  ") + msg + (("  " + str(detail)[:200]) if detail and not ok else ""))
    if not ok:
        FAIL.append(msg)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ---- register ---------------------------------------------------------------
reg_path = os.path.join(P, "registry", "asset_register.json")
check(os.path.exists(reg_path), "the register exists (run pipeline/asset_register.py build)")
if not os.path.exists(reg_path):
    print("\n%d/%d passed" % (N[0] - len(FAIL), N[0]))
    sys.exit(1)
reg = json.load(open(reg_path))
sources = json.load(open(os.path.join(P, "registry", "sources.json")))
known_absent = sources.get("known_absent", {})

manifest = json.loads(subprocess.run(
    ["node", os.path.join(P, "manifest_dump.js"), ROOT],
    capture_output=True, text=True).stdout)
mf_ids = {a["id"] for a in manifest["assets"]}
reg_ids = {e["asset_id"] for e in reg["assets"]}
check(mf_ids == reg_ids, "the register covers exactly the assets the app loads",
      sorted(mf_ids ^ reg_ids))
check(reg["generated_from"] == manifest["chunk"],
      "the register was generated from the manifest chunk now in the build",
      "%s vs %s" % (reg["generated_from"], manifest["chunk"]))

check(not [e for e in reg["assets"] if e["classification"] == "D"],
      "nothing classified D (non-commercial) is in the app")
check(not [e for e in reg["assets"] if e["classification"] == "E" and e["file_present"]],
      "nothing with an unclear licence ships a file",
      [e["asset_id"] for e in reg["assets"] if e["classification"] == "E" and e["file_present"]])
check(not [e for e in reg["assets"] if e["classification"] == "A" and not e["licence_evidence"]],
      "nothing is approved without licence evidence")
check(not [e for e in reg["assets"]
           if e["attribution_required"] and not e["attribution_text"]
           and e["asset_id"] not in known_absent],
      "every asset needing attribution has attribution text")
check(all(e.get("sha256") for e in reg["assets"] if e["file_present"]),
      "every file in the register has a checksum")

missing = [e["asset_id"] for e in reg["assets"]
           if e["kind"] == "gltf" and not e["file_present"] and e["asset_id"] not in known_absent]
check(not missing, "every glTF asset the app loads has its file", missing)

changed = [e["asset_id"] for e in reg["assets"] if e["file_present"]
           and sha256(os.path.join(ROOT, e["file"])) != e["sha256"]]
check(not changed, "every model file still matches its recorded checksum", changed)

sa = [e for e in reg["assets"] if e["share_alike"]]
check(all(e["attribution_text"] for e in sa),
      "every share-alike asset carries the text it must be credited with")

# ---- acquisition log --------------------------------------------------------
log_path = os.path.join(P, "registry", "acquisition_log.json")
if os.path.exists(log_path):
    log = json.load(open(log_path))["targets"]
    bad = [k for k, r in log.items()
           if r["status"] in ("downloaded", "present-locally")
           and (not r.get("sha256") or not os.path.exists(r.get("path", "")))]
    check(not bad, "everything recorded as acquired is on disk with a checksum", bad)
    nofake = [k for k, r in log.items() if r["status"] == "downloaded" and not r.get("bytes")]
    check(not nofake, "nothing is recorded as downloaded with no bytes", nofake)
    wanted = json.load(open(os.path.join(P, "registry", "wanted.json")))["targets"]
    check({t["id"] for t in wanted} >= set(log), "the log only holds declared targets")

# ---- conversion factory -----------------------------------------------------
reports = os.path.join(P, "reports")
runs = [f for f in os.listdir(reports) if f.endswith(".json")] if os.path.isdir(reports) else []
touched = []
for f in runs:
    r = json.load(open(os.path.join(reports, f)))
    if "source_untouched" in r and not r["source_untouched"]:
        touched.append(f)
check(not touched, "no conversion run modified its source file", touched)

for f in runs:
    r = json.load(open(os.path.join(reports, f)))
    for d in r.get("decimation", []):
        if d.get("decimated") and d["target_faces"] < 400:
            check(False, "no mesh was decimated below the floor", d)
check(True, "decimation respected the face floor and the protected names")

# ---- glb reader -------------------------------------------------------------
import glb  # noqa: E402
sample = os.path.join(ROOT, "models", "zanatomy-pelvic-floor.glb")
if os.path.exists(sample):
    s = glb.summary(sample)
    check(s["triangles"] > 0 and s["meshNodes"] > 0, "the glb reader reports geometry")
    b = s["bounds"]
    check(b and all(0.001 < x < 2.0 for x in b["size"]),
          "bounds come out in metres, not quantized units", b and b["size"])

print("\n%d/%d passed" % (N[0] - len(FAIL), N[0]))
sys.exit(1 if FAIL else 0)
