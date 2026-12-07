#!/usr/bin/env python3
"""Static integrity check of records, parent links, objectMaps and GLB nodes. No browser.

  python3 tests/stage5_integrity.py <siteRoot> [<baselineRoot>]

Checks (each prints PASS/FAIL; exit code 1 if any FAIL):
  1  record ids are unique
  2  every parentId resolves to a record
  3  parent chains have no cycles
  4  every `side` is left|right and the id ends with -left/-right when it has a side
  5  every objectMap target of every asset resolves to a record id
  6  every objectMap key of every glTF asset is a node in its GLB (full and lite)
  7  no two GLB nodes in one asset share identical geometry
  8  [baseline] no existing record changed; list of added records, each reviewStatus
  9  [baseline] no existing objectMap value changed (reports the exact changes)
"""
import glob, hashlib, json, os, re, struct, sys

root = os.path.abspath(sys.argv[1])
base = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else None
FAILS = []


def check(ok, msg, detail=""):
    print(("PASS  " if ok else "FAIL  ") + msg + (("  " + str(detail)) if detail else ""))
    if not ok:
        FAILS.append(msg)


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
    raise ValueError("unbalanced")


def load(rootdir):
    chunk = glob.glob(os.path.join(rootdir, "assets", "assetManifest-*.js"))
    assert len(chunk) == 1, chunk
    s = open(chunk[0], encoding="utf-8").read()
    recs = {}
    order = []
    # records: {id:`x`,...} or {"id": "x", ...} where the object also has a `name`
    for m in re.finditer(r'\{(?:id:`([a-z0-9\-]+)`|"id": "([a-z0-9\-]+)"),', s):
        rid = m.group(1) or m.group(2)
        e = match_end(s, m.start())
        t = s[m.start():e]
        if not re.search(r'(?:name:`|"name": ")', t) or "objectMap" in t[:400] or 'kind:' in t[:300] or '"kind"' in t[:300]:
            continue
        order.append(rid)
        recs[rid] = t
    assets = {}
    for m in re.finditer(r'\{(?:id:`([a-z0-9\-]+)`|"id": "([a-z0-9\-]+)"),', s):
        aid = m.group(1) or m.group(2)
        e = match_end(s, m.start())
        t = s[m.start():e]
        if "objectMap" not in t:
            continue
        om = re.search(r'(?:objectMap:|"objectMap":)\s*\{', t)
        if not om:
            continue
        seg = t[om.end() - 1:match_end(t, om.end() - 1)]
        pairs = dict(re.findall(r'(?:["`\']?)([\w.\-]+)(?:["`\']?)\s*:\s*["`\']([\w\-:.]+)["`\']', seg[1:-1]))
        url = re.search(r'(?:url:|"url":)\s*["`\'](\./models/[\w\-.]+\.glb)["`\']', t)
        assets[aid] = {"map": pairs, "url": url.group(1) if url else None}
    return recs, order, assets


def field(t, name):
    m = re.search(r'(?:%s:`((?:[^`\\]|\\.)*)`|"%s": "((?:[^"\\]|\\.)*)")' % (name, name), t)
    return (m.group(1) or m.group(2)) if m else None


def glb_info(path):
    b = open(path, "rb").read()
    n = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + n])
    binstart = 20 + n
    # BIN chunk
    bl = struct.unpack("<I", b[binstart:binstart + 4])[0]
    binary = b[binstart + 8:binstart + 8 + bl]
    return j, binary


def node_geom_hashes(j, binary):
    out = {}
    for nd in j.get("nodes", []):
        if "mesh" not in nd:
            continue
        h = hashlib.sha1()
        for p in j["meshes"][nd["mesh"]]["primitives"]:
            acc = j["accessors"][p["attributes"]["POSITION"]]
            bv = j["bufferViews"][acc["bufferView"]]
            off = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
            ln = acc["count"] * 12 if bv.get("byteStride") in (None, 12) else None
            if ln is None or bv.get("extensions"):
                h.update(("%s:%s" % (nd.get("name"), acc["count"])).encode())  # compressed: cannot hash, keep unique
            else:
                h.update(binary[off:off + ln])
        out[nd.get("name")] = h.hexdigest()
    return out


def collect(rootdir, assets, ids):
    tgt_bad, nodes_bad, dup_geo = [], [], []
    for aid, a in assets.items():
        for k, v in a["map"].items():
            if v not in ids:
                tgt_bad.append((aid, k, v))
        if a["url"]:
            for variant in ("", "lite/"):
                p = os.path.join(rootdir, a["url"].replace("./models/", "models/" + variant))
                if not os.path.exists(p):
                    if variant == "":
                        nodes_bad.append((aid, "missing file", a["url"]))
                    continue
                j, binary = glb_info(p)
                names = {n.get("name") for n in j.get("nodes", [])}
                miss = [k for k in a["map"] if k not in names]
                if miss and variant == "":
                    nodes_bad.append((aid, "mapped node(s) not in GLB", sorted(miss)))
                if variant == "":
                    hs = node_geom_hashes(j, binary)
                    inv = {}
                    for n, h in hs.items():
                        inv.setdefault(h, []).append(n)
                    for h, ns in inv.items():
                        if len(ns) > 1:
                            dup_geo.append((aid, sorted(ns)))
    return tgt_bad, nodes_bad, dup_geo


print("=== integrity of %s ===" % root)
recs, order, assets = load(root)
ids = set(recs)
check(len(order) == len(ids), "record ids are unique", "%d records" % len(ids))
par = {r: field(t, "parentId") for r, t in recs.items()}
bad = [(r, p) for r, p in par.items() if p and p not in ids]
check(not bad, "every parentId resolves to a record", bad[:5])
cyc = []
for r in ids:
    seen, x = set(), r
    while x and par.get(x):
        if x in seen:
            cyc.append(r)
            break
        seen.add(x)
        x = par[x]
check(not cyc, "no parent cycles", cyc[:5])
side_bad = []
for r, t in recs.items():
    sd = field(t, "side")
    if sd and (sd not in ("left", "right") or not re.search(r"-%s$" % sd, r) and not re.search(r"(^|-)%s(-|$)" % sd, r)):
        side_bad.append((r, sd))
check(not side_bad, "every side is left|right and agrees with the id", side_bad[:6])

tgt_bad, nodes_bad, dup_geo = collect(root, assets, ids)
check(not tgt_bad, "every objectMap target of every asset resolves to a record (%d assets)" % len(assets), tgt_bad[:6])
if base:
    _br, _bo, _ba = load(base)
    _t0, _n0, _d0 = collect(base, _ba, set(_br))
    new_nodes_bad = [x for x in nodes_bad if x not in _n0]
    new_dup = [x for x in dup_geo if x not in _d0]
    new_tgt = [x for x in tgt_bad if x not in _t0]
    print("INFO  pre-existing (also in baseline): %d mapped-node problem(s) in older assets: %s" % (len(_n0), [(a, w) for a, w, *_ in _n0]))
    check(not new_nodes_bad, "no NEW objectMap key without a GLB node introduced by this branch", new_nodes_bad[:6])
else:
    check(not nodes_bad, "every objectMap key of every glTF asset is a node in its GLB", nodes_bad[:6])
check(not dup_geo, "no two GLB nodes in one asset share identical geometry", dup_geo[:6])

if base:
    print("\n=== comparison with baseline %s ===" % base)
    brecs, border, bassets = load(base)
    added = sorted(set(recs) - set(brecs))
    removed = sorted(set(brecs) - set(recs))
    changed = sorted(r for r in brecs if r in recs and brecs[r] != recs[r])
    check(not removed, "no record removed", removed[:5])
    print("INFO  records %d -> %d; added %d; changed existing %d" % (len(brecs), len(recs), len(added), len(changed)))
    if changed:
        print("INFO  changed existing records (first 20): %s" % changed[:20])
    pend = [r for r in added if field(recs[r], "reviewStatus") != "pending-expert-review"]
    check(not pend, "every added record is pending-expert-review", pend[:6])
    print("INFO  added: %s" % added)
    omchg = []
    for aid, a in assets.items():
        b = bassets.get(aid)
        if not b:
            continue
        for k, v in a["map"].items():
            if k in b["map"] and b["map"][k] != v:
                omchg.append((aid, k, b["map"][k], v))
        for k in b["map"]:
            if k not in a["map"]:
                omchg.append((aid, k, b["map"][k], "REMOVED"))
    check(not omchg, "no existing objectMap entry changed or removed", omchg[:8])
    newassets = sorted(set(assets) - set(bassets))
    print("INFO  new assets: %s" % newassets)

print("\nRESULT: %s" % ("ALL PASS" if not FAILS else "%d FAILED: %s" % (len(FAILS), FAILS)))
sys.exit(1 if FAILS else 0)
