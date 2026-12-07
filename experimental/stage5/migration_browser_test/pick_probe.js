// Usage: node pick_probe.js <siteRoot> <outDir>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const [root,out]=[path.resolve(process.argv[2]),path.resolve(process.argv[3])];fs.mkdirSync(out,{recursive:true});
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
(async()=>{
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(root,p),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const c=await b.newContext({viewport:{width:393,height:852},serviceWorkers:'block',hasTouch:true});await c.addInitScript(()=>localStorage.setItem('av.disclaimerSeen','1'));
const pg=await c.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e).slice(0,100)));
await pg.goto(`http://localhost:${srv.address().port}/#/app/lab`);await pg.waitForTimeout(9500);
const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
const sel=()=>pg.evaluate(()=>globalThis.__avStore.getState().selectedId);
await S('setSex','female');await pg.waitForTimeout(3500);
const R={};
// SEARCH
for(const q of ['right ovary','left ovary','left uterine tube','right fallopian','ovary','uterine tube']){
  const inp=pg.locator('input[placeholder*="Search"]').first();await inp.fill('');await inp.fill(q);await pg.waitForTimeout(900);
  const items=await pg.evaluate(()=>[...document.querySelectorAll('[role=option],[role=listbox] li,[role=listbox] button')].slice(0,8).map(e=>e.innerText.replace(/\s+/g,' ').slice(0,60)));
  R['search:'+q]=items;console.log('search',q,'=>',JSON.stringify(items));
  await pg.screenshot({path:`${out}/search_${q.replace(/ /g,'_')}.png`});
}
{const inp=pg.locator('input[placeholder*="Search"]').first();await inp.fill('');await pg.keyboard.press('Escape');await pg.waitForTimeout(500);}
// TAP PICK on isolated ovaries
await S('restoreVisibility');await S('select',null);await S('focusStructure','ovary',{reveal:true});await pg.waitForTimeout(2500);
await S('isolate',['ovary']);await pg.waitForTimeout(2500);await S('select',null);await pg.waitForTimeout(500);
await pg.screenshot({path:`${out}/pick_before.png`});
for(const [nm,x,y] of [['screen-left-mesh',72,425],['screen-right-mesh',320,425]]){
  await S('select',null);await pg.waitForTimeout(400);
  await pg.mouse.click(x,y);await pg.waitForTimeout(1500);
  const s=await sel();R['tap:'+nm]=s;console.log('tap',nm,x,y,'=> selectedId',s);
  await pg.screenshot({path:`${out}/pick_${nm}.png`});
}
// Same with tubes
await S('restoreVisibility');await S('select',null);await S('focusStructure','uterine-tube',{reveal:true});await pg.waitForTimeout(2500);
await S('isolate',['uterine-tube']);await pg.waitForTimeout(2500);await S('select',null);
await pg.screenshot({path:`${out}/pick_tube_before.png`});
for(const [nm,x,y] of [['tube-screen-left',144,303],['tube-screen-right',274,275]]){
  await S('select',null);await pg.waitForTimeout(400);
  await pg.mouse.click(x,y);await pg.waitForTimeout(1500);
  const s=await sel();R['tap:'+nm]=s;console.log('tap',nm,x,y,'=> selectedId',s);
  await pg.screenshot({path:`${out}/pick_${nm}.png`});
}
fs.writeFileSync(`${out}/pick.json`,JSON.stringify(R,null,1));console.log('errors',errs);
await b.close();srv.close();process.exit(0)})();
