// Part centroids / bounds of a built dissection GLB (world frame, metres): node geo.mjs <glb>
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
export async function partPoints(file) {
  const doc = await io.read(file); await doc.transform(dequantize());
  const parts = {};
  for (const n of doc.getRoot().listNodes()) {
    const m = n.getMesh(); if (!m) continue;
    const id = n.getExtras().part || n.getName().split('#')[0]; const W = n.getWorldMatrix();
    const arr = parts[id] ||= [];
    for (const p of m.listPrimitives()) { const a = p.getAttribute('POSITION'), v = [0, 0, 0];
      for (let i = 0; i < a.getCount(); i++) { a.getElement(i, v);
        arr.push([W[0]*v[0]+W[4]*v[1]+W[8]*v[2]+W[12], W[1]*v[0]+W[5]*v[1]+W[9]*v[2]+W[13], W[2]*v[0]+W[6]*v[1]+W[10]*v[2]+W[14]]); } }
  }
  return parts;
}
export const mean = a => { const s = [0, 0, 0]; for (const p of a) { s[0] += p[0]; s[1] += p[1]; s[2] += p[2]; } return s.map(x => x / a.length); };
if (process.argv[2]) {
  const parts = await partPoints(process.argv[2]);
  for (const [k, a] of Object.entries(parts)) {
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const p of a) for (let j = 0; j < 3; j++) { lo[j] = Math.min(lo[j], p[j]); hi[j] = Math.max(hi[j], p[j]); }
    console.log(k.padEnd(28), mean(a).map(x => x.toFixed(3)).join(' '), ' size', hi.map((h, j) => ((h - lo[j]) * 100).toFixed(1)).join(' '));
  }
}
