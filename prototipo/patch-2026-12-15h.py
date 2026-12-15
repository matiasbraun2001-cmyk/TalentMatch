# 15/12 (h): una sola lista de candidatos (el Tablero) con barra de filtros; Cargar CV queda solo con la zona de subida (propuestas 3.1 y 2A).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''
.fbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 6px}
.fbar input[type=search]{flex:1 1 260px;min-width:12em;border:1px solid var(--line);background:var(--card);border-radius:12px;padding:10px 14px;font:inherit;color:var(--ink)}
.fdd{position:relative}.fdd summary{list-style:none;cursor:pointer;border:1px solid var(--line);background:var(--card);border-radius:12px;padding:9px 14px;font-size:14px;white-space:nowrap}.fdd summary::-webkit-details-marker{display:none}
.fdd[open] summary{border-color:var(--ink)}
.fmenu{position:absolute;z-index:20;top:calc(100% + 4px);left:0;min-width:200px;max-height:300px;overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.18);padding:8px;display:grid;gap:2px}
.fmenu label{display:flex;gap:8px;align-items:center;padding:6px 8px;font-size:14px;cursor:pointer;margin:0;white-space:nowrap}.fmenu h5{margin:6px 8px 2px;font-size:12px;color:var(--mute);font-weight:600}
.fmenu .muted{padding:6px 8px;font-size:13px;max-width:240px;white-space:normal}
.fsort{display:flex;gap:6px;align-items:center;font-size:14px;margin:0;white-space:nowrap}.fsort select{min-height:40px}
.fpills{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0}
.fpill{display:inline-flex;gap:6px;align-items:center;background:var(--soft);border-radius:99px;padding:4px 6px 4px 12px;font-size:13px}.fpill button{border:0;background:none;cursor:pointer;color:var(--ink);font-size:14px;min-height:24px;padding:0 6px}
.fline{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:2px 0 8px;font-size:13.5px}
.fline .row{gap:6px}.fline button{min-height:34px;font-size:13px}
.fsform{display:flex;gap:6px;align-items:center}.fsform input{border:1px solid var(--line);background:var(--card);border-radius:10px;padding:6px 10px;font:inherit;color:var(--ink);min-width:10em}
.fsv{display:inline-flex;gap:2px;align-items:center;background:var(--soft);border-radius:99px;padding:2px 4px 2px 4px}.fsv button{min-height:28px;border:0;background:none;cursor:pointer;color:var(--ink);font-size:13px;padding:0 8px}
#compare .board td[data-l=Acción]{white-space:nowrap}#compare .board td[data-l=Acción] button{min-height:34px;padding:6px 12px;font-size:13px}
body[data-role=admin] [data-del]{display:none!important}
'''
JS='''
/* ===== Filtros del Tablero (una sola lista) ===== */
let FLT={q:"",est:[],ent:[],etq:[],org:[],ord:"total"};
let FSAVED=[],FSL=false;const fsLoad=()=>{if(!FSL){FSL=true;const s=ls.get("tm-filtros");if(Array.isArray(s))FSAVED=s}};
const ENTO=["Agendada","Sin agendar","Invitación sin respuesta"],ORGO=["Ejemplo","Subido","Base de datos"];
const orgOf=c=>c.ex?"Ejemplo":(c.poolId||c.fromPool)?"Base de datos":"Subido";
const etqOk=t=>t.length<=28&&!/[()]/.test(t);
const etqHas=(c,t)=>norm(String(c.text||"")).includes(norm(t));
const FKEYS=[["est","Estado"],["ent","Entrevista"],["etq","Etiqueta"],["org","De dónde viene"]];
function fltPass(c){
 if(FLT.q.trim()){let t=norm(String(c.text||"")+" "+String(c.name||""));if(BLIND)t=norm(String(c.text||"")).split(norm(String(c.name||"x"))).join(" ");if(!norm(FLT.q.trim()).split(/\\s+/).every(w=>t.includes(w)))return false}
 if(FLT.est.length&&!FLT.est.includes(estOf(c)))return false;
 if(FLT.ent.length){const iv=c.entrevista,st=iv?.inv?.estado;const m={"Agendada":!!iv,"Sin agendar":!iv,"Invitación sin respuesta":!!iv&&(st==="pendiente"||st==="sinresp")};if(!FLT.ent.some(o=>m[o]))return false}
 if(FLT.etq.length&&!FLT.etq.every(k=>{const [g,...r]=k.split(": ");return etqHas(c,r.join(": "))}))return false;
 if(FLT.org.length&&!FLT.org.includes(orgOf(c)))return false;
 return true}
function fltDD(key,label,opts){return `<details class="fdd"><summary>${label}${FLT[key].length?" ("+FLT[key].length+")":""} ▾</summary><div class="fmenu">${opts.map(o=>`<label><input type="checkbox" data-fopt="${key}" value="${esc(o)}"${FLT[key].includes(o)?" checked":""}> ${esc(o)}</label>`).join("")}</div></details>`}
function fltEtq(){let h="",any=false;for(const g of ETQ){const ts=(g.tags||[]).filter(etqOk).map(t=>[t,cands.filter(c=>etqHas(c,t)).length]).filter(x=>x[1]>0);if(!ts.length)continue;any=true;h+=`<h5>${esc(g.name)}</h5>`+ts.map(([t,n])=>{const v=g.name+": "+t;return `<label><input type="checkbox" data-fopt="etq" value="${esc(v)}"${FLT.etq.includes(v)?" checked":""}> ${esc(t)} <span class="muted" style="padding:0">(${n})</span></label>`}).join("")}
 return `<details class="fdd"><summary>Etiquetas${FLT.etq.length?" ("+FLT.etq.length+")":""} ▾</summary><div class="fmenu">${any?h:'<p class="muted">Ningún CV menciona todavía una de tus etiquetas.</p>'}</div></details>`}
function fltBar(){
 fsLoad();
 const ords=[["total","Nota total"],["nombre","Nombre (A–Z)"],...CATS.map(c=>[c.id,c.short])];
 return `<div class="fbar"><input type="search" id="fq" placeholder="Buscar por nombre o habilidad (ej.: React, inglés)" aria-label="Buscar candidatos" value="${esc(FLT.q)}">${fltDD("est","Estado",ESTADOS)}${fltDD("ent","Entrevista",ENTO)}${fltEtq()}${fltDD("org","De dónde viene",ORGO)}<label class="fsort">Ordenar: <select id="ford">${ords.map(o=>`<option value="${o[0]}"${FLT.ord===o[0]?" selected":""}>${o[1]}</option>`).join("")}</select></label></div>
 <div class="fpills" id="fpills"></div>
 <div class="fline"><span class="muted" id="fcount"></span><span class="row"><span id="fsave"></span>${FSAVED.map((s,k)=>`<span class="fsv"><button type="button" data-fuse="${k}" title="Usar este filtro">★ ${esc(s.n)}</button><button type="button" data-fsdel="${k}" aria-label="Borrar el filtro ${esc(s.n)}">✕</button></span>`).join("")}</span></div>`}
function fltActive(){return !!FLT.q.trim()||FKEYS.some(([k])=>FLT[k].length)}
function fltApply(){
 const rows=[...document.querySelectorAll("#compare tbody tr[data-fi]")];if(!rows.length)return;
 const tb=rows[0].parentNode;let shown=0,fits=0;
 rows.forEach(tr=>{const fit=tr.dataset.fit==="1";if(fit)fits++;const ok=fit&&fltPass(cands[+tr.dataset.fi]);tr.hidden=!ok;if(ok)shown++});
 const ci=CATS.findIndex(c=>c.id===FLT.ord);
 const key=tr=>FLT.ord==="nombre"?0:ci>=0?+tr.dataset.s.split(",")[ci]:+tr.dataset.tot;
 rows.sort((a,b)=>FLT.ord==="nombre"?String(cands[+a.dataset.fi].name).localeCompare(String(cands[+b.dataset.fi].name),"es"):(key(b)-key(a))||(+b.dataset.tot-+a.dataset.tot));
 const em=document.getElementById("fempty");rows.forEach(r=>tb.appendChild(r));if(em){tb.appendChild(em);em.hidden=shown>0;em.querySelector("td").textContent=fits?"Ningún CV cumple estas condiciones. Probá con «Limpiar filtros».":"Todavía nadie llega a 7: mirá el grupo de abajo."}
 const f=document.getElementById("fcount");if(f)f.textContent=`Mostrando ${shown} de ${cands.length} CV`;
 const pills=[];if(FLT.q.trim())pills.push(["q","","Texto: “"+FLT.q.trim()+"”"]);FKEYS.forEach(([k,l])=>FLT[k].forEach(v=>pills.push([k,v,l+": "+(k==="etq"?v.split(": ").slice(1).join(": "):v)])));
 const p=document.getElementById("fpills");if(p)p.innerHTML=pills.map(x=>`<span class="fpill">${esc(x[2])}<button type="button" data-frm="${esc(x[0]+"|"+x[1])}" aria-label="Sacar este filtro">✕</button></span>`).join("")+(pills.length?`<button type="button" class="linkbtn" data-fclr="1">Limpiar filtros</button>`:"");
 const sv=document.getElementById("fsave");if(sv&&!sv.querySelector("input"))sv.innerHTML=pills.length?`<button type="button" class="ghost" data-fsave="1">Guardar este filtro</button>`:"";
 const q=document.getElementById("fq");if(q&&q.value!==FLT.q&&document.activeElement!==q)q.value=FLT.q;
 document.querySelectorAll("[data-fopt]").forEach(x=>x.checked=FLT[x.dataset.fopt].includes(x.value))}
const fltRedo=()=>{const b=document.getElementById("fbar");if(b){b.innerHTML=fltBar();fltApply()}};
document.addEventListener("input",e=>{if(e.target.id==="fq"){FLT.q=e.target.value;fltApply()}});
document.addEventListener("change",e=>{const o=e.target.closest?.("[data-fopt]");if(o){const a=FLT[o.dataset.fopt],i=a.indexOf(o.value);if(o.checked&&i<0)a.push(o.value);if(!o.checked&&i>=0)a.splice(i,1);fltApply();const sm=o.closest("details")?.querySelector("summary");return}
 if(e.target.id==="ford"){FLT.ord=e.target.value;fltApply()}});
document.addEventListener("click",e=>{const t=e.target;
 const dd=t.closest?.(".fdd");document.querySelectorAll(".fdd[open]").forEach(d=>{if(d!==dd)d.open=false});
 const vl=t.closest?.("[data-vlist]");if(vl){$("compare").scrollIntoView({behavior:"smooth",block:"start"});return}
 const rm=t.closest?.("[data-frm]");if(rm){const [k,v]=rm.dataset.frm.split("|");if(k==="q")FLT.q="";else FLT[k]=FLT[k].filter(x=>x!==v);fltRedo();return}
 if(t.closest?.("[data-fclr]")){FLT={q:"",est:[],ent:[],etq:[],org:[],ord:FLT.ord};fltRedo();return}
 if(t.closest?.("[data-fsave]")){const s=document.getElementById("fsave");s.innerHTML='<span class="fsform"><input type="text" id="fsname" maxlength="30" placeholder="Nombre del filtro" aria-label="Nombre del filtro"><button type="button" class="cta" data-fsok="1">Guardar</button></span>';document.getElementById("fsname").focus();return}
 if(t.closest?.("[data-fsok]")){const n=(document.getElementById("fsname").value||"").trim()||"Mi filtro";FSAVED.push({n,f:JSON.parse(JSON.stringify(FLT))});ls.set("tm-filtros",FSAVED);fltRedo();return}
 const fu=t.closest?.("[data-fuse]");if(fu){const s=FSAVED[+fu.dataset.fuse];if(s){FLT={...JSON.parse(JSON.stringify(s.f)),ord:s.f.ord||"total"};fltRedo()}return}
 const fd=t.closest?.("[data-fsdel]");if(fd){FSAVED.splice(+fd.dataset.fsdel,1);ls.set("tm-filtros",FSAVED);fltRedo();return}
});
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    s=rep(s,"#clist [data-del],#clist .dbb","#clist [data-del],.board [data-del],#clist .dbb") if "#clist [data-del],#clist .dbb" in s else s
    s=rep(s,"function render(){\n search=computeSearch();",JS+"function render(){\n search=computeSearch();")
    # lista de Cargar CV: solo línea resumen + cola de carga; el grupo "No encajan" va debajo del Tablero
    s=rep(s,'$("clist").after(g)','$("compare").after(g)')
    s=rep(s,'''$("clist").innerHTML=(cands.length?`<li class="chead"><b>${_fit.length?"Encajan con esta búsqueda":"Todavía nadie llega a 7 con esta búsqueda"}</b><span class="muted">${_fit.length?`${_fit.length} CV · 7 o más`:"Sumá más CV o revisá el texto del aviso"}</span></li>`:"")+_fit.map((i,k)=>_row(i,k,true)).join("")''',
      '''$("clist").innerHTML=(cands.length?`<li class="chead"><b>${cands.length} CV cargados</b><span class="muted"><button type="button" class="linkbtn" data-vlist="1">ver la lista</button></span></li>`:"")''')
    # Tablero: barra de filtros, filas con datos para filtrar y columna de acción
    s=rep(s,' <div class="scroll"><table class="board stack"><thead><tr><th>Candidato</th>${CATS',' <div id="fbar">${fltBar()}</div>\n <div class="scroll"><table class="board stack"><thead><tr><th>Candidato</th>${CATS')
    s=rep(s,'<th>Estado</th><th>Entrevista</th></tr></thead><tbody>${order.map(i=>`<tr class="st-${ESTADOS.indexOf(estOf(cands[i]))}">','<th>Estado</th><th>Entrevista</th><th>Acción</th></tr></thead><tbody>${order.map(i=>`<tr class="st-${ESTADOS.indexOf(estOf(cands[i]))}" data-fi="${i}" data-fit="${rs[i].total>=70?1:0}" data-tot="${Math.round(rs[i].total)}" data-s="${CATS.map(c=>Math.round(rs[i].areas[c.id].score*100)).join(",")}">')
    s=rep(s,'${cands[i].entrevista?invChip(cands[i]):""}</td></tr>`).join("")}</tbody></table></div>`;','${cands[i].entrevista?invChip(cands[i]):""}</td><td data-l="Acción"><button class="cta" type="button" data-sel="${i}" data-go="1">Ver informe</button> <button class="ghost" type="button" data-del="${i}" aria-label="Quitar ${esc(rs[i].name)}">Quitar</button></td></tr>`).join("")}<tr id="fempty" hidden><td colspan="12" class="muted"></td></tr></tbody></table></div>`;')
    s=rep(s,'lastOrder=order;document.body.classList.toggle("solo",focus);','fltApply();lastOrder=order;document.body.classList.toggle("solo",focus);')
    open(f,"w",encoding="utf-8").write(s)
