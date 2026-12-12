// Dump world-space vertices and triangles of matching nodes: node dump_nodes.mjs <regex> <out.json> <glb...>
import fs from 'node:fs';
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize } from '@gltf-transform/functions'; import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const [re, out, ...files] = process.argv.slice(2); const R = new RegExp(re); const res = {};
for (const f of files) {
  const d = await io.read(f); await d.transform(dequantize());
  for (const n of d.getRoot().listNodes()) {
    if (!n.getMesh() || !R.test(n.getName())) continue; const W = n.getWorldMatrix(); const V = [], T = [];
    for (const p of n.getMesh().listPrimitives()) {
      const a = p.getAttribute('POSITION'), o = V.length / 3, v = [0, 0, 0];
      for (let i = 0; i < a.getCount(); i++) { a.getElement(i, v); for (let j = 0; j < 3; j++) V.push(+(W[j] * v[0] + W[4 + j] * v[1] + W[8 + j] * v[2] + W[12 + j]).toFixed(5)); }
      const ix = p.getIndices().getArray(); for (const i of ix) T.push(i + o);
    }
    res[n.getName()] = { v: V, t: T };
  }
}
fs.writeFileSync(out, JSON.stringify(res)); console.log(Object.keys(res).length, 'nodes');
