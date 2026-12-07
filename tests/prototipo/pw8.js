const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await (await b.newContext({viewport:{width:1280,height:900}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,200)));
await p.route(/cdnjs/,r=>r.abort());
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(6000);
const mk=(name,txt)=>p.evaluateHandle(([n,t])=>{const d=new DataTransfer();d.items.add(new File([t],n,{type:'text/plain'}));return d},[name,txt]);
// drag file over page body -> overlay
let dt=await mk('juan.txt','Juan Pérez\nDesarrollador Python y SQL. Comunicación.');
await p.dispatchEvent('h1','dragenter',{dataTransfer:dt});await p.dispatchEvent('h1','dragover',{dataTransfer:dt});
console.log('overlay shown',await p.isVisible('#dropov'));await p.screenshot({path:'/tmp/tmbuild/ov.png'});
await p.dispatchEvent('#dropov [data-z=pool]','drop',{dataTransfer:dt});await p.waitForTimeout(2500);
console.log('overlay hidden',!(await p.isVisible('#dropov')),'pool:',(await p.textContent('#pool')).replace(/\s+/g,' ').slice(40,120));
dt=await mk('ana.txt','Ana Gómez\nDesarrolladora JavaScript con React, SQL y Git. Trabajo en equipo.');
await p.dispatchEvent('h1','dragenter',{dataTransfer:dt});await p.dispatchEvent('#dropov [data-z=cv]','drop',{dataTransfer:dt});await p.waitForTimeout(500);
if(await p.isVisible('#cvok')){await p.check('#cvokchk');await p.click('#cvokgo')}await p.waitForTimeout(4000);
console.log('clist:',(await p.textContent('#clist')).replace(/\s+/g,' ').slice(0,80));
// drag card to dbadd
dt=await p.evaluateHandle(()=>new DataTransfer());
await p.dispatchEvent('#clist [data-drag]','dragstart',{dataTransfer:dt});console.log('dbadd on',await p.$eval('#dbadd',e=>e.className));
await p.dispatchEvent('#dbadd','drop',{dataTransfer:dt});await p.waitForTimeout(2500);
console.log('dbok',await p.$$eval('#clist .dbok',x=>x.length),'pool:',(await p.textContent('#pool')).replace(/\s+/g,' ').slice(40,120));
// direct file drop on dbadd
dt=await mk('leo.txt','Leo Ruiz\nDesarrollador Java.');await p.dispatchEvent('#dbadd','drop',{dataTransfer:dt});await p.waitForTimeout(2500);
console.log('pool3:',(await p.textContent('#pool')).replace(/\s+/g,' ').slice(40,100));
console.log('errs',errs);await b.close()})();
