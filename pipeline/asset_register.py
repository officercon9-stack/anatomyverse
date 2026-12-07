#!/usr/bin/env python3
"""Build and validate the asset register.

The register is the answer to "what is in this app, where did it come from, and
are we allowed to sell it". It is generated, never typed: the asset list comes
from the compiled manifest, the file facts from the files themselves, and the
licence facts from pipeline/registry/sources.json, which records the evidence.

  python3 pipeline/asset_register.py build  [siteRoot]   write the register
  python3 pipeline/asset_register.py check  [siteRoot]   validate, exit 1 on a problem
  python3 pipeline/asset_register.py report [siteRoot]   write the markdown view

Rule that matters: an asset whose licence string does not map to a known source
is classified E (unclear - reject), never approved by default.
"""
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import glb  # noqa: E402

REG = os.path.join(HERE, "registry", "asset_register.json")
SRC = os.path.join(HERE, "registry", "sources.json")
MD = os.path.join(HERE, "registry", "ASSET_REGISTER.md")

CLASS_TEXT = {
    "A": "approved for commercial integration",
    "B": "commercial use permitted subject to conditions",
    "C": "permission required",
    "D": "non-commercial only - must not ship",
    "E": "licence unclear - reject for now",
}

# Which upstream project a manifest licence string belongs to. Order matters:
# the first pattern that matches wins, and a mixed file is held to the strictest
# of the licences it contains.
LICENCE_MAP = [
    (r"makehuman",                      "makehuman"),
    (r"\bCC0\b",                        "makehuman"),
    (r"hubmap|ccf 3d reference|visible human", "hubmap-ccf"),
    (r"z-anatomy",                      "z-anatomy"),
    (r"bodyparts3d",                    "bodyparts3d"),
    (r"^original work|3d anatomy|original generated geometry|\bMIT\b", "original"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def classify(lic, sources):
    """(source key, classification, why) for a manifest licence string."""
    if not lic:
        return "unresolved", "E", "no licence recorded in the manifest"
    hits = []
    for pat, key in LICENCE_MAP:
        if re.search(pat, lic, re.I):
            hits.append(key)
    if not hits:
        return "unresolved", "E", "licence string matches no known source: %r" % lic[:80]
    # a file holding more than one source takes the strictest classification
    order = "EDCBA"
    worst = min(hits, key=lambda k: order.index(sources["sources"][k]["classification"]))
    cls = sources["sources"][worst]["classification"]
    why = "mixed: " + ", ".join(sorted(set(hits))) if len(set(hits)) > 1 else ""
    return worst, cls, why


def manifest(root):
    out = subprocess.run(["node", os.path.join(HERE, "manifest_dump.js"), root],
                         capture_output=True, text=True)
    if out.returncode:
        raise SystemExit("manifest dump failed: " + out.stderr.strip())
    return json.loads(out.stdout)


def build(root):
    sources = json.load(open(SRC))
    mf = manifest(root)
    entries = []
    for a in mf["assets"]:
        url = a.get("url")
        rel = url[2:] if url and url.startswith("./") else url
        path = os.path.join(root, rel) if rel else None
        present = bool(path and os.path.exists(path))
        key, cls, why = classify(a.get("license"), sources)
        s = sources["sources"][key]
        e = {
            "asset_id": a.get("id"),
            "name": a.get("name"),
            "kind": a.get("kind"),
            "fidelity": a.get("fidelity"),
            "file": rel,
            "file_present": present,
            "licence_recorded": a.get("license"),
            "attribution_recorded": a.get("attribution"),
            "source_key": key,
            "source_project": s["project"],
            "source_release": s["release"],
            "download_page": s["download_page"],
            "licence": s["licence"],
            "licence_evidence": s["licence_evidence"],
            "commercial_use": s["commercial_use"],
            "share_alike": s["share_alike"],
            "attribution_required": s["attribution_required"],
            "attribution_text": s["attribution_text"],
            "modification_allowed": s["modification_allowed"],
            "redistribution_allowed": s["redistribution_allowed"],
            "classification": cls,
            "classification_text": CLASS_TEXT[cls],
            "classification_note": why,
            "download_status": "in repository" if present else ("no file (procedural)" if a.get("kind") == "procedural" else "missing"),
            "mapped_structures": len(a.get("objectMap") or {}),
        }
        if present:
            e["bytes"] = os.path.getsize(path)
            e["sha256"] = sha256(path)
            try:
                g = glb.summary(path)
                e["geometry"] = {k: g[k] for k in
                                 ("meshNodes", "meshes", "triangles", "vertices",
                                  "materials", "compressed", "quantized", "bounds")}
                e["embedded_copyright"] = g["copyright"]
                e["geometry_inspected"] = True
            except Exception as ex:                      # not a glb, or unreadable
                e["geometry"] = {"error": str(ex)}
                e["geometry_inspected"] = False
        else:
            e["geometry_inspected"] = False
        entries.append(e)
    reg = {
        "generated_from": mf["chunk"],
        "source_catalogue": os.path.relpath(SRC, root),
        "class_meanings": CLASS_TEXT,
        "rejected_sources": sources["rejected"],
        "assets": entries,
    }
    os.makedirs(os.path.dirname(REG), exist_ok=True)
    json.dump(reg, open(REG, "w"), indent=1)
    return reg


def check(root, reg=None):
    reg = reg or json.load(open(REG))
    known = json.load(open(SRC)).get("known_absent", {})
    bad, noted = [], []
    for e in reg["assets"]:
        a = e["asset_id"]
        if e["classification"] in ("D",):
            bad.append((a, "non-commercial material is shipped"))
        if e["classification"] == "A" and not e["licence_evidence"]:
            bad.append((a, "approved with no licence evidence"))
        if e["classification"] == "E" and e["file_present"] and a not in known:
            bad.append((a, "unclear licence but the file ships: " + (e["classification_note"] or "")))
        if e["attribution_required"] and not e["attribution_text"] and a not in known:
            bad.append((a, "attribution required but no text recorded"))
        if e["kind"] == "gltf" and not e["file_present"]:
            (noted if a in known else bad).append(
                (a, "no file at %s - %s" % (e["file"], known.get(a, "manifest points at a missing file"))))
        if e["file_present"] and not e.get("sha256"):
            bad.append((a, "no checksum"))
    for a, m in noted:
        print("NOTE    %s: %s" % (a, m))
    return bad


def report(root, reg=None):
    reg = reg or json.load(open(REG))
    L = ["# Asset register", "",
         "Generated by `pipeline/asset_register.py` from `%s`, the files in `models/`, and" % reg["generated_from"],
         "`pipeline/registry/sources.json`. Do not edit by hand.", "",
         "| class | meaning |", "|---|---|"]
    for k, v in reg["class_meanings"].items():
        L.append("| %s | %s |" % (k, v))
    L += ["", "## Assets", "",
          "| asset | file | source | licence | class | commercial | share-alike | triangles | sha256 |",
          "|---|---|---|---|---|---|---|---|---|"]
    for e in sorted(reg["assets"], key=lambda x: (x["classification"], x["asset_id"] or "")):
        g = e.get("geometry") or {}
        L.append("| `%s` | %s | %s | %s | %s | %s | %s | %s | `%s` |" % (
            e["asset_id"], e["file"] or "-", e["source_project"], e["licence"] or "-",
            e["classification"], "yes" if e["commercial_use"] else "no",
            "yes" if e["share_alike"] else "no",
            g.get("triangles", "-"), (e.get("sha256") or "")[:16]))
    L += ["", "## Rejected sources", "", "| what | why | class |", "|---|---|---|"]
    for r in reg["rejected_sources"]:
        L.append("| %s | %s | %s |" % (r["what"], r["why"], r["classification"]))
    open(MD, "w").write("\n".join(L) + "\n")
    return MD


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    root = sys.argv[2] if len(sys.argv) > 2 else "."
    if cmd == "build":
        r = build(root)
        print("wrote %s: %d assets" % (REG, len(r["assets"])))
        report(root, r)
        print("wrote %s" % MD)
        bad = check(root, r)
        for a, m in bad:
            print("PROBLEM %s: %s" % (a, m))
        print("%d problem(s)" % len(bad))
        sys.exit(1 if bad else 0)
    if cmd == "check":
        bad = check(root)
        for a, m in bad:
            print("PROBLEM %s: %s" % (a, m))
        print("%d problem(s)" % len(bad))
        sys.exit(1 if bad else 0)
    if cmd == "report":
        print(report(root))
        sys.exit(0)
    raise SystemExit(__doc__)
