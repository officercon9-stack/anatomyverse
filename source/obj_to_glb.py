#!/usr/bin/env python3
"""Convert a per-object OBJ+MTL (as written by the build_*_external.py scripts)
into a GLB with one named node/mesh per OBJ object and matching material
colours, doubleSided and a roughness value drawn from the MTL (if present) or
a flat default.

usage: python3 source/obj_to_glb.py in.obj out.glb [--roughness 0.42]
"""
import json
import struct
import sys

import trimesh


def convert(src, dst, roughness):
    scene = trimesh.load(src, process=False, split_objects=True, group_material=False)
    if not isinstance(scene, trimesh.Scene):
        raise SystemExit("expected a multi-object OBJ (did every object get an `o` line?)")
    glb_bytes = scene.export(file_type="glb")

    # Patch materials: force doubleSided and a uniform roughness so the result
    # matches the flat, matte convention this app's other schematic assets use.
    magic, version, length = struct.unpack("<4sII", glb_bytes[:12])
    off = 12
    json_len, json_type = struct.unpack("<II", glb_bytes[off:off + 8])
    j = json.loads(glb_bytes[off + 8:off + 8 + json_len])
    for m in j.get("materials", []):
        m["doubleSided"] = True
        m.setdefault("pbrMetallicRoughness", {})["roughnessFactor"] = roughness
        m["pbrMetallicRoughness"]["metallicFactor"] = 0.0
    new_json = json.dumps(j, separators=(",", ":")).encode("utf-8")
    pad = (-len(new_json)) % 4
    new_json += b" " * pad

    bin_off = off + 8 + json_len
    bin_chunk = glb_bytes[bin_off:]  # chunk header + data, unchanged

    total_len = 12 + 8 + len(new_json) + len(bin_chunk)
    header = struct.pack("<4sII", magic, version, total_len)
    json_chunk_header = struct.pack("<II", len(new_json), json_type)
    out = header + json_chunk_header + new_json + bin_chunk
    with open(dst, "wb") as fh:
        fh.write(out)
    return j


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    roughness = 0.42
    if "--roughness" in sys.argv:
        roughness = float(sys.argv[sys.argv.index("--roughness") + 1])
    j = convert(src, dst, roughness)
    names = [m.get("name") for m in j.get("meshes", [])]
    tris = sum(a["count"] // 3 for a in j["accessors"] if a.get("type") == "SCALAR" and "max" not in a) if False else None
    print("wrote %s: %d nodes" % (dst, len(names)))
    for n in names:
        print("  " + n)
