const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const vp of [{width:1280,height:850},{width:390,height:820}]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,300)));
await p.route(/cdnjs/,r=>r.abort());
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"');
 const s=async()=>({text:''});s.limits=async()=>({tools:{maxCount:8}});
 s.json=async()=>({puesto:"Vendedor/a",empresa:"Tienda X",rubro:"Retail",resumen:"Atención al público.",tareas:["Atender clientes"],responsabilidades:["Caja"],perfil:"Persona amable",requisitos:{tecnicos:[{nombre:"Manejo de caja",sinonimos:["caja"],obligatorio:true}],blandas:[],aptitudes:[],formacion:[]},descartados:["Edad: 20 a 30 años","Buena presencia"],fuente:"página del aviso",confianza:"alta",texto_aviso:"Buscamos vendedor/a de 20 a 30 años, buena presencia, para atender clientes y caja."});
 const mcp={describeTool:async()=>({inputSchema:{properties:{url:{}}}}),callTool:async()=>({payload:'ok'})};
 window.claude={use:async n=>n==='sample'?s:n==='mcp'?mcp:null};});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(3500);
await p.fill('#jobq','https://ar.linkedin.com/jobs/view/vendedor-123');await p.click('#jobbtn button[type=submit]');await p.waitForTimeout(800);
console.log(vp.width,'job:',(await p.textContent('#job')).replace(/\s+/g,' ').slice(0,260));
await p.screenshot({path:`/tmp/tmbuild/j${vp.width}.png`});
await p.click('[data-reader="job"]');await p.waitForTimeout(300);console.log('reader:',(await p.textContent('#rbody')).slice(0,80),'|',(await p.textContent('#rnote')).slice(0,60));
await p.screenshot({path:`/tmp/tmbuild/r${vp.width}.png`});await p.keyboard.press('Escape');
await p.click('#misdatos');await p.waitForTimeout(400);console.log('datos:',(await p.textContent('#dbody')).replace(/\s+/g,' ').slice(0,200));
await p.screenshot({path:`/tmp/tmbuild/d${vp.width}.png`});
await p.click('#ddel');await p.click('#ddel');await p.waitForTimeout(400);console.log('borrado:',await p.textContent('#ctext'));
console.log('errs',errs);await p.close()}
await b.close()})();
