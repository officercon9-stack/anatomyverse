#!/usr/bin/env node
/* Put the male pelvic and genital group into the same frame as the app's bones.
 *
 * Why: zanatomy-organs2.glb was exported in Z-Anatomy's raw coordinates
 * ((x, z, -y) of Startup.blend, THIRD_PARTY_ASSETS.md: "exported ... no geometry was
 * altered"). The pelvis fit that every later Z-Anatomy import uses
 *     x' = 1.067 x,  y' = 0.967 y + 0.0581,  z' = 1.067 z + 0.0136
 * (THIRD_PARTY_ASSETS.md "Joints and ligaments"; fitted Z-Anatomy hip bones agree with the
 * app's hip bones to about 2 mm) was never applied to it. Everything later built around those
 * organs (urethra, ejaculatory ducts, scrotum, spermatic cords, testicular vessels) shares the
 * same unfitted frame. Result in the app: prostate below the levator ani and the anal
 * sphincter, bladder below the hip bones, rectum 3 cm below the anal sphincter, penis and
 * testes about 3 cm low and 1.4 cm posterior to the bony pelvis.
 *
 * What this does, for the full and the lite copy of each asset:
 *   - applies exactly that fit, in world space, to every male pelvic/genital node listed
 *     below (head and neck nodes of zanatomy-organs2 are not touched);
 *   - testicular vessels and the genital branch of the genitofemoral nerve run up to the
 *     aorta, renal vein and psoas, which are already in the app frame: the fit is blended
 *     from full (world y <= 0.90 m) to none (y >= 1.00 m), so their upper ends stay put;
 *   - splits the Z-Anatomy corpus cavernosum into the paired body and the left and right crura
 *     (the crura are where the two bodies separate, behind z = +6 mm), and the corpus
 *     spongiosum into body and bulb (the widened part behind z = +5 mm). Faces are only
 *     reassigned; no vertex is moved beyond the fit and no geometry is added;
 *   - keeps node names, materials and quantization; mirrored nodes keep correct winding.
 * Writes <name>-pf.glb next to each source and source/zp_landmarks.json (bulb landmark).
 *
 *   node source/refit_male_pelvis.mjs <site-root>
 * Needs @gltf-transform/core, extensions, functions and meshoptimizer (npm).
 */
import fs from 'node:fs';
import path from 'node:path';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize, quantize, prune } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';

const ROOT = path.resolve(process.argv[2] || '.');
const FIT = v => [1.067 * v[0], 0.967 * v[1] + 0.0581, 1.067 * v[2] + 0.0136];
const AINV = [1 / 1.067, 1 / 0.967, 1 / 1.067];              // inverse-transpose of the diagonal fit
const blendW = y => (y <= 0.90 ? 1 : y >= 1.00 ? 0 : (t => 1 - t * t * (3 - 2 * t))((y - 0.90) / 0.10));
const CRUS_Z = 0.006, BULB_Z = 0.005;

const ASSETS = {
  'zanatomy-organs2': { nodes: ['za2_epididymis_l', 'za2_epididymis_r', 'za2_prostate', 'za2_testis_l', 'za2_testis_r',
    'za2_corpus_cavernosum', 'za2_corpus_spongiosum', 'za2_glans_penis', 'za2_seminal_gland_l', 'za2_seminal_gland_r',
    'za2_urinary_bladder', 'bp_rectum'], split: true, femaleBladderCopy: true },
  'zanatomy-male-urethra': { nodes: '*' },
  'hubmap-ejaculatory-duct': { nodes: '*' },
  'makehuman-scrotum': { nodes: '*' },
  'anatomyverse-scrotum': { nodes: '*' },
  'zanatomy-cord-vessels-nerve': { nodes: '*', blend: true },
};

await MeshoptDecoder.ready; await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });

const m4 = e => e;                                            // column-major 16
const xf = (M, v) => [M[0] * v[0] + M[4] * v[1] + M[8] * v[2] + M[12], M[1] * v[0] + M[5] * v[1] + M[9] * v[2] + M[13], M[2] * v[0] + M[6] * v[1] + M[10] * v[2] + M[14]];
function inv3T(M) {                                           // inverse-transpose of the upper 3x3
  const a = M[0], b = M[4], c = M[8], d = M[1], e = M[5], f = M[9], g = M[2], h = M[6], i = M[10];
  const A = e * i - f * h, B = -(d * i - f * g), C = d * h - e * g, det = a * A + b * B + c * C;
  const inv = [A, -(b * i - c * h), b * f - c * e, B, a * i - c * g, -(a * f - c * d), C, -(a * h - b * g), a * e - b * d].map(x => x / det);
  return { T: [inv[0], inv[3], inv[6], inv[1], inv[4], inv[7], inv[2], inv[5], inv[8]], det };   // rows of inv^T
}
const norm = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };

/* left/right organs share one mesh mirrored by a negative scale: give the node its own copy
   (with its own accessors) before baking, or the shared vertices are transformed twice */
function ownMesh(doc, node) {
  const mesh = node.getMesh(), users = mesh.listParents().filter(p => p.propertyType === 'Node');
  if (users.length < 2) return;
  const copy = doc.createMesh(node.getName());
  for (const p of mesh.listPrimitives()) {
    const q = doc.createPrimitive().setMaterial(p.getMaterial()).setMode(p.getMode());
    for (const s of p.listSemantics()) q.setAttribute(s, p.getAttribute(s).clone());
    if (p.getIndices()) q.setIndices(p.getIndices().clone());
    copy.addPrimitive(q);
  }
  node.setMesh(copy);
}
function bakeAndFit(node, blend, noFit) {
  const W = m4(node.getWorldMatrix()); const { T, det } = inv3T(W);
  for (const prim of node.getMesh().listPrimitives()) {
    const P = prim.getAttribute('POSITION'), N = prim.getAttribute('NORMAL'), I = prim.getIndices();
    for (let k = 0; k < P.getCount(); k++) {
      const w = xf(W, P.getElement(k, [])), wt = noFit ? 0 : blend ? blendW(w[1]) : 1, f = FIT(w);
      P.setElement(k, [w[0] + wt * (f[0] - w[0]), w[1] + wt * (f[1] - w[1]), w[2] + wt * (f[2] - w[2])]);
      if (N) {
        const n = N.getElement(k, []), nw = norm([T[0] * n[0] + T[1] * n[1] + T[2] * n[2], T[3] * n[0] + T[4] * n[1] + T[5] * n[2], T[6] * n[0] + T[7] * n[1] + T[8] * n[2]]);
        const nf = norm(nw.map((x, j) => x * (1 + wt * (AINV[j] - 1))));
        N.setElement(k, nf);
      }
    }
    if (det < 0 && I) {                                         // baking a mirrored node: keep outward winding
      for (let t = 0; t < I.getCount(); t += 3) { const a = I.getScalar(t + 1), b = I.getScalar(t + 2); I.setScalar(t + 1, b); I.setScalar(t + 2, a); }
    }
  }
  node.setTranslation([0, 0, 0]).setRotation([0, 0, 0, 1]).setScale([1, 1, 1]);
}

/* move a subset of faces of node's only primitive into a new node with compact accessors */
function splitFaces(doc, node, pick, newName) {
  const prim = node.getMesh().listPrimitives()[0];
  const P = prim.getAttribute('POSITION'), I = prim.getIndices(), attrs = prim.listSemantics();
  const keep = [], move = [];
  for (let t = 0; t < I.getCount(); t += 3) {
    const ids = [I.getScalar(t), I.getScalar(t + 1), I.getScalar(t + 2)];
    const c = ids.map(i => P.getElement(i, [])).reduce((s, v) => s.map((x, j) => x + v[j] / 3), [0, 0, 0]);
    (pick(c) ? move : keep).push(ids);
  }
  const build = (tris) => {
    const remap = new Map(), order = [];
    for (const tr of tris) for (const i of tr) if (!remap.has(i)) { remap.set(i, order.length); order.push(i); }
    const out = doc.createPrimitive().setMaterial(prim.getMaterial()).setMode(prim.getMode());
    for (const s of attrs) {
      const src = prim.getAttribute(s), n = src.getElementSize(), arr = new Float32Array(order.length * n);
      order.forEach((i, j) => { const e = src.getElement(i, []); for (let q = 0; q < n; q++) arr[j * n + q] = e[q]; });
      out.setAttribute(s, doc.createAccessor().setType(src.getType()).setArray(arr).setBuffer(src.getBuffer()));
    }
    const idx = new Uint32Array(tris.length * 3); tris.forEach((tr, j) => tr.forEach((i, q) => { idx[j * 3 + q] = remap.get(i); }));
    out.setIndices(doc.createAccessor().setType('SCALAR').setArray(idx).setBuffer(I.getBuffer()));
    return out;
  };
  node.setMesh(doc.createMesh(node.getName()).addPrimitive(build(keep)));
  const nn = doc.createNode(newName).setMesh(doc.createMesh(newName).addPrimitive(build(move)));
  doc.getRoot().listScenes()[0].addChild(nn);
  return { kept: keep.length, moved: move.length, node: nn };
}

function primVerts(node) { const P = node.getMesh().listPrimitives()[0].getAttribute('POSITION'); const a = []; for (let k = 0; k < P.getCount(); k++) a.push(P.getElement(k, [])); return a; }

const report = {}; let landmarks = null;
for (const [id, cfg] of Object.entries(ASSETS)) {
  for (const sub of ['', 'lite/']) {
    const src = path.join(ROOT, 'models', sub, id + '.glb'), dst = path.join(ROOT, 'models', sub, id + '-pf.glb');
    const doc = await io.read(src);
    await doc.transform(dequantize());
    const r0 = {};
    const nodes = doc.getRoot().listNodes().filter(n => n.getMesh() && (cfg.nodes === '*' || cfg.nodes.includes(n.getName())));
    const missing = cfg.nodes === '*' ? [] : cfg.nodes.filter(n => !nodes.some(x => x.getName() === n));
    if (missing.length) throw new Error(`${src}: nodes missing ${missing}`);
    if (cfg.femaleBladderCopy) {
      /* The Z-Anatomy bladder comes from a male body. Fitted, it is right for the male pelvis
         but in the female view it runs into the HuBMAP uterus and cervix (which were fitted to
         the app pelvis separately). Keep the bladder exactly as the female view had it, as a
         second node the viewer shows only in the female view. */
      const b = doc.getRoot().listNodes().find(n => n.getName() === 'za2_urinary_bladder');
      const fb = doc.createNode('za2_urinary_bladder_f').setMesh(b.getMesh())
        .setTranslation(b.getTranslation()).setRotation(b.getRotation()).setScale(b.getScale());
      doc.getRoot().listScenes()[0].addChild(fb);
      ownMesh(doc, fb); bakeAndFit(fb, false, true);
      r0.female_bladder_copy = 'za2_urinary_bladder_f (unfitted)';
    }
    for (const n of nodes) {
      if (n.getParentNode && n.getParentNode()) throw new Error(`${n.getName()} has a parent node; not handled`);
      ownMesh(doc, n);
      bakeAndFit(n, !!cfg.blend);
    }
    Object.assign(r0, { refit: nodes.map(n => n.getName()) }); const r = r0;
    if (cfg.split) {
      const cav = doc.getRoot().listNodes().find(n => n.getName() === 'za2_corpus_cavernosum');
      const spo = doc.getRoot().listNodes().find(n => n.getName() === 'za2_corpus_spongiosum');
      const L = splitFaces(doc, cav, c => c[2] < CRUS_Z && c[0] > 0, 'za2_crus_l');
      const R = splitFaces(doc, cav, c => c[2] < CRUS_Z && c[0] <= 0, 'za2_crus_r');
      const B = splitFaces(doc, spo, c => c[2] < BULB_Z, 'za2_bulb');
      r.split = { crus_l: L.moved, crus_r: R.moved, cavernosum_body: R.kept, bulb: B.moved, spongiosum_body: B.kept };
      if (!sub) {
        const bv = primVerts(B.node), zmin = Math.min(...bv.map(v => v[2]));
        const back = bv.filter(v => v[2] < zmin + 0.004), ytop = Math.max(...back.map(v => v[1]));
        landmarks = { frame: 'metres, +Y up, +Z anterior, +X patient left, app world space (after the pelvis fit)',
          source: 'za2_bulb, the posterior part of the Z-Anatomy corpus spongiosum (z < +5 mm), zanatomy-organs2-pf.glb',
          bulb_root: [0, +ytop.toFixed(4), +zmin.toFixed(4)], note: 'posterior-superior end of the bulb, on the perineal membrane' };
      }
    }
    await doc.transform(prune(), quantize());
    await io.write(dst, doc);
    report[sub + id] = { ...r, bytes_in: fs.statSync(src).size, bytes_out: fs.statSync(dst).size };
  }
}
fs.writeFileSync(path.join(ROOT, 'source', 'zp_landmarks.json'), JSON.stringify(landmarks, null, 2) + '\n');
console.log(JSON.stringify(report, null, 1));
console.log(JSON.stringify(landmarks));
