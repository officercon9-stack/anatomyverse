#!/usr/bin/env node
/* Build the Dissection organ models from the HuBMAP CCF 3D Reference Object Library
 * (https://github.com/hubmapconsortium/ccf-3d-reference-object-library, CC BY 4.0).
 *
 *   node source/dissection/build_organs.mjs <hubmap-library-root> <organ|all>
 *
 * For each organ in organs.spec.json: take the listed source GLBs (all in the Visible Human
 * body frame, metres), keep the mesh nodes whose names match a part rule, rename each to its
 * part id (several meshes of one part get #2, #3 ...), give it the part's colour, weld,
 * simplify for phones (meshoptimizer, ratio and error per organ), then quantize + meshopt and
 * write dissection/organs/<organ>.glb. Geometry is never moved: parts that came from separate
 * files of the library stay aligned as published.
 *
 * Needs @gltf-transform/core, /extensions, /functions and meshoptimizer (NODE_PATH).
 */
import fs from 'node:fs';
import path from 'node:path';
import { Document, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize, weld, simplify, prune, quantize, meshopt, dedup } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';

const HERE = path.dirname(new URL(import.meta.url).pathname);
const ROOT = path.resolve(HERE, '..', '..');
const [libRoot, which] = process.argv.slice(2);
if (!libRoot || !which) { console.error('usage: build_organs.mjs <hubmap-lib-root> <organ|all>'); process.exit(2); }
const SPEC = JSON.parse(fs.readFileSync(path.join(HERE, 'organs.spec.json'), 'utf8'));

await MeshoptDecoder.ready; await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });

function hex(c) { const n = parseInt(c.replace('#', ''), 16); return [((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255]; }
function srgbToLinear(c) { return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }

async function buildOrgan(key, spec) {
  const out = new Document();
  const buf = out.createBuffer();
  const scene = out.createScene(key);
  const mats = new Map();
  const counts = new Map();
  const report = [];
  const pending = [];
  for (const src of spec.sources) {
    if (src.json) {   // world-space meshes prepared by a script in this folder (e.g. fitted vessels): {name: {v, t}}
      const J = JSON.parse(fs.readFileSync(path.join(HERE, src.json), 'utf8'));
      for (const [name, m] of Object.entries(J)) {
        const rule = spec.parts.find(p => new RegExp(p.match).test(name) && p.file === src.json);
        if (!rule) continue;
        pending.push({ rule, name, src: { file: src.json }, P: Float32Array.from(m.v), I: Uint32Array.from(m.t) });
      }
      continue;
    }
    const doc = await io.read(src.file.startsWith('@repo/') ? path.join(ROOT, src.file.slice(6)) : path.join(libRoot, src.file));   // @repo/ = this repository
    await doc.transform(dequantize());
    for (const node of doc.getRoot().listNodes()) {
      const mesh = node.getMesh(); if (!mesh) continue;
      const name = node.getName();
      const rule = spec.parts.find(p => new RegExp(p.match).test(name) && (!p.file || p.file === src.file));
      if (!rule) continue;
      if (src.only && !new RegExp(src.only).test(name)) continue;
      if (spec.exclude && new RegExp(spec.exclude).test(name)) { console.log(`  ${key}: left out ${name} (see THIRD_PARTY_ASSETS.md)`); continue; }
      const M = node.getWorldMatrix();
      for (const prim of mesh.listPrimitives()) {
        const pos = prim.getAttribute('POSITION'); const idx = prim.getIndices();
        const n = pos.getCount(), P = new Float32Array(n * 3), v = [0, 0, 0];
        for (let i = 0; i < n; i++) {
          pos.getElement(i, v);
          P[3 * i] = M[0] * v[0] + M[4] * v[1] + M[8] * v[2] + M[12];
          P[3 * i + 1] = M[1] * v[0] + M[5] * v[1] + M[9] * v[2] + M[13];
          P[3 * i + 2] = M[2] * v[0] + M[6] * v[1] + M[10] * v[2] + M[14];
        }
        let I = idx ? Uint32Array.from(idx.getArray()) : Uint32Array.from({ length: n }, (_, i) => i);
        pending.push({ rule, name, src, P, get I() { return I; }, set I(v) { I = v; } });
        continue;
      }
    }
  }
  if (process.env.REPORT) fs.writeFileSync(`/tmp/dis_assign_${key}.json`, JSON.stringify(report, null, 0));

  // optional crop: drop triangles whose centroid lies outside the box around the core parts
  if (spec.crop) {
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    for (const q of pending) if (spec.crop.parts.includes(q.rule.id)) for (let i = 0; i < q.P.length; i += 3) for (let j = 0; j < 3; j++) { lo[j] = Math.min(lo[j], q.P[i + j]); hi[j] = Math.max(hi[j], q.P[i + j]); }
    const mg = spec.crop.margin;
    for (const q of pending) {
      if (spec.crop.parts.includes(q.rule.id)) continue;
      const keep = [];
      for (let t = 0; t < q.I.length; t += 3) {
        let ok = true;
        for (let j = 0; j < 3 && ok; j++) { const c = (q.P[3 * q.I[t] + j] + q.P[3 * q.I[t + 1] + j] + q.P[3 * q.I[t + 2] + j]) / 3; ok = c > lo[j] - mg && c < hi[j] + mg; }
        if (ok) keep.push(q.I[t], q.I[t + 1], q.I[t + 2]);
      }
      q.I = Uint32Array.from(keep);
    }
  }
  for (const q of pending) {
    const { rule, name, src, P } = q; const I = q.I;
    if (!I.length) continue;
    if (!mats.has(rule.id)) {
      const c = hex(rule.color).map(srgbToLinear);
      const m = out.createMaterial(rule.id).setBaseColorFactor([...c, rule.opacity ?? 1]).setRoughnessFactor(rule.rough ?? 0.6).setMetallicFactor(0).setDoubleSided(true);
      if ((rule.opacity ?? 1) < 1) m.setAlphaMode('BLEND');
      mats.set(rule.id, m);
    }
    const k = (counts.get(rule.id) || 0) + 1; counts.set(rule.id, k);
    const p2 = out.createPrimitive()
      .setAttribute('POSITION', out.createAccessor().setType('VEC3').setArray(P).setBuffer(buf))
      .setIndices(out.createAccessor().setType('SCALAR').setArray(I).setBuffer(buf))
      .setMaterial(mats.get(rule.id));
    const nn = out.createNode(k === 1 ? rule.id : `${rule.id}#${k}`).setMesh(out.createMesh(rule.id).addPrimitive(p2));
    nn.setExtras({ part: rule.id, source: src.file.split('/').pop(), sourceNode: name });
    scene.addChild(nn);
    report.push([rule.id, name, I.length / 3]);
  }
  const tris0 = report.reduce((a, r) => a + r[2], 0);
  await out.transform(weld(), ...(spec.simplify.ratio < 1 ? [simplify({ simplifier: MeshoptSimplifier, ratio: spec.simplify.ratio, error: spec.simplify.error, lockBorder: false })] : []), dedup(), prune());
  for (const node of out.getRoot().listNodes()) {   // closed (watertight) meshes get a solid cut face
    const prim = node.getMesh()?.listPrimitives()[0]; if (!prim) continue;
    const pa = prim.getAttribute('POSITION').getArray(), ia = prim.getIndices().getArray();
    const key = i => `${pa[3 * i].toFixed(6)},${pa[3 * i + 1].toFixed(6)},${pa[3 * i + 2].toFixed(6)}`;
    const vid = new Map(), id = i => { const k2 = key(i); if (!vid.has(k2)) vid.set(k2, vid.size); return vid.get(k2); };
    const edges = new Map();
    for (let t = 0; t < ia.length; t += 3) for (let e = 0; e < 3; e++) {
      const a2 = id(ia[t + e]), b2 = id(ia[t + (e + 1) % 3]); const k3 = a2 < b2 ? a2 * 4194304 + b2 : b2 * 4194304 + a2;
      edges.set(k3, (edges.get(k3) || 0) + 1);
    }
    let open = 0; for (const c of edges.values()) if (c === 1) open++;
    const rule = spec.parts.find(r => r.id === node.getExtras().part) || {};   // cap: true / false in the spec overrides the geometry test
    node.setExtras({ ...node.getExtras(), closed: rule.cap === false ? false : (rule.cap === true || open / Math.max(1, edges.size) < 0.03), openEdges: open });
  }
  await out.transform(quantize({ quantizePosition: 14 }), meshopt({ encoder: MeshoptEncoder, level: 'high' }));
  let tris1 = 0; for (const m of out.getRoot().listMeshes()) for (const p of m.listPrimitives()) tris1 += p.getIndices().getCount() / 3;
  const file = path.join(ROOT, 'dissection', 'organs', `${key}.glb`);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  await io.write(file, out);
  const missing = spec.parts.filter(p => !counts.has(p.id) && !p.optional).map(p => p.id);
  console.log(`${key}: ${counts.size} parts, ${report.length} meshes, ${Math.round(tris0)} -> ${Math.round(tris1)} triangles, ${(fs.statSync(file).size / 1024).toFixed(0)} KB${missing.length ? '  MISSING: ' + missing.join(', ') : ''}`);
}

for (const [key, spec] of Object.entries(SPEC)) if (which === 'all' || which === key) await buildOrgan(key, spec);
