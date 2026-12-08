// Calibración escala 1 a 10: compara la app con la evaluación manual de RR. HH.
const {chromium}=require('playwright');
const MAN={"Tomás Quiroga":[82,{tec:4.5,soft:4,apt:4.5,edu:4,exp:2.5}],"Martina Ibáñez":[80.5,{tec:4.5,soft:4.5,apt:5,edu:3,exp:2}],"Lucía Ferreyra":[71.5,{tec:3.5,soft:2.5,apt:3,edu:4.5,exp:5}],"Valentina Sosa":[66,{tec:2,soft:5,apt:4,edu:3.5,exp:3}],"Rodrigo Paz":[37.5,{tec:1.5,soft:1,apt:1,edu:4,exp:2}]};
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1280,height:1000}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-blind','false');localStorage.setItem('tm-mailask:yo@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');await p.fill('#lmail','yo@x.com');await p.fill('#lpass','x');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(9000);
const rk=await p.evaluate(()=>window.__tmRank());let errA=0,n=0,errT=0;
for(const r of rk){const m=Object.entries(MAN).find(([k])=>r.name.startsWith(k.split(' ')[0]));if(!m){console.log('sin manual',r.name);continue}
 const [mt,ma]=m[1];const row=Object.keys(ma).map(k=>{const app=Math.max(1,Math.round(r.areas[k]*20)/2),man=ma[k]*2;if(k!=='soft'){errA+=Math.abs(app-man);n++}return `${k} ${app}/${man}`});
 errT+=Math.abs(r.total-mt);console.log(r.name.padEnd(16),'total',r.total,'manual',mt,'|',row.join('  '))}
console.log('error medio por área sin blandas (sobre 10):',(errA/n).toFixed(2),'| error medio total:',(errT/rk.length).toFixed(1));
const ordApp=[...rk].sort((a,b)=>b.total-a.total).map(r=>r.name.split(' ')[0]);console.log('orden app',ordApp.join(' > '),'| manual Tomás > Martina > Lucía > Valentina > Rodrigo');
console.log('tabla',(await p.innerText('#compare table')).split('\n').slice(0,3).join(' | ').slice(0,300));
await p.screenshot({path:'/tmp/work/escala10.png',fullPage:false});
console.log(errs);await b.close()})();
