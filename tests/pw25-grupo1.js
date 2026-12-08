// Grupo 1: modo ciego en PDF y Chispa (T8), invitación sin datos internos (L6), CV que exagera (P3)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:yo@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail','yo@x.com');await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
const T=(f,...a)=>p.evaluate(([f,a])=>window.__tmTest[f](...a),[f,a]);
// P3
const rk=await p.evaluate(()=>window.__tmRank());console.log('rodrigo',JSON.stringify(rk.find(r=>/Rodrigo/.test(r.name))));
await p.click('#compare [data-sel]:text("Rodrigo Paz")').catch(()=>{});await p.waitForTimeout(400);
console.log('informe rodrigo menciona:',await p.evaluate(()=>{const t=document.getElementById('report').innerText;return ['Dice dominar todo','Tecnologías viejas'].map(k=>k+":"+t.includes(k)).join(' ')}));
await p.reload();await p.waitForTimeout(9000);console.log('tras recargar, login visible:',await p.isVisible('#lgo'));
console.log('sin ciego pdf:',await T('pdf','1. Tomás Quiroga'));
await p.evaluate(()=>document.getElementById('blindbtn').click());await p.waitForTimeout(500);
console.log('ciego pdf:',await T('pdf','1. Tomás Quiroga · Martina Ibáñez'));
console.log('ciego chispa:',await p.textContent('#ctext'));
// pegar un CV con modo ciego: el aviso de Chispa no debe mostrar el nombre
await p.evaluate(()=>{document.getElementById('cbub').hidden=true;document.querySelector('details:has(#ptext)').open=true});
await p.fill('#ptext','Ana Prueba\nDesarrolladora con JavaScript y React.\nEXPERIENCIA\n2021 - 2025 Dev en Empresa X');await p.click('#padd');await p.waitForTimeout(300);
if(await p.isVisible('#cvok')){await p.check('#cvokchk');await p.click('#cvokgo')}await p.waitForTimeout(4500);
const ct=await p.textContent('#ctext');console.log('chispa al cargar:',ct,'| fuga:',/Ana Prueba/.test(ct));
await p.evaluate(()=>document.getElementById('blindbtn').click());await p.waitForTimeout(300);
// L6
const c={vb:{com:"Que siga, buen perfil"},evalTec:{com:"Flojo en SQL"}};
console.log('cal:',JSON.stringify(await T('cal',"Traé tu DNI\nPuntaje 84/100, va primero\nQue siga, buen perfil\nPreguntar por Flojo en SQL\nEntrá por la puerta lateral",c)));
console.log('extra:',JSON.stringify(await T('extra',{notas:"Traé tu notebook\nNota 8,4/10 en técnicos",dir:""},c)));
console.log(errs);await b.close()})();
