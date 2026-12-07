#!/usr/bin/env python3
"""Fetch candidate source assets and record exactly what happened.

Three channels, because this sandbox can reach some hosts and not others:

  http    a direct URL (works for raw.githubusercontent.com)
  git     a path inside a public GitHub repository, fetched with a blobless
          shallow clone and then `git checkout` of just that path
  manual  a host this environment cannot reach. Nothing is downloaded and the
          exact page, file name and destination are written to the manifest so
          the download can be done by hand and verified with the same checksum.

Nothing is ever recorded as downloaded unless the bytes are on disk and their
sha256 has been computed from them.

  python3 pipeline/acquire.py plan                 what would be fetched
  python3 pipeline/acquire.py fetch [target-id...] fetch all, or just these
  python3 pipeline/acquire.py verify               re-check checksums on disk
  python3 pipeline/acquire.py manifest             write the manual-download manifest
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WANTED = os.path.join(HERE, "registry", "wanted.json")
LOG = os.path.join(HERE, "registry", "acquisition_log.json")
MANIFEST = os.path.join(HERE, "registry", "MANUAL_DOWNLOADS.md")
CACHE = os.environ.get("AV_ACQUIRE_CACHE", os.path.expanduser("~/acq"))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def load():
    return json.load(open(WANTED))


def dest_of(t):
    return os.path.join(CACHE, "downloads", t["dest"])


def fetch_http(t, rec):
    dest = dest_of(t)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        req = urllib.request.Request(t["url"], headers={"User-Agent": "anatomyverse-acquire/1"})
        with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
            shutil.copyfileobj(r, f)
    except Exception as e:                       # proxy refusal, 404, timeout
        rec["status"] = "blocked"
        rec["error"] = "%s: %s" % (type(e).__name__, e)
        if os.path.exists(dest):
            os.remove(dest)
        return rec
    rec["status"] = "downloaded"
    rec["path"] = dest
    rec["bytes"] = os.path.getsize(dest)
    rec["sha256"] = sha256(dest)
    return rec


def fetch_git(t, rec):
    repo_dir = os.path.join(CACHE, t["repo"].rstrip("/").split("/")[-1])
    if not os.path.isdir(os.path.join(repo_dir, ".git")):
        os.makedirs(CACHE, exist_ok=True)
        p = subprocess.run(["git", "clone", "--depth", "1", "--filter=blob:none",
                            "https://github.com/" + t["repo"], repo_dir],
                           capture_output=True, text=True,
                           env=dict(os.environ, GIT_LFS_SKIP_SMUDGE="1"))
        if p.returncode:
            rec["status"] = "blocked"
            rec["error"] = (p.stderr or p.stdout).strip()[:300]
            return rec
    src = os.path.join(repo_dir, t["path"])
    if not os.path.exists(src) or os.path.getsize(src) == 0:
        p = subprocess.run(["git", "-C", repo_dir, "checkout", "HEAD", "--", t["path"]],
                           capture_output=True, text=True)
        if p.returncode and not os.path.exists(src):
            rec["status"] = "blocked"
            rec["error"] = (p.stderr or p.stdout).strip()[:300]
            return rec
    if not os.path.exists(src):
        rec["status"] = "missing-in-repo"
        rec["error"] = "no %s in %s" % (t["path"], t["repo"])
        return rec
    dest = dest_of(t)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(src, dest)
    rec["status"] = "downloaded"
    rec["path"] = dest
    rec["bytes"] = os.path.getsize(dest)
    rec["sha256"] = sha256(dest)
    rec["commit"] = subprocess.run(["git", "-C", repo_dir, "rev-parse", "HEAD"],
                                   capture_output=True, text=True).stdout.strip()
    return rec


def fetch_manual(t, rec):
    local = t.get("local_path")
    if local and os.path.exists(local):
        rec["status"] = "present-locally"
        rec["path"] = local
        rec["bytes"] = os.path.getsize(local)
        rec["sha256"] = sha256(local)
        return rec
    rec["status"] = "manual-download-required"
    rec["error"] = t.get("why_manual", "this environment cannot reach the host")
    return rec


def fetch(ids=None):
    w = load()
    out = {}
    if os.path.exists(LOG):
        out = json.load(open(LOG)).get("targets", {})
    for t in w["targets"]:
        if ids and t["id"] not in ids:
            continue
        rec = {"id": t["id"], "structure": t["structure"], "source_key": t["source_key"],
               "channel": t["channel"], "origin": t.get("url") or
               ("github:%s/%s" % (t.get("repo"), t.get("path")) if t.get("repo") else t.get("page")),
               "licence_page": t.get("licence_page"), "dest": t["dest"]}
        fn = {"http": fetch_http, "git": fetch_git, "manual": fetch_manual}[t["channel"]]
        out[t["id"]] = fn(t, rec)
        print("%-34s %s%s" % (t["id"], out[t["id"]]["status"],
                              "" if out[t["id"]]["status"] in ("downloaded", "present-locally")
                              else "  (" + (out[t["id"]].get("error") or "")[:90] + ")"))
    json.dump({"cache": CACHE, "targets": out}, open(LOG, "w"), indent=1)
    return out


def verify():
    if not os.path.exists(LOG):
        raise SystemExit("nothing acquired yet")
    log = json.load(open(LOG))
    bad = 0
    for tid, r in log["targets"].items():
        if r["status"] not in ("downloaded", "present-locally"):
            continue
        if not os.path.exists(r["path"]):
            print("GONE    %s %s" % (tid, r["path"]))
            bad += 1
            continue
        now = sha256(r["path"])
        ok = now == r["sha256"]
        print("%-7s %-34s %s" % ("OK" if ok else "CHANGED", tid, now[:16]))
        bad += 0 if ok else 1
    print("%d problem(s)" % bad)
    return bad


def manifest():
    w = load()
    log = json.load(open(LOG))["targets"] if os.path.exists(LOG) else {}
    L = ["# Manual downloads", "",
         "Files this environment could not fetch. Download each one from the page",
         "below, put it at the destination path, then run",
         "`python3 pipeline/acquire.py verify` to record its checksum.", ""]
    rows = 0
    for t in w["targets"]:
        st = (log.get(t["id"]) or {}).get("status", "not attempted")
        if st in ("downloaded", "present-locally"):
            continue
        rows += 1
        L += ["## %s — %s" % (t["id"], t["structure"]), "",
              "| | |", "|---|---|",
              "| source | %s |" % t["source_key"],
              "| page | %s |" % (t.get("page") or t.get("url") or "-"),
              "| file | `%s` |" % (t.get("file_name") or os.path.basename(t["dest"])),
              "| licence page | %s |" % (t.get("licence_page") or "-"),
              "| put it at | `%s` |" % os.path.join(CACHE, "downloads", t["dest"]),
              "| status | %s |" % st,
              "| why | %s |" % (t.get("why_manual") or (log.get(t["id"]) or {}).get("error", "-")), ""]
    if not rows:
        L.append("Nothing outstanding: every target has been fetched.")
    open(MANIFEST, "w").write("\n".join(L) + "\n")
    print("wrote %s (%d outstanding)" % (MANIFEST, rows))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if cmd == "plan":
        for t in load()["targets"]:
            print("%-34s %-7s %s" % (t["id"], t["channel"], t.get("url") or t.get("repo", "") + "/" + t.get("path", "") or t.get("page")))
    elif cmd == "fetch":
        fetch(sys.argv[2:] or None)
        manifest()
    elif cmd == "verify":
        sys.exit(1 if verify() else 0)
    elif cmd == "manifest":
        manifest()
    else:
        raise SystemExit(__doc__)
