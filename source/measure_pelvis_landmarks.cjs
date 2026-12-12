#!/usr/bin/env node
/* Measure pelvic landmarks from the live scene's own hip-bone meshes and write
 * source/pelvis_landmarks.json, so structures that attach to the pubic region
 * are placed from measured bone geometry rather than from hand-typed offsets.
 *
 *   node source/measure_pelvis_landmarks.cjs <site-root> [out.json]
 *
 * Needs playwright and a Chrome binary (same harness as tests/stage5_checks.js).
 * Frame: metres, +Y up, +Z anterior, +X the patient's left (world space, i.e. after
 * every asset's own transform and the procedural Y map have been applied).
 *
 * Landmarks (midline band |x| < 30 mm, both hip bones):
 *   subpubic_apex  lowest vertex on the anterior half of the pelvis - where the
 *                  two inferior pubic rami meet below the symphysis (the apex of
 *                  the pubic arch). The crura of the penis attach here.
 *   pubic_front    most anterior vertex of the pubic region (front of the symphysis).
 */
const path = require('path'), http = require('http'), fs = require('fs');
const root = path.resolve(process.argv[2] || '.');
const out = process.argv[3] || path.join(__dirname, 'pelvis_landmarks.json');
const pw = require(process.env.PLAYWRIGHT_PATH || 'playwright');
const types = {'.html':'text/html','.js':'application/javascript','.css':'text/css','.json':'application/json','.glb':'model/gltf-binary','.svg':'image/svg+xml','.png':'image/png'};
const srv = http.createServer((q, res) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, {'Content-Type': types[path.extname(f)] || 'application/octet-stream'}); res.end(d); });
});
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const b = await pw.chromium.launch({executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
  const ctx = await b.newContext({viewport: {width: 700, height: 1000}});
  await ctx.addInitScript(() => localStorage.setItem('av.disclaimerSeen', '1'));
  const p = await ctx.newPage();
  await p.goto(`http://localhost:${port}/#/app/lab?structure=penis`, {waitUntil: 'networkidle'});
  await p.waitForFunction(() => globalThis.__scn && (() => { let n = 0; globalThis.__scn.traverse(o => { if (o.isMesh) n++; }); return n > 700; })(), null, {timeout: 60000});
  await p.waitForTimeout(3000);
  const r = await p.evaluate(() => {
    const sc = globalThis.__scn; sc.updateMatrixWorld(true); const V = [];
    sc.traverse(o => {
      if (!o.isMesh) return; const sid = o.userData?.structureId || o.parent?.userData?.structureId || '';
      if (!/^hip-bone-(left|right)$/.test(sid)) return;
      const pos = o.geometry.attributes.position, v = new o.position.constructor();
      for (let i = 0; i < pos.count; i++) { v.set(pos.getX(i), pos.getY(i), pos.getZ(i)).applyMatrix4(o.matrixWorld); V.push([v.x, v.y, v.z]); }
    });
    const mid = V.filter(v => Math.abs(v[0]) < 0.03 && v[2] > 0.04);
    const apex = mid.reduce((a, v) => v[1] < a[1] ? v : a, [0, 9, 0]);
    const front = mid.reduce((a, v) => v[2] > a[2] ? v : a, [0, 0, -9]);
    return {n: V.length, apex, front};
  });
  const mm = x => Math.round(x * 1000) / 1000;
  const j = {frame: 'metres, +Y up, +Z anterior, +X patient left, world space',
    source: 'hip-bone-left/right meshes of anatomyverse-limbs, midline band |x|<0.03 m, anterior z>0.04 m',
    subpubic_apex: {y: mm(r.apex[1]), z: mm(r.apex[2])}, pubic_front: {y: mm(r.front[1]), z: mm(r.front[2])}, vertices: r.n};
  fs.writeFileSync(out, JSON.stringify(j, null, 2) + '\n'); console.log(JSON.stringify(j)); await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
