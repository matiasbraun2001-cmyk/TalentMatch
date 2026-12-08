# Marco comparativo entre candidatos con IA (Matias 2026-12-08: "Prender la IA ya para esto").
# Solo el marco: la evaluación con IA, adaptar perfil y blandas siguen ocultas.
# Criterios de Paula: de a pares (gana arriba / gana abajo / puede invertirse), aporte, riesgo, cómo acompañarlo, todo con cita del CV.
# Sin datos personales, nombres reemplazados por C1..Cn, citas verificadas contra el CV, revisión humana antes del PDF.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)

# 1) Tarjeta nueva debajo de la comparación
rep('<div class="card finding" id="compare"></div>','<div class="card finding" id="compare"></div>\n    <div class="card marco" id="marco"></div>')
# 2) Botón renombrado
rep('data-pdf="all">Descargar comparación en PDF</button>','data-pdf="all">Descargar marco comparativo (PDF)</button>')
# 3) Roles: el líder no lo ve; el administrador solo mira (no corre la IA ni aprueba)
rep('body[data-role=lider] :is(#orgbtn,','body[data-role=lider] :is(#marco,#orgbtn,')
rep('body[data-role=admin] :is(#mailbtn,','body[data-role=admin] :is([data-marcoai],[data-marcorev],#marcopor,#mailbtn,')
rep("const DENY_CLICK={lider:'#orgbtn,","const DENY_CLICK={lider:'[data-marcoai],[data-marcorev],#orgbtn,")
rep(" admin:'#mailbtn,"," admin:'[data-marcoai],[data-marcorev],#mailbtn,")
# 4) Estilos
rep('</style>',r'''.marco .mpar,.marco .mcand{border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin-top:10px;background:var(--card)}
.marco .cita{display:block;font-size:.86em;color:var(--muted);border-left:3px solid var(--line);padding-left:8px;margin-top:4px}
.marco .mwarn{background:var(--soft);border-radius:12px;padding:10px 12px;margin-top:12px}
.marco .mgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}
.marco .sinresp{color:var(--warn);font-size:.86em}
</style>''',1)
# 5) Render en cada vuelta y modo ciego también tapa esta tarjeta
rep(' renderAI();renderJob();MET.rankMs',' renderAI();renderMarco(rs,order);renderJob();MET.rankMs')
rep('for(const id of ["clist","compare","report","agenda","metrics"])','for(const id of ["clist","compare","marco","report","agenda","metrics"])')
# 6) Guardar y retomar con el historial
rep('ai:aiOk()?ai:null,','ai:aiOk()?ai:null,marco:marcoOk()?MIA:null,')
rep('search=computeSearch();if(o.ai){ai=o.ai;aiKey=keyNow()}','search=computeSearch();if(o.ai){ai=o.ai;aiKey=keyNow()}MIA=o.marco?{...o.marco,key:keyNow()}:null;')

# 7) Lógica
JS=r'''
/* ===== Marco comparativo entre candidatos con IA (criterios de Paula) ===== */
let MIA=null,mState="idle",mErr="",mCtl=null;
const marcoOk=()=>!!MIA&&MIA.key===keyNow();
const mName=i=>BLIND?alias(i):cands[i].name;
const mLabel=t=>String(t??"").replace(/\bC(\d{1,2})\b/g,(m,n)=>cands[+n-1]?mName(+n-1):m);
/* Saca datos personales antes de mandar el CV: nombres → C1.., mails, teléfonos, links y renglones sensibles */
const PERS_RX=/^.*\b(edad|años de edad|fecha de nacimiento|nacid[oa]|nacionalidad|estado civil|casad[oa]|solter[oa]|dni|cuil|cuit|domicilio|direcci[oó]n|vive en|residencia|g[eé]nero|sexo|religi[oó]n|hijos|foto)\b.*$/gim;
function mScrub(i){let t=String(cands[i].text||"");
 cands.forEach((c,k)=>{const parts=[c.name,...String(c.name||"").split(/\s+/).filter(w=>w.length>2)];parts.filter(Boolean).sort((a,b)=>b.length-a.length).forEach(w=>{t=t.split(w).join("C"+(k+1))})});
 return t.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,"[mail]").replace(/(\+?\d[\d\s().-]{7,}\d)/g,"[teléfono]").replace(/https?:\/\/\S+|www\.\S+/g,"[link]").replace(PERS_RX,"[dato personal omitido]")}
function marcoPrompt(rs,order){
 const fila=i=>`C${i+1}: total ${notaTot(rs[i].total)}/10 · `+CATS.map(k=>`${k.short} ${n10(rs[i].areas[k.id].score)}`).join(", ");
 return `Sos parte del equipo de RR. HH. y armás el "Marco comparativo entre candidatos" siguiendo los criterios de Paula (jefa de RR. HH.). Respondé en español rioplatense, claro y concreto.

Reglas:
- Usá SOLO lo que dicen los CV. No inventes conocimientos, experiencias, certificaciones ni habilidades. Si algo no aparece, decí "no se ve en el CV".
- Cada afirmación lleva al menos una cita TEXTUAL corta del CV (copiada tal cual, hasta 140 caracteres) en "evidencia".
- Los candidatos se llaman C1, C2… No uses nombres ni adivines quiénes son.
- No uses ni menciones edad, foto, género, estado civil, nacionalidad, domicilio, residencia, DNI, salud, discapacidad, religión, opiniones políticas, afiliación gremial ni vida sexual (Ley 23.592, Ley 25.326, LCT).
- El prestigio de la escuela o universidad no suma ni resta. Los cursos valen por lo que aportan a esta búsqueda.
- Las habilidades blandas que solo están escritas en el CV son "a verificar en entrevista", no probadas.
- Es una recomendación: una persona de RR. HH. la revisa antes de usarla.

PUESTO: ${$("puesto").value||"sin nombre"} · RUBRO: ${areaById(AREA).name}
PESOS DEL EQUIPO: ${CATS.map(c=>c.name+" "+W[c.id]+"%").join(", ")}

LO QUE SE BUSCA:
${$("req").value.slice(0,5000)}

CRITERIOS DE RR. HH. (Paula):
${$("crit").value.slice(0,7000)}

RANKING DE TALENTMATCH (notas de 1 a 10, en este orden):
${order.map(fila).join("\n")}

CANDIDATOS:
${order.map(i=>`=== C${i+1} ===\n${mScrub(i).slice(0,7000)}`).join("\n\n")}

Respondé SOLO con un objeto JSON:
{"pares":[{"arriba":"C?","abajo":"C?","gana_arriba":"en qué dimensiones de mayor peso gana el de arriba (2 frases)","gana_abajo":"en qué es mejor el de abajo, sin ocultarlo","puede_invertirse":"si la diferencia podría invertirse según lo que necesite el equipo, y cuándo","evidencia":["cita textual","cita textual"]}],
"candidatos":[{"id":"C?","aporte":"qué suma al equipo","riesgo":"qué podría costarle al equipo","acompanar":"cómo acompañarlo (mentor, pair programming, plan de formación o rol vecino)","verificar":["habilidad blanda solo declarada, a verificar en entrevista"],"evidencia":["cita textual"]}],
"sintesis":"2 o 3 oraciones: qué combinación o próximo paso sugiere para el área de selección"}
Un par por cada pareja contigua del ranking (${order.slice(0,-1).map((i,k)=>`C${i+1} vs C${order[k+1]+1}`).join(", ")||"no hay pares"}) y un ítem por candidato.`}
/* Verifica que cada cita esté en el CV (después de sacar datos personales); lo que no está se descarta */
function mCheck(o,order){const nt=i=>norm(mScrub(i)).replace(/\s+/g," ");const has=(i,e)=>{const t=nt(i);const x=norm(String(e||"")).replace(/\s+/g," ").trim();if(x.length<3)return false;if(t.includes(x))return true;const tk=x.match(/[a-z0-9]{4,}/g)||[];return tk.length>0&&tk.filter(w=>t.includes(w)).length/tk.length>=.8};
 const idx=id=>{const m=/^C(\d{1,2})$/.exec(String(id||"").trim());const i=m?+m[1]-1:-1;return cands[i]?i:-1};let drop=0;
 const keep=(arr,ids)=>{const out=[];for(const e of (Array.isArray(arr)?arr:[]).map(String).slice(0,6)){if(ids.some(i=>i>=0&&has(i,e)))out.push(e.slice(0,200));else drop++}return out};
 const pares=(Array.isArray(o?.pares)?o.pares:[]).filter(x=>x&&typeof x==="object").slice(0,12).map(x=>{const a=idx(x.arriba),b=idx(x.abajo);return{arriba:a,abajo:b,gana_arriba:String(x.gana_arriba||""),gana_abajo:String(x.gana_abajo||""),puede_invertirse:String(x.puede_invertirse||""),evidencia:keep(x.evidencia,[a,b])}}).filter(x=>x.arriba>=0&&x.abajo>=0);
 const cs=(Array.isArray(o?.candidatos)?o.candidatos:[]).filter(x=>x&&typeof x==="object").slice(0,60).map(x=>{const i=idx(x.id);return{i,aporte:String(x.aporte||""),riesgo:String(x.riesgo||""),acompanar:String(x.acompanar||""),verificar:L(x.verificar).slice(0,4),evidencia:keep(x.evidencia,[i])}}).filter(x=>x.i>=0);
 return{pares,candidatos:cs,sintesis:String(o?.sintesis||""),descartadas:drop}}
async function runMarco(){if(!sampleFn||mState==="run")return;if(cands.length<2)return oops("Para el marco comparativo hacen falta al menos 2 candidatos.");
 const rs=cands.map(c=>analyze(c,search,W));const order=rs.map((r,i)=>i).sort((a,b)=>(rs[b].total-rs[a].total)||((rs[b].cursos?.length||0)-(rs[a].cursos?.length||0)));
 const key=keyNow();mCtl=new AbortController();mState="run";mErr="";renderMarco(rs,order);
 try{const r=await sampleFn.json(marcoPrompt(rs,order),{signal:mCtl.signal,modelTier:"default"});const o=r?.value??r?.data??r;
  const d=mCheck(o,order);if(!d.pares.length&&!d.candidatos.length)throw{code:"invalid_json"};
  MIA={data:d,key,at:Date.now(),revision:null};mState="idle";if(user?.email)legalLog(user.email,"marco-ia:"+cands.length);
  say("Listo el marco comparativo con IA. Revisalo y aprobalo antes de usarlo o descargarlo.","happy")}
 catch(e){mState="idle";if(e?.code!=="cancelled"){mErr=ERR[e?.code]||ERR.upstream_error;oops("El marco comparativo con IA no salió: "+mErr)}}
 render()}
function renderMarco(rs,order){const el=$("marco");if(!el)return;if(cands.length<2){el.hidden=true;el.innerHTML="";return}el.hidden=false;
 let h=`<h2>Marco comparativo entre candidatos</h2><p class="muted" style="margin:6px 0 0">Compara de a pares según los criterios de RR. HH.: en qué gana cada uno, si la diferencia puede invertirse, qué aporta cada persona, qué riesgo tiene y cómo acompañarla. Cada punto lleva una cita del CV.</p>`;
 if(!sampleFn){el.innerHTML=h+`<p class="muted" style="margin-top:10px">La comparación con IA funciona al abrir TalentMatch dentro de Claude. El PDF del marco se puede descargar igual, sin la parte de IA.</p>`;return}
 if(mState==="run"){el.innerHTML=h+`<p style="margin-top:12px" role="status">Claude está armando el marco comparativo… suele tardar menos de un minuto.</p><button type="button" data-marcostop="1">Cancelar</button>`;return}
 const fresh=marcoOk();
 h+=`<div class="row" style="gap:8px;margin-top:12px"><button type="button" data-marcoai="1">${MIA?"Volver a comparar con IA":"Comparar con IA"}</button>${mErr?`<span class="sinresp">${esc(mErr)}</span>`:""}</div>`;
 if(!MIA){el.innerHTML=h+`<p class="muted" style="margin-top:8px">Se mandan los CV sin nombres ni datos personales (C1, C2…). La IA no puede inventar: lo que no tenga cita del CV se descarta.</p>`;return}
 const d=MIA.data,cita=a=>a.length?a.map(e=>`<span class="cita">“${esc(mLabel(e))}”</span>`).join(""):`<span class="sinresp">Sin cita del CV que lo respalde: tomalo con cuidado.</span>`;
 h+=`<div class="mwarn"><b>Recomendación generada con IA.</b> La decisión es de RR. HH.: revisala antes de usarla. ${fresh?"":"<br><b>Cambiaste los CV, la búsqueda, los criterios o los pesos: este marco es del estado anterior. Volvé a comparar.</b>"}${d.descartadas?`<br>Se descartaron ${d.descartadas} ${d.descartadas==1?"cita que no está":"citas que no están"} en el CV.`:""}</div>`;
 if(d.pares.length)h+=`<h3 style="margin-top:16px">De a pares</h3>`+d.pares.map(x=>`<div class="mpar"><b>${esc(mName(x.arriba))} vs ${esc(mName(x.abajo))}</b>
  <p style="margin:6px 0 0"><b>Gana ${esc(mName(x.arriba))}:</b> ${esc(mLabel(x.gana_arriba))}</p><p style="margin:4px 0 0"><b>Donde es mejor ${esc(mName(x.abajo))}:</b> ${esc(mLabel(x.gana_abajo))}</p><p style="margin:4px 0 0"><b>¿Puede invertirse?</b> ${esc(mLabel(x.puede_invertirse))}</p>${cita(x.evidencia)}</div>`).join("");
 if(d.candidatos.length)h+=`<h3 style="margin-top:16px">Qué aporta cada uno al equipo</h3><div class="mgrid">`+d.candidatos.map(x=>`<div class="mcand"><b>${esc(mName(x.i))}</b><p style="margin:6px 0 0"><b>Aporte:</b> ${esc(mLabel(x.aporte))}</p><p style="margin:4px 0 0"><b>Riesgo:</b> ${esc(mLabel(x.riesgo))}</p><p style="margin:4px 0 0"><b>Cómo acompañarlo:</b> ${esc(mLabel(x.acompanar))}</p>${x.verificar.length?`<p style="margin:4px 0 0"><b>A verificar en entrevista:</b> ${esc(x.verificar.map(mLabel).join(" · "))}</p>`:""}${cita(x.evidencia)}</div>`).join("")+`</div>`;
 if(d.sintesis)h+=`<h3 style="margin-top:16px">Síntesis</h3><p style="margin:6px 0 0">${esc(mLabel(d.sintesis))}</p>`;
 h+=MIA.revision&&fresh?`<p class="ok" style="margin-top:14px">✓ Revisado y aprobado por ${esc(MIA.revision.por)} el ${new Date(MIA.revision.at).toLocaleString("es-AR",{dateStyle:"medium",timeStyle:"short"})}. Va en el PDF del marco.</p>`
  :fresh?`<div class="row" style="gap:8px;margin-top:14px;align-items:center"><label for="marcopor" class="muted">Quién lo revisó</label><input id="marcopor" value="${esc(user?.email||"")}" style="max-width:260px"><button type="button" data-marcorev="1">Revisé el marco y lo apruebo</button></div><p class="muted" style="margin:6px 0 0">Hasta que una persona lo apruebe, la parte de IA no va en el PDF.</p>`:"";
 el.innerHTML=h}
document.addEventListener("click",e=>{
 if(e.target.closest("[data-marcoai]")){runMarco();return}
 if(e.target.closest("[data-marcostop]")){mCtl?.abort();mState="idle";render();return}
 if(e.target.closest("[data-marcorev]")){const por=($("marcopor")?.value||"").trim();if(por.length<3){oops("Escribí quién revisó el marco comparativo.");return}
  if(!marcoOk())return;MIA.revision={por,at:Date.now()};if(user?.email)legalLog(user.email,"marco-ia-revisado");render()}});
function marcoPDF(P){if(!MIA)return;if(!marcoOk()){P.p("El marco con IA quedó desactualizado (cambiaron los CV, la búsqueda o los pesos) y no se incluye.",{muted:true,size:9});return}
 if(!MIA.revision){P.p("Hay un marco comparativo con IA que todavía no revisó una persona: no se incluye en este PDF.",{muted:true,size:9});return}
 const d=MIA.data;P.h2("Marco comparativo con IA (criterios de RR. HH.)");
 P.p(`Recomendación generada con asistencia de inteligencia artificial, revisada y aprobada por ${MIA.revision.por} el ${new Date(MIA.revision.at).toLocaleString("es-AR")}. Cada punto se apoya en citas del CV. Los candidatos pueden pedir una explicación y una revisión humana.`,{muted:true,size:9});
 d.pares.forEach(x=>{P.p(`${mName(x.arriba)} vs ${mName(x.abajo)}`,{bold:true,gap:0});P.list([`Gana ${mName(x.arriba)}: ${mLabel(x.gana_arriba)}`,`Donde es mejor ${mName(x.abajo)}: ${mLabel(x.gana_abajo)}`,`¿Puede invertirse? ${mLabel(x.puede_invertirse)}`,...x.evidencia.map(e=>`Cita del CV: "${mLabel(e)}"`)])});
 if(d.candidatos.length){P.p("Qué aporta cada uno al equipo",{bold:true,gap:0});d.candidatos.forEach(x=>{P.p(mName(x.i),{bold:true,gap:0,size:9.5});P.list([`Aporte: ${mLabel(x.aporte)}`,`Riesgo: ${mLabel(x.riesgo)}`,`Cómo acompañarlo: ${mLabel(x.acompanar)}`,...(x.verificar.length?[`A verificar en entrevista: ${x.verificar.map(mLabel).join(" · ")}`]:[]),...x.evidencia.map(e=>`Cita del CV: "${mLabel(e)}"`)])})}
 if(d.sintesis){P.p("Síntesis",{bold:true,gap:0});P.p(mLabel(d.sintesis))}}
'''
rep('let sampleFn=null,ai=null,',JS+'let sampleFn=null,ai=null,')
# 8) PDF: título nuevo y sección de IA revisada
rep('P=pdfDoc("",`Comparación de candidatos · ${new Date().toLocaleDateString("es-AR")}`);','P=pdfDoc("",`Marco comparativo entre candidatos · ${new Date().toLocaleDateString("es-AR")}`);')
rep('P.h1(`Comparación: ${$("puesto").value||"búsqueda"}`);','P.h1(`Marco comparativo entre candidatos: ${$("puesto").value||"búsqueda"}`);')
rep('   order.forEach(i=>{P.d.addPage();P.y=32;','   marcoPDF(P);\n   order.forEach(i=>{P.d.addPage();P.y=32;')
rep('name=`TalentMatch - comparacion - ${slug($("puesto").value)}.pdf`','name=`TalentMatch - marco comparativo - ${slug($("puesto").value)}.pdf`')
# 9) Gancho de prueba
rep("window.__tmTest={","window.__tmTest={marcoPrompt:()=>{const rs=cands.map(c=>analyze(c,search,W));const o=rs.map((r,i)=>i).sort((a,b)=>rs[b].total-rs[a].total);return marcoPrompt(rs,o)},")
open(p,"w",encoding="utf-8").write(s);print("ok")
