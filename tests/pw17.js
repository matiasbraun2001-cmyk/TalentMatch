const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
const p=await (await b.newContext({viewport:{width:1280,height:1100}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,400)));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(8000);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelectorAll('.modal').forEach(m=>m.hidden=true)});
// load the CV as pasted text: use pipeline via file input
const cvIn=await p.$('input[type=file][multiple], #files');
await p.evaluate(()=>{document.querySelector('[data-clear], #clearall')});
const fi=await p.$$('input[type=file]');console.log('file inputs',await Promise.all(fi.map(x=>x.getAttribute('id'))));
await p.evaluate(()=>{document.getElementById('clear').click()});await p.waitForTimeout(500);
await p.evaluate(()=>{document.querySelectorAll('.modal').forEach(m=>m.hidden=true);sessionStorage.setItem('tm-cvok','1');document.querySelector('#ptext').closest('details').open=true});
await p.fill('#pname','Laura Benítez');await p.fill('#ptext',fs.readFileSync('/tmp/work/of/cv.txt','utf8'));await p.click('#padd');await p.waitForTimeout(5000);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelectorAll('.modal').forEach(m=>m.hidden=true)});
const names=await p.$$eval('.tabs button',b=>b.map(x=>x.textContent));console.log('cands',names);
const li=names.findIndex(n=>/Laura/.test(n));
for(const [f,mime] of [['medico.txt','text/plain'],['fullstack.txt','text/plain'],['admin.txt','text/plain']]){
 await p.setInputFiles('#reqfile',{name:f,mimeType:mime,buffer:fs.readFileSync('/tmp/work/of/'+f)});await p.waitForTimeout(2500);console.log('chispa:',await p.textContent('#ctext'));
 await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelectorAll('.modal,.side').forEach(m=>m.hidden=true)});
 if(li>=0)await p.evaluate(i=>document.querySelectorAll('.tabs button')[i]?.click(),li);await p.waitForTimeout(400);
 const info=await p.evaluate(()=>({puesto:document.getElementById('puesto').value,area:document.getElementById('areasel').value,
   det:[...document.querySelectorAll('#detected .reqcat')].map(x=>x.innerText.replace(/\n/g,' ')).join(' || '),
   perfil:[...document.querySelectorAll('.perfbox .psec')].map(x=>x.innerText.replace(/\n/g,' ')).join(' || '),
   total:document.getElementById('scoreNum')?.textContent}));
 console.log('\n=== '+f+' ===\n',JSON.stringify(info,null,1));
 await p.evaluate(()=>document.querySelector('.perfbox')?.scrollIntoView());await p.screenshot({path:'/tmp/work/perf-'+f.split('.')[0]+'.png'});
}
console.log('errs',errs);await b.close()})();
