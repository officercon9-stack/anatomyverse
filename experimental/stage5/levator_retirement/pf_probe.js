// Usage: node pf_probe.js <siteRoot> <outDir> <legacyFlag 0|1> [W H]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const [root,out,flag]=[path.resolve(process.argv[2]),path.resolve(process.argv[3]),process.argv[4]||'0'];fs.mkdirSync(out,{recursive:true});
const W=+process.argv[5]||393,H=+process.argv[6]||852;
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
(async()=>{
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(root,p),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const c=await b.newContext({viewport:{width:W,height:H},serviceWorkers:'block'});
await c.addInitScript(f=>{localStorage.setItem('av.disclaimerSeen','1');if(f==='1')localStorage.setItem('av.legacyPelvicFloor','1')},flag);
const pg=await c.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e).slice(0,100)));
await pg.goto(`http://localhost:${srv.address().port}/#/app/lab`);await pg.waitForTimeout(10000);
const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
const scan=()=>pg.evaluate(()=>{const o={old:[],neu:[]};const sc=globalThis.__scn;if(!sc)return {err:'no scene'};
 sc.traverse(n=>{if(!n.isMesh)return;let v=true,p=n;while(p){if(p.visible===false){v=false;break}p=p.parent}
  const nm=n.name||'';const sid=(n.userData&&n.userData.structureId)||'';
  const key=nm+' '+sid;
  if(/pelvic-floor-muscles/.test(key)&&!/(coccyg|pubo|ilio|puboanalis|tendinous|anal-sphincter)/.test(key))o.old.push([nm,v]);
  else if(/(coccygeus|iliococcygeus|pubococcygeus|puboanalis|tendinous-arch|external-anal-sphincter)/.test(key))o.neu.push([nm,v]);});
 return o});
await S('setSex','female');await pg.waitForTimeout(4500);
const res={flag,errs:[]};
res.default=await scan();
console.log('legacy flag',flag,'scene meshes old:',JSON.stringify((res.default.old||[]).slice(0,8)),'new count',(res.default.neu||[]).length);
for(const [id,view] of [['pelvic-floor-muscles',null],['pelvic-floor-muscles-left',null],['pelvic-floor-muscles-right',null],['pubococcygeus-left',null],['coccygeus-right',null]]){
  await S('restoreVisibility');await S('select',null);await pg.waitForTimeout(400);
  await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(2500);
  await S('isolate',[id]);await pg.waitForTimeout(2500);
  const st=await pg.evaluate(()=>{const s=globalThis.__avStore.getState();return {sel:s.selectedId,iso:s.isolated}});
  await pg.screenshot({path:`${out}/iso_${id}_${W}_L${flag}.png`});
  res[id]=st;console.log('isolate',id,JSON.stringify(st));
}
await S('restoreVisibility');await S('select',null);
fs.writeFileSync(`${out}/pf_${W}_L${flag}.json`,JSON.stringify(res,null,1));console.log('errors',errs);
await b.close();srv.close();process.exit(0)})();
