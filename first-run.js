(function(){
  try{ if(localStorage.getItem('av.disclaimerSeen')==='1') return; }catch(e){}
  function show(){
    /* One-time notice shown as a centred dialog on a dimmed background (not a banner over the content). */
    var d=document.createElement('div');
    d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label','Educational use notice');
    d.style.cssText='position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:max(16px,env(safe-area-inset-top,0px)) 16px max(16px,env(safe-area-inset-bottom,0px));box-sizing:border-box;background:rgba(3,8,20,.72);font:14px/1.45 Inter,system-ui,sans-serif';
    d.innerHTML='<div style="width:min(420px,100%);max-height:100%;overflow:auto;box-sizing:border-box;padding:18px;border-radius:16px;background:#101a30;color:#e6edf7;border:1px solid rgba(255,255,255,.18);box-shadow:0 8px 30px rgba(0,0,0,.5)"><div style="font-weight:600;font-size:16px;margin-bottom:6px">For education only</div><div style="color:#b9c6da">3D Anatomy helps you study anatomy. It is not medical advice and does not diagnose or treat anything. Models are simplified for teaching.</div><div style="display:flex;gap:12px;justify-content:flex-end;align-items:center;margin-top:14px"><a href="#/legal/disclaimer" style="color:#7dd3fc;font-size:13px;padding:10px 4px">Read more</a><button type="button" style="border:0;border-radius:10px;padding:11px 18px;min-height:44px;background:#22d3ee;color:#04202a;font:600 14px Inter,system-ui,sans-serif;cursor:pointer">I understand</button></div></div>';
    d.querySelector('button').addEventListener('click',function(){try{localStorage.setItem('av.disclaimerSeen','1')}catch(e){}d.remove()});
    d.querySelector('a').addEventListener('click',function(){try{localStorage.setItem('av.disclaimerSeen','1')}catch(e){}d.remove()});
    document.body.appendChild(d);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(show,1200)});else setTimeout(show,1200);
})();
if('serviceWorker' in navigator && !window.Capacitor && (location.protocol==='https:'||location.hostname==='localhost')){
  window.addEventListener('load',function(){navigator.serviceWorker.register('./sw.js').then(function(){return navigator.serviceWorker.ready}).then(function(reg){setTimeout(function(){var u=performance.getEntriesByType('resource').map(function(e){return e.name}).filter(function(x){return !/\/models\//.test(x)});if(reg.active)reg.active.postMessage({cache:u.concat([location.href.split('#')[0]])})},4000)}).catch(function(){})});
}
