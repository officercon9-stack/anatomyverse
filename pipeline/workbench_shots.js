#!/usr/bin/env node
/* Drive the preview workbench headlessly and save the inspection views.

   node pipeline/workbench_shots.js --a models/x.glb [--b other.glb]
        [--out pipeline/reports/shots] [--name x] [--licence "CC BY 4.0 - ..."]
        [--views front,back,left,right,top,bottom] [--size 900x700]

   Writes one PNG per view, a contact sheet, and a JSON of what the workbench
   measured (structures, triangles, size in millimetres) so the numbers in a
   report come from the same place as the pictures.
*/
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const A = {};
for (let i = 2; i < process.argv.length; i += 2) A[process.argv[i].replace(/^--/, '')] = process.argv[i + 1];
if (!A.a) { console.error('--a is required'); process.exit(2); }
const ROOT = path.resolve(A.root || '.');
const OUT = path.resolve(A.out || 'pipeline/reports/shots');
const NAME = A.name || path.basename(A.a).replace(/\.glb$/i, '');
const VIEWS = (A.views || 'front,left,top').split(',');
const [W, H] = (A.size || '900x700').split('x').map(Number);
fs.mkdirSync(OUT, { recursive: true });

const TYPES = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html',
  '.css': 'text/css', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };

// files outside the repo (a freshly downloaded source, say) are served under /ext/
const EXT = {};
function serveName(p) {
  const abs = path.resolve(p);
  if (abs.startsWith(ROOT + path.sep)) return '/' + path.relative(ROOT, abs).split(path.sep).join('/');
  const n = '/ext/' + path.basename(abs);
  EXT[n] = abs;
  return n;
}

(async () => {
  const srv = http.createServer((q, r) => {
    let p = decodeURIComponent(q.url.split('?')[0]);
    if (p.endsWith('/')) p += 'index.html';
    if (p === '/favicon.ico') { r.writeHead(204); return r.end(); }
    if (EXT[p]) {
      return fs.readFile(EXT[p], (e, d) => {
        if (e) { r.writeHead(404); return r.end(); }
        r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' });
        r.end(d);
      });
    }
    const f = path.join(ROOT, p);
    if (!f.startsWith(ROOT)) { r.writeHead(403); return r.end(); }
    fs.readFile(f, (e, d) => {
      if (e) { r.writeHead(404); return r.end(String(e.code)); }
      r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' });
      r.end(d);
    });
  }).listen(0);
  const port = srv.address().port;
  const url = `http://localhost:${port}/tools/workbench/index.html?a=${encodeURIComponent(serveName(A.a))}` +
    (A.b ? `&b=${encodeURIComponent(serveName(A.b))}` : '') +
    (A.licence ? `&licence=${encodeURIComponent(A.licence)}` : '') +
    (A.source ? `&source=${encodeURIComponent(A.source)}` : '');

  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome',
    args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'] });
  const ctx = await br.newContext({ viewport: { width: W, height: H } });
  const pg = await ctx.newPage();
  const errs = [];
  pg.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') errs.push(m.text().slice(0, 200)); });
  await pg.goto(url);
  try {
    await pg.waitForFunction('window.__wbReady === true', { timeout: 90000 });
  } catch (e) {
    console.error('workbench did not become ready. page errors:\n  ' + (errs.join('\n  ') || '(none)'));
    await pg.screenshot({ path: path.join(OUT, NAME + '_FAILED.png') });
    await br.close(); srv.close(); process.exit(3);
  }
  await pg.waitForTimeout(1200);

  const measured = await pg.evaluate(() => document.getElementById('hud').textContent);
  const files = [];
  for (const v of VIEWS) {
    await pg.evaluate(v => window.__wb.setView(v), v);
    await pg.waitForTimeout(700);
    const f = path.join(OUT, `${NAME}_${v}.png`);
    await pg.screenshot({ path: f });
    files.push(f);
  }
  if (A.b) {                                   // one more with the comparison overlaid
    await pg.click('#overlay');
    await pg.evaluate(() => window.__wb.setView('front'));
    await pg.waitForTimeout(900);
    const f = path.join(OUT, `${NAME}_overlay.png`);
    await pg.screenshot({ path: f });
    files.push(f);
  }
  const report = { asset: A.a, compare: A.b || null, licence: A.licence || null,
    measured, views: VIEWS, files, errors: errs };
  fs.writeFileSync(path.join(OUT, `${NAME}_workbench.json`), JSON.stringify(report, null, 1));
  console.log(measured);
  console.log('wrote', files.length, 'views to', OUT, errs.length ? ('ERRORS ' + errs.join(' | ')) : '');
  await br.close(); srv.close(); process.exit(errs.length ? 1 : 0);
})();
