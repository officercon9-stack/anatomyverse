/* Dump world-space sample points (<=300 per mesh, or NPTS) of every mesh the Lab draws, with its structure id and record
 * system, for male or female.  node source/dump_scene_points.cjs <site-root> <port> <out.json> [male|female]
 * Needs playwright + Chrome (PLAYWRIGHT_PATH / CHROME env, as tests/stage5_checks.js). */
const pw=require(process.env.PLAYWRIGHT_PATH||'playwright');const {serve,launch}=require(__dirname+'/serve_lib.cjs');const fs=require('fs');
const [root,port,out,sex]=[process.argv[2],+process.argv[3],process.argv[4],process.argv[5]||'male'];
(async()=>{const s=await serve(root,port);const b=await launch(pw);
const ctx=await b.newContext({viewport:{width:900,height:900}});await ctx.addInitScript(()=>{localStorage.setItem('av.disclaimerSeen','1')});
const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${port}/#/app/lab`,{waitUntil:'networkidle'});await p.waitForTimeout(8000);
await p.evaluate((sx)=>{const re=sx==='female'?/^\s*♀?\s*Female\s*$/:/^\s*♂?\s*Male\s*$/;const b=[...document.querySelectorAll('button')].find(b=>re.test(b.textContent));if(b)b.click()},sex);
await p.waitForTimeout(9000);
const rows=await p.evaluate((NPTS)=>{const sc=globalThis.__scn;sc.updateMatrixWorld(true);const R=globalThis.__avRec||{};const out=[];
sc.traverse(o=>{if(!o.isMesh||!o.geometry||!o.geometry.attributes.position)return;let v=true,q=o;while(q){if(q.visible===false){v=false;break}q=q.parent};
const sid=o.userData?.structureId||'';const r=R[sid]||{};const pos=o.geometry.attributes.position,e=o.matrixWorld.elements;const n=pos.count,st=Math.max(1,Math.floor(n/NPTS)),P=[];
for(let i=0;i<n;i+=st){const x=pos.getX(i),y=pos.getY(i),z=pos.getZ(i);P.push(+(e[0]*x+e[4]*y+e[8]*z+e[12]).toFixed(4),+(e[1]*x+e[5]*y+e[9]*z+e[13]).toFixed(4),+(e[2]*x+e[6]*y+e[10]*z+e[14]).toFixed(4))}
out.push({vis:v,asset:o.parent?.name||'',name:o.name||'',sid,sys:r.system||'',layer:r.layer||'',region:r.region||'',side:r.side||'',nv:n,P})});return out},+(process.env.NPTS||300));
fs.writeFileSync(out,JSON.stringify(rows));console.log(sex,'meshes',rows.length);await b.close();s.close()})();
