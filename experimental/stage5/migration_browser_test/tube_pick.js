// Usage: node tube_pick.js <siteRoot> <id1,id2,...>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const root=path.resolve(process.argv[2]);const ids=process.argv[3].split(',');
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
(async()=>{
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(root,p),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const c=await b.newContext({viewport:{width:393,height:852},serviceWorkers:'block'});await c.addInitScript(()=>localStorage.setItem('av.disclaimerSeen','1'));
const pg=await c.newPage();
await pg.goto(`http://localhost:${srv.address().port}/#/app/lab`);await pg.waitForTimeout(9500);
const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
const sel=()=>pg.evaluate(()=>globalThis.__avStore.getState().selectedId);
await S('setSex','female');await pg.waitForTimeout(3500);
for(const id of ids){
  await S('restoreVisibility');await S('select',null);await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(2500);
  await S('isolate',[id]);await pg.waitForTimeout(2500);await S('select',null);await pg.waitForTimeout(300);
  const hits={};let n=0;
  for(let y=200;y<=420;y+=22)for(let x=40;x<=360;x+=20){await pg.mouse.click(x,y);await pg.waitForTimeout(120);const s=await sel();n++;if(s){hits[s]=(hits[s]||0)+1;await S('select',null);}}
  console.log('focus/isolate',id,'taps',n,'hits',JSON.stringify(hits));
}
await b.close();srv.close();process.exit(0)})();
