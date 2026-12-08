// Admin solo mira (Matias 2026-12-08)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.click('[data-demo=admin]');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(8500);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
console.log('estado disabled',await p.$$eval('[data-estado]',s=>s.every(x=>x.disabled)));
await p.evaluate(()=>document.querySelector('[data-pdf]')?.click());await p.waitForTimeout(200);console.log('bubble',await p.textContent('#ctext'));
await p.screenshot({path:'/tmp/work/admin.png',fullPage:true});console.log(errs);await b.close()})();
