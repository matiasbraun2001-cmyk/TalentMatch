// Marco comparativo entre candidatos con IA: prompt sin nombres ni datos personales, citas verificadas, revisión humana antes del PDF, roles
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const run=async(mail,fn)=>{const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(m=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:'+m,'"no"');
 window.__saved=[];window.claude={use:async k=>k==="sample"?{json:async pr=>{window.__prompt=pr;const ln=id=>{const sec=pr.split("=== "+id+" ===\n")[1]||"";return sec.split("\n").map(x=>x.trim()).find(x=>x.length>25&&!x.startsWith("["))?.slice(0,60)||"x"};
  return {pares:[{arriba:"C1",abajo:"C2",gana_arriba:"C1 gana en técnicos.",gana_abajo:"C2 comunica mejor.",puede_invertirse:"Sí, si el equipo necesita backend.",evidencia:[ln("C1"),"Certificado de Kubernetes de Google con honores"]}],
   candidatos:[{id:"C1",aporte:"Stack completo.",riesgo:"Poca experiencia en equipo.",acompanar:"Pair programming.",verificar:["trabajo en equipo"],evidencia:[ln("C1")]},{id:"C2",aporte:"Comunicación.",riesgo:"Backend flojo.",acompanar:"Mentor.",verificar:[],evidencia:["Lideró 40 personas en la NASA"]}],sintesis:"Conviene entrevistar primero a C1."}},limits:async()=>({})}
  :k==="downloads"?{save:async o=>{window.__saved.push([o.filename,await o.data.text()])}}:null}},mail);
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail',mail);await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
await fn(p);console.log(mail,'errores:',errs);await p.context().close()};
await run('yo@x.com',async p=>{
 const names=await p.evaluate(()=>window.__tmCands().map(c=>c.name));
 console.log('tarjeta visible:',await p.isVisible('#marco'),'| botón PDF:',await p.textContent('#compare [data-pdf="all"]'));
 await p.click('[data-marcoai]');await p.waitForTimeout(800);
 const pr=await p.evaluate(()=>window.__prompt);
 console.log('prompt con nombres:',names.filter(n=>pr.includes(n)||n.split(' ').some(w=>w.length>2&&pr.includes(w))),'| mails:',/[\w.]+@[\w-]+\.\w/.test(pr),'| tiene criterios Paula:',pr.includes('POR QUÉ UN CANDIDATO ES MEJOR'));
 const t=await p.textContent('#marco');
 console.log('muestra par:',t.includes(' vs '),'| descartadas:',/Se descartaron 2 citas/.test(t),'| sin respaldo C2:',t.includes('Sin cita del CV'),'| invento visible:',t.includes('Kubernetes de Google')||t.includes('NASA'));
 await p.click('[data-pdf="all"]');await p.waitForTimeout(300);if(await p.isVisible('#revm')){await p.click('#revyes')}await p.waitForTimeout(2500);
 let s=await p.evaluate(()=>window.__saved.at(-1));console.log('pdf1:',s?.[0],'| IA sin revisar excluida:',/todav.a no revis/.test(s?.[1]||''));
 await p.click('[data-marcorev]');await p.waitForTimeout(300);console.log('aprobado:',(await p.textContent('#marco')).includes('Revisado y aprobado'));
 await p.click('[data-pdf="all"]');await p.waitForTimeout(2500);s=await p.evaluate(()=>window.__saved.at(-1));
 console.log('pdf2 incluye IA:',/Marco comparativo con IA/.test(s?.[1]||''),'| bytes',s?.[1]?.length);
 await p.evaluate(()=>document.getElementById('blindbtn').click());await p.waitForTimeout(400);
 const tb=await p.textContent('#marco');console.log('ciego oculta nombres en marco:',!names.some(n=>tb.includes(n)),tb.includes('Candidato A'));
});
await run('lider@talentmatch.demo',async p=>{console.log('lider ve marco:',await p.isVisible('#marco'))});
await run('admin@talentmatch.demo',async p=>{console.log('admin ve marco:',await p.isVisible('#marco'),'| admin ve botón IA:',await p.isVisible('[data-marcoai]'))});
await b.close()})();
