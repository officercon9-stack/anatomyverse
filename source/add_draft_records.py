#!/usr/bin/env python3
"""Stage 2: add the two DRAFT records (ductus-deferens, ejaculatory-duct) to the records
array in the compiled index chunk, directly after the `seminal-vesicle` record.

Both stay reviewStatus `pending-expert-review`. No other record, objectMap or manifest entry
is touched. Dry run by default; pass --write to apply.

  python3 source/add_draft_records.py .            # dry run: checks only
  python3 source/add_draft_records.py . --write    # apply, then cache-bust with source/bump.py
"""
import glob, json, os, re, subprocess, sys, tempfile

ROOT = sys.argv[1]
WRITE = "--write" in sys.argv
DRAFT = os.path.join(ROOT, "source", "stage2_draft_records.json")
chunk = glob.glob(os.path.join(ROOT, "assets", "index-*.js"))
assert len(chunk) == 1, chunk
chunk = chunk[0]
src = open(chunk, encoding="utf-8").read()
recs = json.load(open(DRAFT, encoding="utf-8"))["records"]
for r in recs:
    assert r["reviewStatus"] == "pending-expert-review", r["id"]
    assert ("id:`%s`" % r["id"]) not in src, "already present: " + r["id"]


def lit(v):
    if isinstance(v, str):
        return "`" + v.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${") + "`"
    if isinstance(v, list):
        return "[" + ",".join(lit(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ",".join("%s:%s" % (k, lit(x)) for k, x in v.items()) + "}"
    raise TypeError(type(v))


def match_end(s, j):
    """index just past the } that closes the { at s[j]; honours ` ' \" strings."""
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


k = src.index("id:`seminal-vesicle`")
start = end = None
j = k
while j > k - 4000:
    j = src.rfind("{", 0, j)
    if j < 0:
        break
    try:
        e = match_end(src, j)
    except ValueError:
        continue
    if e > k:
        start, end = j, e
        break
assert start is not None, "seminal-vesicle record object not found"
assert src[end] == ",", "record is not an array element: %r" % src[end:end + 20]
new = "".join("," + lit(r) for r in recs)
out = src[:end] + new + src[end:]

tmp = tempfile.mktemp(suffix=".mjs")
open(tmp, "w", encoding="utf-8").write(out)
chk = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
os.unlink(tmp)
assert chk.returncode == 0, "syntax check failed: " + chk.stderr[:300]
print("anchor record: %d chars; adding %d records; syntax OK" % (end - start, len(recs)))
if WRITE:
    open(chunk, "w", encoding="utf-8").write(out)
    print("written. Now run: python3 source/bump.py . b194 %s and bump sw.js" % os.path.basename(chunk))
else:
    print("dry run only (no file changed)")
