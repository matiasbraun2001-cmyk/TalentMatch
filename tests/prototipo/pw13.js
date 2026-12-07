const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,200)));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"');window.open=()=>({});
 const store={};window.__puts=0;
 window.claude={use:async k=>k==="sample"?{json:async(pr)=>{window.__prompt=pr;await new Promise(r=>setTimeout(r,200));return{asunto:"Gracias por postularte",mensaje:"Hola, Tomás:\n\nTexto escrito por la IA de prueba con más de cuarenta caracteres.\n\nSaludos,\n"}},limits:async()=>({})}:null}});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(5000);
await p.evaluate(()=>document.getElementById('sample').click());await p.waitForTimeout(3500);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelector('[data-devol]').click()});await p.waitForTimeout(800);
console.log('fb subj:',await p.inputValue('#fbsubj'),'| text:',(await p.inputValue('#fbtext')).slice(0,60).replace(/\n/g,' '));
console.log('prompt has borrador:',(await p.evaluate(()=>window.__prompt||'')).includes('Lo que más valoramos'));
await p.evaluate(()=>{document.getElementById('fb').hidden=true});
// close search: own candidates needed; mark samples as own
await p.evaluate(()=>{window.__tmCands().forEach(c=>c.ex=false)});

await p.click('#closedel');await p.waitForTimeout(300);console.log('cands after delete',await p.evaluate(()=>window.__tmCands().length));
// date-triggered
await p.evaluate(()=>document.getElementById('sample').click());await p.waitForTimeout(3000);
await p.evaluate(()=>{window.__tmCands().forEach(c=>c.ex=false)});
await p.fill('#cierre','2026-01-01');await p.dispatchEvent('#cierre','change');
await p.evaluate(()=>cierreCheck&&0);
console.log('stored',await p.evaluate(()=>localStorage.getItem('tm-cierre:m@x.com')));
console.log('errs',errs);await b.close()})();
