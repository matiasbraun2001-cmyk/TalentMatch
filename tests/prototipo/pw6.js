const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
fs.writeFileSync('/tmp/tmbuild/ana.txt','Ana Gómez\nDNI: 30.123.456\nDesarrolladora JavaScript con React, Node.js, SQL y Git. Trabajo en equipo y comunicación. Aprendí por cuenta propia TypeScript. Resolví problemas de rendimiento. Licenciatura en Sistemas en curso. Curso de Platzi de APIs REST.');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const ctx=await b.newContext({viewport:{width:1280,height:900}});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,200)));
await p.route(/cdnjs/,r=>r.abort());
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(7000);
console.log('pool empty:',(await p.textContent('#pool')).replace(/\s+/g,' ').slice(0,160));
await p.setInputFiles('#files','/tmp/tmbuild/ana.txt');await p.waitForTimeout(200);
await p.check('#cvokpool');await p.check('#cvokchk');await p.click('#cvokgo');await p.waitForTimeout(4500);
console.log('pool after:',(await p.textContent('#pool')).replace(/\s+/g,' ').slice(0,260));
await p.evaluate(()=>document.getElementById('pool').scrollIntoView());await p.screenshot({path:'/tmp/tmbuild/pool1.png'});
// agenda + bank
await p.click('#report [data-agendar]');await p.waitForTimeout(300);console.log('qs:',(await p.textContent('#agq')).slice(0,300));
await p.click('#agbankd summary');await p.waitForTimeout(100);await p.click('[data-bkadd]:not([disabled])');await p.waitForTimeout(100);console.log('nq',await p.$$eval('#agq input',x=>x.length));
await p.screenshot({path:'/tmp/tmbuild/bank.png'});await p.click('#agsave');await p.waitForTimeout(300);
// reload
await p.reload();await p.waitForTimeout(4000);
console.log('reload pool:',(await p.textContent('#pool')).replace(/\s+/g,' ').slice(0,200));
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
await p.click('#clear');await p.waitForTimeout(300);
await p.click('[data-pooladd]');await p.waitForTimeout(4000);console.log('list:',(await p.textContent('#clist')).replace(/\s+/g,' ').slice(0,120));
console.log('pool tag:',(await p.textContent('#plist')).replace(/\s+/g,' ').slice(0,160));
await p.click('#misdatos');await p.waitForTimeout(300);console.log('datos:',(await p.textContent('#dbody')).replace(/\s+/g,' ').slice(0,260));
console.log('errs',errs);await b.close()})();
