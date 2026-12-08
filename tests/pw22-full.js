// Mail propio = acceso completo (Matias 2026-12-08)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:yo@gmail.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail','yo@gmail.com');await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(8500);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
console.log('role',await p.evaluate(()=>document.body.dataset.role),await p.textContent('#whoami'));
const S=['#orgbtn','#mailbtn','#histbtn','#drop','#dbadd','[data-agendar]','[data-devol]','[data-pdf]','.clipm','[data-etsave]','.etec'];const o={};for(const x of S)o[x]=await p.isVisible(x);console.log(JSON.stringify(o));
console.log('estado enabled',await p.$$eval('[data-estado]',s=>s.every(x=>!x.disabled)),'wcard inert',await p.evaluate(()=>document.getElementById('wcard').inert));
console.log(errs);await b.close()})();
