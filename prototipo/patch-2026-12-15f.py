# 15/12 (f): las etiquetas se pueden editar (agregar, cambiar y sacar etiquetas y grupos) por quien maneja el sistema (pedido de Matias).
import sys,json
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
TAGS=[("Modalidad",["Remoto","Híbrido","Presencial","Remoto con reuniones esporádicas"]),
("Ubicación",["Zona geográfica o localidad","Cercanía (5, 10 o 25 km)","Disponibilidad para viajar","Disponibilidad para mudarse","Trabajo en campo o rutero"]),
("Jornada y tipo de contrato",["Full-time","Part-time","Por horas o por proyecto","Horario fijo","Horario flexible","Turnos rotativos","Fines de semana y feriados","Nocturno","Efectivo","Temporal o eventual","Pasantía","Freelance o monotributo"]),
("Disponibilidad",["Disponibilidad inmediata","Contratación urgente","Con preaviso (15 o 30 días)","En búsqueda activa"]),
("Idiomas",["Inglés","Portugués","Italiano","Francés","Alemán","Chino mandarín","Básico (A1-A2)","Intermedio (B1-B2)","Avanzado (C1)","Bilingüe o nativo (C2)","Inglés técnico","Certificación internacional"]),
("Nivel de experiencia",["Sin experiencia o primer empleo","Trainee o pasante","Junior (0 a 2 años)","Semi senior (2 a 5 años)","Senior (más de 5 años)","Team leader","Supervisor o coordinador","Jefe o gerente","Director"])]
old="".join(f'<div class="cfgtg"><h4>{g}</h4><div class="cfgchips">'+"".join(f'<span class="chip" style="--k:var(--c0)">{t}</span>' for t in ts)+'</div></div>' for g,ts in TAGS)
INTRO_OLD='<p class="muted" style="margin:0 0 6px">Estos son los 6 grupos de etiquetas que elegiste. Cómo se cargan y cómo se usan para filtrar lo definimos juntos.</p>'
CSS='''
/* 15/12 (f): etiquetas editables */
.etq{display:grid;gap:12px}.etq .row{gap:6px;flex-wrap:wrap;align-items:center}.etq input{min-height:36px;padding:0 10px;border-radius:10px;font-size:14px}
.etq .etn{flex:1;min-width:10em;font-weight:700}.etq button{min-height:36px;padding:0 12px;font-size:13.5px;border-radius:99px}
.chip.ed{display:inline-flex;align-items:center;gap:2px;padding:2px 4px 2px 8px}.chip.ed input{min-height:28px;border:0;background:transparent;padding:0 2px;font-size:13px;color:var(--ink)}.chip.ed button{min-height:26px;width:26px;padding:0;background:none;border:0;font-size:14px}
.etq .grp{display:grid;gap:8px;padding:12px;border-radius:14px;background:var(--bg)}
'''
JS=r'''
/* ===== 15/12 (f): etiquetas editables ===== */
const ETQ0=__ETQ0__;
const etqCan=()=>["admin","full"].includes(ROLE());
let ETQ=(()=>{const s=ls.get("tm-etiquetas");return Array.isArray(s)&&s.length?s:JSON.parse(JSON.stringify(ETQ0))})(),etqEdit=false,etqArm=null;
const etqSave=()=>ls.set("tm-etiquetas",ETQ);
function etqRender(keepFocus){const h=$("cfgetq");if(!h)return;const can=etqCan(),on=can&&etqEdit;
 $("etqintro").textContent=can?(on?"Estás editando: cambiá el nombre tocándolo, sacá con la ✕ o agregá nuevas. Se guarda solo.":"Estos son los grupos de etiquetas. Como sos quien maneja el sistema, podés agregar, cambiar o sacar etiquetas y grupos."):"Estos son los grupos de etiquetas. Solo la persona que maneja el sistema las puede editar.";
 h.innerHTML=(can?`<div class="row"><button type="button" class="${on?"cta":""}" data-etmode="1">${on?"Listo":"Editar etiquetas"}</button></div>`:"")+
  ETQ.map((g,i)=>on?`<div class="grp"><div class="row"><input class="etn" data-eg="${i}" value="${esc(g.name)}" aria-label="Nombre del grupo"><button type="button" class="ghost" data-egdel="${i}">${etqArm==="g"+i?"¿Seguro? Tocá de nuevo":"Quitar grupo"}</button></div><div class="cfgchips">${g.tags.map((t,k)=>`<span class="chip ed" style="--k:var(--c0)"><input data-et="${i}|${k}" value="${esc(t)}" style="width:${Math.max(6,t.length+2)}ch" aria-label="Etiqueta"><button type="button" data-etdel="${i}|${k}" aria-label="Sacar la etiqueta ${esc(t)}">✕</button></span>`).join("")}</div><div class="row"><input data-etnew="${i}" placeholder="Nueva etiqueta en este grupo" style="flex:1;min-width:10em"><button type="button" data-etadd="${i}">Agregar</button></div></div>`
   :`<div class="cfgtg"><h4>${esc(g.name)}</h4><div class="cfgchips">${g.tags.length?g.tags.map(t=>`<span class="chip" style="--k:var(--c0)">${esc(t)}</span>`).join(""):'<span class="muted">Sin etiquetas</span>'}</div></div>`).join("")+
  (on?`<div class="row"><input id="etgnew" placeholder="Nombre de un grupo nuevo" style="flex:1;min-width:10em"><button type="button" id="etgadd">Agregar grupo</button><button type="button" class="ghost" data-etreset="1">${etqArm==="reset"?"¿Seguro? Tocá de nuevo":"Volver a las originales"}</button></div>`:"");
 if(keepFocus){const el=h.querySelector(keepFocus);el&&el.focus()}}
const etqClean=v=>String(v||"").trim().slice(0,40);
function etqAdd(i){const inp=document.querySelector(`[data-etnew="${i}"]`),v=etqClean(inp?.value);if(!v)return;if(ETQ[i].tags.some(t=>t.toLowerCase()===v.toLowerCase())){inp.value="";return}ETQ[i].tags.push(v);etqSave();etqRender(`[data-etnew="${i}"]`)}
$("cfgetq").addEventListener("click",e=>{if(!etqCan())return;const b=e.target.closest("button");if(!b)return;const d=b.dataset;
 if(d.etmode){etqEdit=!etqEdit;etqArm=null;etqRender();return}
 if(d.etadd!=null){etqAdd(+d.etadd);return}
 if(d.etdel){const [i,k]=d.etdel.split("|").map(Number);ETQ[i].tags.splice(k,1);etqSave();etqRender();return}
 if(d.egdel!=null){if(etqArm==="g"+d.egdel){ETQ.splice(+d.egdel,1);etqArm=null;etqSave()}else etqArm="g"+d.egdel;etqRender();return}
 if(b.id==="etgadd"){const v=etqClean($("etgnew").value);if(!v)return;if(!ETQ.some(g=>g.name.toLowerCase()===v.toLowerCase())){ETQ.push({name:v,tags:[]});etqSave()}etqRender(`[data-etnew="${ETQ.length-1}"]`);return}
 if(d.etreset){if(etqArm==="reset"){ETQ=JSON.parse(JSON.stringify(ETQ0));etqArm=null;ls.set("tm-etiquetas",null)}else etqArm="reset";etqRender();return}});
$("cfgetq").addEventListener("change",e=>{if(!etqCan())return;const t=e.target;
 if(t.dataset.eg!=null){const v=etqClean(t.value);if(v){ETQ[+t.dataset.eg].name=v;etqSave()}else t.value=ETQ[+t.dataset.eg].name;return}
 if(t.dataset.et){const [i,k]=t.dataset.et.split("|").map(Number),v=etqClean(t.value);if(!v){ETQ[i].tags.splice(k,1);etqSave();etqRender();return}ETQ[i].tags[k]=v;etqSave()}});
$("cfgetq").addEventListener("keydown",e=>{if(e.key!=="Enter")return;const t=e.target;if(t.dataset?.etnew!=null){e.preventDefault();etqAdd(+t.dataset.etnew)}else if(t.id==="etgnew"){e.preventDefault();$("etgadd").click()}else if(t.matches?.("[data-et],[data-eg]")){e.preventDefault();t.blur()}});
'''.replace("__ETQ0__",json.dumps([{"name":g,"tags":ts} for g,ts in TAGS],ensure_ascii=False))
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,INTRO_OLD,'<p class="muted" id="etqintro" style="margin:0 0 6px"></p>')
    s=rep(s,old,'<div class="etq" id="cfgetq"></div>')
    s=rep(s,'function cfgTab(k){','function cfgTab(k){if(k==="etiq"){etqEdit=false;etqArm=null;setTimeout(etqRender,0)}')
    s=rep(s,'$("cfgbtn").onclick=()=>{cfgSync();cfgTab("pref");openModal("cfgm")};','$("cfgbtn").onclick=()=>{cfgSync();cfgTab("pref");openModal("cfgm")};'+JS)
    assert '</style>' in s; s=s.replace('</style>',CSS+'</style>',1)
    open(f,"w",encoding="utf-8").write(s)
