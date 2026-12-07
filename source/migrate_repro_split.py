#!/usr/bin/env python3
"""Backward-compatible split of the aggregate `ovary` and `uterine-tube` records into right/left records.

What it changes (and nothing else):
  1. INSERTS four DRAFT records (ovary-right, ovary-left, uterine-tube-right, uterine-tube-left; parentId =
     the existing aggregate record; reviewStatus pending-expert-review) directly after the `ovary` record.
  2. REPOINTS eight existing objectMap values of asset `hubmap-female-repro`
        hm_ovary_{l,r}                            ovary        -> ovary-{left,right}
        hm_tube_{infundibulum,ampulla,isthmus}_{l,r}  uterine-tube -> uterine-tube-{left,right}
The existing records `ovary`, `uterine-tube`, `uterus`, `cervix`, `fimbriae-of-uterine-tube` are not touched, no
mesh file is touched, every other objectMap entry is untouched. Old ids keep working because the viewer already
resolves a parent id to its children (selection, isolation, search, breadcrumbs) -- the ids stay valid records.

  python3 source/migrate_repro_split.py <root>                    # DRY RUN (default): prints diff + checks, writes nothing
  python3 source/migrate_repro_split.py <root> --write            # apply  (then cache-bust with source/bump.py)
  python3 source/migrate_repro_split.py <root> --rollback         # dry run of the exact inverse
  python3 source/migrate_repro_split.py <root> --rollback --write # restore
"""
import glob, hashlib, json, os, re, struct, subprocess, sys, tempfile

ROOT = sys.argv[1]
WRITE = "--write" in sys.argv
ROLLBACK = "--rollback" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(open(os.path.join(HERE, "repro_split_records.json"), encoding="utf-8"))
RECS = SPEC["records"]
OMC = SPEC["objectMapChanges"]
ASSET_ID = "hubmap-female-repro"
ANCHOR = "{id:`ovary`,"
chunks = glob.glob(os.path.join(ROOT, "assets", "assetManifest-*.js"))
assert len(chunks) == 1, chunks
chunk = chunks[0]
src = open(chunk, encoding="utf-8").read()
SRC_SHA = hashlib.sha256(src.encode()).hexdigest()


def lit(v):
    if isinstance(v, str):
        return "`" + v.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${") + "`"
    if isinstance(v, list):
        return "[" + ",".join(lit(x) for x in v) + "]"
    raise TypeError(type(v))


def rec_js(r):
    parts = ["id:" + lit(r["id"])]
    for k, v in r.items():
        if k in ("id", "sources", "reviewStatus"):
            continue
        parts.append("%s:%s" % (k, lit(v)))
    parts.append("sources:[...y(v.reproductive)]")  # identical expression to the parent records
    parts.append("reviewStatus:" + lit(r["reviewStatus"]))
    return "{" + ",".join(parts) + "}"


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


def check(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok:
        sys.exit("refusing to continue: " + msg)


def asset_map(s):
    st = s.index('{"id": "%s"' % ASSET_ID)
    return json.loads(s[st:match_end(s, st)])["objectMap"]


def glb_nodes(path):
    b = open(path, "rb").read()
    n = struct.unpack("<I", b[12:16])[0]
    return {x.get("name") for x in json.loads(b[20:20 + n])["nodes"]}


def apply_forward(s):
    start = s.index(ANCHOR)
    end = match_end(s, start)
    assert s[end] == ","
    out = s[:end] + "".join("," + rec_js(r) for r in RECS) + s[end:]
    for k, (old, new) in OMC.items():
        a, b = '"%s": "%s"' % (k, old), '"%s": "%s"' % (k, new)
        assert out.count(a) == 1, a
        out = out.replace(a, b)
    return out


def apply_backward(s):
    out = s
    for k, (old, new) in OMC.items():
        a, b = '"%s": "%s"' % (k, new), '"%s": "%s"' % (k, old)
        assert out.count(a) == 1, a
        out = out.replace(a, b)
    for r in RECS:
        js = "," + rec_js(r)
        assert out.count(js) == 1, r["id"]
        out = out.replace(js, "")
    return out


def js_syntax_ok(text):
    tmp = tempfile.mktemp(suffix=".mjs")
    open(tmp, "w", encoding="utf-8").write(text)
    ok = subprocess.run(["node", "--check", tmp], capture_output=True).returncode == 0
    os.unlink(tmp)
    return ok


def rec_text(s, rid):
    st = s.index("{id:`%s`," % rid)
    return s[st:match_end(s, st)]


if ROLLBACK:
    print("=== ROLLBACK (exact inverse) ===")
    out = apply_backward(src)
    check(js_syntax_ok(out), "JavaScript syntax of the restored chunk")
    for r in RECS:
        check(("id:`%s`" % r["id"]) not in out, "record %s removed" % r["id"])
    m = asset_map(out)
    for k, (old, new) in OMC.items():
        check(m[k] == old, "objectMap %s restored to %s" % (k, old))
    print("restored sha256 %s" % hashlib.sha256(out.encode()).hexdigest()[:16])
    if WRITE:
        open(chunk, "w", encoding="utf-8").write(out)
        print("written. Re-run source/bump.py to cache-bust")
    else:
        print("dry run only (no file changed)")
    sys.exit(0)

print("=== DRY RUN" + (" + WRITE" if WRITE else "") + ": split ovary and uterine-tube into right/left ===")
print("chunk %s  sha256 %s" % (os.path.basename(chunk), SRC_SHA[:16]))

# ---- CHECKS on the current tree
check(src.count(ANCHOR) == 1, "anchor record `ovary` occurs exactly once")
for pid in ("ovary", "uterine-tube", "uterus", "cervix", "fimbriae-of-uterine-tube"):
    check(src.count("{id:`%s`," % pid) == 1, "existing record `%s` present exactly once" % pid)
for r in RECS:
    check(not re.search(r"(?<![\w\-])%s(?![\w\-])" % re.escape(r["id"]), src), "new id '%s' is not used anywhere in the manifest chunk" % r["id"])
    check(src.count("{id:`%s`," % r["parentId"]) == 1, "parent '%s' of %s exists" % (r["parentId"], r["id"]))
    check(r["reviewStatus"] == "pending-expert-review", "%s is pending-expert-review" % r["id"])
for f in glob.glob(os.path.join(ROOT, "assets", "*.js")):
    if f != chunk:
        t = open(f, encoding="utf-8").read()
        for r in RECS:
            check(("id:`%s`" % r["id"]) not in t, "no record '%s' defined in %s" % (r["id"], os.path.basename(f)))
before_map = asset_map(src)
for k, (old, new) in OMC.items():
    check(before_map.get(k) == old, "currently %s -> %s" % (k, old))
glb = os.path.join(ROOT, "models", "hubmap-female-repro.glb")
nodes = glb_nodes(glb)
for k in OMC:
    check(k in nodes, "mesh node %s exists in hubmap-female-repro.glb (geometry untouched)" % k)

# ---- build, then prove what changed
out = apply_forward(src)
after_map = asset_map(out)
changed = {k for k in before_map if before_map[k] != after_map[k]}
check(changed == set(OMC), "objectMap: exactly the %d intended keys differ, all other entries identical" % len(OMC))
check(set(before_map) == set(after_map), "objectMap: no key added or removed")
ids_b = re.findall(r"\{id:`([a-z0-9\-]+)`,", src)
ids_a = re.findall(r"\{id:`([a-z0-9\-]+)`,", out)
check(sorted(set(ids_a) - set(ids_b)) == sorted(r["id"] for r in RECS) and len(ids_a) == len(ids_b) + 4, "record ids: %d -> %d, only the four new ids added, none removed" % (len(ids_b), len(ids_a)))
for pid in ("ovary", "uterine-tube", "uterus", "cervix", "fimbriae-of-uterine-tube"):
    check(rec_text(src, pid) == rec_text(out, pid), "record `%s` byte-identical after migration" % pid)
for r in RECS:
    check(r["id"] in after_map.values(), "new record %s is mapped by at least one mesh node" % r["id"])
# every objectMap target in every asset still resolves to a record
targets = set(re.findall(r'(?:"[A-Za-z0-9_.\-]+"|[A-Za-z0-9_]+):\s*[`"]([a-z0-9\-]+)[`"]', out))
all_ids = set(ids_a)
check(all(t in all_ids for t in set(after_map.values())), "every objectMap target of %s resolves to a record" % ASSET_ID)
check(js_syntax_ok(out), "JavaScript syntax check of the migrated chunk")
rb = apply_backward(out)
check(rb == src, "ROLLBACK SIMULATION: migrate then inverse gives a chunk byte-identical to the original")

# ---- how old references continue to work
refs = {}
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "*.js"))) + [os.path.join(ROOT, "data", "i18n-structures.json")]:
    t = open(f, encoding="utf-8").read()
    for pid in ("ovary", "uterine-tube", "uterus"):
        n = len(re.findall(r"[`\"]%s[`\"]" % pid, t))
        if n:
            refs.setdefault(pid, []).append("%s x%d" % (os.path.basename(f), n))
print("\n--- REFERENCES TO THE OLD IDS (all stay valid: the three records are unchanged and still exist) ---")
for pid, v in refs.items():
    print("  %-13s %s" % (pid, "; ".join(v)))

print("\n--- NEW RECORDS (proposed) ---")
for r in RECS:
    print("  + %-20s side=%-5s parent=%-12s %s" % (r["id"], r["side"], r["parentId"], r["name"]))
print("\n--- OBJECTMAP CHANGES (asset %s) ---" % ASSET_ID)
for k, (old, new) in OMC.items():
    print("  %-26s %-13s -> %s" % (k, old, new))
print("  unchanged: hm_tube_intramural -> uterine-tube, hm_fimbriae_{l,r} -> fimbriae-of-uterine-tube, hm_uterus_* -> uterus, hm_cervix* -> cervix")
if WRITE:
    open(chunk, "w", encoding="utf-8").write(out)
    print("\nwritten. Now: python3 source/bump.py . <new-suffix> %s ; bump sw.js" % os.path.basename(chunk))
else:
    print("\ndry run only (no file changed)")
