# Roles v1 (Paula + Mateo, pedido de Matias 2026-12-08): RR. HH., Líder técnico, Administrador + 3 usuarios de prueba.
# Prototipo: los permisos se aplican en la pantalla. La seguridad real va en el backend (RLS por rol).
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)

# ---------- CSS ----------
rep("</style>\n</head>","""
.demo{margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}.demo .row{gap:6px;flex-wrap:wrap}.demo button{flex:1 1 30%;min-height:44px;line-height:1.15}.demo button small{display:block;font-weight:400;font-size:12px;color:var(--mute)}
.rolechip{display:inline-block;font-size:12.5px;font-weight:700;padding:2px 10px;border-radius:999px;background:var(--soft);color:var(--ink);margin-left:6px}
.ronly{display:none}body[data-role=lider] .ronly-lider{display:block}body:not([data-role=admin]) .ronly-noadm{display:block}
body[data-role=lider] :is(#orgbtn,#mailbtn,#histbtn,#opensearch,#jobbtn,#drop,#dbadd,#clist,#ai,#agenda,#pool,#job,#msg,.hero .lead),body[data-role=lider] .hero>.row:has(#sample){display:none!important}
body[data-role=rrhh] :is(#orgbtn,.clipm,[data-tdel],[data-twedit],#resetw,#critreset),body[data-role=rrhh] #critcard .drop{display:none!important}
body:not([data-role=admin]) :is(#wcard,#critcard) :is(select,input,textarea){opacity:.75}
.etec{margin-top:14px}.etec .eg{display:grid;grid-template-columns:1fr auto;gap:6px 12px;align-items:center;margin-top:8px}.etec .eg select{min-width:9em}
</style>
</head>""")

# ---------- Login: usuarios de prueba ----------
rep("""El mail no se verifica y la contraseña no se guarda.</p>
  </form>""","""El mail no se verifica y la contraseña no se guarda.</p>
    <div class="demo"><p class="muted" style="margin:0 0 8px">Usuarios de prueba, uno por rol. Elegí uno, escribí cualquier contraseña y aceptá los términos.</p><div class="row"><button type="button" data-demo="rrhh">Paula<small>RR. HH.</small></button><button type="button" data-demo="lider">Mateo<small>Líder técnico</small></button><button type="button" data-demo="admin">Matias<small>Administrador</small></button></div></div>
  </form>""")

# ---------- Textos por rol en el hero ----------
rep("""<p class="lead">Adjuntá los CV""","""<p class="lead ronly ronly-lider" style="display:none">Vista del líder técnico: ves las competencias y habilidades técnicas de cada candidato, adjuntás la entrevista técnica y la evaluás. El CV completo, los datos de contacto y la agenda los maneja RR. HH.</p>
    <p class="lead">Adjuntá los CV""")

# ---------- Ids en tarjetas de pesos y criterios ----------
rep("""    <div class="card">
      <h3>Peso de cada área</h3>""","""    <div class="card" id="wcard">
      <h3>Peso de cada área</h3>
      <p class="muted ronly ronly-noadm" style="margin:4px 0 0">Los pesos los define el administrador. Acá los ves para saber cómo se calcula el puntaje.</p>""")
rep("""    <div class="card">
      <h3>Criterios de RR. HH.</h3>""","""    <div class="card" id="critcard">
      <h3>Criterios de RR. HH.</h3>
      <p class="muted ronly ronly-noadm" style="margin:4px 0 0">Los criterios los carga el administrador.</p>""")

# ---------- Tipo de entrevista ----------
rep("""<div><label for="agmod">Modalidad</label>""","""<div><label for="agtipo">Tipo</label><select id="agtipo"><option value="rrhh">Con RR. HH.</option><option value="tec">Técnica</option></select></div><div><label for="agmod">Modalidad</label>""")
rep("""$("agmod").value=iv?.mod||"Videollamada";""","""$("agmod").value=iv?.mod||"Videollamada";$("agtipo").value=iv?.tipo||"rrhh";""")
rep("""c.entrevista={fecha:$("agdate").value,""","""c.entrevista={tipo:$("agtipo").value,fecha:$("agdate").value,""")
rep("""function fmtIv(iv){try{const d=new Date(iv.fecha+"T"+(iv.hora||"09:00"));return d.toLocaleDateString""","""function fmtIv(iv){try{const d=new Date(iv.fecha+"T"+(iv.hora||"09:00"));return (iv.tipo==="tec"?"técnica, ":"")+d.toLocaleDateString""")
rep("""const title=`Entrevista: ${c.name}""","""const title=`Entrevista${c.entrevista.tipo==="tec"?" técnica":""}: ${c.name}""")
rep("""SUMMARY:${esI("Entrevista: "+c.name""","""SUMMARY:${esI("Entrevista"+(c.entrevista.tipo==="tec"?" técnica":"")+": "+c.name""")

# ---------- Snapshot: evaluación técnica ----------
rep("""perfiles:c.perfiles||null,test:""","""perfiles:c.perfiles||null,evalTec:c.evalTec||null,test:""")

# ---------- Historial en memoria compartido entre sesiones de la misma pestaña ----------
rep("""else{const mem={};const all=()=>mem;""","""else{const mem=window.__tmMem||(window.__tmMem={});const all=()=>mem;""")

# ---------- Roles: lógica ----------
rep("""const MOUTH={n:""","""/* ===== Roles v1 (Paula + Mateo). Prototipo: se aplica en pantalla; la seguridad real va en el backend con permisos por rol. ===== */
const ROLES={rrhh:{name:"RR. HH.",who:"Paula"},lider:{name:"Líder técnico",who:"Mateo"},admin:{name:"Administrador",who:"Matias"}};
const DEMO={rrhh:"rrhh@talentmatch.demo",lider:"lider@talentmatch.demo",admin:"admin@talentmatch.demo"};
const roleOf=em=>em===DEMO.rrhh?"rrhh":em===DEMO.lider?"lider":"admin";
const ROLE=()=>user?.role||"admin";
const DENY_CLICK={lider:'#orgbtn,#mailbtn,#histbtn,#opensearch,#pubbtn,#jobbtn button,[data-agendar],[data-devol],[data-poolsave],[data-del],[data-pdf],#savehist,#endsearch,#sample,#clear,#padd,#airun,[data-runai],[data-hopen],[data-perfai],#drop,#dbadd',
 rrhh:'#orgbtn,.clipm summary,.clipi,[data-tdel],[data-twedit],[data-twok],#resetw,#critreset,[data-etsave]'};
const DENY_CHANGE={lider:'#files,#poolfiles,[data-estado],#reqfile,#jobfile,#critfile',rrhh:'[data-tpdf],[data-tvid],[data-tnote],#critfile'};
function roleNo(){say(ROLE()==="lider"?"Eso lo maneja RR. HH. Como líder técnico ves las competencias técnicas, adjuntás la entrevista técnica y la evaluás.":"Eso lo hace el administrador o el líder técnico. Si lo necesitás, pedíselo.","help")}
for(const [ev,map] of [["click",DENY_CLICK],["change",DENY_CHANGE]])window.addEventListener(ev,e=>{const sel=map[ROLE()];if(!sel||!user)return;if(e.target.closest?.(sel)){e.preventDefault();e.stopImmediatePropagation();roleNo()}},true);
for(const ev of ["dragenter","dragover","drop"])window.addEventListener(ev,e=>{if(user&&ROLE()==="lider"){e.preventDefault();e.stopImmediatePropagation()}},true);
function applyRole(){const r=ROLE();document.body.dataset.role=r;const adm=r==="admin";for(const id of ["wcard","critcard"]){const el=$(id);if(el)el.inert=!adm}
 $("whoami").innerHTML=`<span class="rolechip" style="margin:0 6px 0 0">${ROLES[r].name}</span>${esc(user.email)}`}
document.addEventListener("click",e=>{const b=e.target.closest("[data-demo]");if(!b)return;const r=b.dataset.demo;$("lmail").value=DEMO[r];$("lmail").dispatchEvent(new Event("input"));if(!$("lpass").value)$("lpass").value="demo";$("lterms").focus()});
const etecOf=i=>cands[i]?.evalTec||null;
const ETRES={aprueba:["Aprueba","var(--ok)"],dudas:["Con dudas","var(--warn)"],no:["No aprueba","var(--bad)"]};
function etecTag(c){const e=c?.evalTec;if(!e)return `<span class="tag" style="--k:var(--mute)">Sin evaluar</span>`;const [t,k]=ETRES[e.res]||["Evaluada","var(--mute)"];return `<span class="tag" style="--k:${k}">${t}${e.nivel?" · "+e.nivel+"/5":""}</span>`}
function techReqs(){return [...(search.req.tec||[]),...(search.req.apt||[])].map(x=>x.label||String(x)).filter((v,k,a)=>a.indexOf(v)===k).slice(0,12)}
function etecHTML(i){const c=cands[i];if(!c)return"";const e=c.evalTec||{};const can=ROLE()!=="rrhh";
 if(!can)return c.evalTec?`<div class="aisec etec"><h3>Evaluación del líder técnico ${etecTag(c)}</h3><p class="muted" style="margin:6px 0 0">Por ${esc(e.por||"el líder técnico")} el ${esc(new Date(e.at).toLocaleString("es-AR",{dateStyle:"medium",timeStyle:"short"}))}.</p>${Object.keys(e.items||{}).length?`<div class="chips" style="margin-top:8px">${Object.entries(e.items).filter(([,v])=>v).map(([k,v])=>`<span class="chip">${esc(k)} <small>· ${v}/5</small></span>`).join("")}</div>`:""}${e.com?`<p style="margin:8px 0 0;white-space:pre-wrap">${esc(e.com)}</p>`:""}</div>`:`<div class="aisec etec"><h3>Evaluación del líder técnico</h3><p class="muted" style="margin:6px 0 0">Todavía no la cargó. La hace el líder técnico después de la entrevista técnica.</p></div>`;
 const rq=techReqs();const opt=(v)=>`<option value="">No se vio</option>${[1,2,3,4,5].map(n=>`<option value="${n}"${+v===n?" selected":""}>${n} de 5</option>`).join("")}`;
 return `<div class="aisec etec"><h3>Evaluar la entrevista técnica ${c.evalTec?etecTag(c):""}</h3><p class="muted" style="margin:6px 0 0">Puntuá lo que viste en la entrevista o en la prueba, de 1 (no lo sabe) a 5 (lo domina). Lo que no se vio queda sin puntaje. RR. HH. ve el resultado para decidir si sigue en el proceso.</p>
 ${rq.length?`<div class="eg">${rq.map((l,k)=>`<label for="et-${i}-${k}" style="margin:0;font-weight:400">${esc(l)}</label><select id="et-${i}-${k}" data-etitem="${esc(l)}">${opt(e.items?.[l])}</select>`).join("")}</div>`:`<p class="muted">La búsqueda no tiene requisitos técnicos detectados: usá el nivel general y los comentarios.</p>`}
 <div class="eg"><label for="etn-${i}" style="margin:0"><b>Nivel técnico general</b></label><select id="etn-${i}">${opt(e.nivel)}</select><label for="etr-${i}" style="margin:0"><b>Resultado</b></label><select id="etr-${i}"><option value="">Elegí</option>${Object.entries(ETRES).map(([k,[t]])=>`<option value="${k}"${e.res===k?" selected":""}>${t}</option>`).join("")}</select></div>
 <label for="etc-${i}">Comentarios para RR. HH.</label><textarea id="etc-${i}" style="min-height:90px" placeholder="Qué resolvió bien, qué le costó, qué conviene reforzar si entra">${esc(e.com||"")}</textarea>
 <div class="tbtn"><button class="cta" type="button" data-etsave="${i}">Guardar evaluación</button></div></div>`}
document.addEventListener("click",e=>{const b=e.target.closest("[data-etsave]");if(!b)return;const i=+b.dataset.etsave,c=cands[i];if(!c)return;
 const res=$("etr-"+i).value;if(!res)return oops("Elegí el resultado: Aprueba, Con dudas o No aprueba.");
 const items={};document.querySelectorAll(`[id^="et-${i}-"]`).forEach(s=>{items[s.dataset.etitem]=+s.value||0});
 c.evalTec={por:user?.email||"",at:Date.now(),items,nivel:+$("etn-"+i).value||0,res,com:$("etc-"+i).value.trim().slice(0,3000)};
 if(res!=="dudas")c.vb={...(c.vb||{}),lider:c.vb?.lider||user?.email||"",estado:res==="aprueba"?"aprobado":"rechazado",com:c.evalTec.com,at:Date.now()};
 legalLog(user?.email||"","evaluacion-tecnica");render();say(`Listo, guardé la evaluación técnica de ${c.name}. RR. HH. ya la ve en su informe.`,"happy")});
function liderPaint(rs,order){
 const sc=i=>{const a=rs[i].areas;const wt=(W.tec||1)+(W.apt||1);return Math.round((a.tec.score*(W.tec||1)+a.apt.score*(W.apt||1))/wt*100)};
 const ord=[...order].sort((a,b)=>sc(b)-sc(a));
 $("compare").innerHTML=`<h2>Candidatos para la entrevista técnica</h2><p class="muted" style="margin:6px 0 0">${esc($("puesto").value||"Puesto sin nombre")} · ${cands.length} ${cands.length==1?"candidato":"candidatos"}. Ves solo técnicos y competencias. Tocá un nombre para ver su perfil técnico.</p>
 <div class="kpis"><div><b>${cands.filter(c=>c.test).length}</b><span>con prueba adjunta</span></div><div><b>${cands.filter(c=>c.evalTec).length}</b><span>evaluados por vos</span></div><div><b>${cands.filter(c=>c.entrevista?.tipo==="tec").length}</b><span>entrevistas técnicas</span></div></div>
 <div class="scroll"><table class="board stack"><thead><tr><th>Candidato</th><th>Técnicos</th><th>Competencias</th><th>Ajuste técnico</th><th>Prueba</th><th>Entrevista técnica</th><th>Tu evaluación</th></tr></thead><tbody>${ord.map(i=>`<tr><td data-l="Candidato"><button type="button" class="linkbtn" data-sel="${i}">${esc(rs[i].name)}</button></td><td class="ar" data-l="Técnicos"><span class="heat" style="--k:${col(0)};--v:${Math.round(rs[i].areas.tec.score*100)}%">${pct(rs[i].areas.tec.score)}</span></td><td class="ar" data-l="Competencias"><span class="heat" style="--k:${col(2)};--v:${Math.round(rs[i].areas.apt.score*100)}%">${pct(rs[i].areas.apt.score)}</span></td><td data-l="Ajuste técnico"><b>${sc(i)}</b></td><td class="ar" data-l="Prueba">${cands[i].test?"Sí":"No"}</td><td data-l="Entrevista técnica">${cands[i].entrevista?.tipo==="tec"?esc(fmtIv(cands[i].entrevista)):"–"}</td><td data-l="Tu evaluación">${etecTag(cands[i])}</td></tr>`).join("")}</tbody></table></div>
 <p class="fair">El ajuste técnico pondera técnicos y competencias con los pesos de la búsqueda. No incluye habilidades blandas, formación ni experiencia, ni ningún dato personal.</p>`;
 const r=rs[sel],c=cands[sel];const sts=id=>(r.areas[id].states||[]);
 const blk=(t,id,k)=>{const a=r.areas[id];return `<div class="psec"><h4>${t} <span class="muted">${pct(a.score)}</span></h4><div class="meter" style="margin:6px 0"><i style="width:${pct(a.score)};--k:${col(k)}"></i></div><div class="chips">${sts(id).length?sts(id).map(stChip).join(""):a.matched.map(m=>`<span class="chip" style="--k:${col(k)}">${esc(m)}</span>`).join("")+a.missing.map(m=>`<span class="chip miss">${esc(m)}</span>`).join("")}${a.extra.map(m=>`<span class="chip extra">+ ${esc(m)}</span>`).join("")}</div></div>`};
 $("report").innerHTML=`<div class="tabs" role="group" aria-label="Elegir candidato">${ord.map(i=>`<button type="button" data-sel="${i}" aria-pressed="${i===sel}">${esc(cands[i].name)}</button>`).join("")}</div>
 <h2 style="margin-top:14px">${esc(r.name)} <span class="tag" style="--k:var(--c0)">Ajuste técnico ${sc(sel)}</span></h2>
 <p class="muted" style="margin:4px 0 10px">Perfil técnico armado con lo que pide la búsqueda y lo que dice el CV. <b>Acreditada</b>: aparece en su experiencia o proyectos. <b>Declarada</b>: solo la menciona. <b>Parcial</b>: tiene una parte. <b>Falta</b>: no aparece.</p>
 <div class="pgrid">${blk("Habilidades técnicas y herramientas","tec",0)}${blk("Competencias","apt",2)}</div>
 ${c.entrevista?.tipo==="tec"?`<p style="margin:12px 0 0"><b>Entrevista técnica:</b> ${esc(fmtIv(c.entrevista))} · ${esc(c.entrevista.mod)}${c.entrevista.link?` · <a href="${esc(c.entrevista.link)}" target="_blank" rel="noopener">link</a>`:""}</p>`:""}
 ${testHTML(sel)}${etecHTML(sel)}`;
}
const MOUTH={n:""")

# enter(): rol
rep("""async function enter(email){
 user={email};$("whoami").textContent=email;""","""async function enter(email){
 user={email,role:roleOf(email)};applyRole();""")
rep(""" if(!ls.get("tm-tour"))setTimeout(()=>showTour(0),700);
 else if(!ls.get("tm-mailask:"+email))""",""" if(user.role!=="admin"){setTimeout(()=>{if($("cbub").hidden)say(user.role==="lider"?`Hola ${ROLES.lider.who}. Entraste como líder técnico: ves técnicos y competencias de cada candidato, adjuntás la entrevista técnica y la evaluás.`:`Hola ${ROLES.rrhh.who}. Entraste como RR. HH.: ves el CV completo, agendás entrevistas, contactás a los candidatos, decidís si siguen y guardás CV en la base.`,"happy")},1500)}
 else if(!ls.get("tm-tour"))setTimeout(()=>showTour(0),700);
 if(user.role==="lider"){}
 else if(!ls.get("tm-mailask:"+email))""")

# render(): vista del líder + evaluación técnica en el informe
rep(""" renderAI();renderJob();autosave();
}""",""" renderAI();renderJob();if(ROLE()==="lider")liderPaint(rs,order);autosave();
}""")
rep(""" ${testHTML(sel)}
 ${focus&&!aiOk()""",""" ${testHTML(sel)}
 ${etecHTML(sel)}
 ${focus&&!aiOk()""")

# logout: guarda antes de salir y limpia el rol
rep("""$("logout").onclick=()=>{hist=null;""","""$("logout").onclick=()=>{clearTimeout(saveT);try{if(hist&&user&&cands.length&&!queue.length)hist.put("actual",snapshot())}catch{}delete document.body.dataset.role;hist=null;""")

open(p,"w",encoding="utf-8").write(s);print("ok")
