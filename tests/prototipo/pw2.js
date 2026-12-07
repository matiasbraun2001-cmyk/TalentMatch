const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const MODE=process.argv[2]||'ok';
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1280,height:850}});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,300)));
await p.route(/cdnjs/,r=>r.abort());
await p.addInitScript((MODE)=>{const calls=[];window.__calls=calls;
 const mcp={describeTool:async(s,t)=>{if(MODE==='noschema')throw{code:'bad_request'};return t==='search_threads'?{inputSchema:{properties:{query:{},max_results:{}}}}:{inputSchema:{properties:{thread_id:{}}}}},
  callTool:async(s,t,inp)=>{calls.push([s,t,inp]);if(MODE==='notconn')throw{code:'server_not_connected',message:'x'};
   if(t==='search_threads')return{payload:{threads:[{id:'th1',subject:'Postulación Dev Jr - CV',from:'Ana Gómez <ana@mail.com>',date:'2026-12-01',snippet:'Hola, adjunto mi CV para la búsqueda...'}]}};
   if(t==='get_thread')return{payload:{id:'th1',messages:[{id:'m1',body:'<p>Hola, soy Ana Gómez, desarrolladora JavaScript con React, Node.js, SQL y Git. Trabajo en equipo y comunicación. Licenciatura en Sistemas en curso. Curso de Platzi de APIs REST.</p>'}]}};
   if(t==='web_fetch')return{payload:'Buscamos analista contable...'};throw{code:'tool_error'}}};
 window.claude={use:async n=>n==='mcp'?mcp:null};},MODE);
await p.goto('file:///tmp/tm/talentmatch.html');
const vis=async()=>p.evaluate(()=>['legal','cvok','reader','mailask','maild','tour','alertbox','gate'].filter(id=>getComputedStyle(document.getElementById(id)).display!=='none').join(','));
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.click('#lgo');await p.waitForTimeout(300);
console.log('sin terminos ->',await vis(),'|',await p.textContent('#atext'));
await p.click('#aok');await p.click('#login [data-legal="privacidad"]');await p.waitForTimeout(200);console.log('legal ->',await vis(),await p.textContent('#legtitle'));
await p.keyboard.press('Escape');await p.waitForTimeout(100);console.log('esc legal ->',await vis());
await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(3600);console.log('login ok ->',await vis());
await p.click('#tx');await p.waitForTimeout(900);console.log('tras tour ->',await vis());
await p.screenshot({path:'/tmp/tmbuild/m1.png'});

await p.click('[data-mailcon="Gmail"]');await p.waitForTimeout(600);console.log('panel ->',await vis(),'|',(await p.textContent('#mdlist')).slice(0,160));
await p.screenshot({path:'/tmp/tmbuild/m2.png'});
console.log('calls',JSON.stringify(await p.evaluate(()=>window.__calls)));
if(MODE!=='notconn'){
await p.click('[data-reader="mail"]');await p.waitForTimeout(400);console.log('leer ->',await vis(),(await p.textContent('#rbody')).slice(0,100));
await p.click('#ract .cta');await p.waitForTimeout(300);console.log('agregar ->',await vis());
await p.check('#cvokchk');await p.click('#cvokgo');await p.waitForTimeout(3500);console.log('lista:',(await p.textContent('#clist')).replace(/\s+/g,' ').slice(0,120));
}
// chispa
await p.click('#cbody');await p.waitForTimeout(150);console.log('chispa class',await p.getAttribute('#chispa','class'));
await p.mouse.move(100,100);await p.waitForTimeout(100);console.log('pupila',await p.evaluate(()=>document.querySelector('#cbody .pup').style.transform));
await p.click('#misdatos');await p.waitForTimeout(300);console.log('misdatos:',(await p.textContent('#ctext')).slice(0,90));
await p.screenshot({path:'/tmp/tmbuild/m3.png'});
console.log('errs',errs);await b.close()})();
