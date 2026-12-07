// Usage: node split_probe.js <siteRoot> <outDir> [W H]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const [root,out]=[path.resolve(process.argv[2]),path.resolve(process.argv[3])];fs.mkdirSync(out,{recursive:true});
const W=+process.argv[4]||393,H=+process.argv[5]||852;
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
(async()=>{
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(root,p),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const c=await b.newContext({viewport:{width:W,height:H},serviceWorkers:'block'});await c.addInitScript(()=>localStorage.setItem('av.disclaimerSeen','1'));
const pg=await c.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e).slice(0,100)));
await pg.goto(`http://localhost:${srv.address().port}/#/app/lab`);await pg.waitForTimeout(9500);
const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
const st=()=>pg.evaluate(()=>{const s=globalThis.__avStore.getState();return {sel:s.selectedId,iso:s.isolated,sex:s.sex}});
const NODES=['hm_ovary_l','hm_ovary_r','hm_tube_ampulla_l','hm_tube_ampulla_r','hm_tube_isthmus_l','hm_tube_isthmus_r','hm_tube_infundibulum_l','hm_tube_infundibulum_r','hm_tube_intramural','hm_fimbriae_l','hm_fimbriae_r','hm_uterus_body','hm_cervix'];
const vis=()=>pg.evaluate(n=>{const d=globalThis.__anatomyverse.debugObject;const o={};for(const k of n){try{const r=d(k);o[k]=r&&r.visible?1:0}catch(e){o[k]='?'}}return o},NODES);
await S('setSex','female');await pg.waitForTimeout(3500);
const res={};
for(const id of ['ovary','ovary-left','ovary-right','uterine-tube','uterine-tube-left','uterine-tube-right','uterus','fimbriae-of-uterine-tube']){
  await S('restoreVisibility');await S('select',null);await pg.waitForTimeout(500);
  await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(2200);
  const a=await st();
  await pg.screenshot({path:`${out}/focus_${id}_${W}.png`});
  await S('isolate',[id]);await pg.waitForTimeout(2200);
  const iso=await st();const v=await vis();
  await pg.screenshot({path:`${out}/iso_${id}_${W}.png`});
  await S('restoreVisibility');await pg.waitForTimeout(800);
  res[id]={sel:a.sel,iso:iso.iso,visible:Object.entries(v).filter(([k,x])=>x===1).map(([k])=>k).join(' ')||'(none flagged visible)',raw:v};
  console.log(id,'sel=',a.sel,'| iso=',JSON.stringify(iso.iso),'| visible:',res[id].visible)}
fs.writeFileSync(`${out}/probe_${W}.json`,JSON.stringify(res,null,1));console.log('errors',errs);
await b.close();srv.close();process.exit(0)})();
