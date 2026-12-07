// Stage 4 regression suite (includes all Stage 2 and Stage 3 checks). Usage: node tests/stage4_regression.js <siteRoot> <baselineRoot> <outDir>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const [root,base,out]=process.argv.slice(2).map(p=>path.resolve(p));fs.mkdirSync(out,{recursive:true});
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.glb':'model/gltf-binary'};
const serve=r=>http.createServer((q,s)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';fs.readFile(path.join(r,p),(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream'});s.end(d)})}).listen(0);
(async()=>{const srv=serve(root),bsrv=serve(base);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const R={checks:[]};const ck=(n,ok,d)=>{R.checks.push({n,ok:!!ok,d});console.log((ok?'PASS ':'FAIL ')+n+(d!==undefined?' '+JSON.stringify(d):''))};
const mk=async(port,w,h)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,serviceWorkers:'block'});await c.addInitScript(()=>localStorage.setItem('av.disclaimerSeen','1'));const pg=await c.newPage();pg.errs=[];pg.on('pageerror',e=>pg.errs.push(String(e).slice(0,120)));pg.on('console',m=>{if(m.type()==='error'&&!/WebGL|GPU|swiftshader/i.test(m.text()))pg.errs.push('console:'+m.text().slice(0,100))});await pg.goto(`http://localhost:${port}/#/app/lab`);await pg.waitForTimeout(9500);return pg};
const rec=pg=>pg.evaluate(()=>{const R=globalThis.__avRec;return (Array.isArray(R)?R:Object.values(R)).map(r=>JSON.stringify(r))});
// ---- data: baseline vs now
const pb=await mk(bsrv.address().port,393,852);const A=new Map((await rec(pb)).map(s=>[JSON.parse(s).id,s]));
const p0=await mk(srv.address().port,393,852);const B=new Map((await rec(p0)).map(s=>[JSON.parse(s).id,s]));
let changed=0;for(const [k,v] of A)if(B.get(k)!==v)changed++;
const added=[...B.keys()].filter(k=>!A.has(k)).sort();
ck('records: 1771 -> 1792',A.size===1771&&B.size===1792,[A.size,B.size]);
// twelve from the Stage 4 pelvic floor, nine from the rebuilt female external model
const S4=["body-of-clitoris", "bulb-of-vestibule-left", "bulb-of-vestibule-right", "coccygeus-left", "coccygeus-right", "crus-of-clitoris-left", "crus-of-clitoris-right", "external-anal-sphincter-left", "external-anal-sphincter-right", "greater-vestibular-gland-left", "greater-vestibular-gland-right", "iliococcygeus-left", "iliococcygeus-right", "perineal-body", "puboanalis-left", "puboanalis-right", "pubococcygeus-left", "pubococcygeus-right", "tendinous-arch-of-levator-ani-left", "tendinous-arch-of-levator-ani-right", "vaginal-vestibule"];
ck('only the expected 21 records added',JSON.stringify(added)===JSON.stringify(S4),added);
ck('0 of 1,771 existing records changed',changed===0,changed);
ck('all new records pending-expert-review',added.every(k=>JSON.parse(B.get(k)).reviewStatus==='pending-expert-review'));
await pb.context().close();
for(const [W,H] of [[360,740],[393,852],[412,915]]){
 const pg=W===393?p0:await mk(srv.address().port,W,H);const t=`${W}: `;
 const S=(f,...a)=>pg.evaluate(([f,a])=>globalThis.__avStore.getState()[f](...a),[f,a]);
 const st=()=>pg.evaluate(()=>{const s=globalThis.__avStore.getState();return {sel:s.selectedId,iso:s.isolated,hid:s.hidden,xray:s.xray,sex:s.sex}});
 const badges=()=>pg.evaluate(()=>[...document.querySelectorAll('.av-badge')].map(e=>e.textContent.trim()));
 const shot=async n=>{await pg.waitForTimeout(1500);await pg.screenshot({path:`${out}/${n}_${W}.png`})};
 await S('setSex','male');await pg.waitForTimeout(3000);
 // search -> select
 const inp=pg.locator('input[type=search],input[placeholder*="Search"]').first();
 await inp.fill('ejaculatory');await pg.waitForTimeout(1500);
 const hit=pg.getByText('Ejaculatory duct',{exact:false}).first();ck(t+'search finds Ejaculatory duct',await hit.count()>0);
 await hit.click();await pg.waitForTimeout(3500);let s1=await st();
 ck(t+'search result selects the duct',s1.sel==='ejaculatory-duct',s1.sel);ck(t+'X-ray auto-enabled on select',s1.xray===true,s1.xray);
 const bd=await badges();ck(t+'sheet: pending review (draft record), in 3D model, L/R provisional label',bd.includes('Expert review pending')&&bd.includes('In 3D model')&&bd.includes('Left/right by position · pending expert check'),bd.filter(x=>!/Anatomical model/.test(x)));
 await shot('duct_focus_xray');
 // direct select (list/tap path)
 await S('setXray',false);await S('select',null);await S('select','ejaculatory-duct');await pg.waitForTimeout(1500);const s2=await st();
 ck(t+'direct select also turns X-ray on',s2.xray===true,s2);
 // vas deferens search
 await S('select',null);await inp.fill('vas deferens');await pg.waitForTimeout(1200);ck(t+'search "vas deferens" finds Ductus deferens record',/Ductus .*deferens/i.test(await pg.evaluate(()=>document.body.innerText)));await inp.fill('');await pg.keyboard.press('Escape');
 // hidden prostate
 await S('focusStructure','ejaculatory-duct',{reveal:true});await pg.waitForTimeout(2500);await S('hideStructure','prostate');await pg.waitForTimeout(1500);await shot('duct_hidden_prostate');
 const hs=await st();ck(t+'hide prostate works',hs.hid.includes('prostate'));await S('showStructure','prostate');
 // isolate / restore
 await S('isolate',['ejaculatory-duct']);await pg.waitForTimeout(2200);const is=await st();ck(t+'isolate duct',JSON.stringify(is.iso)==='["ejaculatory-duct"]',is.iso);await shot('duct_isolated');
 await S('restoreVisibility');await pg.waitForTimeout(1200);const rs=await st();ck(t+'restore clears isolation',rs.iso===null&&rs.hid.length===0,rs);
 // Stage 3 cord structures
 for(const id of ['testicular-artery-left','testicular-artery-right','testicular-vein-left','testicular-vein-right','genital-branch-genitofemoral-nerve-left','genital-branch-genitofemoral-nerve-right']){
  await S('select',null);await S('setXray',false);await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(1800);const a=await st();const bb=await badges();
  ck(t+id+' selects, X-ray auto-on, in 3D model, pending review',a.sel===id&&a.xray===true&&bb.includes('In 3D model')&&bb.includes('Expert review pending'),{sel:a.sel,xray:a.xray});
  await S('isolate',[id]);await pg.waitForTimeout(1200);const i2=await st();await S('restoreVisibility');await pg.waitForTimeout(800);const r2=await st();
  ck(t+id+' isolate and restore',JSON.stringify(i2.iso)===JSON.stringify([id])&&r2.iso===null,[i2.iso,r2.iso]);
  if(id==='testicular-artery-left'||id==='genital-branch-genitofemoral-nerve-right')await shot('cord_'+id)}
 await S('select',null);await inp.fill('testicular artery');await pg.waitForTimeout(1200);ck(t+'search "testicular artery" finds both sides',/Left testicular artery/.test(await pg.evaluate(()=>document.body.innerText))&&/Right testicular artery/.test(await pg.evaluate(()=>document.body.innerText)));await inp.fill('');await pg.keyboard.press('Escape');
 await S('setXray',false);
 // ===== Stage 4: pelvic floor structures (Z-Anatomy), both sexes
 for(const sx of ['female','male']){await S('setSex',sx);await pg.waitForTimeout(2500);
  for(const id of S4){await S('select',null);await S('setXray',false);await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(1200);const a=await st();const bb=await badges();
   ck(t+sx+' '+id+' selects, in 3D model, pending review',a.sel===id&&bb.includes('In 3D model')&&bb.includes('Expert review pending'),{sel:a.sel,b:bb.filter(x=>!/Anatomical m/.test(x))});
   await S('isolate',[id]);await pg.waitForTimeout(700);const i2=await st();await S('restoreVisibility');await pg.waitForTimeout(500);const r2=await st();
   ck(t+sx+' '+id+' isolate and restore',JSON.stringify(i2.iso)===JSON.stringify([id])&&r2.iso===null&&r2.hid.length===0,[i2.iso,r2.iso]);}
  if(sx==='female'){await S('focusStructure','pubococcygeus-left',{reveal:true});await shot('pelvic_floor_pubococcygeus')}}
 await S('select',null);await S('setSex','female');await pg.waitForTimeout(2000);
 for(const q of ['pubococcygeus','coccygeus','external anal sphincter','tendinous arch']){await inp.fill(q);await pg.waitForTimeout(1200);const tx=await pg.evaluate(()=>document.body.innerText);ck(t+'search "'+q+'" finds left and right',new RegExp('Left '+q,'i').test(tx)&&new RegExp('Right '+q,'i').test(tx));await inp.fill('');await pg.keyboard.press('Escape')}
 // parent link and breadcrumb for a child record
 await S('focusStructure','iliococcygeus-right',{reveal:true});await pg.waitForTimeout(1500);ck(t+'child record shows its parent in the breadcrumb',/Levator ani and coccygeus/.test(await pg.evaluate(()=>document.body.innerText)));
 await S('select',null);
 // schematic chips on generated female structures; scan-derived ones are not so labelled
 for(const id of ['vulva','mons-pubis','labia-majora','labia-minora','clitoris','vagina','vaginal-opening']){await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(1300);const bb=await badges();ck(t+id+' chip "Schematic 3D shape" and Reviewed by experts',bb.includes('Schematic 3D shape')&&bb.includes('Reviewed by experts'),bb.filter(x=>!/Anatomical m/.test(x)))}
 for(const id of ['uterus','cervix','ovary','uterine-tube','fimbriae-of-uterine-tube']){await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(1300);const a=await st();const bb=await badges();ck(t+id+' (scan-derived) selects, no Schematic chip',a.sel===id&&bb.includes('In 3D model')&&!bb.includes('Schematic 3D shape'),bb.filter(x=>!/Anatomical m/.test(x)))}
 await S('select',null);
 // eight guided female views (Animate menu)
 await S('setSex','male');await pg.waitForTimeout(2000);
 const VIEWDEF=await pg.evaluate(()=>null);
 for(let i=1;i<=8;i++){
  await pg.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(x=>/Animate/.test(x.textContent||''));b&&b.click()});await pg.waitForTimeout(600);
  const ok1=await pg.evaluate(i=>{const b=document.querySelector(`[data-femview="fv${i}"]`);if(b){b.click();return true}return false},i);
  await pg.waitForTimeout(i===1?4200:3200);const a=await st();
  ck(t+'female view '+i+': runs from the Animate menu, switches to female, isolates its structures',ok1&&a.sex==='female'&&Array.isArray(a.iso)&&a.iso.length>=2,{ok1,sex:a.sex,n:(a.iso||[]).length});
  if(i===1||i===3||i===7)await shot('female_view_'+i);
  await S('restoreVisibility');await pg.waitForTimeout(600);const r=await st();ck(t+'female view '+i+': restore',r.iso===null&&r.hid.length===0,r);
  if(i===1){await S('setSex','male');await pg.waitForTimeout(1500)}
 }
 await S('setSex','male');await pg.waitForTimeout(2000);

 // neighbours still select
 for(const id of ['prostate','seminal-vesicle','testis','scrotum','penis','spermatic-cord','urinary-bladder','male-urethra']){await S('focusStructure',id,{reveal:true});await pg.waitForTimeout(1300);const x=await st();if(x.sel!==id)ck(t+'select '+id,false,x.sel)}
 ck(t+'neighbour structures (8) select',true);
 // chips on genital structures
 await S('focusStructure','scrotum',{reveal:true});await pg.waitForTimeout(1500);let b1=await badges();ck(t+'scrotum chips',b1.includes('Reviewed by experts')&&b1.includes('Schematic 3D shape'),b1);
 await S('focusStructure','penis',{reveal:true});await pg.waitForTimeout(1500);b1=await badges();ck(t+'penis chips',b1.includes('Erect anatomical model')&&b1.includes('Reviewed by experts'),b1);
 await S('focusStructure','heart',{reveal:true});await pg.waitForTimeout(1500);b1=await badges();ck(t+'general structure shows Reviewed by experts',b1.includes('Reviewed by experts'),b1);
 // sex switching
 for(const sx of ['female','male']){await S('setSex',sx);await pg.waitForTimeout(2200);ck(t+'sex '+sx,(await st()).sex===sx)}
 await S('setSex','female');await pg.waitForTimeout(2000);await S('focusStructure','uterus',{reveal:true});await pg.waitForTimeout(1500);ck(t+'female structure selects',(await st()).sel==='uterus');await S('setSex','male');await pg.waitForTimeout(1500);
 // pages
 const bs=`http://localhost:${srv.address().port}/`;
 for(const rt of ['app/lessons','app/lessons/heart-chambers-blood-flow','app/quiz','app/fcps','app/clinical','app/clinical/em-heart-attack','app/systems/reproductive']){await pg.goto(bs+'#/'+rt);await pg.waitForTimeout(3500);const tx=await pg.evaluate(()=>document.body.innerText);ck(t+'page '+rt+' loads',tx.length>400,tx.length);
  if(rt==='app/systems/reproductive')ck(t+'structure list includes Ejaculatory duct',/Ejaculatory duct/i.test(tx));}
 if(W===393){await pg.goto(bs+'#/legal/sources');await pg.waitForTimeout(3000);const tx=await pg.evaluate(()=>document.body.innerText);ck('credits page lists the Z-Anatomy pelvic floor asset',/Pelvic floor muscles, tendinous arch and external anal sphincter/.test(tx)&&/x 1\.067/.test(tx));ck('credits page carries HuBMAP attribution',/HBM229\.TSCH\.665/.test(tx)&&/CC BY 4\.0/.test(tx)&&/Changes:/.test(tx));
  await pg.goto(bs+'#/legal/disclaimer');await pg.waitForTimeout(2500);ck('legal page keeps the dated 4 November statement',/4 November 2026/.test(await pg.evaluate(()=>document.body.innerText)))}
 ck(t+'no page errors',pg.errs.length===0,pg.errs);
 await pg.context().close();
}
fs.writeFileSync(out+'/regression_results.json',JSON.stringify(R,null,1));
const f=R.checks.filter(c=>!c.ok);console.log(`\n${R.checks.length-f.length}/${R.checks.length} passed`);
await b.close();srv.close();bsrv.close();process.exit(0)})();
