/* 3D Anatomy: phone layout helpers (UI only, no content or logic changes).
   - Lesson screen: the 3D preview can be collapsed ("Hide 3D"), the lesson text can be collapsed
     ("Hide text") so the model gets the screen, and the tool rows can be hidden ("Controls").
   - Main menu: adds a "Credits and licences" link (full attribution lives on the Content sources page). */
(function () {
  'use strict';
  var body = document.body, K3 = 'av.lesson3d', KC = 'av.lessonCtl', KT = 'av.lessonText';
  function get(k, d) { try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function inLesson() { return /#\/app\/lessons\/[^/?]+/.test(location.hash) || /#\/lessons\/[^/?]+/.test(location.hash); }

  function apply() {
    if (inLesson()) {
      body.setAttribute('data-av-lesson', '1');
      body.setAttribute('data-av-3d', get(K3, 'on'));
      body.setAttribute('data-av-ctl', get(KC, 'off'));
      body.setAttribute('data-av-txt', get(KT, 'on'));
    } else {
      body.removeAttribute('data-av-lesson'); body.removeAttribute('data-av-3d');
      body.removeAttribute('data-av-ctl'); body.removeAttribute('data-av-txt');
    }
  }
  function mk(id, label) {
    var b = document.createElement('button'); b.type = 'button'; b.id = id; b.className = 'avl-tog'; b.textContent = label; return b;
  }
  function paint() {
    var a = document.getElementById('avl-3d'), c = document.getElementById('avl-ctl'), t = document.getElementById('avl-txt');
    if (a) { var on = body.getAttribute('data-av-3d') !== 'off'; a.textContent = on ? 'Hide 3D' : 'Show 3D'; a.setAttribute('aria-pressed', String(on)); }
    if (c) { var co = body.getAttribute('data-av-ctl') === 'on'; c.textContent = co ? 'Hide controls' : 'Controls'; c.setAttribute('aria-pressed', String(co)); }
    if (t) {
      var tx = body.getAttribute('data-av-txt') !== 'off';
      t.textContent = tx ? 'Hide text' : 'Show text';
      t.setAttribute('aria-pressed', String(tx));
      t.setAttribute('aria-expanded', String(tx));
      t.setAttribute('aria-label', tx ? 'Collapse the lesson text' : 'Show the lesson text');
    }
  }
  function mountLesson() {
    if (!inLesson()) return;
    var head = document.querySelector('main aside.av-panel > div.border-b');
    if (!head || head.querySelector('#avl-bar')) return;
    var bar = document.createElement('div'); bar.id = 'avl-bar';
    var a = mk('avl-3d', 'Hide 3D'), c = mk('avl-ctl', 'Controls'), t = mk('avl-txt', 'Hide text');
    // the model and the text cannot both be collapsed, or the screen would be empty
    function setBoth(k3, kt) {
      set(K3, k3); set(KT, kt);
      body.setAttribute('data-av-3d', k3); body.setAttribute('data-av-txt', kt);
      paint();
      setTimeout(function () { window.dispatchEvent(new Event('resize')); }, 60);
    }
    a.onclick = function () {
      var v = body.getAttribute('data-av-3d') === 'off' ? 'on' : 'off';
      setBoth(v, v === 'off' ? 'on' : body.getAttribute('data-av-txt') || 'on');
    };
    t.onclick = function () {
      var v = body.getAttribute('data-av-txt') === 'off' ? 'on' : 'off';
      setBoth(v === 'off' ? 'on' : body.getAttribute('data-av-3d') || 'on', v);
      if (v === 'on') {                       // put the reader back where they were reading
        var sc = document.querySelector('main aside.av-panel > div.min-h-0');
        if (sc) sc.scrollTop = 0;
      }
    };
    c.onclick = function () { var v = body.getAttribute('data-av-ctl') === 'on' ? 'off' : 'on'; set(KC, v); body.setAttribute('data-av-ctl', v); paint(); };
    bar.appendChild(a); bar.appendChild(t); bar.appendChild(c); head.appendChild(bar); paint();
  }
  function mountMenu() {
    var dlg = document.querySelector('div[role=dialog] .av-nav-link');
    dlg = dlg && dlg.closest('div[role=dialog]');
    if (!dlg || dlg.querySelector('#avl-credits')) return;
    var foot = dlg.querySelector('.mt-auto'); if (!foot) return;
    var a = document.createElement('a'); a.id = 'avl-credits'; a.href = '#/legal/sources'; a.className = 'av-nav-link';
    var s = document.createElement('span'); s.className = 'min-w-0 flex-1 truncate'; s.textContent = 'Credits and licences'; a.appendChild(s);
    foot.appendChild(a);
  }
  function tick() { apply(); mountLesson(); mountMenu(); }
  window.addEventListener('hashchange', function () { tick(); window.dispatchEvent(new Event('resize')); });
  var pend = 0;
  new MutationObserver(function () { if (pend) return; pend = 1; setTimeout(function () { pend = 0; tick(); }, 150); }).observe(document.body, { childList: true, subtree: true });
  tick();
})();
