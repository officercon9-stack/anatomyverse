// Phone screenshots of the Dissection screens: node tests/dissection_shots.cjs <outdir> [organ[:plane]...]
const pw = require('/opt/npm-tools/node_modules/playwright');
const { serve, launch } = require('../source/serve_lib.cjs');
const path = require('path');
(async () => {
  const out = process.argv[2] || '/tmp/shots/dis'; const want = process.argv.slice(3);
  const srv = await serve(path.join(__dirname, '..'), 8931);
  const b = await launch(pw);
  const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 2, serviceWorkers: 'block' });
  await ctx.addInitScript(() => { try { localStorage.setItem('av.disclaimerSeen', '1'); } catch (e) {} });
  const pg = await ctx.newPage(); const errs = [];
  pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await pg.goto('http://localhost:8931/#/dissection'); await pg.waitForSelector('.dx-tile', { timeout: 30000 });
  await pg.screenshot({ path: out + '/menu.png' });
  for (const w of want.length ? want : ['kidney', 'heart', 'brain', 'eye']) {
    const [organ, plane, extra] = w.split(':');
    const t0 = Date.now();
    await pg.evaluate(o => { location.hash = '#/dissection/' + o; }, organ);
    await pg.waitForSelector('.dx-lab', { timeout: 90000 }).catch(() => {});
    if (plane) { await pg.locator('.dx-row .dx-btn', { hasText: plane }).first().click(); await pg.waitForTimeout(1500); }
    if (extra === 'off') { await pg.locator('.dx-row .dx-btn', { hasText: 'Cut' }).first().click(); await pg.waitForTimeout(1500); }
    await pg.waitForTimeout(1200);
    const n = await pg.locator('.dx-lab').count();
    console.log(w, 'labels', n, 'ms', Date.now() - t0);
    await pg.screenshot({ path: `${out}/${w.replace(/:/g, '_')}.png` });
  }
  console.log('errors:', errs.slice(0, 5));
  await b.close(); srv.close();
})();
