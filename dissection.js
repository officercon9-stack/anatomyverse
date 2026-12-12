/* 3D Anatomy: Dissection menu.
   Adds "Dissection" to the main menu and opens #/dissection (organ list) and #/dissection/<organ>
   (cut-open organ with labels and supply) in a full-screen layer. The 3D viewer (dissection/viewer.js)
   and the organ models are only downloaded when the layer is opened. */
(function () {
  'use strict';
  var V = '2', BASE = './dissection/', view = null, host = null, dataP = null, modP = null, entry = '';

  function route() { var m = /^#\/dissection(?:\/([a-z-]+))?\/?(?:\?.*)?$/.exec(location.hash); return m ? { organ: m[1] || '' } : null; }
  function loadData() { return dataP || (dataP = fetch(BASE + 'organs.json?v=' + V).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(function (e) { dataP = null; throw e; })); }
  function loadMod() { return modP || (modP = import(BASE + 'viewer.js?v=' + V).catch(function (e) { modP = null; throw e; })); }
  function go(organ) { location.hash = '#/dissection' + (organ ? '/' + organ : ''); }
  // go back to the screen the user opened Dissection from
  function close() { location.hash = entry || '#/app'; }

  function showError(msg) {
    if (!host) return;
    host.innerHTML = '';
    var box = document.createElement('div');
    box.style.cssText = 'position:fixed;inset:0;z-index:60;display:grid;place-items:center;background:var(--av-bg,#0f2149);color:var(--av-text,#fff);font:14px system-ui,sans-serif;text-align:center;padding:24px';
    box.innerHTML = '<div><p></p><button type="button" style="margin-top:10px;border:1px solid #3a5ca3;background:#183166;color:#fff;border-radius:10px;padding:8px 14px;font:inherit">Close</button></div>';
    box.querySelector('p').textContent = msg; box.querySelector('button').onclick = close;
    host.appendChild(box);
  }

  function open(r) {
    if (view) { view.destroy(); view = null; }
    if (!host) { host = document.createElement('div'); host.id = 'av-dissection'; document.body.appendChild(host); }
    host.innerHTML = '';
    document.documentElement.setAttribute('data-av-dissection', '1');
    var token = {}; open.token = token;
    Promise.all([loadData(), loadMod()]).then(function (res) {
      if (open.token !== token || !route()) return;
      host.innerHTML = '';
      view = res[1].mountDissection(host, { data: res[0], base: BASE, organ: r.organ, go: go, close: close });
    }).catch(function (e) {
      console.warn('[dissection]', e);
      showError(navigator.onLine === false ? 'Dissection needs to download once. Connect to the internet and try again.' : 'Dissection could not be opened. Please try again.');
    });
  }
  function shut() {
    open.token = null;
    if (view) { view.destroy(); view = null; }
    if (host) { host.remove(); host = null; }
    document.documentElement.removeAttribute('data-av-dissection');
  }
  function sync(e) {
    var r = route();
    if (r) {
      if (e && e.oldURL && !/#\/dissection/.test(e.oldURL)) { var i = e.oldURL.indexOf('#'); entry = i >= 0 ? e.oldURL.slice(i) : ''; }
      open(r);
    } else if (host) shut();
  }

  // menu entry, next to the other links in the slide-out menu
  function mountMenu() {
    // the slide-out menu (phones) and the sidebar (wide screens) each get one entry, after the third link
    var seen = [];
    Array.prototype.forEach.call(document.querySelectorAll('.av-nav-link'), function (l) { if (l.id !== 'avl-credits' && !l.classList.contains('avd-menu') && seen.indexOf(l.parentNode) < 0) seen.push(l.parentNode); });
    seen.forEach(function (box) { if (!box.querySelector('.avd-menu')) addEntry(box); });
  }
  function addEntry(box) {
    var links = Array.prototype.filter.call(box.children, function (c) { return c.classList && c.classList.contains('av-nav-link') && c.id !== 'avl-credits'; });
    if (links.length < 4) return;   // main link list only, not the account/footer group
    var after = links[Math.min(links.length - 1, 2)];
    var a = document.createElement('a'); a.href = '#/dissection'; a.className = after.className.replace(/\bactive\b/g, '') + ' avd-menu';
    if (!document.getElementById('avd-menu')) a.id = 'avd-menu';
    var ref = after.querySelector('svg');
    if (ref) {   // same size and colour classes as the other menu icons; a scalpel drawn in the same line style
      var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      ['class', 'width', 'height', 'stroke-width', 'aria-hidden'].forEach(function (k) { if (ref.getAttribute(k)) svg.setAttribute(k, ref.getAttribute(k)); });
      svg.setAttribute('viewBox', '0 0 24 24'); svg.setAttribute('fill', 'none'); svg.setAttribute('stroke', 'currentColor');
      svg.setAttribute('stroke-linecap', 'round'); svg.setAttribute('stroke-linejoin', 'round');
      svg.innerHTML = '<path d="M3 21l8.5-8.5"/><path d="M11.5 12.5l7.8-7.8a2.1 2.1 0 0 1 3 3l-6.3 6.3c-1.6 1.6-3.7 2.5-6 2.5"/><path d="M8 16l-2-2"/>';
      a.appendChild(svg);
    }
    var s = document.createElement('span'); s.className = 'min-w-0 flex-1 truncate'; s.textContent = 'Dissection';
    a.appendChild(s);
    a.addEventListener('click', function () { if (!a.closest('[role=dialog]')) return; var esc = new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }); setTimeout(function () { document.dispatchEvent(esc); }, 0); });
    after.parentNode.insertBefore(a, after.nextSibling);
  }
  window.addEventListener('hashchange', sync);
  var pend = 0;
  new MutationObserver(function () { if (pend) return; pend = 1; setTimeout(function () { pend = 0; mountMenu(); }, 200); }).observe(document.body, { childList: true, subtree: true });
  sync(); mountMenu();
  window.__avDissection = { open: go };
})();
