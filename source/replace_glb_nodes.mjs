#!/usr/bin/env node
/* Read or replace the geometry of named mesh nodes in a (meshopt + quantized) GLB.
 *
 *   node source/replace_glb_nodes.mjs dump    in.glb  out.json  name1,name2,...
 *   node source/replace_glb_nodes.mjs replace in.glb  out.glb   parts.json
 *
 * dump    writes {name: {positions:[x,y,z,...], indices:[...]}} in world space
 *         (node transform applied, quantization undone).
 * replace swaps in new world-space geometry for each named node: the node keeps its
 *         name, mesh name and material; its transform is reset to identity. Every other
 *         node is left as it was. The file is re-quantized and meshopt-compressed the
 *         same way as before. parts.json has the same shape as the dump output.
 *
 * Needs @gltf-transform/core, /extensions, /functions and meshoptimizer
 * (NODE_PATH or a local node_modules).
 */
import fs from 'node:fs';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize, quantize, meshopt } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';

const [mode, inp, out, arg] = process.argv.slice(2);
await MeshoptDecoder.ready; await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const doc = await io.read(inp);
await doc.transform(dequantize());
const root = doc.getRoot();
const byName = new Map(root.listNodes().map(n => [n.getName(), n]));

function worldOf(node) {
  const prim = node.getMesh().listPrimitives()[0];
  const pos = prim.getAttribute('POSITION'), idx = prim.getIndices();
  const m = node.getWorldMatrix(), P = [], v = [0, 0, 0];
  for (let i = 0; i < pos.getCount(); i++) {
    pos.getElement(i, v);
    P.push(m[0] * v[0] + m[4] * v[1] + m[8] * v[2] + m[12], m[1] * v[0] + m[5] * v[1] + m[9] * v[2] + m[13], m[2] * v[0] + m[6] * v[1] + m[10] * v[2] + m[14]);
  }
  return { positions: P, indices: idx ? Array.from(idx.getArray()) : null };
}

if (mode === 'dump') {
  const names = arg.split(','), res = {};
  for (const n of names) { const node = byName.get(n); if (!node) throw new Error('no node ' + n); res[n] = worldOf(node); }
  fs.writeFileSync(out, JSON.stringify(res));
  console.log('dumped', Object.keys(res).length);
} else if (mode === 'replace') {
  const parts = JSON.parse(fs.readFileSync(arg, 'utf8'));
  const buffer = root.listBuffers()[0];
  for (const [n, g] of Object.entries(parts)) {
    const node = byName.get(n); if (!node) throw new Error('no node ' + n);
    const prim = node.getMesh().listPrimitives()[0];
    const pos = doc.createAccessor().setType('VEC3').setArray(new Float32Array(g.positions)).setBuffer(buffer);
    const idx = doc.createAccessor().setType('SCALAR').setArray(new Uint32Array(g.indices)).setBuffer(buffer);
    for (const s of prim.listSemantics()) prim.setAttribute(s, null);   // drop old normals etc.; the viewer computes its own
    prim.setAttribute('POSITION', pos).setIndices(idx);
    node.setTranslation([0, 0, 0]).setRotation([0, 0, 0, 1]).setScale([1, 1, 1]);
    console.log('replaced', n, g.positions.length / 3, 'vertices');
  }
  await doc.transform(quantize(), meshopt({ encoder: MeshoptEncoder, level: 'medium' }));
  await io.write(out, doc);
  console.log('wrote', out, fs.statSync(out).size, 'bytes');
} else {
  console.error('usage: dump|replace in out arg'); process.exit(2);
}
