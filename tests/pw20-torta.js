const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000},deviceScaleFactor:1})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:admin@talentmatch.demo','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.click('[data-demo=admin]');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(8500);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
const el=await p.$('#report .rep');await el.screenshot({path:'/tmp/work/pie1.png'});
await p.click('#report .tabs button:has-text("Rodrigo")');await p.waitForTimeout(900);await (await p.$('#report .rep')).screenshot({path:'/tmp/work/pie2.png'});
await p.evaluate(()=>{document.documentElement.dataset.mode='dark'});await p.waitForTimeout(300);await (await p.$('#report .rep')).screenshot({path:'/tmp/work/pie3.png'});
console.log(errs);await b.close()})();
