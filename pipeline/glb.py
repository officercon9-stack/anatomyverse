"""Read a .glb without a 3D library.

Only the JSON chunk is needed for most questions (node names, mesh counts,
triangle counts, extensions), and that chunk is readable even when the vertex
data is meshopt-compressed, which the app's models are. Vertex bytes are
returned too for the callers that can use them.
"""
import json
import struct


def read(path):
    """Return (gltf_json, bin_chunk_bytes). Raises ValueError on a bad file."""
    b = open(path, "rb").read()
    if len(b) < 20 or b[:4] != b"glTF":
        raise ValueError("not a binary glTF: %s" % path)
    n = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + n])
    binary = b""
    p = 20 + n
    if p + 8 <= len(b):
        bl = struct.unpack("<I", b[p:p + 4])[0]
        binary = b[p + 8:p + 8 + bl]
    return j, binary


def triangles_of_mesh(j, mi):
    t = 0
    for p in j["meshes"][mi].get("primitives", []):
        mode = p.get("mode", 4)
        if mode != 4:                       # only triangles are counted
            continue
        if "indices" in p:
            t += j["accessors"][p["indices"]]["count"] // 3
        elif "POSITION" in p.get("attributes", {}):
            t += j["accessors"][p["attributes"]["POSITION"]]["count"] // 3
    return t


def vertices_of_mesh(j, mi):
    v = 0
    for p in j["meshes"][mi].get("primitives", []):
        a = p.get("attributes", {}).get("POSITION")
        if a is not None:
            v += j["accessors"][a]["count"]
    return v


def nodes(j):
    """[{name, mesh, triangles, vertices, primitives}] for every node with a mesh."""
    out = []
    for nd in j.get("nodes", []):
        if "mesh" not in nd:
            continue
        mi = nd["mesh"]
        out.append({
            "name": nd.get("name"),
            "mesh": mi,
            "triangles": triangles_of_mesh(j, mi),
            "vertices": vertices_of_mesh(j, mi),
            "primitives": len(j["meshes"][mi].get("primitives", [])),
        })
    return out


def summary(path):
    j, _ = read(path)
    nd = nodes(j)
    exts = sorted(set(j.get("extensionsUsed", [])))
    bb = bounds(j)
    return {
        "generator": j.get("asset", {}).get("generator"),
        "copyright": j.get("asset", {}).get("copyright"),
        "extensionsUsed": exts,
        "compressed": any("meshopt" in e.lower() or "draco" in e.lower() for e in exts),
        "quantized": any("quantization" in e.lower() for e in exts),
        "nodes": len(j.get("nodes", [])),
        "meshNodes": len(nd),
        "meshes": len(j.get("meshes", [])),
        "triangles": sum(x["triangles"] for x in nd),
        "vertices": sum(x["vertices"] for x in nd),
        "materials": len(j.get("materials", [])),
        "bounds": bb,
        "nodeList": nd,
    }


def bounds(j):
    """World bounding box from accessor min/max put through each node's own
    transform. Parent chains in these files are one level, which is what the
    exporter writes; deeper trees would need the full walk."""
    import math
    lo = [math.inf] * 3
    hi = [-math.inf] * 3
    parent = {}
    for i, nd in enumerate(j.get("nodes", [])):
        for c in nd.get("children", []):
            parent[c] = i

    def trs(i):
        nd = j["nodes"][i]
        t = nd.get("translation", [0, 0, 0])
        s = nd.get("scale", [1, 1, 1])
        return t, s

    for i, nd in enumerate(j.get("nodes", [])):
        if "mesh" not in nd:
            continue
        for p in j["meshes"][nd["mesh"]].get("primitives", []):
            a = p.get("attributes", {}).get("POSITION")
            if a is None:
                continue
            acc = j["accessors"][a]
            if "min" not in acc or "max" not in acc:
                continue
            mn, mx = list(acc["min"]), list(acc["max"])
            if acc.get("normalized"):
                # KHR_mesh_quantization: stored as integers mapped onto [-1,1] or [0,1]
                div = {5120: 127.0, 5121: 255.0, 5122: 32767.0, 5123: 65535.0}.get(acc["componentType"])
                if div:
                    mn = [max(-1.0, v / div) for v in mn]
                    mx = [max(-1.0, v / div) for v in mx]
            k = i
            guard = 0
            while k is not None and guard < 8:
                t, s = trs(k)
                mn = [mn[d] * s[d] + t[d] for d in range(3)]
                mx = [mx[d] * s[d] + t[d] for d in range(3)]
                k = parent.get(k)
                guard += 1
            for d in range(3):
                lo[d] = min(lo[d], mn[d], mx[d])
                hi[d] = max(hi[d], mn[d], mx[d])
    if lo[0] is math.inf:
        return None
    return {"min": [round(x, 4) for x in lo], "max": [round(x, 4) for x in hi],
            "size": [round(hi[d] - lo[d], 4) for d in range(3)]}


if __name__ == "__main__":
    import sys
    print(json.dumps(summary(sys.argv[1]), indent=1)[:4000])
