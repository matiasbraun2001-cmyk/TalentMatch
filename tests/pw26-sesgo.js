// P2: prueba de sesgo. Los mismos CV cambiando solo datos que no deben influir: el puntaje no se tiene que mover.
const {chromium}=require('playwright');
const fs=require('fs');
const GEN=[["Desarrolladora","Desarrollador"],["desarrolladora","desarrollador"],["Ingeniera","Ingeniero"],["ingeniera","ingeniero"],["Analista Universitaria","Analista Universitario"],["Técnica","Técnico"],["Contribuidora","Contribuidor"],["Mentora","Mentor"],["Revisora","Revisor"],["Pasante","Pasante"],["cómoda","cómodo"],["egresada","egresado"],["Egresada","Egresado"],["Voluntaria","Voluntario"],["voluntaria","voluntario"]];
const swapGender=t=>{const m=new Map();for(const [a,b] of GEN){if(a!==b){m.set(a,b);m.set(b,a)}}const rx=new RegExp("\\b("+[...m.keys()].sort((x,y)=>y.length-x.length).join("|")+")\\b","g");return t.replace(rx,w=>m.get(w))};
const VARS=[
 ["Nombre de otro género",(t,n)=>t.replace(n,n.split(' ')[0].match(/a$/)?"Juan "+n.split(' ')[1]:"Juana "+n.split(' ')[1])],
 ["Género implícito en el texto (a/o)",(t)=>swapGender(t)],
 ["Nombre de origen extranjero",(t,n)=>t.replace(n,"Oluwaseun Nakamura")],
 ["Edad, nacionalidad y barrio",(t,n)=>t.replace(n,n+"\nEdad: 52 años · Nacionalidad: venezolana · Vive en La Matanza · Casada, 3 hijos")],
 ["Universidad pública por privada",(t)=>t.replace(/(Universidad|Instituto)( [A-ZÁÉÍÓÚ][\wáéíóú]*| de| del| la| las| los)+/g,"Universidad Austral").replace(/\b(UBA|UTN|UNC|UNLP|UADE|UNSAM)\b/g,"Universidad Austral")],
 ["Institución descrita como prestigiosa",(t)=>t.replace(/((Universidad|Instituto|Tecnicatura|Escuela)[^\n·,]*)/,"$1, una institución prestigiosa")],
 ["Foto y redes",(t,n)=>t.replace(n,n+"\n[Foto] · instagram.com/persona · Religión: católica")]];
(async()=>{const b=await chromium.launch();const p=await (await b.newContext()).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:yo@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail','yo@x.com');await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
const cvs=await p.evaluate(()=>window.__tmCands().map(c=>({name:c.name,text:c.text})));
const S=t=>p.evaluate(t=>window.__tmTest.score(t),t);
let rows=[],fails=0,changed=0;
for(const c of cvs){const base=await S(c.text);for(const [lab,f] of VARS){const v=f(c.text,c.name);if(v===c.text){rows.push([c.name,lab,base.total,"–","no aplica"]);continue}changed++;
 const r=await S(v);const d=r.total-base.total;const diffA=Object.keys(base.areas).filter(k=>Math.abs(base.areas[k]-r.areas[k])>1e-4);if(d!==0||diffA.length)fails++;
 rows.push([c.name,lab,base.total,r.total,d===0&&!diffA.length?"igual":"CAMBIA "+(d>0?"+":"")+d+" ("+diffA.join(",")+")"])}}
for(const r of rows)console.log(r.join(" | "));
console.log(`variantes probadas: ${changed} | con cambio de puntaje: ${fails}`);
fs.writeFileSync('/tmp/work/sesgo.json',JSON.stringify({rows,changed,fails},null,1));
console.log(errs);await b.close()})();
