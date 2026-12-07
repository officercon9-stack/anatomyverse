/* Asset preview workbench.
   Loads one or two GLB files named in the query string and lets a model be
   looked at properly before anyone decides to put it in the app:
   rotate, zoom, the six orthogonal views, per-structure show/hide, isolate,
   left/right comparison, transparency, a cross-section, and the file's own
   numbers (structures, triangles, size in millimetres) with its licence.

   tools/workbench/index.html?a=../../models/zanatomy-pelvic-floor.glb
                             &b=../../pipeline/reports/demo_z_pelvic_floor.glb
                             &licence=CC%20BY-SA%204.0%20...
*/
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

const Q = new URLSearchParams(location.search);
const stage = document.getElementById('stage');
const hud = document.getElementById('hud');
const lic = document.getElementById('lic');

const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.localClippingEnabled = true;
stage.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x0a1430);
const camera = new THREE.PerspectiveCamera(35, 1, 0.001, 100);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;

scene.add(new THREE.HemisphereLight(0xdfefff, 0x20304f, 2.1));
const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(1, 1.4, 1.6); scene.add(key);
const fill = new THREE.DirectionalLight(0xbfd8ff, 0.7); fill.position.set(-1.2, 0.4, -1); scene.add(fill);

const helpers = new THREE.Group();
helpers.add(new THREE.AxesHelper(0.1));
scene.add(helpers);

const groups = { a: new THREE.Group(), b: new THREE.Group() };
scene.add(groups.a, groups.b);
groups.b.visible = false;

const clipPlane = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 10);
const state = { parts: [], centre: new THREE.Vector3(), radius: 0.2, isolated: null, info: {} };

const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);

function load(url, into) {
  return new Promise((res, rej) => loader.load(url, g => {
    const parts = [];
    g.scene.updateMatrixWorld(true);
    g.scene.traverse(o => {
      if (!o.isMesh) return;
      if (!o.geometry.attributes.normal) o.geometry.computeVertexNormals();   // several app models ship positions only
      o.geometry.computeBoundingBox();
      const m = new THREE.MeshStandardMaterial({
        color: (o.material && o.material.color && o.material.color.getHex() !== 0x000000)
          ? o.material.color.clone() : new THREE.Color(0xc98c82),
        roughness: 0.75, metalness: 0.02, side: THREE.DoubleSide, clippingPlanes: [clipPlane]
      });
      o.material = m;
      parts.push(o);
    });
    into.add(g.scene);
    res({ scene: g.scene, parts, json: g.parser && g.parser.json });
  }, undefined, rej));
}

function frame() {
  const box = new THREE.Box3();
  groups.a.visible && box.expandByObject(groups.a);
  if (groups.b.visible) box.expandByObject(groups.b);
  if (box.isEmpty()) return;
  box.getCenter(state.centre);
  state.radius = Math.max(box.getSize(new THREE.Vector3()).length() / 2, 1e-3);
  controls.target.copy(state.centre);
  setView(Q.get('view') || 'front');
  const g = new THREE.GridHelper(Math.ceil(state.radius * 20) / 10, Math.ceil(state.radius * 20), 0x2d5496, 0x18305c);
  g.position.set(state.centre.x, box.min.y, state.centre.z);
  helpers.children.filter(c => c.isGridHelper).forEach(c => helpers.remove(c));
  helpers.add(g);
  helpers.children.filter(c => c.isAxesHelper).forEach(c => { c.scale.setScalar(state.radius * 8); c.position.copy(box.min); });
}

const DIRS = { front: [0, 0, 1], back: [0, 0, -1], left: [1, 0, 0], right: [-1, 0, 0], top: [0, 1, 0.001], bottom: [0, -1, 0.001] };
function setView(v) {
  const d = DIRS[v] || DIRS.front;
  const r = state.radius * 3.1;
  camera.position.set(state.centre.x + d[0] * r, state.centre.y + d[1] * r, state.centre.z + d[2] * r);
  camera.up.set(0, 1, 0);
  camera.near = Math.max(r / 400, 0.0005); camera.far = r * 40; camera.updateProjectionMatrix();
  controls.target.copy(state.centre); controls.update();
  document.querySelectorAll('[data-view]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.view === v)));
}

function resize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h; camera.updateProjectionMatrix();
}
addEventListener('resize', resize);

function tris(parts) {
  let t = 0;
  for (const p of parts) {
    const g = p.geometry;
    t += g.index ? g.index.count / 3 : g.attributes.position.count / 3;
  }
  return Math.round(t);
}

function mm(v) { return (v * 1000).toFixed(1); }

function refreshHud() {
  const box = new THREE.Box3();
  for (const p of state.parts) if (p.visible) box.expandByObject(p);
  const s = box.isEmpty() ? new THREE.Vector3() : box.getSize(new THREE.Vector3());
  const vis = state.parts.filter(p => p.visible);
  hud.textContent =
    `file      ${state.info.aName || '-'}\n` +
    `structures ${vis.length} of ${state.parts.length} shown\n` +
    `triangles  ${tris(vis).toLocaleString()} shown / ${tris(state.parts).toLocaleString()} total\n` +
    `size       ${mm(s.x)} x ${mm(s.y)} x ${mm(s.z)} mm\n` +
    `centre     ${mm(box.isEmpty() ? 0 : (box.min.x + box.max.x) / 2)}, ${mm(box.isEmpty() ? 0 : (box.min.y + box.max.y) / 2)}, ${mm(box.isEmpty() ? 0 : (box.min.z + box.max.z) / 2)} mm` +
    (state.info.bName ? `\ncompare    ${state.info.bName}${groups.b.visible ? ' (overlaid, green)' : ' (hidden)'}` : '');
}

function buildList() {
  const ul = document.getElementById('list');
  ul.innerHTML = '';
  state.parts.forEach((p, i) => {
    const li = document.createElement('li');
    const b = document.createElement('button');
    b.textContent = p.name || ('mesh ' + i);
    b.setAttribute('aria-pressed', 'true');
    b.addEventListener('click', ev => {
      if (ev.shiftKey) {                       // shift-click isolates
        state.isolated = state.isolated === p ? null : p;
        state.parts.forEach(q => (q.visible = !state.isolated || q === state.isolated));
      } else {
        p.visible = !p.visible;
      }
      syncList(); refreshHud();
    });
    li.appendChild(b); ul.appendChild(li);
  });
}
function syncList() {
  document.querySelectorAll('#list button').forEach((b, i) =>
    b.setAttribute('aria-pressed', String(state.parts[i].visible)));
}

function wire() {
  document.querySelectorAll('[data-view]').forEach(b => b.addEventListener('click', () => setView(b.dataset.view)));
  document.getElementById('wire').addEventListener('change', e =>
    state.parts.forEach(p => { p.material.wireframe = e.target.checked; }));
  document.getElementById('xray').addEventListener('change', e =>
    state.parts.forEach(p => { p.material.transparent = e.target.checked; p.material.opacity = e.target.checked ? 0.34 : 1; p.material.depthWrite = !e.target.checked; }));
  document.getElementById('normals').addEventListener('change', e =>
    state.parts.forEach(p => { p.material.flatShading = e.target.checked; p.material.needsUpdate = true; }));
  document.getElementById('axes').addEventListener('change', e => { helpers.visible = e.target.checked; });
  document.getElementById('overlay').addEventListener('change', e => { groups.b.visible = e.target.checked; frame(); refreshHud(); });
  document.getElementById('allon').addEventListener('click', () => {
    state.isolated = null; state.parts.forEach(p => (p.visible = true)); syncList(); refreshHud();
  });
  document.getElementById('pair').addEventListener('click', () => {
    // show only the structures that come in a left/right pair, to compare them
    const base = n => (n || '').replace(/[._-](l|r|left|right)$/i, '').toLowerCase();
    const count = {};
    state.parts.forEach(p => { const b = base(p.name); count[b] = (count[b] || 0) + 1; });
    state.parts.forEach(p => (p.visible = count[base(p.name)] > 1));
    syncList(); refreshHud();
  });
  const clip = document.getElementById('clip'), clipax = document.getElementById('clipax');
  const applyClip = () => {
    // slider at 100 keeps the whole model; lower values cut it away from one side
    const t = +clip.value / 100;
    const axis = clipax.checked ? 'z' : 'x';
    const half = state.radius * 1.2;
    const c = axis === 'x' ? state.centre.x : state.centre.z;
    const at = c - half + t * 2 * half;
    const n = new THREE.Vector3(axis === 'x' ? -1 : 0, 0, axis === 'z' ? -1 : 0);
    const point = new THREE.Vector3(axis === 'x' ? at : state.centre.x, state.centre.y,
                                    axis === 'z' ? at : state.centre.z);
    clipPlane.setFromNormalAndCoplanarPoint(n, point);
  };
  clip.addEventListener('input', applyClip);
  clipax.addEventListener('change', applyClip);
  applyClip();
}

(async function main() {
  const a = Q.get('a'), b = Q.get('b');
  if (!a) { hud.textContent = 'add ?a=path/to/model.glb to the address'; resize(); return; }
  const A = await load(a, groups.a);
  state.parts = A.parts;
  state.info.aName = a.split('/').pop();
  if (b) {
    const B = await load(b, groups.b);
    B.parts.forEach(p => { p.material = p.material.clone(); p.material.color.set(0x53d08a); p.material.clippingPlanes = [clipPlane]; });
    state.info.bName = b.split('/').pop();
    document.getElementById('overlay').checked = false;
  }
  const files = document.getElementById('files');
  files.innerHTML = `<div><b>A</b> ${state.info.aName}</div>` + (b ? `<div><b>B</b> ${state.info.bName} <span style="color:#53d08a">(green)</span></div>` : '');
  const copyright = (A.json && A.json.asset && A.json.asset.copyright) || '';
  lic.innerHTML = (Q.get('licence') ? '<b>Licence:</b> ' + Q.get('licence') + '<br>' : '') +
    (copyright ? '<b>Embedded credit:</b> ' + copyright : '<i>No credit embedded in the file</i>') +
    (Q.get('source') ? '<br><b>Source:</b> ' + Q.get('source') : '');
  buildList(); wire(); resize(); frame(); refreshHud();
  window.__wbReady = true;
  window.__wb = { setView, state, groups, renderer, scene, camera, refreshHud, syncList };
  (function loop() { requestAnimationFrame(loop); controls.update(); renderer.render(scene, camera); })();
})();
