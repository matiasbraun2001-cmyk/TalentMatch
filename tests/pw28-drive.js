// Base de datos también en Drive: al guardar un CV en la base se crea un .txt en la carpeta de Drive
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:yo@x.com','"no"');window.__calls=[];
 window.claude={use:async k=>k==="mcp"?{callTool:async(s,t,i)=>{window.__calls.push([s,t,i]);if(window.__fail&&i.parentId==="1Wni_GLWsq2aPC7MTj2-CrpaiGJ02R7ei")throw{code:"tool_error"};return{payload:{id:i.contentMimeType==="application/vnd.google-apps.folder"?"nueva":"f1"}}},describeTool:async()=>null}:null}});
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail','yo@x.com');await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
const pegar=async t=>{await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelector('details:has(#ptext)').open=true});await p.fill('#ptext',t);await p.click('#padd');await p.waitForTimeout(300);if(await p.isVisible('#cvok')){await p.check('#cvokchk');await p.click('#cvokgo')}await p.waitForTimeout(4500)};
await pegar('Ana Prueba\nDesarrolladora con JavaScript y React.\nEXPERIENCIA\n2021 - 2025 Dev en Empresa X');
await pegar('Juan Prueba\nDesarrollador con Node.js y SQL.\nEXPERIENCIA\n2020 - 2024 Dev en Empresa Y');
console.log('botones base:',await p.evaluate(()=>document.querySelectorAll('#clist .dbb').length),'llamadas previas',await p.evaluate(()=>window.__calls.length));
await p.evaluate(()=>window.__calls=[]);
await p.evaluate(()=>document.querySelector('#clist .dbb')?.click());await p.waitForTimeout(1500);
console.log('llamadas',JSON.stringify(await p.evaluate(()=>window.__calls.map(c=>[c[0],c[1],c[2].title,c[2].parentId,(c[2].textContent||'').slice(0,60)]))));
console.log('chispa:',await p.textContent('#ctext'));
await p.evaluate(()=>{window.__fail=true;window.__calls=[];document.querySelector('#clist .dbb')?.click()});await p.waitForTimeout(1500);
console.log('si la carpeta no está:',JSON.stringify(await p.evaluate(()=>window.__calls.map(c=>[c[1],c[2].title,c[2].parentId||'-']))),await p.evaluate(()=>localStorage.getItem('tm-drivebase:yo@x.com')));
console.log(errs);await b.close()})();
