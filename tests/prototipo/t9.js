const {JSDOM,VirtualConsole}=require('/tmp/pdft/node_modules/jsdom');const fs=require('fs');
const errs=[];const vc=new VirtualConsole();vc.on('jsdomError',e=>{errs.push(e.message);console.log('ERR',e.message)});
const jspdf=fs.readFileSync('/tmp/pdft/node_modules/jspdf/dist/jspdf.umd.min.js','utf8');
let html=fs.readFileSync('/tmp/tm/talentmatch.html','utf8').replace(/<script src="[^"]*jspdf[^"]*"><\/script>/,'<script>'+jspdf.replace(/<\/script/g,'<\\/script')+'</script>').replace(/<script src="[^"]*pdf\.[^"]*"><\/script>/g,'');
const mode=process.argv[2]||'db';
const store={};const saved=[];
function mkWin(w){w.matchMedia=()=>({matches:false});w.HTMLElement.prototype.scrollIntoView=function(){};w.scrollTo=()=>{};w.requestAnimationFrame=f=>setTimeout(()=>f(Date.now()),16);
 const col=p=>({async get(){return{docs:Object.entries(store).map(([id,o])=>({id,data:()=>JSON.parse(o)}))}},doc:id=>({async get(){return{exists:id in store,data:()=>JSON.parse(store[id])}},async set(o){const j=JSON.stringify(o);if(j.length>256*1024)throw{code:'too_large'};store[id]=j},async delete(){delete store[id]}})});
 const s=async()=>({text:""});s.limits=async()=>({tools:{maxCount:8}});
 s.json=async(p,o)=>({ranking:[],candidatos:[]});
 w.claude={use:async n=>{if(n==='downloads')return{save:async({filename,data})=>{saved.push({filename,size:data.size,buf:await new Promise(r=>{const fr=new w.FileReader();fr.onload=()=>r(Buffer.from(fr.result));fr.readAsArrayBuffer(data)})});return{}}};if(mode==='db'&&n==='db')return{collection:col};if(mode==='db'&&n==='user')return{id:async()=>'u1'};if(n==='sample')return s;return null}}}
const T=t=>new Promise(r=>setTimeout(r,t));
async function boot(lsData){const dom=new JSDOM(html,{runScripts:'dangerously',virtualConsole:vc,url:'https://x.test/',beforeParse(w){mkWin(w);if(lsData)for(const[k,v]of Object.entries(lsData))w.localStorage.setItem(k,v)}});
 const w=dom.window,d=w.document,$=id=>d.getElementById(id);await T(50);w.localStorage.setItem('tm-tour','1');$('lmail').value='m@x.com';$('lpass').value='1';$('login').dispatchEvent(new w.Event('submit',{cancelable:true}));await T(2200);return{w,d,$}}
(async()=>{
 let {w,d,$}=await boot();await T(6000);
 const names=[...d.querySelectorAll('#clist .nm, #clist li')].length;console.log('cands li',names,'compare?',!!$('compare').textContent.trim());
 // PDF comparativo
 let b=d.querySelector('[data-pdf="all"]');console.log('btn all',!!b);b&&b.click();await T(800);
 // individual
 const pick=d.querySelector('[data-solo],[data-view],[data-sel]');console.log('pick attr',pick&&pick.outerHTML.slice(0,90));pick&&pick.click();await T(300);
 b=d.querySelector('[data-pdf="one"]');console.log('btn one',!!b);b&&b.click();await T(800);
 console.log('saved',saved.map(s=>s.filename+' '+s.size));console.log('chispa',$('ctext').textContent);
 saved.forEach((s,i)=>fs.writeFileSync('/tmp/tmbuild/out'+i+'.pdf',s.buf));
 $('puesto').value='Dev prueba';$('puesto').dispatchEvent(new w.Event('input'));
 $('savehist')?$('savehist').click():console.log('NO savehist');await T(300);console.log('after save:',$('ctext').textContent);
 $('histbtn').click();await T(300);console.log('hist:',$('hwhere').textContent,'|',$('hlist').textContent.replace(/\s+/g,' ').slice(0,200));
 await T(2500);console.log('store keys',Object.keys(store), 'ls keys',Object.keys(w.localStorage));
 const lsData={};for(let i=0;i<w.localStorage.length;i++){const k=w.localStorage.key(i);lsData[k]=w.localStorage.getItem(k)}
 w.close();
 ({w,d,$}=await boot(lsData));await T(1200);
 console.log('RELOAD puesto=',$('puesto').value,'| chispa:',$('ctext').textContent.slice(0,120));console.log('cands after reload',d.querySelectorAll('#clist li').length);
 $('histbtn').click();await T(300);const op=d.querySelector('[data-hopen]');console.log('open btn',!!op);op&&op.click();await T(400);console.log('after open puesto',$('puesto').value,'histd hidden',$('histd').hidden);
 const del=d.querySelector('[data-hdel]');$('histbtn').click();await T(300);d.querySelector('[data-hdel]')?.click();await T(300);console.log('after del',$('hlist').textContent.replace(/\s+/g,' ').slice(0,100));
 console.log('ERRS',errs.length);process.exit(0)})();
