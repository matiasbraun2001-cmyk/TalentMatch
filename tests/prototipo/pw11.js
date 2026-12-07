const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:1280,height:900}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,200)));
const opened=[];await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"');window.open=(u)=>{(window.__op=window.__op||[]).push(u);return {}}});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(5000);
await p.evaluate(()=>document.getElementById('sample').click());await p.waitForTimeout(3500);
const body=await p.evaluate(()=>document.body.innerText);console.log('Preguntas visibles:',(body.match(/Preguntas (sugeridas|para)/g)||[]).length);
// agenda modal
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelector('[data-agendar]')?.click()});await p.waitForTimeout(400);
console.log('agqwrap visible:',await p.isVisible('#agqwrap'),'| modal:',await p.isVisible('#agm'));
await p.evaluate(()=>{document.getElementById('agm').hidden=true});
// devolución
await p.evaluate(()=>document.querySelector('[data-devol]')?.click());await p.waitForTimeout(300);
console.log('fb visible',await p.isVisible('#fb'),'mail:',await p.inputValue('#fbmail'),'subj:',await p.inputValue('#fbsubj'));
await p.fill('#fbmail','');await p.click('#fbgmail');console.log('err:',await p.textContent('#fberr'));
await p.fill('#fbmail','ana@ejemplo.com');await p.selectOption('#fbtone','no');await p.click('#fbgmail');await p.waitForTimeout(300);
const op=await p.evaluate(()=>window.__op);console.log('opened:',decodeURIComponent(op[op.length-1]).slice(0,220));
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
await p.evaluate(()=>document.querySelector('[data-devol]')?.click());await p.waitForTimeout(300);
await p.screenshot({path:'/tmp/work/fb.png'});
console.log('errs',errs);await b.close()})();
