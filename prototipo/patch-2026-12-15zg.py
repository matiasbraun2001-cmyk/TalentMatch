import sys,re
f=sys.argv[1];s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
def between(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]

# ---------- 1) computeSearch aplica excluyente / no excluyente ----------
rep('if(job&&+job.experiencia_anios>0)s.target=Math.min(15,+job.experiencia_anios);\n return s;\n}',
    'if(job&&+job.experiencia_anios>0)s.target=Math.min(15,+job.experiencia_anios);\n srcApply(s);return s;\n}')

JS_A=r'''
/* ===== 15/12 (zg): requisitos excluyentes / no excluyentes, tres resultados, sin puntaje ===== */
const SRCS=(()=>{let o={};try{o=JSON.parse(localStorage.getItem("tm-srcs")||"{}")||{}}catch{}o.ov=o.ov||{};o.del=o.del||[];o.extra=o.extra||[];o.tie=o.tie||"exp";o.okKey=o.okKey||"";return o})();
const srcSave=()=>{try{localStorage.setItem("tm-srcs",JSON.stringify(SRCS))}catch{}};
const srcKey=()=>{const t=($("puesto")?.value||"")+"|"+($("req")?.value||"");let h=0;for(let i=0;i<t.length;i++)h=(h*31+t.charCodeAt(i))|0;return String(h)};
const srcOk=()=>SRCS.okKey===srcKey();
const CUE_EX=/excluyente|indispensable|imprescindible|obligatori|requisito|requerid[oa]|se requiere|necesari[oa]/;
const CUE_NO=/deseable|se valora|valorable|valorad[oa]|\bplus\b|\bsuma(n)?\b|opcional|no excluyente/;
function srcCue(raw,at){
 const line=norm(raw[at]);let hdr="";
 for(let j=at-1;j>=0;j--){const t=raw[j].trim();if(t&&t.length<60&&(/:$/.test(t)||(t===t.toUpperCase()&&/[A-ZÁÉÍÓÚÑ]{3}/.test(t)))){hdr=norm(t);break}}
 const no=CUE_NO.test(line)||(!CUE_EX.test(line)&&CUE_NO.test(hdr));
 const ex=!no&&(CUE_EX.test(line)||CUE_EX.test(hdr));
 return{src:raw[at].replace(/^[\s•·\-*–—>\d.)]+/,"").trim().slice(0,150),ex,rev:!no&&!ex}}
function srcFind(r){
 const raw=String($("req")?.value||"").split(/\n/);let at=-1;
 for(let i=0;i<raw.length;i++){const n=norm(raw[i]);if(!n.trim())continue;
  let hit=(r.ts||[]).some(t=>has(t,n));
  if(!hit&&r.toks&&r.toks.length){const h=r.toks.filter(x=>x.test(n)).length;hit=r.toks.length<=2?h===r.toks.length:h/r.toks.length>=.6}
  if(!hit&&r.custom&&n.includes(norm(r.label).slice(0,30)))hit=true;
  if(hit){at=i;break}}
 if(at<0)return{src:"",ex:false,rev:true};return srcCue(raw,at)}
function srcApply(s){
 const dk=(c,l)=>c+"|"+norm(l);
 for(const c of CATS){if(c.id==="exp")continue;s.req[c.id]=s.req[c.id].filter(r=>!SRCS.del.includes(dk(c.id,r.label)))}
 for(const x of SRCS.extra){if(SRCS.del.includes(dk(x.cat,x.label)))continue;if(s.req[x.cat].some(r=>norm(r.label)===norm(x.label)))continue;
  const t=[x.label,norm(x.label)];t.rx=[rx(norm(x.label))];s.req[x.cat].push({label:x.label,w:1,ts:[t],extra:1})}
 for(const c of CATS){if(c.id==="exp")continue;for(const r of s.req[c.id]){const k=dk(c.id,r.label);const f=r.extra?{src:"Lo agregaste vos",ex:false,rev:false}:srcFind(r);
  r.src=f.src;r.key=k;r.rev=f.rev&&!(k in SRCS.ov);r.ex=(k in SRCS.ov)?!!SRCS.ov[k]:f.ex;r.w=r.ex?1:.5}}
 s.expReq=null;const raw=String($("req")?.value||"").split(/\n/);
 for(let i=0;i<raw.length;i++){const n=norm(raw[i]);const m=n.match(/(\d+)\s*(?:a\s*(\d+)\s*)?anos?/);if(m&&/experiencia/.test(n)&&+(m[2]||m[1])<=15){const t=+(m[2]||m[1]);const f=srcCue(raw,i);const k="exp|exp";
  s.expReq={label:t+" "+(t==1?"año":"años")+" de experiencia",target:t,src:f.src,key:k,rev:f.rev&&!(k in SRCS.ov),ex:(k in SRCS.ov)?!!SRCS.ov[k]:f.ex};break}}
}
const LVN=["","A1","A2","B1","B2","C1","C2"],LVM={a1:1,a2:2,b1:3,b2:4,c1:5,c2:6};
function lvWords(n){const m=n.match(/\b([abc][12])\b/);if(m)return LVM[m[1]];if(/nativ|bilingue|fluido|fluent/.test(n))return 6;if(/avanzado|advanced|upper/.test(n))return 5;if(/intermedio.?alto/.test(n))return 4;if(/intermedio|intermediate/.test(n))return 3;if(/basico|basic|elemental/.test(n))return 2;return 0}
function enHave(text){const n=norm(text);const i=n.search(/ingles|english/);if(i<0)return 0;return lvWords(n.slice(Math.max(0,i-60),i+120))}
const fmtY=y=>{const v=Math.round(y*10)/10;return v.toLocaleString("es-AR")+" "+(v===1?"año":"años")};
function cvLine(c,q){const lines=String(c.text||"").split(/\n/);
 for(const raw of lines){const n=norm(raw);if(n.length<4)continue;let hit=(q.ts||[]).some(t=>has(t,n));
  if(!hit&&q.toks&&q.toks.length){const h=q.toks.filter(x=>x.test(n)).length;hit=q.toks.length<=2?h===q.toks.length:h/q.toks.length>=.6}
  if(hit)return raw.replace(/^[\s•·\-*–—>]+/,"").trim().slice(0,110)}return ""}
function fitInfo(r,c,sx){sx=sx||search;const rows=[];
 for(const cat of CATS){if(cat.id==="exp"||cat.id==="soft")continue;const sts=r.areas[cat.id]?.states||[];
  (sx.req[cat.id]||[]).forEach((q,k)=>{const s0=sts[k]?.st||"falta";let st=s0==="acreditada"?"ok":s0==="falta"?"no":"conf",val="";
   if(/ingl[eé]s|english/i.test(q.label)){const need=lvWords(norm(q.label)),have=enHave(c.text||"");if(need&&have){st=have>=need?"ok":"no";val=`tiene ${LVN[have]}, se pide ${LVN[need]}`}}
   rows.push({cat:cat.id,label:q.label,ex:!!q.ex,rev:!!q.rev,src:q.src||"",st,val,q})})}
 if(sx.expReq){const y=r.years||0,t=sx.expReq.target;rows.push({cat:"exp",label:sx.expReq.label,ex:!!sx.expReq.ex,rev:!!sx.expReq.rev,src:sx.expReq.src||"",st:y>=t?"ok":"no",val:`tiene ${fmtY(y)}, se pide ${t}`,q:null,exp:1})}
 if(c.adj)for(const x of rows)if(x.label===c.adj.label&&x.st!=="ok"){x.st="ok";x.adjd=1;x.val=(x.val?x.val+" · ":"")+"dado por cumplido a mano"}
 const exNo=rows.filter(x=>x.ex&&x.st==="no"),exCf=rows.filter(x=>x.ex&&x.st==="conf"),nx=rows.filter(x=>!x.ex);
 const g=exNo.length>=2?"no2":exNo.length===1?"no1":exCf.length?"conf":"ok";
 return{rows,exNo,exCf,nxTot:nx.length,nxOk:nx.filter(x=>x.st==="ok").length,conf:rows.filter(x=>x.st==="conf").length,yrs:r.years||0,g,adj:!!c.adj}}
const fiOf=r=>{const c=cands.find(x=>x.name===r.name)||{text:"",name:r.name};return fitInfo(r,c)};
const GRK={ok:0,conf:1,no1:2,no2:3},GL={ok:"Encaja",conf:"Encaja a confirmar",no1:"No encaja",no2:"No encaja"};
function orderBy(fis){const idx=fis.map((f,i)=>i),tie=SRCS.tie;
 const cmp=(a,b)=>GRK[fis[a].g]-GRK[fis[b].g]||fis[b].nxOk-fis[a].nxOk||fis[a].exNo.length-fis[b].exNo.length||(tie==="exp"?Math.round(fis[b].yrs*10)-Math.round(fis[a].yrs*10):tie==="conf"?fis[a].conf-fis[b].conf:0);
 idx.sort((a,b)=>cmp(a,b)||a-b);return{idx,cmp}}
function markTies(fis,order,cmp,nameOf){for(let k=1;k<order.length;k++){const a=order[k-1],b=order[k];if(fis[a].g===fis[b].g&&cmp(a,b)===0)fis[b].emp=nameOf(a)}}
const motivo=f=>{const p=[];p.push(f.nxTot?`${f.nxOk} de ${f.nxTot} no excluyentes`:"cumple los excluyentes");if(f.yrs)p.push(fmtY(f.yrs)+" de experiencia");return p.join(" · ")};
const faltaTxt=f=>f.exNo.map(x=>x.label+(x.val?` (${x.val})`:"")).join(", ");
const confTxt=f=>f.exCf.map(x=>x.label).join(", ");
const encB=x=>{const g=x&&typeof x==="object"?x.g:(x>=70?"ok":"no");return `<span class="enc ${g==="ok"?"ok":g==="conf"?"par":"no"}">${GL[g]}</span>`};
const grpsNow=()=>{const s2=computeSearch();return cands.map(c=>GL[fitInfo(analyze(c,s2,W),c,s2).g])};
function reqChange(mut){const snap=JSON.stringify([SRCS.ov,SRCS.del,SRCS.extra]);const g0=cands.length?grpsNow():[];mut();
 if(!cands.length){srcSave();render();return}
 const g1=grpsNow(),d={};g0.forEach((a,i)=>{if(a!==g1[i]){const k=a+"|"+g1[i];(d[k]=d[k]||[]).push(i)}});const ks=Object.keys(d);
 if(!ks.length){srcSave();render();info("Ningún candidato cambia de grupo.");return}
 [SRCS.ov,SRCS.del,SRCS.extra]=JSON.parse(snap);renderDetected();
 const msg=ks.map(k=>{const [a,b]=k.split("|"),n=d[k].length;return `${n==1?"Pasa a 1 candidato":"Pasan "+n+" candidatos"} de ${a} a ${b}`}).join(". ")+".";
 cfmBox("Este cambio mueve candidatos",msg,"Aplicar",()=>{mut();srcSave();render()},false)}
function reqNeed(){warn("Antes de cargar CV, revisá los requisitos de la búsqueda y tocá “Confirmar requisitos”.");try{openD();setTimeout(()=>$("detected")?.scrollIntoView({block:"start"}),80)}catch{}}
function renderDetected(){const el=$("detected");if(!el)return;const ok=srcOk();
 const rowH=(key,label,ex,rev,src,soft,del)=>`<div class="rq"><div class="rqt"><b>${esc(label)}</b>${rev&&!ok&&!soft?'<span class="rvw">Revisar</span>':""}<small>${src?"Del aviso: “"+esc(src)+"”":"No aparece en el aviso"}</small></div>${soft?'<span class="muted rqs">Se evalúa en la entrevista</span>':`<label class="rqsw"><input type="checkbox" data-rqx="${esc(key)}"${ex?" checked":""}><span>${ex?"Excluyente":"No excluyente"}</span></label>`}${del?`<button type="button" class="ghost rqd" data-rqdel="${esc(key)}" aria-label="Borrar ${esc(label)}">✕</button>`:""}</div>`;
 let h="";let nrev=0;
 for(const c of CATS){if(c.id==="exp")continue;const L=search.req[c.id]||[];if(!L.length)continue;if(c.id!=="soft")nrev+=L.filter(r=>r.rev&&!(r.key in SRCS.ov)).length;
  h+=`<div class="rqg"><h4>${esc(c.short)}</h4>${L.map(r=>rowH(r.key,r.label,r.ex,r.rev,r.src,c.id==="soft",true)).join("")}</div>`}
 if(search.expReq){const e=search.expReq;nrev+=e.rev?1:0;h+=`<div class="rqg"><h4>Experiencia</h4>${rowH(e.key,e.label,e.ex,e.rev,e.src,false,false)}</div>`}
 if(!h)h='<p class="muted">Todavía no se detectó ningún requisito. Pegá el texto del aviso o agregá uno.</p>';
 el.innerHTML=`<div class="rqnote">${ok?"✓ Requisitos confirmados. Ya podés cargar CV.":"Revisá la lista y tocá “Confirmar requisitos”: hasta entonces no se pueden cargar CV."}${!ok&&nrev?` <b>${nrev} para revisar</b> (el aviso no aclara si son excluyentes; quedan como no excluyentes).`:""}</div>${h}
 <div class="rqadd"><input type="text" id="rqnew" maxlength="60" placeholder="Agregar un requisito (ej.: Docker)" aria-label="Nuevo requisito"><button type="button" class="ghost" id="rqaddb">+ Agregar requisito</button></div>
 <div class="row" style="margin-top:10px"><button type="button" class="cta" id="rqok"${ok?" disabled":""}>${ok?"Requisitos confirmados":"Confirmar requisitos"}</button></div>`}
document.addEventListener("change",e=>{const t=e.target;
 if(t.matches?.("[data-rqx]")){const k=t.dataset.rqx,v=t.checked;reqChange(()=>{SRCS.ov[k]=v});return}
 if(t.matches?.("[data-cmp]")){const c=cands[+t.dataset.cmp];if(!c)return;const i=CMPSEL.indexOf(c);if(t.checked&&i<0)CMPSEL.push(c);if(!t.checked&&i>=0)CMPSEL.splice(i,1);return}
 if(t.id==="ftie"){SRCS.tie=t.value;srcSave();render()}});
const CMPSEL=[];
document.addEventListener("click",e=>{const t=e.target;if(!t.closest)return;
 const dl=t.closest("[data-rqdel]");if(dl){const k=dl.dataset.rqdel;reqChange(()=>{if(!SRCS.del.includes(k))SRCS.del.push(k);SRCS.extra=SRCS.extra.filter(x=>x.cat+"|"+norm(x.label)!==k)});return}
 if(t.closest("#rqaddb")){const v=($("rqnew").value||"").trim();if(v.length<2)return;const cat=EDU_RX.test(norm(v))?"edu":"tec";const k=cat+"|"+norm(v);
  reqChange(()=>{SRCS.del=SRCS.del.filter(x=>x!==k);if(!SRCS.extra.some(x=>x.cat+"|"+norm(x.label)===k))SRCS.extra.push({cat,label:v[0].toUpperCase()+v.slice(1)})});return}
 if(t.closest("#rqok")){SRCS.okKey=srcKey();srcSave();renderDetected();say("¡Listo! Requisitos confirmados. Ya podés cargar CV.","happy",[["Ok",()=>$("cbub").hidden=true]]);return}
 if(t.closest("#cmpgo")){if(CMPSEL.length<2||CMPSEL.length>3){info("Elegí entre dos y tres candidatos.");return}cmpOpen();return}
 const ad=t.closest("[data-adj]");if(ad){if(ROLE()!=="rrhh"&&ROLE()!=="full")return;adjBox(+ad.dataset.adj);return}
 const au=t.closest("[data-adjundo]");if(au){if(ROLE()!=="rrhh"&&ROLE()!=="full")return;const c=cands[+au.dataset.adjundo];if(!c||!c.adj)return;
  (c.adjLog=c.adjLog||[]).push({a:"deshacer",label:c.adj.label,motivo:c.adj.motivo,por:user?.email||"RR. HH.",at:Date.now()});c.adj=null;render();info("Deshice el ajuste: vuelve a su grupo anterior.");return}});
function adjBox(i){const c=cands[i];if(!c)return;const f=fitInfo(analyze(c,search,W),c);if(f.g!=="no1")return;const x=f.exNo[0];
 const o=document.createElement("div");o.id="cfmov";o.innerHTML=`<div class="cfm" role="dialog" aria-modal="true" aria-label="Darlo por cumplido"><h3>Darlo por cumplido</h3><p>${esc(BLIND?alias(i):c.name)} no cumple “${esc(x.label)}”${x.val?` (${esc(x.val)})`:""}. Si decidís darlo por cumplido, pasa a “Encaja” con la marca “ajustado a mano”. Escribí el motivo (es obligatorio).</p><textarea id="adjmot" rows="3" style="width:100%" aria-label="Motivo"></textarea><p class="cmsg bad" id="adjerr" role="alert" style="margin:6px 0 0"></p><div class="row"><button type="button" class="ghost" data-cfn="0">Cancelar</button><button type="button" class="cta" data-cfn="1">Darlo por cumplido</button></div></div>`;
 document.body.append(o);$("adjmot").focus();
 o.addEventListener("click",ev=>{const b=ev.target.closest("[data-cfn]");if(!b)return;if(b.dataset.cfn==="0"){o.remove();return}
  const m=$("adjmot").value.trim();if(m.length<3){$("adjerr").textContent="Escribí el motivo para poder darlo por cumplido.";return}
  c.adj={label:x.label,motivo:m,por:user?.email||"RR. HH.",at:Date.now()};(c.adjLog=c.adjLog||[]).push({a:"ajuste",label:x.label,motivo:m,por:c.adj.por,at:c.adj.at});o.remove();render();info("Listo: pasó a “Encaja” con la marca “ajustado a mano”.")})}
function cmpOpen(){const list=CMPSEL.filter(c=>cands.includes(c));if(list.length<2||list.length>3){info("Elegí entre dos y tres candidatos.");return}
 const fis=list.map(c=>fitInfo(analyze(c,search,W),c));const names=list.map(c=>BLIND?alias(cands.indexOf(c)):c.name);
 const labels=fis[0].rows.map(r=>({label:r.label,ex:r.ex,exp:r.exp}));
 const cell=(f,c,k)=>{const r=f.rows[k];const ic=r.st==="ok"?'<span class="ok">✓</span>':r.st==="no"?'<span class="no">✗</span>':'<span class="cf">a confirmar</span>';
  let ev="";if(r.st!=="no"){ev=r.exp?"":(r.q?cvLine(c,r.q):"")}const val=r.val&&r.st==="no"||r.exp||(r.val&&/tiene/.test(r.val))?r.val:"";
  return `<td>${ic}${val?`<div class="cev">${esc(val)}</div>`:""}${ev?`<div class="cev">“${esc(ev)}”</div>`:""}</td>`};
 const o=document.createElement("div");o.id="cfmov";
 o.innerHTML=`<div class="cfm" role="dialog" aria-modal="true" aria-label="Comparar candidatos" style="max-width:min(980px,96vw);max-height:88vh;overflow:auto"><h3>Comparar candidatos</h3><p>Requisito por requisito, con la frase del CV que justifica cada ✓.</p><div class="scroll"><table class="cmpt"><thead><tr><th>Requisito</th>${names.map(n=>`<th>${esc(n)}</th>`).join("")}</tr></thead><tbody><tr><td><b>Resultado</b></td>${fis.map(f=>`<td>${encB(f)}</td>`).join("")}</tr>${labels.map((l,k)=>`<tr><td>${esc(l.label)}<small class="muted"> · ${l.ex?"Excluyente":"No excluyente"}</small></td>${fis.map((f,j)=>cell(f,list[j],k)).join("")}</tr>`).join("")}</tbody></table></div><div class="row" style="margin-top:12px"><button type="button" class="cta" data-cfn="0">Cerrar</button></div></div>`;
 document.body.append(o);o.addEventListener("click",ev=>{if(ev.target===o||ev.target.closest("[data-cfn]"))o.remove()})}
'''
rep('function openJob(){openD();',JS_A+'function openJob(){openD();')

# ---------- 2) quitar el renderDetected viejo ----------
between('function renderDetected(){\n $("detected").innerHTML=CATS','function pie(parts,total){','')

# ---------- 3) encB/encK viejos ----------
rep('const encK=t=>t>=70?"ok":t>=50?"par":"no";const encL=t=>({ok:"Mejor encaje",par:"Encaje parcial",no:"No encaja"})[encK(t)];const encB=t=>`<span class="enc ${encK(t)}">${encL(t)}</span>`;\n','')
s=s.replace('encB(r.total)','encB(fiOf(r))')

# ---------- 4) render(): orden por requisitos, tabla sin puntaje ----------
rep('const tR0=performance.now();const rs=cands.map(c=>analyze(c,search,W));const order=rs.map((r,i)=>i).sort((a,b)=>(rs[b].total-rs[a].total)||((rs[b].cursos?.length||0)-(rs[a].cursos?.length||0)));',
    'const tR0=performance.now();const rs=cands.map(c=>analyze(c,search,W));const fi=rs.map((r,i)=>fitInfo(r,cands[i]));const od=orderBy(fi);const order=od.idx;markTies(fi,order,od.cmp,i=>BLIND?alias(i):cands[i].name);')
rep('const gap=order.length>1?top.total-rs[order[1]].total:0;','const nEnc=order.filter(i=>fi[i].g==="ok").length,main=order.filter(i=>fi[i].g==="ok"||fi[i].g==="conf");')
rep('<h2>${top.total>=70?`${esc(top.name)} encaja mejor con esta búsqueda`:"Todavía nadie llega a 7 con esta búsqueda"}</h2>',
    '<h2>${fi[order[0]].g==="ok"?`${esc(top.name)} encaja mejor con esta búsqueda`:"Todavía nadie cumple todos los requisitos excluyentes"}</h2>')
rep('${order.length>1?` · ${(gap/10).toLocaleString("es-AR",{maximumFractionDigits:1})} ${gap==10?"punto":"puntos"} sobre ${esc(rs[order[1]].name)}`:""}. Tocá una fila para ver su informe.',
    ' · ${nEnc} ${nEnc==1?"encaja":"encajan"}. Tocá una fila para ver su informe.')
ROW_OLD_START='<div class="scroll"><table class="board stack"><thead><tr><th>Candidato</th>'
ROW_OLD_END='<tr id="fempty" hidden><td colspan="12" class="muted"></td></tr></tbody></table></div>`;'
NEW_TABLE=r'''<div class="row cmpbar"><button type="button" class="cta" id="cmpgo">Comparar</button><span class="muted">Tildá 2 o 3 candidatos y tocá Comparar.</span><label class="fsort">Si hay empate: <select id="ftie" aria-label="Desempate"><option value="exp"${SRCS.tie==="exp"?" selected":""}>Más experiencia</option><option value="conf"${SRCS.tie==="conf"?" selected":""}>Menos datos a confirmar</option><option value="llegada"${SRCS.tie==="llegada"?" selected":""}>Orden de llegada</option></select></label></div>
 <div class="scroll"><table class="board stack"><thead><tr><th><span class="vh">Elegir</span></th><th>Candidato</th><th>Resultado</th><th>Estado</th></tr></thead><tbody>${main.map(i=>{const f=fi[i];return `<tr class="st-${ESTADOS.indexOf(estOf(cands[i]))}" data-fi="${i}" data-fit="1" data-pos="${order.indexOf(i)}" data-tot="0" data-yrs="${rs[i].years||0}" data-s="0,0,0,0,0"><td data-l="Elegir"><input type="checkbox" data-cmp="${i}" aria-label="Elegir ${esc(rs[i].name)} para comparar"${CMPSEL.includes(cands[i])?" checked":""}></td><td data-l="Candidato"><button type="button" class="linkbtn" data-sel="${i}" data-go="1">${esc(BLIND?alias(i):rs[i].name)}</button>${candTags(cands[i]).length?`<small>${candTags(cands[i]).map(esc).join(" · ")}</small>`:""}<small class="why">${esc(motivo(f))}${f.emp?" · empatado con "+esc(f.emp):""}${f.adj?` · <b>ajustado a mano</b> (${esc(cands[i].adj.motivo)})${ROLE()==="rrhh"||ROLE()==="full"?` <button type="button" class="linkbtn" data-adjundo="${i}">Deshacer ajuste</button>`:""}`:""}</small></td><td data-l="Resultado">${encB(f)}${f.g==="conf"?`<small>A confirmar: ${esc(confTxt(f))}</small>`:""}</td><td data-l="Estado"><select data-estado="${i}" aria-label="Estado de ${esc(rs[i].name)}">${estOpts(cands[i])}</select></td></tr>${avisoRow(i,rs[i].name)}`}).join("")}<tr id="fempty" hidden><td colspan="12" class="muted"></td></tr></tbody></table></div>`;'''
between(ROW_OLD_START,'\n renderAgenda();renderPool();',NEW_TABLE)

# ---------- 5) filtros y orden ----------
rep('const FKEYS=[["ent","Entrevista"],["nota","Nota"],["anio","Experiencia"],["etq","Etiqueta"]];','const FKEYS=[["ent","Entrevista"],["anio","Experiencia"],["etq","Etiqueta"]];')
rep(' if(FLT.nota.length){const t=analyze(c,search,W).total/10;const o=t>=9?"De 9 a 10":t>=8?"De 8 a 9":"De 7 a 8";if(!FLT.nota.includes(o))return false}\n','')
rep('${fltDD("nota","Nota",NOTAO)}','')
rep('const ords=[["total","Nota total"],["nombre","Nombre (A–Z)"],...CATS.map(c=>[c.id,c.id==="exp"?"Años de experiencia":c.short])];',
    'if(!["req","nombre","exp"].includes(FLT.ord))FLT.ord="req";const ords=[["req","Por requisitos"],["nombre","Nombre (A–Z)"],["exp","Años de experiencia"]];')
rep('${FLT.dir===-1?(FLT.ord==="nombre"?"Z → A":"↑ Menor primero"):(FLT.ord==="nombre"?"A → Z":"↓ Mayor primero")}',
    '${FLT.dir===-1?(FLT.ord==="nombre"?"Z → A":FLT.ord==="req"?"↑ Peor primero":"↑ Menor primero"):(FLT.ord==="nombre"?"A → Z":FLT.ord==="req"?"↓ Mejor primero":"↓ Mayor primero")}')
rep('const ci=CATS.findIndex(c=>c.id===FLT.ord);','if(!["req","nombre","exp"].includes(FLT.ord))FLT.ord="req";const ci=-1;')
rep('key=tr=>FLT.ord==="nombre"?0:FLT.ord==="exp"?+tr.dataset.yrs:ci>=0?+tr.dataset.s.split(",")[ci]:+tr.dataset.tot;',
    'key=tr=>FLT.ord==="nombre"?0:FLT.ord==="exp"?+tr.dataset.yrs:-(+tr.dataset.pos);')
rep('||dir*(+b.dataset.tot-+a.dataset.tot));','||(+a.dataset.pos-+b.dataset.pos));')
rep('"Todavía nadie llega a 7: mirá el grupo de abajo."','"Todavía nadie encaja: mirá el grupo de abajo."')

# ---------- 6) lista de CV cargados y grupo "No encajan" ----------
rep('const _rs=cands.map(c=>analyze(c,search,W)),_ord=_rs.map((r,i)=>i).sort((a,b)=>_rs[b].total-_rs[a].total),_pos=[];',
    'const _rs=cands.map(c=>analyze(c,search,W)),_fi=_rs.map((r,i)=>fitInfo(r,cands[i])),_ord=orderBy(_fi).idx,_pos=[];')
between(' const _row=(i,k,ok)=>{',' const _fit=_ord.filter(',
 r''' const _row=(i,k,ok)=>{const c=cands[i],f=_fi[i];const sub=ok?motivo(f)+(f.g==="conf"?" · a confirmar: "+confTxt(f):""):("Le falta: "+faltaTxt(f)+(f.nxTot?" · "+f.nxOk+" de "+f.nxTot+" no excluyentes":""));
  return `<li class="crow${ok&&k===0?" nvtop":""}${c.fresh?" rise":""}" style="order:${k}"><span class="cpos">${_ord.indexOf(i)+1}</span><span class="cnm"><span class="nm">${esc(BLIND?alias(i):c.name)}</span>${ok&&k===0&&f.g==="ok"?'<span class="ctag">Mejor encaje</span>':""}${encB(f)}${f.g==="no1"?'<span class="enc no">Le falta 1</span>':""}<small>${esc(sub)}</small></span><span class="cbt">${ok?`<button class="cta" type="button" data-sel="${i}" data-go="1">Ver análisis</button><button class="ghost" type="button" data-cdel="${i}" aria-label="Borrar ${esc(c.name)}">Borrar</button>`:`<button type="button" class="ghost" data-sel="${i}" data-go="1">Ver informe</button><button type="button" data-cvver="${i}">Ver CV</button>${f.g==="no1"&&(ROLE()==="rrhh"||ROLE()==="full")?`<button type="button" class="cta" data-adj="${i}">Darlo por cumplido</button>`:""}<button class="ghost" type="button" data-cdel="${i}">Borrar</button>`}</span></li>`};
''')
rep('const _fit=_ord.filter(i=>_rs[i].total>=70),_low=_ord.filter(i=>_rs[i].total<70);','const _fit=_ord.filter(i=>_fi[i].g==="ok"||_fi[i].g==="conf"),_low=_ord.filter(i=>_fi[i].g==="no1"||_fi[i].g==="no2"),_l1=_low.filter(i=>_fi[i].g==="no1"),_l2=_low.filter(i=>_fi[i].g==="no2");')
rep('g.innerHTML=_low.length?`<summary><span>No encajan con esta búsqueda (${_low.length})</span><span class="cver"></span></summary><p class="muted">Tienen menos de 7. Elegí con cada uno: guardarlo para futuras búsquedas o borrarlo. La app no borra nada sola.</p><ul class="clow">${_low.map((i,k)=>_row(i,k,false)).join("")}</ul>`:""}',
    'g.innerHTML=_low.length?`<summary><span>No encajan (${_low.length})${_l1.length?` · ${_l1.length} por un solo requisito`:""}</span><span class="cver"></span></summary><p class="muted">Les falta algún requisito excluyente. Elegí con cada uno: guardarlo para futuras búsquedas o borrarlo. La app no borra nada sola.</p>${_l1.length?`<h4 class="gh">Le falta 1</h4><ul class="clow">${_l1.map((i,k)=>_row(i,k,false)).join("")}</ul>`:""}${_l2.length?`<h4 class="gh">Les faltan 2 o más</h4><ul class="clow">${_l2.map((i,k)=>_row(i,k,false)).join("")}</ul>`:""}`:""}')

# ---------- 7) Los 5 que más encajan ----------
between('function renderSug(){','const MOUTH=',r'''function renderSug(){const el=$("compare");if(!el||!user||!cands.length)return;
 const mine=cands.map((c,i)=>{const r=analyze(c,search,W);return{k:"c",i,name:BLIND?alias(i):c.name,f:fitInfo(r,c)}});
 const base=(poolLoaded?poolItems:[]).filter(x=>!cands.some(c=>c.poolId===x.id)).map(x=>{const cv={name:x.name,text:x.text};const r=analyze(cv,search,W);return{k:"p",id:x.id,name:x.name,f:fitInfo(r,cv)}});
 const same=t=>norm(String(t||"")).replace(/\s+/g," ").trim();const seen=new Set(cands.map(c=>same(c.text)));
 const baseU=base.filter(x=>{const t=same(poolItems.find(y=>y.id===x.id)?.text);if(seen.has(t))return false;seen.add(t);return true});
 const every=[...mine,...baseU];const sorted=orderBy(every.map(x=>x.f)).idx.map(i=>every[i]);
 const ok=sorted.filter(x=>x.f.g==="ok"||x.f.g==="conf");const all=ok.slice(0,5);const low=every.length-ok.length;
 let bn=0;const nm=x=>x.k==="p"&&BLIND?"Perfil de la base "+(++bn):x.name;
 const html=`<div class="top5"><div class="row" style="justify-content:space-between;align-items:baseline"><h3 style="margin:0">${all.length>1?`Los ${all.length} que más encajan`:all.length?"El que más encaja":"Todavía nadie encaja"}</h3><span class="muted">Cumplen los excluyentes · de esta búsqueda y de tu base de datos</span></div>${all.length?"":`<p class="muted" style="margin:8px 0 0">Ningún CV cumple todos los excluyentes de esta búsqueda. Probá sumar más CV o revisá los requisitos.</p>`}<ol>${all.map((x,k)=>`<li><span class="t5n">${k+1}</span><span class="t5b"><b>${esc(nm(x))}</b> <span class="t5s">${x.k==="c"?"En esta búsqueda":"De tu base de datos"}</span> ${encB(x.f)}<br><span class="muted">${esc(motivo(x.f))}</span></span>${x.k==="c"?`<button type="button" class="ghost" data-sel="${x.i}" data-go="1">Ver informe</button>`:`<button type="button" class="cta" data-pooladd="${esc(x.id)}">Sumar a esta búsqueda</button>`}</li>`).join("")}</ol><p class="muted" style="margin:8px 0 0;font-size:13px">${low?`${low} ${low==1?"CV no encaja":"CV no encajan"} y no ${low==1?"aparece":"aparecen"} acá: están en el grupo “No encajan”. `:""}Es un orden sugerido. La decisión es tuya.</p></div>`;
 const p=el.querySelector(":scope>p");if(p)p.insertAdjacentHTML("afterend",html);else el.insertAdjacentHTML("afterbegin",html)}
''')

# ---------- 8) bloquear carga de CV hasta confirmar ----------
rep('function cvConsent(again){if(!user||sessionStorage.getItem("tm-cvok"))return true;','function cvConsent(again){if(user&&!srcOk()){reqNeed();return false}if(!user||sessionStorage.getItem("tm-cvok"))return true;')

# ---------- 9) CSS ----------
CSS=r'''
/* 15/12 (zg): excluyentes, tablero por requisitos */
#wcard{display:none!important}
.rqnote{background:color-mix(in srgb,var(--warn,#d9822b) 12%,var(--card));border-radius:12px;padding:10px 12px;margin:6px 0 10px;font-size:14px}
.rqg h4{margin:12px 0 4px;font-size:14px}.rq{display:flex;align-items:center;gap:10px;background:var(--bg);border-radius:12px;padding:8px 12px;margin:6px 0}
.rqt{flex:1;min-width:0;display:grid;gap:1px}.rqt small{color:var(--mute);font-size:12.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rvw{display:inline-block;margin-left:8px;font-size:11.5px;font-weight:700;padding:1px 8px;border-radius:99px;background:#F3E3B3;color:#6b5311}
.rqsw{display:flex;align-items:center;gap:6px;font-size:13.5px;font-weight:600;white-space:nowrap;cursor:pointer}.rqsw input{width:20px;height:20px}
.rqs{font-size:12.5px}.rqd{min-height:32px;width:32px;padding:0;border-radius:99px}.rqadd{display:flex;gap:8px;margin-top:10px}.rqadd input{flex:1}
.cmpbar{align-items:center;gap:12px;margin:10px 0;flex-wrap:wrap}.cmpbar .fsort{margin-left:auto}
.board .why{display:block;color:var(--mute)}.board td small{display:block}
.vh{position:absolute;left:-9999px}
#compare .board th,#compare .board td{text-align:left}#compare .board td[data-l=Elegir],#compare .board th:first-child{width:36px}#compare .board td input[type=checkbox]{width:20px;height:20px}
.gh{margin:12px 0 2px;font-size:14px}
.top5 .t5n{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--soft);font-weight:700}
.cmpt{width:100%;border-collapse:collapse}.cmpt th,.cmpt td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.cmpt .ok{color:#0F6B4F;font-weight:700}.cmpt .no{color:#B3261E;font-weight:700}.cmpt .cf{background:#F3E3B3;border-radius:99px;padding:2px 9px;font-size:12px}
.cmpt .cev{font-size:12.5px;color:var(--mute);margin-top:3px}
'''
rep('</style>',CSS+'</style>',1) if s.count('</style>')==1 else None
if CSS not in s:
    i=s.rindex('</style>');s=s[:i]+CSS+s[i:]

# ---------- 10) aviso de ejemplo: sin "peso sugerido" y sin renglones cortados ----------
s=re.sub(r' \(PESO SUGERIDO \d+%\)','',s)
rep('(Node.js o\\nJava)','(Node.js o Java)',s.count('(Node.js o\\nJava)'))
rep('pondera solo técnicos y competencias con los pesos de la búsqueda. No incluye','mira solo técnicos y competencias. No incluye')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 02:40',s)
open(f,"w",encoding="utf-8").write(s)
