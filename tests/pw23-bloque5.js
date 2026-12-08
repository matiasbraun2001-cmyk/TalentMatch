// Bloque 5: modo ciego, métricas, sugeridos de la base
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:yo@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail','yo@x.com');await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
const hide=()=>p.evaluate(()=>{document.getElementById('cbub').hidden=true});await hide();
console.log('metrics summary',(await p.textContent('#metrics summary')).trim());
await p.click('#metrics summary');await p.waitForTimeout(200);console.log('metrics',(await p.innerText('#metrics')).replace(/\n+/g,' | ').slice(0,700));
// pegar 2 CV, guardarlos en la base, sacarlos, pegar otro -> sugeridos
const paste=async(t)=>{await p.evaluate(()=>document.querySelector('details:has(#ptext)').open=true);await p.fill('#ptext',t);await p.click('#padd');await p.waitForTimeout(300);if(await p.isVisible('#cvok')){await p.check('#cvokchk');await p.click('#cvokgo')}await p.waitForTimeout(4500);await hide()};
await paste('Ana Prueba\nDesarrolladora Full Stack con JavaScript, TypeScript, React, Node.js, SQL, Git y APIs REST. Trabajo en equipo, comunicación, adaptabilidad, feedback. Resolución de problemas, aprendizaje continuo, proactividad.\nFORMACIÓN\nTecnicatura en Programación. Curso de React. Metodologías ágiles Scrum.\nEXPERIENCIA\n2021 - 2025 Desarrolladora en Empresa X: APIs REST con Node.js, tests con Jest, Docker y AWS.');
await paste('Beto Prueba\nDesarrollador con React, Node.js, Docker, Git, SQL y testing con Jest. Resolución de problemas.\nEXPERIENCIA\n2020 - 2025 Dev en Empresa Y');
for(const nm of ['Ana Prueba','Beto Prueba']){await p.click('#report .tabs button:has-text("'+nm+'")');await p.waitForTimeout(300);await p.click('#report [data-poolsave]');await p.waitForTimeout(900);await hide()}
for(let k=0;k<8;k++){const d=await p.$('#clist [data-del]');if(!d)break;await d.click();await p.waitForTimeout(300);await hide()}
await paste('Juan Test\nDesarrollador con JavaScript y React.\nEXPERIENCIA\n2022 - 2024 Dev');
console.log('pool',(await p.innerText('#pool')).slice(0,400).replace(/\n+/g,' | '));console.log('sug',await p.$$eval('.sugpool li',l=>l.map(x=>x.innerText.replace(/\n/g,' '))));
// modo ciego
await p.click('#blindbtn');await p.waitForTimeout(400);await hide();
console.log('blind btn',await p.textContent('#blindbtn'),'compare h2',await p.textContent('#compare h2'),'tabs',await p.$$eval('#report .tabs button',t=>t.map(x=>x.textContent)));
console.log('names leak?',await p.evaluate(()=>/Juan Test|Tomás Quiroga/.test(document.getElementById('compare').innerText+document.getElementById('report').innerText)));
await p.screenshot({path:'/tmp/work/b5.png',fullPage:true});
await p.click('#blindbtn');await p.waitForTimeout(300);console.log('off',await p.textContent('#compare h2'));
console.log(errs);await b.close()})();
