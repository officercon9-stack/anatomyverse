// In-app experiment harness. Builds a THROWAWAY copy of the site in /tmp (symlinks to the repo), applies the
// draft-records patch and an experimental asset entry in memory-only copies, then drives the real app.
// Usage: node inapp_test.js <repoRoot> <outDir>      Nothing in the repo is modified.
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path'),cp=require('child_process');
const repo=path.resolve(process.argv[2]),out=path.resolve(process.argv[3]);fs.mkdirSync(out,{recursive:true});
const tmp='/tmp/s2exp';cp.execSync(`rm -rf ${tmp} && mkdir -p ${tmp}/assets ${tmp}/models ${tmp}/source`);
for(const f of fs.readdirSync(repo)){if(['assets','models','source','experimental','.git'].includes(f))continue;fs.symlinkSync(path.join(repo,f),path.join(tmp,f))}
for(const f of fs.readdirSync(repo+'/models')){if(f==='lite')continue;fs.symlinkSync(path.join(repo,'models',f),path.join(tmp,'models',f))}
fs.mkdirSync(tmp+'/models/lite');for(const f of fs.readdirSync(repo+'/models/lite'))fs.symlinkSync(path.join(repo,'models/lite',f),path.join(tmp,'models/lite',f));

for(const d of ['/models/experimental-hubmap-duct.glb','/models/lite/experimental-hubmap-duct.glb'])fs.copyFileSync(repo+'/experimental/hubmap-ejaculatory-duct/hubmap-ejaculatory-duct-demo.glb',tmp+d);
for(const f of fs.readdirSync(repo+'/assets')){const s=path.join(repo,'assets',f),d=path.join(tmp,'assets',f);if(/^assetManifest-/.test(f))fs.copyFileSync(s,d);else fs.symlinkSync(s,d)}
fs.copyFileSync(repo+'/source/stage2_draft_records.json',tmp+'/source/stage2_draft_records.json');
cp.execSync(`python3 -I ${repo}/source/add_draft_records.py ${tmp} --write`,{stdio:'pipe'});
const mf=fs.readdirSync(tmp+'/assets').find(f=>/^assetManifest-/.test(f));let m=fs.readFileSync(tmp+'/assets/'+mf,'utf8');
const entry='{"id": "experimental-hubmap-ejaculatory-duct", "name": "Ejaculatory ducts (HuBMAP, experimental)", "kind": "gltf", "url": "./models/experimental-hubmap-duct.glb", "fidelity": "anatomical", "license": "CC BY 4.0 \\u2014 HuBMAP Human Reference Atlas, release HBM229.TSCH.665", "attribution": "HuBMAP Human Reference Atlas, 3D Reference Organ for Prostate, Male v1.1 (HBM229.TSCH.665, DOI 10.48539/HBM229.TSCH.665), CC BY 4.0. Creators Kristen Browne and Heidi Schlehlein. Changes: ducts split, rotated to the app frame, scaled 0.945, positioned to the app prostate, simplified. Sides assigned by position, pending expert verification.", "description": "Left and right ejaculatory ducts (experimental).", "objectMap": {"ejaculatory-duct-right": "ejaculatory-duct", "ejaculatory-duct-left": "ejaculatory-duct"}},';
const a1='{"id": "zanatomy-oral", "name": "Gums,',a2='{assetId:`zanatomy-oral`,replacesParts:[]}';
if(m.split(a1).length!==2||m.split(a2).length!==2)throw new Error('anchors');
m=m.replace(a1,entry+a1).replace(a2,'{assetId:`experimental-hubmap-ejaculatory-duct`,replacesParts:[]},'+a2);fs.writeFileSync(tmp+'/assets/'+mf,m);
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(tmp,p),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(d)})}).listen(0);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const c=await b.newContext({viewport:{width:393,height:852},deviceScaleFactor:1,serviceWorkers:'block'});await c.addInitScript(()=>localStorage.setItem('av.disclaimerSeen','1'));
const pg=await c.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e).slice(0,120)));const R={};
await pg.goto(`http://localhost:${srv.address().port}/#/app/lab`);await pg.waitForTimeout(9000);
const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
const st=()=>pg.evaluate(()=>{const s=globalThis.__avStore.getState();return {sel:s.selectedId,iso:s.isolated,hid:s.hidden,xray:s.xray,err:s.assetError}});
const shot=async n=>{await pg.waitForTimeout(1500);const p=`${out}/${n}.png`;await pg.screenshot({path:p});return p};
await S('setSex','male');await pg.waitForTimeout(3000);
// 1 default view
await S('focusStructure','ejaculatory-duct',{reveal:true});await pg.waitForTimeout(3500);
R.afterFocus=await st();R.badges=await pg.evaluate(()=>[...document.querySelectorAll('.av-badge')].map(e=>e.textContent.trim()));
await S('setXray',false);await pg.waitForTimeout(1500);await shot('1_default_prostate_opaque');
// duct pixel mask = diff with duct hidden
const read=p=>fs.readFileSync(p).toString('base64');
const withDuct=read(`${out}/1_default_prostate_opaque.png`);await S('hideStructure','ejaculatory-duct');await shot('1b_duct_hidden');const noDuct=read(`${out}/1b_duct_hidden.png`);await S('showStructure','ejaculatory-duct');
let helper;const diff=async(a,b)=>{helper=helper||await c.newPage();return helper.evaluate(async([a,b])=>{const load=s=>new Promise(r=>{const i=new Image();i.onload=()=>{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d');x.drawImage(i,0,0);r(x.getImageData(0,0,i.width,i.height).data)};i.src='data:image/png;base64,'+s});const A=await load(a),B=await load(b);let n=0,sx=0,sy=0,pts=[];for(let y=120;y<700;y++)for(let x=0;x<393;x++){const i=(y*393+x)*4;const d=Math.abs(A[i]-B[i])+Math.abs(A[i+1]-B[i+1])+Math.abs(A[i+2]-B[i+2]);if(d>60){n++;sx+=x;sy+=y;pts.push([x,y])}}return {n,pts,cx:n?sx/n:0,cy:n?sy/n:0}},[a,b])};
R.defaultDuctPixels=(await diff(withDuct,noDuct)).n;
// 2 transparent (x-ray) mode
await S('focusStructure','ejaculatory-duct',{reveal:true});await S('setXray',true);await pg.waitForTimeout(2500);await shot('2_transparent_xray');R.xray=await st();
const xa=read(`${out}/2_transparent_xray.png`);await S('hideStructure','ejaculatory-duct');await shot('2b_xray_duct_hidden');const xb=read(`${out}/2b_xray_duct_hidden.png`);await S('showStructure','ejaculatory-duct');
const dx=await diff(xa,xb);R.xrayDuctPixels=dx.n;
// pick test: click a grid around the projected centre (true-size duct, no enlargement)
const pickGrid=async(refocus)=>{const c0=await pg.evaluate(()=>globalThis.__anatomyverse.project('ejaculatory-duct'));let hits=0,tot=0;const seen={};if(!c0)return {proj:null};
 for(let dy=-14;dy<=14;dy+=2)for(let dx=-6;dx<=6;dx+=2){if(refocus){await S('focusStructure','ejaculatory-duct',{reveal:true});await pg.waitForTimeout(900)}else await S('select',null);await pg.mouse.click(c0.x+dx,c0.y+dy);await pg.waitForTimeout(120);const sel=(await st()).sel;tot++;seen[sel]=(seen[sel]||0)+1;if(sel==='ejaculatory-duct')hits++}return {proj:c0,hits,tot,seen}};
R.pickXrayEmphasised=await pickGrid(true);R.pickXrayCleared=await pickGrid(false);
await S('setXray',false);
// 3 hidden prostate mode
await S('select',null);await S('hideStructure','prostate');await S('focusStructure','ejaculatory-duct',{reveal:true});await pg.waitForTimeout(3000);await shot('3_hidden_prostate');
const ha=read(`${out}/3_hidden_prostate.png`);await S('hideStructure','ejaculatory-duct');await shot('3b_hidden_both');const hb=read(`${out}/3b_hidden_both.png`);await S('showStructure','ejaculatory-duct');
const dh=await diff(ha,hb);R.hiddenDuctPixels=dh.n;await S('select',null);await pg.waitForTimeout(500);
await S('hideStructure','male-urethra');await S('hideStructure','urinary-bladder');R.pickHiddenProstateUrethraBladder=await pickGrid(false);await S('showStructure','male-urethra');await S('showStructure','urinary-bladder');R.pickHiddenProstateOnly=await pickGrid(false);
await S('showStructure','prostate');
// 4 isolation
await S('select',null);await S('isolate',['ejaculatory-duct']);await pg.waitForTimeout(2500);R.isolated=await st();await shot('4_isolated_duct');
await S('restoreVisibility');await pg.waitForTimeout(1500);R.restored=await st();
// 5 prostate still selectable + other structures
await S('focusStructure','prostate',{reveal:true});await pg.waitForTimeout(2500);R.prostateSel=(await st()).sel;await shot('5_prostate_after');
for(const id of ['seminal-vesicle','testis','scrotum']){await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(1500);R['sel_'+id]=(await st()).sel}
// 6 sex switch
for(const sx of ['female','male']){await S('setSex',sx);await pg.waitForTimeout(1800);R['sex_'+sx]=await pg.evaluate(()=>globalThis.__avStore.getState().sex)}
R.errors=errs;fs.writeFileSync(`${out}/inapp_results.json`,JSON.stringify(R,(k,v)=>k==='pts'?undefined:v,1));console.log(JSON.stringify(R));
await b.close();srv.close();process.exit(0)})();
