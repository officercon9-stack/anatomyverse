// Every label must point at its own part: walks every organ (and magnified view), every step, every cut plane,
// at the default framing and zoomed in, and asks the viewer whether each label's dot sits on its own part.
//   node tests/dissection_label_check.cjs
const pw = require('/opt/npm-tools/node_modules/playwright');
const { serve, launch } = require('../source/serve_lib.cjs');
const path = require('path'), fs = require('fs');
const root = path.join(__dirname, '..');
(async () => {
  const data = JSON.parse(fs.readFileSync(path.join(root, 'dissection/organs.json'), 'utf8'));
  const srv = await serve(root, 8981); const b = await launch(pw);
  const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, serviceWorkers: 'block' });
  await ctx.addInitScript(() => localStorage.setItem('av.disclaimerSeen', '1'));
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
  await pg.goto('http://localhost:8981/#/dissection'); await pg.waitForSelector('.dx-tile');
  let views = 0, labels = 0; const hard = [], soft = [];
  const check = async (where) => {
    await pg.waitForTimeout(700);
    const r = await pg.evaluate(() => ({ n: (window.__dxView.lastLabels || []).length, bad: window.__dxView.checkLabels() }));
    views++; labels += r.n;
    for (const x of r.bad) (x.soft ? soft : hard).push(`${where}: "${x.label}" ${x.problem} (${x.on})`);
  };
  for (const [id, o] of Object.entries(data.organs)) {
    await pg.evaluate(i => { location.hash = '#/dissection/' + i; }, id);
    await pg.waitForSelector('.dx-lab', { timeout: 90000 }).catch(() => {});
    await pg.waitForTimeout(900);
    const n = o.steps ? o.steps.length : 1;
    for (let s = 0; s < n; s++) {
      if (s) await pg.locator('.dx-step button[aria-label="Next step"]').click();
      await check(`${id} step ${s + 1}`);
      // zoomed in, as a student would pinch: move the camera halfway to the target
      await pg.evaluate(() => { const v = window.__dxView; v.camera.position.lerp(v.controls.target, 0.5); v.controls.update(); v.requestRender(); v.labelsSoon(10); });
      await check(`${id} step ${s + 1} zoomed`);
    }
    for (let i = 0; i < (o.planes || []).length; i++) {
      await pg.locator('.dx-row .dx-btn', { hasText: o.planes[i].name }).first().click();
      await check(`${id} cut "${o.planes[i].name}"`);
    }
  }
  console.log(`${views} views, ${labels} labels checked`);
  console.log(`labels not on their own part: ${hard.length}`); hard.forEach(x => console.log('  FAIL ' + x));
  console.log(`labels on a part seen through a see-through layer: ${soft.length}`); soft.slice(0, 40).forEach(x => console.log('  note ' + x));
  console.log('page errors:', errs.length ? errs.slice(0, 3) : 'none');
  await b.close(); srv.close(); process.exit(hard.length || errs.length ? 1 : 0);
})();
