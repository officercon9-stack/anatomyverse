// Stage 5 browser checks. Usage: node tests/stage5_checks.js <siteRoot> <outDir>
// Covers what the Stage 2 to 4 suites do not: duplicate/overlapping visible meshes in each sex, retired levator ani and its
// hidden switch, legacy ids isolating to something (not a blank view), sex-specific meshes, isolate/restore round trip.
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const [root,out]=process.argv.slice(2).map(p=>path.resolve(p));fs.mkdirSync(out,{recursive:true});
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
const srv=http.createServer((q,s)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(root,p),(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});s.end(d)})}).listen(0);
const R={checks:[],extra:{}};const ck=(n,ok,d)=>{R.checks.push({n,ok:!!ok,d});console.log((ok?'PASS ':'FAIL ')+n+(d!==undefined?' '+JSON.stringify(d).slice(0,300):''))};
const NEW12=["coccygeus-left","coccygeus-right","external-anal-sphincter-left","external-anal-sphincter-right","iliococcygeus-left","iliococcygeus-right","puboanalis-left","puboanalis-right","pubococcygeus-left","pubococcygeus-right","tendinous-arch-of-levator-ani-left","tendinous-arch-of-levator-ani-right"];
(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const mk=async(w,h,legacy)=>{const c=await b.newContext({viewport:{width:w,height:h},serviceWorkers:'block'});await c.addInitScript(l=>{localStorage.setItem('av.disclaimerSeen','1');if(l)localStorage.setItem('av.legacyPelvicFloor','1')},!!legacy);const pg=await c.newPage();pg.errs=[];pg.on('pageerror',e=>pg.errs.push(String(e).slice(0,120)));await pg.goto(`http://localhost:${srv.address().port}/#/app/lab`);await pg.waitForTimeout(10000);return pg};
// scan visible meshes: name, bbox in world space (metres)
const SCAN=()=>{const sc=globalThis.__scn;const o=[];if(!sc)return null;sc.updateMatrixWorld(true);
 sc.traverse(n=>{if(!n.isMesh||!n.geometry)return;let v=true,p=n;while(p){if(p.visible===false){v=false;break}p=p.parent}if(!v)return;
  const g=n.geometry;if(!g.boundingBox)g.computeBoundingBox();const bb=g.boundingBox;const e=n.matrixWorld.elements;let mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];
  for(const x of [bb.min.x,bb.max.x])for(const y of [bb.min.y,bb.max.y])for(const z of [bb.min.z,bb.max.z]){const X=e[0]*x+e[4]*y+e[8]*z+e[12],Y=e[1]*x+e[5]*y+e[9]*z+e[13],Z=e[2]*x+e[6]*y+e[10]*z+e[14];mn=[Math.min(mn[0],X),Math.min(mn[1],Y),Math.min(mn[2],Z)];mx=[Math.max(mx[0],X),Math.max(mx[1],Y),Math.max(mx[2],Z)]}
  const op=n.material&&n.material.opacity;o.push({name:n.name||'',sid:(n.userData&&n.userData.structureId)||'',mn,mx,vc:g.attributes.position?g.attributes.position.count:0,op:op===undefined?1:op})});return o};
const dupes=list=>{const out=[],ov=[];for(let i=0;i<list.length;i++)for(let j=i+1;j<list.length;j++){const a=list[i],c=list[j];
  const ca=a.mn.map((v,k)=>(v+a.mx[k])/2),cb=c.mn.map((v,k)=>(v+c.mx[k])/2),sa=a.mn.map((v,k)=>a.mx[k]-v),sb=c.mn.map((v,k)=>c.mx[k]-v);
  const near=ca.every((v,k)=>Math.abs(v-cb[k])<0.003)&&sa.every((v,k)=>Math.abs(v-sb[k])<=0.03*Math.max(v,sb[k],1e-4)+1e-4);
  if(near&&a.vc===c.vc&&a.vc>0)out.push([a.name,c.name,a.vc]);
  // same-structure overlap (IoU of boxes > 0.85) between different nodes
  const iv=[0,1,2].map(k=>Math.max(0,Math.min(a.mx[k],c.mx[k])-Math.max(a.mn[k],c.mn[k])));const inter=iv[0]*iv[1]*iv[2];const va=sa[0]*sa[1]*sa[2],vb=sb[0]*sb[1]*sb[2];const iou=inter/(va+vb-inter||1);
  const pair=a.name.replace(/^[mt]_/,'')===c.name.replace(/^[mt]_/,'');  // a muscle and its own tendon (m_/t_ nodes) are one structure by design
  if(iou>0.85&&a.sid&&a.sid===c.sid&&a.name!==c.name&&!pair)ov.push([a.name,c.name,Math.round(iou*100)/100])}return {out,ov}};
const pg=await mk(393,852,false);
const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
const st=()=>pg.evaluate(()=>{const s=globalThis.__avStore.getState();return {sel:s.selectedId,iso:s.isolated,hid:s.hidden,sex:s.sex}});
// ---- 1. default scene, each sex: duplicates, retired meshes, sex-specific meshes
const counts={};
for(const sx of ['female','male']){await S('setSex',sx);await pg.waitForTimeout(4500);
 const sc=await pg.evaluate(SCAN);ck(sx+': scene scan works',Array.isArray(sc)&&sc.length>100,sc&&sc.length);counts[sx]=sc.length;
 const d=dupes(sc);ck(sx+': no two visible meshes are identical copies (same box, size, vertex count)',d.out.length===0,d.out.slice(0,6));
 R.extra['sameStructureOverlaps_'+sx]=d.ov;ck(sx+': no visible same-structure meshes overlapping >85% (box IoU)',d.ov.length===0,d.ov.slice(0,6));
 const old=sc.filter(m=>/pelvic-floor-muscles/.test(m.name)&&!/(coccyg|pubo|ilio|tendinous|sphincter)/.test(m.name));ck(sx+': old aggregate levator ani meshes (m_/t_pelvic-floor-muscles_*) are not drawn by default',old.length===0,old.map(m=>m.name));
 const nw=sc.filter(m=>NEW12.includes(m.name)||NEW12.some(n=>m.name.includes(n)));ck(sx+': the twelve new pelvic-floor meshes are drawn',nw.length>=12,nw.length);
 const hm=sc.filter(m=>/^hm_(uterus|ovary|tube|cervix|fimbriae)/.test(m.name));const tes=sc.filter(m=>/testis|epididym|prostate|seminal/.test(m.name+m.sid));
 ck(sx+': sex-specific meshes follow the switch',sx==='female'?(hm.length>0&&tes.length===0):(hm.length===0&&tes.length>0),{hmFemaleRepro:hm.length,maleRepro:tes.length});
 await pg.screenshot({path:`${out}/default_${sx}_393.png`})}
R.extra.visibleMeshCounts=counts;
// ---- 2. legacy ids: isolating them shows something and is not blank
await S('setSex','female');await pg.waitForTimeout(3500);
const nonBg=async f=>{await pg.screenshot({path:f});return pg.evaluate(async src=>{const im=new Image();im.src=src;await im.decode().catch(()=>{});return 0},f)};
for(const id of ['pelvic-floor-muscles','pelvic-floor-muscles-left','pelvic-floor-muscles-right']){
 await S('restoreVisibility');await S('select',null);await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(2200);await S('isolate',[id]);await pg.waitForTimeout(2200);
 const sc=await pg.evaluate(SCAN);const vis=sc.filter(m=>NEW12.some(n=>m.name.includes(n))&&m.op>0.5);const s=await st();
 await pg.screenshot({path:`${out}/legacy_iso_${id}_393.png`});
 ck('legacy id '+id+': focus selects it and isolation draws new meshes (not blank)',s.sel===id&&vis.length>0,{sel:s.sel,drawnNew:vis.length})}
// ---- 3. each new structure: select, isolate, restore round trip; visible mesh count returns
await S('restoreVisibility');await S('select',null);await pg.waitForTimeout(1200);const base=(await pg.evaluate(SCAN)).length;
let bad=[];for(const id of NEW12){for(const sx of ['female','male']){await S('setSex',sx);await pg.waitForTimeout(1500);await S('restoreVisibility');await S('select',null);await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(900);const a=await st();await S('isolate',[id]);await pg.waitForTimeout(900);const i=await st();await S('restoreVisibility');await S('select',null);await pg.waitForTimeout(700);const r=await st();
  if(a.sel!==id||!i.iso||i.iso[0]!==id||(r.iso&&r.iso.length)||(r.hid&&r.hid.length))bad.push([id,sx,a.sel,i.iso,r.iso,r.hid])}}
ck('12 new structures x both sexes: select, isolate, restore leave no isolation or hidden state',bad.length===0,bad.slice(0,4));
await S('setSex','female');await pg.waitForTimeout(3000);await S('restoreVisibility');await S('select',null);await pg.waitForTimeout(1500);
const after=(await pg.evaluate(SCAN)).length;ck('visible mesh count is the same before and after the round trips',Math.abs(after-base)<=2,{base,after});
// ---- 4. rapid sex switching x10 does not break the scene
for(let k=0;k<10;k++){await S('setSex',k%2?'female':'male');await pg.waitForTimeout(350)}
await S('setSex','female');await pg.waitForTimeout(4000);const sc2=await pg.evaluate(SCAN);const d2=dupes(sc2);
ck('after 10 rapid sex switches: scene intact, still no duplicate visible meshes',sc2.length>=base-2&&d2.out.length===0,{n:sc2.length,base,dup:d2.out.length});
ck('no page errors so far',pg.errs.length===0,pg.errs);
await pg.context().close();
// ---- 5. hidden legacy switch brings the old mesh back, and the new ones stay
const pl=await mk(393,852,true);await pl.evaluate(()=>globalThis.__avStore.getState().setSex('female'));await pl.waitForTimeout(4500);
const scl=await pl.evaluate(SCAN);const oldl=scl.filter(m=>/pelvic-floor-muscles/.test(m.name)&&!/(coccyg|pubo|ilio|tendinous|sphincter)/.test(m.name));
ck('hidden switch av.legacyPelvicFloor=1: the 4 old meshes are drawn again',oldl.length===4,oldl.map(m=>m.name));
ck('hidden switch: the twelve new meshes are still drawn',scl.filter(m=>NEW12.some(n=>m.name.includes(n))).length>=12);
await pl.screenshot({path:`${out}/legacy_switch_on_393.png`});ck('no page errors with the switch on',pl.errs.length===0,pl.errs);
fs.writeFileSync(out+'/stage5_checks_results.json',JSON.stringify(R,null,1));
const f=R.checks.filter(c=>!c.ok);console.log(`\nRESULT ${R.checks.length-f.length}/${R.checks.length} pass`);await b.close();srv.close();process.exit(f.length?1:0)})();
