const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,300)));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:m@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelectorAll('.modal').forEach(m=>m.hidden=true)});
const tot=()=>p.$$eval('table.board tbody tr',rs=>rs.map(r=>r.querySelector('td').textContent.trim()+' '+r.querySelector('td[data-l=Total]').textContent));
console.log('area',await p.inputValue('#areasel'),await p.textContent('#areanote'));
console.log('totales',await tot());
console.log('detectArea',await p.evaluate(()=>["Vendedor/a de seguros","Analista de Recursos Humanos","Gerente de operaciones","Enfermera de guardia","Contador junior","Cocinero"].map(t=>t+"→"+detectArea(t)).join(" | ")));
// soft eval: el panel está oculto desde el 08/12 (SHOW_SOFT=false); se prueba solo si aparece
if(await p.$('.softbox')){
await p.evaluate(()=>document.querySelector('.softbox').scrollIntoView());
console.log('softbox',(await p.textContent('.softbox summary')).trim());
await p.selectOption('[data-soft=emp]','5');await p.waitForTimeout(200);await p.selectOption('[data-soft=resp]','4');await p.waitForTimeout(300);
console.log('softbox2',(await p.textContent('.softbox summary')).trim(),'|',(await p.textContent('.softbox .fair')).trim());
console.log('totales2',await tot());
await p.screenshot({path:'/tmp/work/soft.png'});
await p.click('[data-kit]');await p.waitForTimeout(200);console.log('kit',await p.isVisible('#kitm'));await p.screenshot({path:'/tmp/work/kit.png'});
await p.evaluate(()=>document.getElementById('kitm').hidden=true);
}else console.log('softbox oculto (SHOW_SOFT=false), se saltea');
// prestige + courses
console.log('prest',await p.evaluate(()=>{const cv={name:"X",text:"Juan Pérez\nFORMACIÓN\nIngeniería en Sistemas, prestigiosa Universidad de X\nCURSOS\nCurso de React en centro de formación barrial\nCurso de cocina italiana\nEXPERIENCIA\n2020 - 2023 Dev"};const r=analyzeBase(cv,parseSearch("Desarrollador React\nReact, JavaScript"),DEFAULT_W);return JSON.stringify({prest:r.prest,edu:r.parts.find(x=>x.id==="edu").v.toFixed(2),cursos:r.cursos,rel:r.cursosRel})}));
// area change
await p.evaluate(()=>{const s=document.getElementById('areasel');s.value='ven';s.dispatchEvent(new Event('change',{bubbles:true}))});await p.waitForTimeout(300);console.log('W ventas',await p.evaluate(()=>"ok"),await p.textContent('#areanote'));
console.log('snap',await p.evaluate(()=>{const s=snapshot();return s.area+" "+s.areaManual+" "+JSON.stringify(s.cands.find(c=>c.softEval)?.softEval)}));
console.log('errs',errs);await b.close()})();
