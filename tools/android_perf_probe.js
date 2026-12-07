/* 3D Anatomy: on-device performance probe. Read-only: it changes nothing in the app except (optionally) the selection
   when you call avProbeSteps(). It shows no dialogs.

   HOW TO USE (phone plugged in by USB, USB debugging on, test APK installed):
   1. On the computer open Chrome and go to chrome://inspect/#devices, click "inspect" under the 3D Anatomy TEST WebView.
   2. In the DevTools Console paste this whole file and press Enter.
   3. Orbit/zoom the model with your finger for the whole time while it measures:   await avProbe(15000)
   4. Copy the printed JSON into the results sheet (ANDROID_TEST_BUILD.md, section 6).
   Other helpers:
     await avProbeSteps()   // selects each new structure in turn and times how long until two frames are drawn
     avProbeMem()           // quick memory + GPU counters, call it at the start, after 5 minutes, after 10 minutes
*/
(function () {
  const r = n => Math.round(n * 100) / 100;
  const pct = (a, p) => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.min(s.length - 1, Math.floor(p * s.length))] : null; };
  const gl = () => { const s = globalThis.__r3s; return s && s.gl ? s.gl : null; };
  function avProbeMem() {
    const g = gl(); const m = performance.memory || {};
    const info = g ? { calls: g.info.render.calls, triangles: g.info.render.triangles, geometries: g.info.memory.geometries, textures: g.info.memory.textures } : null;
    return { t: new Date().toISOString(), usedJSHeapMB: m.usedJSHeapSize ? r(m.usedJSHeapSize / 1048576) : null, totalJSHeapMB: m.totalJSHeapSize ? r(m.totalJSHeapSize / 1048576) : null, gpuCounters: info, sex: globalThis.__avStore && globalThis.__avStore.getState().sex };
  }
  async function avProbe(ms) {
    ms = ms || 15000;
    const nav = performance.getEntriesByType('navigation')[0] || {};
    const glbs = performance.getEntriesByType('resource').filter(e => /\.glb/.test(e.name)).map(e => ({ file: e.name.split('/').pop(), ms: Math.round(e.duration), kB: Math.round((e.transferSize || e.encodedBodySize || 0) / 1024) }));
    const g = gl(); let renderer = null;
    try { const c = g && g.getContext(); const x = c && c.getExtension('WEBGL_debug_renderer_info'); renderer = x ? c.getParameter(x.UNMASKED_RENDERER_WEBGL) : null; } catch (e) {}
    const deltas = []; let last = performance.now(); const t0 = last;
    await new Promise(res => { const f = t => { deltas.push(t - last); last = t; (t - t0 < ms) ? requestAnimationFrame(f) : res(); }; requestAnimationFrame(f); });
    deltas.shift();
    const sum = deltas.reduce((a, b) => a + b, 0);
    const rep = {
      device: { ua: navigator.userAgent, cores: navigator.hardwareConcurrency, deviceMemoryGB: navigator.deviceMemory || null, dpr: devicePixelRatio, viewport: innerWidth + 'x' + innerHeight, gpu: renderer },
      loading: { domContentLoadedMs: Math.round(nav.domContentLoadedEventEnd || 0), loadEventMs: Math.round(nav.loadEventEnd || 0), glbDownloads: glbs },
      frames: { seconds: r(sum / 1000), count: deltas.length, avgFps: r(1000 * deltas.length / sum), medianFrameMs: r(pct(deltas, 0.5)), p95FrameMs: r(pct(deltas, 0.95)), p99FrameMs: r(pct(deltas, 0.99)), over33ms: deltas.filter(d => d > 33.4).length, over50ms: deltas.filter(d => d > 50).length, worstMs: r(Math.max(...deltas)) },
      memory: avProbeMem(),
      note: 'avgFps below ~24 or p95 above ~50 ms while orbiting = too slow for this device. If the model was still loading, run it again.'
    };
    console.log(JSON.stringify(rep, null, 1)); return rep;
  }
  async function avProbeSteps() {
    const S = globalThis.__avStore; if (!S) { console.log('app store not found'); return; }
    const ids = ['pubococcygeus-left', 'iliococcygeus-right', 'coccygeus-left', 'puboanalis-right', 'tendinous-arch-of-levator-ani-left', 'external-anal-sphincter-right', 'ovary', 'uterine-tube', 'uterus', 'pelvic-floor-muscles'];
    const out = [];
    S.getState().setSex('female'); await new Promise(r2 => setTimeout(r2, 3000));
    for (const id of ids) {
      S.getState().restoreVisibility(); S.getState().select(null);
      const t = performance.now(); S.getState().focusStructure(id, { reveal: true });
      await new Promise(r2 => requestAnimationFrame(() => requestAnimationFrame(r2)));
      out.push({ id, msToTwoFrames: Math.round(performance.now() - t), selected: S.getState().selectedId });
      await new Promise(r2 => setTimeout(r2, 1500));
    }
    S.getState().restoreVisibility(); S.getState().select(null);
    console.log(JSON.stringify(out, null, 1)); return out;
  }
  globalThis.avProbe = avProbe; globalThis.avProbeMem = avProbeMem; globalThis.avProbeSteps = avProbeSteps;
  console.log('Probe ready: await avProbe(15000) | await avProbeSteps() | avProbeMem()');
})();
