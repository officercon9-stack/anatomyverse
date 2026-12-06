/* 3D Anatomy - 2-day free trial, then a one-time in-app "Unlock full app" purchase (Google Play Billing).
   Active only inside the installed Android app. The public web version is never locked.
   Google Play product id (create it in Play Console, type: one-time / non-consumable): full_unlock */
(function () {
  'use strict';
  var PRODUCT_ID = 'full_unlock';
  var TRIAL_MS = 2 * 24 * 60 * 60 * 1000;
  var K_START = 'av_trial_start', K_SEEN = 'av_trial_seen', K_UNLOCK = 'av_unlocked';
  var cap = window.Capacitor;
  var native = !!(cap && typeof cap.isNativePlatform === 'function' && cap.isNativePlatform());
  if (!native && location.search.indexOf('paywall=1') < 0) return; /* ?paywall=1 previews it on the web */

  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  /* Trial clock: never runs backwards, so setting the phone clock back does not extend the trial. */
  var now = Date.now();
  var seen = parseInt(get(K_SEEN) || '0', 10) || 0;
  if (now < seen) now = seen; else set(K_SEEN, String(now));
  var start = parseInt(get(K_START) || '0', 10);
  if (!start) { start = now; set(K_START, String(start)); }
  function remaining() { var n = Math.max(Date.now(), parseInt(get(K_SEEN) || '0', 10) || 0); set(K_SEEN, String(n)); return TRIAL_MS - (n - start); }

  var unlocked = get(K_UNLOCK) === '1';
  var price = '', storeReady = false, msg = '', root = null, chip = null, chipHidden = false;

  function fmt(ms) {
    var m = Math.max(0, Math.floor(ms / 60000)), d = Math.floor(m / 1440), h = Math.floor((m % 1440) / 60);
    return d > 0 ? d + 'd ' + h + 'h' : h > 0 ? h + 'h ' + (m % 60) + 'm' : (m % 60) + 'm';
  }
  function css(el, s) { el.style.cssText = s; return el; }
  function el(tag, s, txt) { var e = document.createElement(tag); if (s) css(e, s); if (txt) e.textContent = txt; return e; }

  function buildWall() {
    var w = css(el('div'), 'position:fixed;inset:0;z-index:2147483647;display:flex;padding:max(16px,env(safe-area-inset-top,0px)) max(16px,env(safe-area-inset-right,0px)) max(16px,env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;background:radial-gradient(ellipse at 50% 30%,#17386a 0%,#071428 70%);color:#e6edf7;font:15px/1.5 system-ui,-apple-system,sans-serif;text-align:center');
    w.id = 'avpw';
    var card = css(el('div'), 'max-width:380px;width:100%;margin:auto');
    card.appendChild(css(el('div', '', '3D Anatomy'), 'font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:#8fb2e8;margin-bottom:14px'));
    card.appendChild(css(el('div', '', 'Your 2-day free trial has ended'), 'font-size:clamp(20px,6vw,28px);font-weight:700;line-height:1.25;margin-bottom:12px'));
    card.appendChild(css(el('div', '', 'Unlock the full app once and keep it forever: every system, structure, label, search and isolation tool, with no subscription.'), 'color:#b9c8e0;margin-bottom:22px'));
    var buy = css(el('button', '', ''), 'width:100%;padding:15px;min-height:48px;border:0;border-radius:12px;background:#c0313b;color:#fff;font-size:17px;font-weight:700');
    buy.id = 'avpw-buy';
    buy.onclick = purchase;
    card.appendChild(buy);
    var rest = css(el('button', '', 'Restore purchase'), 'margin-top:12px;background:none;border:0;color:#8fb2e8;font-size:14px;text-decoration:underline;padding:8px');
    rest.onclick = restore;
    card.appendChild(rest);
    var m = css(el('div', '', ''), 'margin-top:10px;min-height:20px;font-size:13px;color:#f0b4b8');
    m.id = 'avpw-msg';
    card.appendChild(m);
    w.appendChild(card);
    return w;
  }
  function paintWall() {
    if (!root) return;
    var b = root.querySelector('#avpw-buy');
    b.textContent = price ? 'Unlock full app – ' + price : 'Unlock full app';
    b.disabled = !storeReady; b.style.opacity = storeReady ? '1' : '.55';
    root.querySelector('#avpw-msg').textContent = msg || (storeReady ? '' : 'Connecting to Google Play…');
  }
  function showWall() {
    if (unlocked) return;
    if (!root) { root = buildWall(); document.body.appendChild(root); }
    root.style.display = 'flex'; paintWall();
    if (chip) chip.style.display = 'none';
  }
  function hideAll() {
    if (root) root.style.display = 'none';
    if (chip) chip.style.display = 'none';
  }

  /* Small dismissible trial chip: tap x to hide it for this session so it never blocks the model. */
  function paintChip() {
    if (unlocked || chipHidden) { if (chip) chip.style.display = 'none'; return; }
    if (!document.body) return;
    if (!chip) {
      chip = css(el('div'), 'position:fixed;left:max(34px,env(safe-area-inset-left,0px));bottom:calc(84px + env(safe-area-inset-bottom,0px));max-width:calc(100vw - 80px);z-index:2147482000;display:flex;align-items:center;gap:8px;padding:6px 6px 6px 12px;border-radius:999px;background:rgba(7,20,40,.88);border:1px solid rgba(143,178,232,.35);color:#e6edf7;font:12px system-ui,sans-serif');
      var t = el('span'); t.id = 'avpw-t'; t.onclick = function () { msg = ''; if (root) root.style.display = 'flex'; else { root = buildWall(); document.body.appendChild(root); } paintWall(); var c = css(el('button', '', 'Continue trial'), 'position:fixed;bottom:calc(24px + env(safe-area-inset-bottom,0px));left:50%;transform:translateX(-50%);background:none;border:1px solid #3b5f99;color:#e6edf7;border-radius:999px;padding:10px 18px;font-size:14px'); c.onclick = function () { root.style.display = 'none'; c.remove(); }; root.appendChild(c); };
      chip.appendChild(t);
      var x = css(el('button', '', '×'), 'width:24px;height:24px;border-radius:50%;border:0;background:rgba(255,255,255,.12);color:#fff;font-size:15px;line-height:1');
      x.setAttribute('aria-label', 'Hide'); x.onclick = function () { chipHidden = true; chip.style.display = 'none'; };
      chip.appendChild(x); document.body.appendChild(chip);
    }
    chip.style.display = 'flex';
    chip.querySelector('#avpw-t').textContent = 'Free trial: ' + fmt(remaining()) + ' left · Unlock';
  }

  function tick() {
    if (unlocked) { hideAll(); return; }
    if (remaining() <= 0) showWall(); else paintChip();
  }

  function setUnlocked() {
    unlocked = true; set(K_UNLOCK, '1'); hideAll();
  }

  /* ---- Google Play Billing via cordova-plugin-purchase (global CdvPurchase) ---- */
  var P = null;
  function refresh() {
    if (!P) return;
    var store = P.store, prod = store.get(PRODUCT_ID, P.Platform.GOOGLE_PLAY);
    if (prod) {
      storeReady = true;
      var o = prod.getOffer && prod.getOffer();
      var ph = o && o.pricingPhases && o.pricingPhases[0];
      if (ph && ph.price) price = ph.price; else if (prod.pricing && prod.pricing.price) price = prod.pricing.price;
    }
    try { if (store.owned(PRODUCT_ID)) setUnlocked(); } catch (e) {}
    paintWall();
  }
  function initStore() {
    P = window.CdvPurchase; if (!P) return false;
    var store = P.store;
    store.register([{ id: PRODUCT_ID, type: P.ProductType.NON_CONSUMABLE, platform: P.Platform.GOOGLE_PLAY }]);
    store.when().productUpdated(refresh).receiptUpdated(refresh)
      .approved(function (tx) { tx.finish(); })
      .finished(function () { setUnlocked(); });
    store.error(function (e) { msg = 'Google Play: ' + (e && e.message ? e.message : 'something went wrong'); paintWall(); });
    store.initialize([P.Platform.GOOGLE_PLAY]).then(refresh);
    return true;
  }
  function purchase() {
    if (!P) return; msg = '';
    var prod = P.store.get(PRODUCT_ID, P.Platform.GOOGLE_PLAY), offer = prod && prod.getOffer();
    if (!offer) { msg = 'This purchase is not available right now. Check your connection and try again.'; paintWall(); return; }
    offer.order().then(function (err) { if (err && err.code !== P.ErrorCode.PAYMENT_CANCELLED) { msg = err.message || 'Purchase failed.'; paintWall(); } });
  }
  function restore() {
    if (!P) return; msg = 'Checking Google Play…'; paintWall();
    P.store.restorePurchases().then(function () { refresh(); if (!unlocked) { msg = 'No previous purchase found on this Google account.'; paintWall(); } });
  }

  if (native) {
    var tries = 0, iv = setInterval(function () { tries++; if (initStore() || tries > 60) clearInterval(iv); }, 500);
  } else { storeReady = false; msg = 'Preview only: purchases work in the Android app.'; }

  tick(); setInterval(tick, 30000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) tick(); });
})();
