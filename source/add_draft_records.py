#!/usr/bin/env python3
"""Stage 2: add the two DRAFT records (ductus-deferens, ejaculatory-duct) to the structure
records in the asset-manifest chunk, directly after the `seminal-vesicle` record.

Both stay reviewStatus `pending-expert-review`. It is a pure insertion: no existing byte of the
chunk is changed, so no id, objectMap entry, overlay, asset or other record can be overwritten.
The script proves this before writing (see CHECKS) and refuses to run if any check fails.

  python3 source/add_draft_records.py . [records.json anchor-id]   # dry run; defaults: Stage 2 records after seminal-vesicle
  python3 source/add_draft_records.py . --write    # apply (then cache-bust with source/bump.py)
"""
import glob, json, os, re, subprocess, sys, tempfile

ROOT = sys.argv[1]
WRITE = "--write" in sys.argv
DRAFT = os.path.join(ROOT, "source", sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "stage2_draft_records.json")
chunks = glob.glob(os.path.join(ROOT, "assets", "assetManifest-*.js"))
assert len(chunks) == 1, chunks
chunk = chunks[0]
src = open(chunk, encoding="utf-8").read()
recs = json.load(open(DRAFT, encoding="utf-8"))["records"]
ANCHOR = "{id:`%s`,%s" % (sys.argv[3], "name:") if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "{id:`seminal-vesicle`,bloodSupply:"
ID_RE = re.compile(r"\{id:`([a-z0-9\-]+)`,")


def lit(v):
    if isinstance(v, str):
        return "`" + v.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${") + "`"
    if isinstance(v, list):
        return "[" + ",".join(lit(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ",".join("%s:%s" % (k, lit(x)) for k, x in v.items()) + "}"
    raise TypeError(type(v))


def match_end(s, j):
    """index just past the } closing the { at s[j]; honours ` ' \" strings and template ${}."""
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


# ---- CHECKS before anything is built
check(all(r["reviewStatus"] == "pending-expert-review" for r in recs), "both new records are pending-expert-review")
check(src.count(ANCHOR) == 1, "anchor record occurs exactly once")
for r in recs:
    check(not re.search(r"(?<![\w\-])%s(?![\w\-])" % re.escape(r["id"]), src), "id '%s' is not used anywhere in the chunk (no id, objectMap, overlay or text clash)" % r["id"])
for f in glob.glob(os.path.join(ROOT, "assets", "*.js")):
    if f != chunk:
        t = open(f, encoding="utf-8").read()
        for r in recs:
            check(("id:`%s`" % r["id"]) not in t, "no record with id '%s' is defined in %s" % (r["id"], os.path.basename(f)))

start = src.index(ANCHOR)
end = match_end(src, start)
check(src[end] == ",", "anchor record is an array element followed by a comma")
anchor_rec = src[start:end]
check(anchor_rec.rstrip().endswith("}"), "anchor record parsed to its own closing brace")
new = "".join("," + lit(r) for r in recs)
out = src[:end] + new + src[end:]

check(out[:end] == src[:end] and out[end + len(new):] == src[end:], "pure insertion: every original byte is unchanged (nothing overwritten)")
ids_before = ID_RE.findall(src)
ids_after = ID_RE.findall(out)
check(len(ids_after) == len(ids_before) + len(recs) and all(ids_after.count(r["id"]) == 1 for r in recs), "record ids: %d before, %d after, each new id appears once" % (len(ids_before), len(ids_after)))
check(sorted(set(ids_after) - set(ids_before)) == sorted(r["id"] for r in recs), "the only new ids are the draft records")
check(src.count("objectMap") == out.count("objectMap") and len(re.findall(r"objectMap:\{[^}]*\}", src)) == len(re.findall(r"objectMap:\{[^}]*\}", out)), "objectMap blocks: count unchanged")

tmp = tempfile.mktemp(suffix=".mjs")
open(tmp, "w", encoding="utf-8").write(out)
chk = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
os.unlink(tmp)
check(chk.returncode == 0, "JavaScript syntax check of the patched chunk")

print("\n--- PREVIEW (neighbouring records, then the two inserted) ---")
print("BEFORE: ...%s ->  next record starts: %s" % (anchor_rec[:60] + "..." + anchor_rec[-40:], src[end + 1:end + 40]))
print("AFTER : anchor ->  " + " ->  ".join(r["id"] for r in recs) + " ->  %s" % src[end + 1:end + 40])
for r in recs:
    print("\nNEW RECORD %s (%d chars): reviewStatus=%s" % (r["id"], len(lit(r)), r["reviewStatus"]))
if WRITE:
    open(chunk, "w", encoding="utf-8").write(out)
    print("\nwritten. Now: python3 source/bump.py . <new-suffix> %s ; bump the sw.js version" % os.path.basename(chunk))
else:
    print("\ndry run only (no file changed)")
