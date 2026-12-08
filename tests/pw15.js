const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const mode of ['light','dark']){
const p=await (await b.newContext({viewport:{width:1280,height:1000},colorScheme:mode})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,300)));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:m@x.com','"no"');window.open=(u)=>{window.__opened=u;return {}}});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m.braun@x.com'.replace('m.braun','m'));await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelectorAll('.modal').forEach(m=>m.hidden=true)});
if(mode==='light'){
await p.evaluate(()=>{mailSrv="Gmail";openMailPanel(false)});await p.waitForTimeout(300);
console.log('alias',await p.inputValue('#mdalias'),'|',await p.textContent('#mdscope'),'| q',await p.evaluate(()=>mailQuery()));
await p.screenshot({path:'/tmp/work/casilla.png'});
await p.uncheck('#mdonly');console.log('q off',await p.evaluate(()=>mailQuery()));await p.check('#mdonly');
await p.evaluate(()=>document.getElementById('maild').hidden=true);}
await p.click('table.board [data-vb]');await p.waitForTimeout(300);
console.log('vb open',await p.isVisible('#vbm'),await p.textContent('#vbtitle'));
await p.fill('#vbname','Ana Gómez');await p.fill('#vbmail','ana@empresa.com');await p.dispatchEvent('#vbname','change');
await p.screenshot({path:`/tmp/work/vb-${mode}.png`});
await p.click('#vbgmail');await p.waitForTimeout(200);
console.log('opened',(await p.evaluate(()=>window.__opened||'')).slice(0,90));
console.log('state',await p.textContent('#vbstate'));
await p.fill('#vbcom','Que siga, buen perfil');await p.click('[data-vbres=aprobado]');await p.waitForTimeout(300);
console.log('state2',await p.textContent('#vbstate'),'| bubble',await p.textContent('#ctext'));
console.log('snap',JSON.stringify(await p.evaluate(()=>snapshot().cands.filter(c=>c.vb).map(c=>[c.name,c.vb.estado,c.vb.lider,c.vb.com]))));
await p.evaluate(()=>{document.getElementById('vbm').hidden=true;document.getElementById('cbub').hidden=true});
const sels=await p.$$('table.board select[data-estado]');await sels[2].selectOption('Entrevista hecha') /* desde 08/12 los estados son Por realizar / Entrevista hecha */;await p.waitForTimeout(300);
console.log('warn',await p.textContent('#ctext'));
console.log('board',await p.$$eval('table.board td[data-l="Líder"]',t=>t.map(x=>x.textContent).join(' / ')));
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelector('table.board').scrollIntoView()});
await p.screenshot({path:`/tmp/work/board-${mode}.png`});
console.log(mode,'errs',errs);}
await b.close()})();
