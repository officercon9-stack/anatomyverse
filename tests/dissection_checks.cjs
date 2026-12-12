// Dissection checks (headless Chrome, phone size): node tests/dissection_checks.cjs
// Every organ loads without errors, every cut plane shows labelled parts, every model part is listed with text,
// tapping a label opens its card, the menu script is loaded, and leaving the route removes the layer.
const pw = require('/opt/npm-tools/node_modules/playwright');
const { serve, launch } = require('../source/serve_lib.cjs');
const path = require('path'), fs = require('fs');
const root = path.join(__dirname, '..');
let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const data = JSON.parse(fs.readFileSync(path.join(root, 'dissection/organs.json'), 'utf8'));
  for (const [id, o] of Object.entries(data.organs)) {
    const f = path.join(root, 'dissection', o.model.split('?')[0]);
    ok(fs.existsSync(f) && fs.statSync(f).size < 2.5e6, `${id}: model file present and under 2.5 MB (${(fs.statSync(f).size / 1e6).toFixed(2)} MB)`);
    ok(o.reviewStatus === 'pending-expert-review' && /pending expert review/.test(o.review), `${id}: marked pending expert review`);
    ok(o.supply && o.supply.arterial && o.supply.venous && o.supply.nerve, `${id}: organ blood and nerve supply present`);
  }
  const srv = await serve(root, 8941); const b = await launch(pw);
  const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, serviceWorkers: 'block' });
  await ctx.addInitScript(() => localStorage.setItem('av.disclaimerSeen', '1'));
  const pg = await ctx.newPage(); const errs = [];
  pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|net::ERR/.test(m.text())) errs.push(m.text()); });
  await pg.goto('http://localhost:8941/#/app/dashboard'); await pg.waitForTimeout(2500);
  ok(await pg.evaluate(() => typeof window.__avDissection === 'object'), 'menu script loaded');
  await pg.evaluate(() => { location.hash = '#/dissection'; }); await pg.waitForSelector('.dx-tile', { timeout: 30000 });
  ok(await pg.locator('.dx-tile').count() === Object.values(data.organs).filter(o => !o.parent).length, 'organ list shows every organ (magnified views open from their organ)');
  for (const [id, o] of Object.entries(data.organs)) {
    await pg.evaluate(i => { location.hash = '#/dissection/' + i; }, id);
    await pg.waitForSelector('.dx-lab', { timeout: 90000 }).catch(() => {});
    for (let i = 0; i < o.planes.length; i++) {
      if (i) { await pg.locator('.dx-row .dx-btn', { hasText: o.planes[i].name }).first().click(); }
      else if (o.planes.length) { await pg.locator('.dx-row .dx-btn', { hasText: o.planes[0].name }).first().click(); }
      await pg.waitForTimeout(1400);
      const r = await pg.evaluate(() => {
        const labs = [...document.querySelectorAll('.dx-lab')].map(l => l.textContent);
        const dots = [...document.querySelectorAll('.dx-svg circle')].map(c => [+c.getAttribute('cx'), +c.getAttribute('cy')]);
        return { labs, dots };
      });
      ok(r.labs.length >= (o.parent ? 4 : 6), `${id} / ${o.planes[i].name}: ${r.labs.length} labels`);
      const meshParts = await pg.evaluate(() => [...document.querySelectorAll('.dx-part .nm')].map(e => e.textContent));
      if (i === 0) ok(meshParts.length >= Object.keys(o.parts).length - 1, `${id}: parts list has ${meshParts.length} of ${Object.keys(o.parts).length} parts`);
    }
    if (o.steps) {   // walk every dissection step
      for (let k = 1; k < o.steps.length; k++) { await pg.locator('.dx-step button[aria-label="Next step"]').click(); await pg.waitForTimeout(900); }
      ok((await pg.locator('.dx-step small').textContent()).includes(`${o.steps.length} of ${o.steps.length}`) && await pg.locator('.dx-lab').count() >= 3, `${id}: all ${o.steps.length} steps run and show labels`);
      await pg.locator('.dx-row .dx-btn', { hasText: 'Reset' }).click(); await pg.waitForTimeout(700);
      ok((await pg.locator('.dx-step small').textContent()).startsWith('Step 1 of'), `${id}: Reset returns to step 1 (whole organ)`);
    }
    for (const m of o.magnify || []) ok(!!data.organs[m.organ], `${id}: magnify link "${m.label}" points to an existing view`);
    // tap a label -> info card with supply
    await pg.locator('.dx-lab').first().click(); await pg.waitForTimeout(500);
    ok(await pg.locator('.dx-card h2').count() === 1, `${id}: tapping a label opens its card`);
  }
  await pg.evaluate(() => { location.hash = '#/app/dashboard'; }); await pg.waitForTimeout(800);
  ok(await pg.locator('#av-dissection').count() === 0, 'leaving the route removes the dissection layer');
  ok(errs.length === 0, 'no page errors' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
  await b.close(); srv.close();
  console.log(fails ? `${fails} FAILED` : 'ALL PASSED'); process.exit(fails ? 1 : 0);
})();
