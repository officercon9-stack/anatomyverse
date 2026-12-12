/* 3D Anatomy: Dissection viewer.
 * Organ models cut by a movable plane, with solid cut faces (stencil caps), textbook-style labels
 * with leader lines, a parts list with layers, and blood, nerve and lymph supply for every part.
 * Bundled by source/dissection/build_viewer.sh into dissection/viewer.js (three.js r170, MIT).
 */
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const CSS = `
.dx-root{position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;background:var(--av-bg,#0f2149);color:var(--av-text,#f3f7ff);font:14px/1.35 Inter,system-ui,-apple-system,'Segoe UI',Roboto,'Noto Sans',Arial,sans-serif;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}
.dx-top{display:flex;align-items:center;gap:8px;padding:8px 10px;border-bottom:1px solid var(--av-border,#2a4785);min-height:48px}
.dx-top h1{font-size:16px;line-height:1.25;font-weight:650;margin:0;flex:1;min-width:0;overflow-wrap:anywhere;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.dx-root button,.dx-root input{font-family:inherit}
.dx-btn{appearance:none;border:1px solid var(--av-border,#2a4785);background:var(--av-surface,#183166);color:inherit;border-radius:10px;padding:7px 11px;font:inherit;font-size:13px;cursor:pointer;white-space:nowrap}
.dx-btn[aria-pressed=true]{background:var(--av-accent,#176bff);border-color:var(--av-accent,#176bff);color:#fff}
.dx-btn:focus-visible{outline:2px solid var(--av-focus,#00e5ff);outline-offset:1px}
.dx-icon{width:38px;height:38px;padding:0;display:grid;place-items:center;font-size:20px;line-height:1}
.dx-organs{display:flex;gap:6px;overflow-x:auto;padding:8px 10px 0;scrollbar-width:none}
.dx-organs::-webkit-scrollbar{display:none}
.dx-stage{position:relative;flex:1;min-height:0;background:#f5f1e8;overflow:hidden;touch-action:none}
.dx-stage canvas{display:block;width:100%;height:100%}
.dx-svg{position:absolute;inset:0;pointer-events:none}
.dx-lab{position:absolute;color:#1d1d1d;font-size:11.5px;box-sizing:border-box;font-weight:560;line-height:1.15;padding:1px 3px;border-radius:4px;cursor:pointer;transition:opacity .15s;text-shadow:0 0 3px #f5f1e8,0 0 3px #f5f1e8}
.dx-lab.l{text-align:right}
.dx-lab.sel{background:#1d1d1d;color:#fff;text-shadow:none}
.dx-stage.moving .dx-lab,.dx-stage.moving .dx-svg{opacity:0}
.dx-msg{position:absolute;inset:0;display:grid;place-items:center;color:#444;font-size:14px;text-align:center;padding:20px}
.dx-tip{position:absolute;left:8px;bottom:6px;color:#6b6457;font-size:11px;pointer-events:none}
.dx-main{flex:1;min-height:0;display:flex;flex-direction:column}
.dx-panel{border-top:1px solid var(--av-border,#2a4785);background:var(--av-bg-elevated,#142a5a);max-height:42vh;display:flex;flex-direction:column}
@media (min-width:900px){.dx-main{flex-direction:row}.dx-panel{max-height:none;width:380px;flex:none;border-top:0;border-left:1px solid var(--av-border,#2a4785)}.dx-row{flex-wrap:wrap}}
.dx-row{display:flex;flex-wrap:wrap;gap:5px;align-items:center;padding:6px 10px}
.dx-row .dx-btn{padding:5px 9px;font-size:12.5px;border-radius:9px}
@media (max-width:899px){.dx-panel{overflow-y:auto;overscroll-behavior:contain}.dx-panel>.dx-body{flex-shrink:0;overflow:visible}.dx-tabs{position:sticky;top:0;z-index:1;background:var(--av-bg-elevated,#142a5a)}}
.dx-row::-webkit-scrollbar{display:none}
.dx-slider{display:flex;align-items:center;gap:8px;padding:0 12px 6px;font-size:12px;color:var(--av-text-muted,#bccaeb)}
.dx-slider input{flex:1;accent-color:var(--av-cyan,#00e5ff)}
.dx-tabs{display:flex;border-top:1px solid var(--av-border,#2a4785)}
.dx-tabs button{flex:1;appearance:none;background:none;border:0;color:var(--av-text-muted,#bccaeb);font:inherit;font-size:13px;padding:9px 4px;border-bottom:2px solid transparent;cursor:pointer}
.dx-tabs button[aria-selected=true]{color:var(--av-text,#fff);border-bottom-color:var(--av-cyan,#00e5ff)}
.dx-body{overflow-y:auto;padding:4px 12px 14px;min-height:0}
.dx-body h3{font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:var(--av-text-faint,#8fa1c9);margin:12px 0 4px}
.dx-body p{margin:4px 0}
.dx-grp{margin:10px 0 2px;display:flex;align-items:center;gap:8px;font-size:12px;color:var(--av-text-faint,#8fa1c9);text-transform:uppercase;letter-spacing:.04em}
.dx-grp button{margin-left:auto}
.dx-part{display:flex;align-items:center;gap:8px;padding:6px 4px;border-radius:8px;cursor:pointer}
.dx-part.sel{background:var(--av-surface-2,#1e3a76)}
.dx-part .sw{width:12px;height:12px;border-radius:3px;flex:none;border:1px solid rgba(0,0,0,.25)}
.dx-part .nm{flex:1;min-width:0}
.dx-part .eye{appearance:none;background:none;border:0;color:var(--av-text-muted,#bccaeb);font-size:12px;padding:4px 6px;cursor:pointer}
.dx-part.off .nm{opacity:.45;text-decoration:line-through}
.dx-sup{display:grid;grid-template-columns:auto 1fr;gap:4px 10px;margin:6px 0}
.dx-sup dt{color:var(--av-text-faint,#8fa1c9);font-size:12px}
.dx-sup dd{margin:0}
.dx-card{border:1px solid var(--av-border,#2a4785);background:var(--av-surface,#183166);border-radius:12px;padding:10px 12px;margin:8px 0}
.dx-card h2{font-size:15px;margin:0 0 4px}
.dx-step{display:flex;align-items:center;gap:8px;padding:8px 10px 0}
.dx-step b{font-size:13px;flex:1;min-width:0}
.dx-step small{color:var(--av-text-faint,#8fa1c9);font-size:11.5px;white-space:nowrap}
.dx-steptext{padding:4px 12px 0;font-size:12.5px;color:var(--av-text-muted,#bccaeb);max-height:6.9em;overflow-y:auto;overflow-wrap:anywhere;flex:none}
.dx-panel>*{flex-shrink:0}.dx-panel>.dx-body{flex-shrink:1}
.dx-mag{background:var(--av-grad-violet,#9b4dff)!important;border-color:transparent!important;color:#fff!important}
.dx-scale{position:absolute;right:8px;top:8px;background:rgba(255,255,255,.85);color:#333;font-size:11px;padding:3px 7px;border-radius:6px;pointer-events:none}
.dx-note{font-size:11.5px;color:var(--av-text-faint,#8fa1c9);margin-top:10px}
.dx-pick{flex:1;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:4px 14px 24px}
.dx-intro{margin:0 0 4px;color:var(--av-text-muted,#bccaeb);font-size:13px}
.dx-sec{margin:18px 2px 8px;font-size:12px;font-weight:650;letter-spacing:.05em;text-transform:uppercase;color:var(--av-text-faint,#8fa1c9)}
.dx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));grid-auto-rows:auto;gap:10px;align-items:stretch}
.dx-tile{appearance:none;box-sizing:border-box;text-align:left;border:1px solid var(--av-border,#2a4785);background:var(--av-glass,#183166);color:inherit;border-radius:14px;padding:12px;font:inherit;cursor:pointer;height:auto;min-height:0;max-height:none;overflow:visible;white-space:normal;display:flex;flex-direction:column;align-items:flex-start;gap:4px;min-width:0}
.dx-tile:focus-visible{outline:2px solid var(--av-focus,#00e5ff);outline-offset:2px}
.dx-tile b{display:block;font-size:15px;line-height:1.25;overflow-wrap:anywhere;hyphens:auto}
.dx-tile span{display:block;font-size:12.5px;line-height:1.35;color:var(--av-text-muted,#bccaeb);overflow-wrap:anywhere}
.dx-tile i{font-style:normal;font-size:26px;line-height:1}
.dx-tile em{font-style:normal;font-size:11px;color:var(--av-text-faint,#8fa1c9);margin-top:2px}
`;

const PAPER = 0xf5f1e8;
const ORDER_BASE = 10;
const BODY_UP = new THREE.Vector3(0, 1, 0);          // model frame: +x body left, +y superior, +z anterior
const BODY_ANT = new THREE.Vector3(0, 0, 1);

let cssDone = false;
function el(tag, cls, text) { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
function esc(s) { return String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
function hexCss(c) { return '#' + c.getHexString(THREE.SRGBColorSpace); }

export function mountDissection(host, opts) {
  if (!cssDone) { const s = el('style'); s.textContent = CSS; document.head.appendChild(s); cssDone = true; }
  const { data, base, organ: organId, go, close } = opts;
  const root = el('div', 'dx-root'); root.setAttribute('role', 'dialog'); root.setAttribute('aria-label', 'Dissection');
  host.appendChild(root);
  let disposed = false, view = null;

  function header(title, back) {
    const top = el('div', 'dx-top');
    const b = el('button', 'dx-btn dx-icon', '‹'); b.setAttribute('aria-label', back ? 'Back to organs' : 'Close dissection');
    b.onclick = back ? () => go('') : close;
    top.appendChild(b); const h = el('h1', null, title); top.appendChild(h);
    root.appendChild(top); return top;
  }

  if (!organId || !data.organs[organId]) {
    header('Dissection', false);
    const pick = el('div', 'dx-pick');
    pick.appendChild(el('p', 'dx-intro', data.intro));
    const subs = {}; for (const o of Object.values(data.organs)) if (o.parent) subs[o.parent] = (subs[o.parent] || 0) + 1;
    const sections = data.sections || [{ id: undefined, name: '' }];
    for (const sec of sections) {
      const items = Object.entries(data.organs).filter(([, o]) => !o.parent && (sec.id === undefined || o.system === sec.id));
      if (!items.length) continue;
      if (sec.name) pick.appendChild(el('h2', 'dx-sec', sec.name));
      const grid = el('div', 'dx-grid');
      for (const [id, o] of items) {
        const t = el('button', 'dx-tile');
        t.innerHTML = `<i aria-hidden="true">${o.icon || ''}</i><b>${esc(o.name)}</b><span>${esc(o.tagline)}</span>` + (subs[id] ? `<em>+ ${subs[id]} magnified view${subs[id] > 1 ? 's' : ''}</em>` : '');
        t.onclick = () => go(id); grid.appendChild(t);
      }
      pick.appendChild(grid);
    }
    root.appendChild(pick);
    return { destroy() { disposed = true; root.remove(); } };
  }

  const organ = data.organs[organId];
  header(organ.parent ? organ.name : organ.name + ' dissection', true);
  const chips = el('div', 'dx-organs');
  for (const [id, o] of Object.entries(data.organs)) {
    if (o.parent) continue;
    const c = el('button', 'dx-btn', o.short || o.name); c.setAttribute('aria-pressed', String(id === organId || id === organ.parent));
    c.onclick = () => { if (id !== organId) go(id); }; chips.appendChild(c);
  }
  root.appendChild(chips);
  const main = el('div', 'dx-main'); root.appendChild(main);
  const stage = el('div', 'dx-stage'); main.appendChild(stage);
  const msg = el('div', 'dx-msg', 'Loading the ' + organ.name.toLowerCase() + '…'); stage.appendChild(msg);
  const panel = el('div', 'dx-panel'); main.appendChild(panel);

  view = new OrganView(stage, panel, organ, base, msg, go); window.__dxView = view;
  return { destroy() { disposed = true; view && view.dispose(); root.remove(); } };
}

class OrganView {
  constructor(stage, panel, organ, base, msg, go) {
    this.stage = stage; this.panel = panel; this.organ = organ; this.msg = msg; this.go = go;
    this.ghost = new Set(); this.explode = 0; this.stepIdx = -1;
    this.parts = new Map();           // id -> {id, info, mesh, stencilB, stencilF, cap, color, visible, centroid, points}
    this.sel = null; this.labelsOn = true; this.cutOn = organ.cut !== false; this.planeIdx = 0; this.depth = 0; this.tab = 'parts';
    const r = this.renderer = new THREE.WebGLRenderer({ antialias: true, stencil: true, preserveDrawingBuffer: false });
    r.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    r.localClippingEnabled = true;
    r.setClearColor(PAPER, 1);
    r.outputColorSpace = THREE.SRGBColorSpace;
    stage.insertBefore(r.domElement, stage.firstChild);
    this.svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); this.svg.setAttribute('class', 'dx-svg'); stage.appendChild(this.svg);
    this.labLayer = el('div'); stage.appendChild(this.labLayer);
    const tip = el('div', 'dx-tip', 'Drag to turn · pinch to zoom · tap a part'); stage.appendChild(tip);
    if (organ.scaleNote) stage.appendChild(el('div', 'dx-scale', organ.scaleNote));
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(30, 1, 0.001, 10);
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8078, 1.6));
    const key = this.key = new THREE.DirectionalLight(0xffffff, 1.6); this.camera.add(key); key.position.set(0.4, 0.6, 1);
    this.scene.add(this.camera);
    this.clip = new THREE.Plane(new THREE.Vector3(0, 0, -1), 0);
    this.controls = new OrbitControls(this.camera, r.domElement);
    this.controls.enableDamping = true; this.controls.dampingFactor = 0.12; this.controls.rotateSpeed = 0.8;
    this.controls.addEventListener('start', () => { this.moving = true; this.stage.classList.add('moving'); });
    this.controls.addEventListener('change', () => this.requestRender());
    this.controls.addEventListener('end', () => { this.moving = false; this.labelsSoon(250); });
    this.idTarget = new THREE.WebGLRenderTarget(4, 4, { depthBuffer: true, stencilBuffer: true });
    this.onResize = () => this.resize(); window.addEventListener('resize', this.onResize);
    this.ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(this.onResize) : null; this.ro && this.ro.observe(stage);
    this.bindTap();
    this.load(base + organ.model).catch(e => { console.error(e); this.msg.textContent = 'Could not load the model. Check your connection and try again.'; });
  }

  async load(url) {
    const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder);
    const gltf = await loader.loadAsync(url);
    if (this.dead) return;
    gltf.scene.updateMatrixWorld(true);
    const byPart = new Map();
    gltf.scene.traverse(o => {
      if (!o.isMesh) return;
      const id = (o.userData && o.userData.part) || o.name.split('#')[0];
      const g = o.geometry.clone();
      for (const k of Object.keys(g.attributes)) if (k !== 'position') g.deleteAttribute(k);
      // quantized (integer) positions: expand to float BEFORE applying the node matrix, or the result is rounded
      if (g.attributes.position.normalized || !(g.attributes.position.array instanceof Float32Array)) {
        const a = g.attributes.position, f = new Float32Array(a.count * 3);
        for (let i = 0; i < a.count; i++) { f[3 * i] = a.getX(i); f[3 * i + 1] = a.getY(i); f[3 * i + 2] = a.getZ(i); }
        g.setAttribute('position', new THREE.BufferAttribute(f, 3));
      }
      g.applyMatrix4(o.matrixWorld);
      const e = byPart.get(id) || { geos: [], mat: o.material, closed: true };
      e.geos.push(g); if (o.userData && o.userData.closed === false) e.closed = false; byPart.set(id, e);
    });
    // frame: centre the organ on its core parts
    const box = new THREE.Box3();
    const frameIds = this.organ.frame || [...byPart.keys()];
    for (const id of frameIds) { const e = byPart.get(id); if (e) for (const g of e.geos) { g.computeBoundingBox(); box.union(g.boundingBox); } }
    this.centre = box.getCenter(new THREE.Vector3());
    const bs = box.getSize(new THREE.Vector3()); this.radius = Math.max(bs.x, bs.y, bs.z) * 0.62;
    const info = this.organ.parts;
    let k = 0;
    for (const [id, e] of byPart) {
      const geo = e.geos.length > 1 ? mergeGeometries(e.geos, false) : e.geos[0];
      geo.translate(-this.centre.x, -this.centre.y, -this.centre.z);
      geo.computeVertexNormals(); geo.computeBoundingBox(); geo.computeBoundingSphere();
      const src = e.mat; const color = src.color.clone(); const opacity = src.opacity ?? 1;
      const transparent = opacity < 0.99;
      const mat = new THREE.MeshStandardMaterial({ color, roughness: src.roughness ?? 0.6, metalness: 0, side: THREE.DoubleSide, clippingPlanes: [this.clip], transparent, opacity, depthWrite: !transparent });
      const mesh = new THREE.Mesh(geo, mat); mesh.renderOrder = transparent ? 900 : 0; mesh.userData.part = id;
      this.scene.add(mesh);
      const p = { id, k: ++k, info: info[id] || { name: id }, mesh, color, transparent, _op: opacity, closed: e.closed, visible: true, vol: 0 };
      const s = geo.boundingBox.getSize(new THREE.Vector3()); p.vol = s.x * s.y * s.z;
      p.centroid = geo.boundingSphere.center.clone();
      p.dir = p.centroid.clone(); if (p.dir.lengthSq() > 1e-12) p.dir.normalize();
      this.parts.set(id, p);
    }
    this.buildCaps();
    for (const id of this.organ.hidden || []) { const p = this.parts.get(id); if (p) p.visible = false; }
    this.applyVisibility();
    this.msg.remove();
    this.buildPanel();
    this.setPlane(0, true);
    if (this.organ.steps && this.organ.steps.length) this.setStep(0);
    this.resize();
  }

  /* solid cut faces: for every closed part, count the surfaces behind the plane in the stencil buffer (parity) and
     fill the plane where the count is odd. Larger parts are capped first so inner parts paint over them. */
  buildCaps() {
    const capGeo = new THREE.PlaneGeometry(this.radius * 8, this.radius * 8);
    const list = [...this.parts.values()].filter(p => p.closed).sort((a, b) => b.vol - a.vol);
    list.forEach((p, i) => {
      const order = ORDER_BASE + i * 3;
      // parity of surfaces behind each pixel (invert per surface), so the winding of the triangles does not matter
      const ms = new THREE.MeshBasicMaterial({ depthWrite: false, depthTest: false, colorWrite: false, stencilWrite: true, stencilFunc: THREE.AlwaysStencilFunc, clippingPlanes: [this.clip],
        side: THREE.DoubleSide, stencilFail: THREE.InvertStencilOp, stencilZFail: THREE.InvertStencilOp, stencilZPass: THREE.InvertStencilOp });
      const sb = new THREE.Mesh(p.mesh.geometry, ms); sb.renderOrder = order;
      const sf = { visible: false, position: new THREE.Vector3() };
      const capColor = p.color.clone(); if (p.transparent) capColor.lerp(new THREE.Color(1, 1, 1), 0.35); else capColor.multiplyScalar(0.92);
      const mc = new THREE.MeshLambertMaterial({ color: capColor, stencilWrite: true, stencilRef: 0, stencilFunc: THREE.NotEqualStencilFunc, stencilFail: THREE.ReplaceStencilOp, stencilZFail: THREE.ReplaceStencilOp, stencilZPass: THREE.ReplaceStencilOp, depthFunc: THREE.LessEqualDepth, side: THREE.DoubleSide });
      const cap = new THREE.Mesh(capGeo, mc); cap.renderOrder = order + 1; cap.userData.part = p.id;
      cap.onAfterRender = r => r.clearStencil();
      this.scene.add(sb, cap);
      p.stencilB = sb; p.stencilF = sf; p.cap = cap;
    });
  }

  /* ---------- planes ---------- */
  partPoint(spec) {
    // "part" -> centroid; "apex:part:from" -> vertex of part farthest from centroid of "from"
    if (Array.isArray(spec)) return new THREE.Vector3(...spec).sub(this.centre);
    const [kind, a, b] = spec.split(':');
    if (kind !== 'apex') { const p = this.parts.get(spec); return p ? this.meanOf(p) : new THREE.Vector3(); }
    const p = this.parts.get(a), from = this.meanOf(this.parts.get(b));
    const pos = p.mesh.geometry.attributes.position; const v = new THREE.Vector3(), best = new THREE.Vector3(); let bd = -1;
    for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i); const d = v.distanceToSquared(from); if (d > bd) { bd = d; best.copy(v); } }
    return best;
  }
  meanOf(p) {
    if (!p) return new THREE.Vector3();
    if (p._mean) return p._mean.clone();
    const pos = p.mesh.geometry.attributes.position, m = new THREE.Vector3(), v = new THREE.Vector3();
    for (let i = 0; i < pos.count; i++) m.add(v.fromBufferAttribute(pos, i));
    p._mean = m.divideScalar(pos.count); return p._mean.clone();
  }
  pca(ids) {
    const pts = []; const v = new THREE.Vector3();
    for (const id of ids) { const p = this.parts.get(id); if (!p) continue; const pos = p.mesh.geometry.attributes.position; for (let i = 0; i < pos.count; i += 3) pts.push(v.fromBufferAttribute(pos, i).clone()); }
    const m = new THREE.Vector3(); pts.forEach(p => m.add(p)); m.divideScalar(pts.length);
    const C = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (const p of pts) { const d = [p.x - m.x, p.y - m.y, p.z - m.z]; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) C[i][j] += d[i] * d[j]; }
    // power iteration with deflation for the 3 axes
    const axes = []; let A = C.map(r => r.slice());
    for (let n = 0; n < 3; n++) {
      let x = new THREE.Vector3(1, 0.7, 0.3).normalize();
      for (let it = 0; it < 80; it++) { const y = new THREE.Vector3(A[0][0] * x.x + A[0][1] * x.y + A[0][2] * x.z, A[1][0] * x.x + A[1][1] * x.y + A[1][2] * x.z, A[2][0] * x.x + A[2][1] * x.y + A[2][2] * x.z); if (y.lengthSq() < 1e-20) break; x = y.normalize(); }
      for (const a of axes) x.addScaledVector(a, -x.dot(a)); x.normalize();
      const lam = x.x * (A[0][0] * x.x + A[0][1] * x.y + A[0][2] * x.z) + x.y * (A[1][0] * x.x + A[1][1] * x.y + A[1][2] * x.z) + x.z * (A[2][0] * x.x + A[2][1] * x.y + A[2][2] * x.z);
      A = A.map((r, i) => r.map((c, j) => c - lam * x.getComponent(i) * x.getComponent(j)));
      axes.push(x);
    }
    return { mean: m, axes };
  }
  resolvePlane(spec) {
    let n, p;
    if (spec.type === 'pca') { const r = this.pca(spec.parts); n = r.axes[spec.axis ?? 2].clone(); p = spec.through ? this.partPoint(spec.through) : r.mean; }
    else if (spec.type === 'points') {
      const [a, b, c] = spec.points.map(s => this.partPoint(s));
      n = new THREE.Vector3().subVectors(b, a).cross(new THREE.Vector3().subVectors(c, a)).normalize(); p = a.clone().add(b).add(c).divideScalar(3);
    } else if (spec.type === 'axis-points') {          // plane containing the line a->b, as close as possible to containing `with`
      const a = this.partPoint(spec.points[0]), b = this.partPoint(spec.points[1]);
      const ax = new THREE.Vector3().subVectors(b, a).normalize(); const w = new THREE.Vector3(...spec.contains);
      n = new THREE.Vector3().crossVectors(ax, w).normalize(); p = a.clone().add(b).multiplyScalar(0.5);
    } else if (spec.type === 'normal-points') {        // plane perpendicular to a->b through a point along it
      const a = this.partPoint(spec.points[0]), b = this.partPoint(spec.points[1]);
      n = new THREE.Vector3().subVectors(b, a).normalize(); p = a.clone().lerp(b, spec.at ?? 0.5);
    } else { n = new THREE.Vector3(...spec.normal).normalize(); p = spec.through ? this.partPoint(spec.through) : new THREE.Vector3(); }
    if (spec.toward) { const t = new THREE.Vector3(...spec.toward); if (n.dot(t) < 0) n.negate(); }
    const up = new THREE.Vector3(...(spec.up || [0, 1, 0]));
    up.addScaledVector(n, -up.dot(n)); if (up.lengthSq() < 1e-6) up.copy(BODY_ANT).addScaledVector(n, -BODY_ANT.dot(n)); up.normalize();
    // distance range of the organ along n, for the depth slider
    let lo = 1e9, hi = -1e9; const v = new THREE.Vector3();
    for (const id of this.organ.frame || [...this.parts.keys()]) { const q = this.parts.get(id); if (!q) continue; const pos = q.mesh.geometry.attributes.position; for (let i = 0; i < pos.count; i += 7) { const d = v.fromBufferAttribute(pos, i).sub(p).dot(n); lo = Math.min(lo, d); hi = Math.max(hi, d); } }
    return { n, p, up, lo, hi };
  }
  setPlane(i, reframe) {
    this.planeIdx = i; const spec = (this.organ.planes && this.organ.planes[i]) || { type: 'axis', normal: [0, 0, 1], toward: [0, 0, 1] }; this.plane = this.resolvePlane(spec);
    this.depth = 0; if (this.depthInput) { this.depthInput.value = '0'; }
    this.updateClip();
    if (reframe) this.frameView(); else this.frameView();
    this.paintControls();
  }
  updateClip() {
    const { n, p, lo, hi } = this.plane;
    const off = this.depth >= 0 ? this.depth * hi * 0.92 : -this.depth * lo * 0.92;
    const q = p.clone().addScaledVector(n, off);
    if (this.cutOn) this.clip.setFromNormalAndCoplanarPoint(n.clone().negate(), q);
    else this.clip.set(new THREE.Vector3(0, 0, -1), 1e3);
    // caps lie on the plane, facing the viewer
    const quat = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), n);
    for (const pt of this.parts.values()) if (pt.cap) { pt.cap.position.copy(q); pt.cap.quaternion.copy(quat); pt.cap.visible = this.cutOn && pt.visible; }
    this.requestRender(); this.labelsSoon(60);
  }
  // centre and distance factor that frame the given parts; size = how far their box reaches across the view
  // direction, so an end-on view of a long part frames its cross-section
  focusFrame(ids, d) {
    const b = new THREE.Box3(); for (const id of ids) { const q = this.parts.get(id); if (q) { q.mesh.geometry.computeBoundingBox(); b.union(q.mesh.geometry.boundingBox); } }
    if (b.isEmpty()) return null;
    const tgt = b.getCenter(new THREE.Vector3()), dn = d.clone().normalize(); let r = 0;
    for (let k = 0; k < 8; k++) { const c = new THREE.Vector3(k & 1 ? b.max.x : b.min.x, k & 2 ? b.max.y : b.min.y, k & 4 ? b.max.z : b.min.z).sub(tgt); r = Math.max(r, c.sub(dn.clone().multiplyScalar(c.dot(dn))).length()); }
    return { tgt, scale: Math.max(0.12, 1.35 * r / this.radius) };
  }
  frameView() {
    const { n, up } = this.plane;
    let dist = this.fitDistance(); const tgt = new THREE.Vector3();
    const spec = this.organ.planes && this.organ.planes[this.planeIdx];
    if (this.cutOn && spec && spec.focus) {   // a plane may frame its own cut (e.g. across a long limb, seen end-on)
      const f = this.focusFrame(spec.focus, n); if (f) { tgt.copy(f.tgt); dist *= f.scale; }
      if (spec.zoom) dist /= spec.zoom;
    }
    this.controls.target.copy(tgt);
    this.camera.up.copy(up);
    this.camera.position.copy(tgt).addScaledVector(n, dist);
    this.camera.lookAt(tgt); this.controls.update();
    this.requestRender(); this.labelsSoon(80);
  }
  fitDistance() {
    const w = this.stage.clientWidth || 360, h = this.stage.clientHeight || 400;
    // leave room on both sides for labels: the organ takes about 55% of the width on a phone
    const frac = w < 600 ? 0.5 : 0.62;
    const vfov = THREE.MathUtils.degToRad(this.camera.fov);
    const needH = this.radius / Math.tan(vfov / 2) / 0.9;
    const hfov = 2 * Math.atan(Math.tan(vfov / 2) * (w / h));
    const needW = this.radius / Math.tan(hfov / 2) / frac;
    return Math.max(needH, needW) * (this.organ.zoom || 1);
  }

  /* ---------- rendering ---------- */
  resize() {
    const w = this.stage.clientWidth, h = this.stage.clientHeight; if (!w || !h) return;
    this.renderer.setSize(w, h, false); this.camera.aspect = w / h; this.camera.near = this.radius * 0.02 || 0.001; this.camera.far = (this.radius || 1) * 40; this.camera.updateProjectionMatrix();
    this.svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
    this.requestRender(); this.labelsSoon(120);
  }
  requestRender() {
    if (this.raf || this.dead) return;
    this.raf = requestAnimationFrame(() => { this.raf = 0; const more = this.controls.update(); this.renderer.render(this.scene, this.camera); if (more || this.moving) this.requestRender(); });
  }
  applyVisibility() {
    for (const p of this.parts.values()) {
      const dim = this.sel && this.isolate && this.sel !== p.id;
      p.mesh.visible = p.visible && !dim;
      const gh = this.ghost.has(p.id) && this.sel !== p.id;
      const m = p.mesh.material;
      if (gh !== !!p._gh) {
        p._gh = gh;
        if (gh) { m.transparent = true; m.opacity = 0.16; m.depthWrite = false; p.mesh.renderOrder = 950; }
        else { m.transparent = p.transparent; m.opacity = p.transparent ? p._op : 1; m.depthWrite = !p.transparent; p.mesh.renderOrder = p.transparent ? 900 : 0; }
        m.needsUpdate = true;
      }
      if (p.stencilB) { p.stencilB.visible = p.stencilF.visible = p.mesh.visible && !gh; p.cap.visible = this.cutOn && p.mesh.visible && !gh; }
      const off = p.dir.clone().multiplyScalar(this.explode * this.radius * 0.9);
      p.mesh.position.copy(off); if (p.stencilB) { p.stencilB.position.copy(off); p.stencilF.position.copy(off); }
      m.emissive && m.emissive.setHex(this.sel === p.id ? 0x5a3a00 : 0x000000);
      if (p.cap) p.cap.material.emissive && p.cap.material.emissive.setHex(this.sel === p.id ? 0x5a3a00 : 0x000000);
    }
    this.requestRender(); this.labelsSoon(60);
  }

  /* ID pass: every visible part drawn in a flat colour that encodes its number (caps too). */
  renderIds(w, h, viewOffset, mode = 'opaque') {
    const t = this.idTarget; if (t.width !== w || t.height !== h) t.setSize(w, h);
    const swapped = [], front = mode === 'front';
    const depthOnly = this._depthOnly ||= new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide, clippingPlanes: [this.clip] });
    for (const p of this.parts.values()) {
      const c = new THREE.Color((p.k & 255) / 255, ((p.k >> 8) & 255) / 255, 0);
      const see = p.transparent && !p._gh;
      if (p.mesh.visible) {
        swapped.push([p.mesh, p.mesh.material, p.mesh.visible, p.mesh.renderOrder]);
        p.mesh.material = p._idm ||= new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide, clippingPlanes: [this.clip] });
        if (p._gh) p.mesh.visible = false;
        else if (!front && see) p.mesh.visible = false;                         // opaque pass: skip see-through parts
        else if (front && !see) p.mesh.material = depthOnly;                    // front pass: solid parts only hide what is behind them
        if (front && see) p.mesh.renderOrder = 2000;                            // after every solid part and cut face
      }
      if (p.cap) {
        swapped.push([p.cap, p.cap.material, p.cap.visible, p.cap.renderOrder]);
        p.cap.material = front ? (p._idcd ||= new THREE.MeshBasicMaterial({ colorWrite: false, stencilWrite: true, stencilRef: 0, stencilFunc: THREE.NotEqualStencilFunc, stencilFail: THREE.ReplaceStencilOp, stencilZFail: THREE.ReplaceStencilOp, stencilZPass: THREE.ReplaceStencilOp, depthFunc: THREE.LessEqualDepth, side: THREE.DoubleSide }))
          : (p._idc ||= new THREE.MeshBasicMaterial({ color: c, stencilWrite: true, stencilRef: 0, stencilFunc: THREE.NotEqualStencilFunc, stencilFail: THREE.ReplaceStencilOp, stencilZFail: THREE.ReplaceStencilOp, stencilZPass: THREE.ReplaceStencilOp, depthFunc: THREE.LessEqualDepth, side: THREE.DoubleSide }));
      }
    }
    const r = this.renderer, oldClear = r.getClearColor(new THREE.Color()), oldA = r.getClearAlpha(), oldPR = r.getPixelRatio();
    const oldCS = r.outputColorSpace, oldTM = r.toneMapping;
    r.setClearColor(0x000000, 1);
    const cam = this.camera;
    if (viewOffset) cam.setViewOffset(...viewOffset); cam.updateProjectionMatrix();
    r.setRenderTarget(t); r.clear(true, true, true); r.render(this.scene, cam); r.setRenderTarget(null);
    if (viewOffset) { cam.clearViewOffset(); cam.updateProjectionMatrix(); }
    const buf = new Uint8Array(w * h * 4); r.readRenderTargetPixels(t, 0, 0, w, h, buf);
    r.setClearColor(oldClear, oldA); r.outputColorSpace = oldCS; r.toneMapping = oldTM; r.setPixelRatio(oldPR);
    for (const [o, m, v, ro] of swapped) { o.material = m; o.visible = v; o.renderOrder = ro; }
    return buf;
  }
  idAt(buf, i) { return buf[4 * i] + (buf[4 * i + 1] << 8); }
  partByK(k) { for (const p of this.parts.values()) if (p.k === k) return p; return null; }

  checkLabels() {
    const out = []; if (!this._ids || !this.lastLabels) return out;
    const { idO, idF } = this._ids;
    for (const c of this.lastLabels) {
      const see = c.p.transparent && !c.p._gh, k = c.p.k, here = see && idF[c.i] === k ? k : idO[c.i];   // see-through parts may sit on their own (solid) cut face
      if (here !== k) out.push({ label: c.p.info.label || c.p.info.name, problem: 'dot not on its part', on: (this.partByK(here) || {}).id || 'nothing' });
      else if (!see && idF[c.i] && idF[c.i] !== k) out.push({ label: c.p.info.label || c.p.info.name, problem: 'dot behind a see-through part', on: this.partByK(idF[c.i]).id, soft: true });
    }
    return out;
  }
  labelsSoon(ms) { clearTimeout(this.lt); this.lt = setTimeout(() => { if (!this.moving && !this.dead) this.layoutLabels(); }, ms); }

  layoutLabels() {
    this.svg.innerHTML = ''; this.labLayer.innerHTML = '';
    this.stage.classList.remove('moving');
    if (!this.labelsOn || !this.parts.size) return;
    const W = this.stage.clientWidth, H = this.stage.clientHeight; if (!W || !H) return;
    const s = Math.min(1, 300 / Math.max(W, H)); const w = Math.max(8, Math.round(W * s)), h = Math.max(8, Math.round(H * s));
    this.renderer.render(this.scene, this.camera);
    const N = w * h;
    const ids = buf => { const a = new Int32Array(N); for (let i = 0; i < N; i++) a[i] = this.idAt(buf, i); return a; };
    const dist = id => {   // distance to the edge of each region (chamfer), rows bottom-up in the buffer
      const d = new Float32Array(N), INF = 1e9;
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const i = y * w + x; if (!id[i]) { d[i] = 0; continue; }
        const edge = x === 0 || y === 0 || x === w - 1 || y === h - 1 || id[i - 1] !== id[i] || id[i + 1] !== id[i] || id[i - w] !== id[i] || id[i + w] !== id[i];
        d[i] = edge ? 1 : INF;
      }
      for (let y = 1; y < h; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x; if (d[i] <= 1) continue; d[i] = Math.min(d[i], d[i - 1] + 1, d[i - w] + 1, d[i - w - 1] + 1.4, d[i - w + 1] + 1.4); }
      for (let y = h - 2; y >= 0; y--) for (let x = w - 2; x > 0; x--) { const i = y * w + x; if (d[i] <= 1) continue; d[i] = Math.min(d[i], d[i + 1] + 1, d[i + w] + 1, d[i + w + 1] + 1.4, d[i + w - 1] + 1.4); }
      return d;
    };
    const idO = ids(this.renderIds(w, h, null, 'opaque'));
    const hasSee = [...this.parts.values()].some(p => p.transparent && !p._gh && p.mesh.visible);
    const idF = hasSee ? ids(this.renderIds(w, h, null, 'front')) : new Int32Array(N);
    const dO = dist(idO), dF = hasSee ? dist(idF) : null;
    const best = new Map(); let minX = W, maxX = 0;
    // solid parts: prefer places not covered by a see-through part; see-through parts: only where they are in front,
    // preferring places with nothing solid behind them, so the dot never lands on another structure
    const take = (id, d, other, coveredWeight) => {
      for (let i = 0; i < N; i++) {
        const k = id[i]; if (!k) continue; const x = i % w; minX = Math.min(minX, x); maxX = Math.max(maxX, x);
        const sc = d[i] * (other[i] ? coveredWeight : 1);
        const b = best.get(k) || { k, area: 0, d: 0, sc: 0, i: 0 }; b.area++; if (sc > b.sc) { b.sc = sc; b.d = d[i]; b.i = i; } best.set(k, b);
      }
    };
    take(idO, dO, idF, 0.3);
    if (hasSee) take(idF, dF, idO, 0.6);
    this._ids = { idO, idF, w, h, s };
    const minArea = Math.max(6, N * 0.0004);
    let pool = [...best.values()].filter(b => b.area >= minArea && b.d >= 1.5);
    if (pool.length < 7) pool = [...best.values()].filter(b => b.area >= 3 && b.d >= 0.9);   // few big parts: label the small ones too
    let cands = pool.map(b => {
      const p = this.partByK(b.k); const x = (b.i % w + 0.5) / s, y = (h - 1 - Math.floor(b.i / w) + 0.5) / s;
      const pri = (p.id === this.sel ? 1e9 : 0) + (p.info.priority || 1) * 1000 + Math.min(b.area, 5000) / 10;
      return { p, x, y, pri, i: b.i };
    }).filter(c => c.p);
    const maxLab = W < 520 ? 13 : 20;
    cands.sort((a, b) => b.pri - a.pri); cands = cands.slice(0, maxLab); this.lastLabels = cands;
    const cx = ((minX + maxX) / 2 + 0.5) / s;
    const L = [], R = [];
    for (const c of cands) (c.x < cx ? L : R).push(c);
    // balance columns
    while (L.length > R.length + 2) { L.sort((a, b) => b.x - a.x); R.push(L.shift()); }
    while (R.length > L.length + 2) { R.sort((a, b) => a.x - b.x); L.push(R.shift()); }
    const top = 10, bot = H - 24;
    const colW = Math.min(W * (W < 600 ? 0.27 : 0.3), 170);
    const oL = (minX + 0.5) / s, oR = (maxX + 0.5) / s;
    this.colX = { l: Math.max(4, oL - 28 - colW), r: Math.min(W - colW - 4, oR + 28) };
    const place = (col, side) => {
      col.sort((a, b) => a.y - b.y);
      const labs = col.map(c => this.makeLabel(c, side, W, colW));
      const hs = labs.map(l => l.offsetHeight + 3);
      const ys = col.map(c => Math.min(bot, Math.max(top, c.y)));
      const need = (i) => (hs[i - 1] + hs[i]) / 2;
      for (let it = 0; it < 80; it++) {
        let moved = false;
        for (let i = 1; i < ys.length; i++) { const g = need(i); if (ys[i] - ys[i - 1] < g) { const m = (g - (ys[i] - ys[i - 1])) / 2; ys[i - 1] -= m; ys[i] += m; moved = true; } }
        for (let i = 0; i < ys.length; i++) ys[i] = Math.min(bot, Math.max(top, ys[i]));
        if (!moved) break;
      }
      for (let i = ys.length - 2; i >= 0; i--) if (ys[i + 1] - ys[i] < need(i + 1)) ys[i] = ys[i + 1] - need(i + 1);
      for (let i = 1; i < ys.length; i++) if (ys[i] - ys[i - 1] < need(i)) ys[i] = ys[i - 1] + need(i);
      col.forEach((c, i) => this.drawLeader(c, side, ys[i], W, labs[i]));
    };
    place(L, 'l'); place(R, 'r');
  }
  makeLabel(c, side, W, colW) {
    const lab = el('div', 'dx-lab ' + side + (c.p.id === this.sel ? ' sel' : ''), c.p.info.label || c.p.info.name || c.p.id);
    lab.style.width = colW + 'px'; lab.style.left = this.colX[side] + 'px'; lab.style.top = '-999px';
    lab.onclick = e => { e.stopPropagation(); this.select(c.p.id); };
    this.labLayer.appendChild(lab); lab._colW = colW;
    return lab;
  }
  drawLeader(c, side, ly, W, lab) {
    const NS = 'http://www.w3.org/2000/svg', colW = lab._colW;
    lab.style.top = (ly - lab.offsetHeight / 2) + 'px';
    const x1 = side === 'l' ? this.colX.l + colW + 2 : this.colX.r - 2;
    const elbow = side === 'l' ? x1 + 8 : x1 - 8;
    const line = document.createElementNS(NS, 'polyline');
    line.setAttribute('points', `${x1},${ly} ${elbow},${ly} ${c.x},${c.y}`);
    line.setAttribute('fill', 'none'); line.setAttribute('stroke', c.p.id === this.sel ? '#000' : '#2b2b2b'); line.setAttribute('stroke-width', c.p.id === this.sel ? '1.4' : '0.8');
    const dot = document.createElementNS(NS, 'circle'); dot.setAttribute('cx', c.x); dot.setAttribute('cy', c.y); dot.setAttribute('r', '2'); dot.setAttribute('fill', '#111');
    this.svg.appendChild(line); this.svg.appendChild(dot);
  }

  bindTap() {
    const c = this.renderer.domElement; let sx = 0, sy = 0, t0 = 0;
    c.addEventListener('pointerdown', e => { sx = e.clientX; sy = e.clientY; t0 = performance.now(); });
    c.addEventListener('pointerup', e => {
      if (Math.hypot(e.clientX - sx, e.clientY - sy) > 6 || performance.now() - t0 > 500) return;
      const r = c.getBoundingClientRect(); const x = e.clientX - r.left, y = e.clientY - r.top;
      const W = r.width, H = r.height;
      const f = this.partByK(this.idAt(this.renderIds(1, 1, [W, H, x, y, 1, 1], 'front'), 0));
      const p = f || this.partByK(this.idAt(this.renderIds(1, 1, [W, H, x, y, 1, 1], 'opaque'), 0));
      this.select(p ? (p.id === this.sel ? null : p.id) : null);
    });
  }

  select(id) {
    this.sel = id; if (!id) this.isolate = false;
    this.applyVisibility(); this.renderPanelBody();
    if (id && this.tab !== 'parts' && this.tab !== 'supply') this.setTab('parts');
  }

  /* ---------- panel ---------- */
  buildPanel() {
    const P = this.panel; P.innerHTML = '';
    const steps = this.organ.steps || [];
    if (steps.length) {
      const st = el('div', 'dx-step');
      const prev = el('button', 'dx-btn dx-icon', '‹'); prev.setAttribute('aria-label', 'Previous step');
      const next = el('button', 'dx-btn dx-icon', '›'); next.setAttribute('aria-label', 'Next step');
      this.stepTitle = el('b'); this.stepCount = el('small');
      prev.onclick = () => this.setStep(Math.max(0, this.stepIdx - 1)); next.onclick = () => this.setStep(Math.min(steps.length - 1, this.stepIdx + 1));
      st.append(prev, this.stepTitle, this.stepCount, next); P.appendChild(st);
      this.stepText = el('div', 'dx-steptext'); P.appendChild(this.stepText);
    }
    const row = el('div', 'dx-row');
    const cut = this.cutBtn = el('button', 'dx-btn', 'Cut'); cut.onclick = () => { this.cutOn = !this.cutOn; this.updateClip(); this.applyVisibility(); this.paintControls(); };
    row.appendChild(cut);
    this.planeBtns = this.organ.planes.map((pl, i) => { const b = el('button', 'dx-btn', pl.name); b.onclick = () => {
        this.cutOn = true;
        if (pl.hide) {   // a plane with its own scene: start from the default parts, then clear what hides the cut
          const hidden = new Set([...(this.organ.hidden || []), ...pl.hide]);
          for (const q of this.parts.values()) q.visible = !hidden.has(q.id);
          this.ghost = new Set();
        }
        this.setPlane(i); this.applyVisibility(); this.renderPanelBody();
      }; row.appendChild(b); return b; });
    const lab = this.labBtn = el('button', 'dx-btn', 'Labels'); lab.onclick = () => { this.labelsOn = !this.labelsOn; this.paintControls(); this.layoutLabels(); };
    row.appendChild(lab);
    const flip = el('button', 'dx-btn', 'Turn over'); flip.title = 'View the other face'; flip.onclick = () => this.turnOver(); row.appendChild(flip);
    const reset = el('button', 'dx-btn', 'Reset'); reset.title = 'Restore the whole organ';
    reset.onclick = () => this.resetAll(); row.appendChild(reset);
    for (const m of this.organ.magnify || []) { const b = el('button', 'dx-btn dx-mag', m.label); b.onclick = () => this.go(m.organ); row.appendChild(b); }
    if (this.organ.parent) { const b = el('button', 'dx-btn', 'Back to whole organ'); b.onclick = () => this.go(this.organ.parent); row.appendChild(b); }
    if (!(this.organ.planes && this.organ.planes.length)) { cut.style.display = 'none'; }
    P.appendChild(row);
    if (this.organ.explode) {
      const ex = el('div', 'dx-slider'); ex.innerHTML = '<span>Pull apart</span>';
      const ei = this.explodeInput = el('input'); ei.type = 'range'; ei.min = '0'; ei.max = '1'; ei.step = '0.01'; ei.value = '0'; ei.setAttribute('aria-label', 'Pull the parts apart');
      ei.oninput = () => { this.explode = +ei.value; this.applyVisibility(); };
      ex.appendChild(ei); P.appendChild(ex);
    }
    const sl = this.sliderRow = el('div', 'dx-slider');
    sl.innerHTML = '<span>Cut depth</span>';
    const inp = this.depthInput = el('input'); inp.type = 'range'; inp.min = '-1'; inp.max = '1'; inp.step = '0.01'; inp.value = '0'; inp.setAttribute('aria-label', 'Move the cut through the organ');
    inp.oninput = () => { this.depth = +inp.value; this.updateClip(); };
    sl.appendChild(inp); P.appendChild(sl);
    const tabs = el('div', 'dx-tabs'); tabs.setAttribute('role', 'tablist');
    this.tabBtns = {};
    for (const [k, t] of [['parts', 'Parts'], ['supply', 'Blood & nerves'], ['about', 'About']]) {
      const b = el('button', null, t); b.setAttribute('role', 'tab'); b.onclick = () => this.setTab(k); tabs.appendChild(b); this.tabBtns[k] = b;
    }
    P.appendChild(tabs);
    this.body = el('div', 'dx-body'); P.appendChild(this.body);
    this.setTab('parts');
  }
  setStep(i) {
    const st = this.organ.steps[i]; if (!st) return; this.stepIdx = i;
    const hide = new Set(st.hide || []);
    const show = new Set(st.show || []);
    for (const p of this.parts.values()) p.visible = !hide.has(p.id) && (show.has(p.id) || !(this.organ.hidden || []).includes(p.id));
    this.ghost = new Set(st.ghost || []); this.sel = null; this.isolate = false;
    this.explode = st.explode || 0; if (this.explodeInput) this.explodeInput.value = String(this.explode);
    this.cutOn = !!st.cut;
    if (st.cut) this.setPlane(st.plane || 0, true); else { this.updateClip(); }
    if (st.view || st.focus) {
      const d = st.view ? new THREE.Vector3(...st.view.dir).normalize() : this.camera.position.clone().sub(this.controls.target).normalize();
      if (st.view) this.camera.up.set(...(st.view.up || [0, 1, 0]));
      let tgt = new THREE.Vector3(), dist = this.fitDistance();
      if (st.focus) { const f = this.focusFrame(st.focus, d); if (f) { tgt = f.tgt; dist *= f.scale; } }   // frame a group of parts instead of the whole organ
      if (st.zoom) dist /= st.zoom;
      this.controls.target.copy(tgt); this.camera.position.copy(tgt).add(d.multiplyScalar(dist)); this.camera.lookAt(tgt); this.controls.update();
    } else if (!st.cut) this.frameView();
    this.applyVisibility(); this.paintControls(); this.renderPanelBody();
    if (this.stepTitle) { this.stepTitle.textContent = st.name; this.stepCount.textContent = `Step ${i + 1} of ${this.organ.steps.length}`; this.stepText.textContent = st.text || ''; }
  }
  resetAll() {
    if (this.organ.steps && this.organ.steps.length) { this.setStep(0); return; }
    for (const p of this.parts.values()) p.visible = !(this.organ.hidden || []).includes(p.id);
    this.ghost = new Set(); this.sel = null; this.isolate = false; this.explode = 0; if (this.explodeInput) this.explodeInput.value = '0';
    this.cutOn = this.organ.cut !== false && !!(this.organ.planes && this.organ.planes.length);
    this.setPlane(0, true); this.applyVisibility(); this.renderPanelBody();
  }
  turnOver() {
    const off = this.camera.position.clone().sub(this.controls.target); off.applyAxisAngle(this.camera.up, Math.PI);
    this.camera.position.copy(this.controls.target).add(off); this.controls.update(); this.requestRender(); this.labelsSoon(80);
  }
  paintControls() {
    if (!this.cutBtn) return;
    this.cutBtn.setAttribute('aria-pressed', String(this.cutOn));
    this.planeBtns.forEach((b, i) => b.setAttribute('aria-pressed', String(this.cutOn && i === this.planeIdx)));
    this.labBtn.setAttribute('aria-pressed', String(this.labelsOn));
    this.sliderRow.style.display = this.cutOn ? '' : 'none';
  }
  setTab(k) { this.tab = k; for (const [n, b] of Object.entries(this.tabBtns)) b.setAttribute('aria-selected', String(n === k)); this.renderPanelBody(); }

  supplyDl(s) {
    if (!s) return '';
    const rows = [['Arteries', s.arterial], ['Veins', s.venous], ['Nerves', s.nerve], ['Lymph', s.lymph]].filter(r => r[1]);
    return '<dl class="dx-sup">' + rows.map(([a, b]) => `<dt>${a}</dt><dd>${esc(b)}</dd>`).join('') + '</dl>';
  }
  renderPanelBody() {
    const B = this.body; if (!B) return; B.innerHTML = '';
    const sel = this.sel && this.parts.get(this.sel);
    if (sel && this.tab !== 'about') {
      const i = sel.info; const card = el('div', 'dx-card');
      card.innerHTML = `<h2>${esc(i.name || sel.id)}</h2>${i.desc ? `<p>${esc(i.desc)}</p>` : ''}${this.supplyDl(i.supply)}`;
      const r = el('div'); r.style.cssText = 'display:flex;gap:6px;margin-top:6px;flex-wrap:wrap';
      const iso = el('button', 'dx-btn', this.isolate ? 'Show all parts' : 'Show only this'); iso.onclick = () => { this.isolate = !this.isolate; this.applyVisibility(); this.renderPanelBody(); };
      const clr = el('button', 'dx-btn', 'Clear'); clr.onclick = () => this.select(null);
      r.append(iso, clr); card.appendChild(r); B.appendChild(card);
    }
    if (this.tab === 'parts') {
      for (const g of this.organ.groups) {
        const ids = g.parts.filter(id => this.parts.has(id)); if (!ids.length) continue;
        const head = el('div', 'dx-grp'); head.appendChild(el('span', null, g.name));
        const allOn = ids.every(id => this.parts.get(id).visible);
        const tb = el('button', 'dx-btn', allOn ? 'Hide layer' : 'Show layer'); tb.style.cssText = 'padding:3px 8px;font-size:11.5px;text-transform:none;letter-spacing:0';
        tb.onclick = () => { for (const id of ids) this.parts.get(id).visible = !allOn; this.applyVisibility(); this.renderPanelBody(); };
        head.appendChild(tb); B.appendChild(head);
        for (const id of ids) {
          const p = this.parts.get(id);
          const row = el('div', 'dx-part' + (this.sel === id ? ' sel' : '') + (p.visible ? '' : ' off'));
          const sw = el('span', 'sw'); sw.style.background = hexCss(p.color); row.appendChild(sw);
          row.appendChild(el('span', 'nm', p.info.name || id));
          const eye = el('button', 'eye', p.visible ? 'Hide' : 'Show'); eye.setAttribute('aria-label', (p.visible ? 'Hide ' : 'Show ') + (p.info.name || id));
          eye.onclick = e => { e.stopPropagation(); p.visible = !p.visible; if (!p.visible && this.sel === id) this.sel = null; this.applyVisibility(); this.renderPanelBody(); };
          row.appendChild(eye);
          row.onclick = () => this.select(this.sel === id ? null : id);
          B.appendChild(row);
        }
      }
    } else if (this.tab === 'supply') {
      const o = this.organ.supply;
      const sec = (t, html) => { const h = el('h3', null, t); B.appendChild(h); const d = el('div'); d.innerHTML = html; B.appendChild(d); };
      sec('Arterial supply', `<p>${esc(o.arterial)}</p>`);
      if (o.pathway) sec('Path of the blood', '<p>' + o.pathway.map(esc).join(' → ') + '</p>');
      sec('Venous drainage', `<p>${esc(o.venous)}</p>`);
      sec('Nerve supply', `<p>${esc(o.nerve)}</p>`);
      if (o.lymph) sec('Lymphatic drainage', `<p>${esc(o.lymph)}</p>`);
      const vs = (this.organ.vesselParts || []).filter(id => this.parts.has(id));
      if (vs.length) {
        const h = el('h3', null, 'Vessels and nerves in this model'); B.appendChild(h);
        for (const id of vs) { const p = this.parts.get(id); const r = el('div', 'dx-part' + (this.sel === id ? ' sel' : '')); const sw = el('span', 'sw'); sw.style.background = hexCss(p.color); r.append(sw, el('span', 'nm', p.info.name)); r.onclick = () => this.select(id); B.appendChild(r); }
      }
      if (o.notInModel) { const n = el('p', 'dx-note', o.notInModel); B.appendChild(n); }
    } else {
      const a = el('div'); a.innerHTML = `<p>${esc(this.organ.about)}</p><h3>Model</h3><p>${esc(this.organ.credit)}</p><p class="dx-note">${esc(this.organ.review)}</p>`;
      B.appendChild(a);
    }
  }

  dispose() {
    this.dead = true; cancelAnimationFrame(this.raf); clearTimeout(this.lt);
    window.removeEventListener('resize', this.onResize); this.ro && this.ro.disconnect();
    this.controls.dispose();
    this.scene.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.material) o.material.dispose(); });
    for (const p of this.parts.values()) { p._idm && p._idm.dispose(); p._idc && p._idc.dispose(); }
    this.idTarget.dispose(); this.renderer.dispose(); this.renderer.forceContextLoss && this.renderer.forceContextLoss();
  }
}
