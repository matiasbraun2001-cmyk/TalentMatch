# Bloque 3 (Matias, 2026-12-07): pesos por tipo de puesto, blandas confirmadas en la entrevista,
# cursos por aporte a la búsqueda (no por institución) y -1 punto si el CV destaca el "prestigio".
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'template.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f'esperaba {n}, encontré {c}: {a[:90]}')
    s=s.replace(a,b)

# ---- Léxico: blandas nuevas, responsabilidad pasa a blandas, sin nombres de plataformas en cursos
rep('''["Enseñar y acompañar","ensenanza","mentor*","capacitacion de","talleres","acompanamiento de"]]},''',
'''["Enseñar y acompañar","ensenanza","mentor*","capacitacion de","talleres","acompanamiento de"],
  ["Responsabilidad","responsabilidad","responsable","compromiso","comprometid*"],["Sinceridad y pedir ayuda","sinceridad","sincer*","honestidad","honest*","transparencia","pedir ayuda","pido ayuda","pedi ayuda","consultar dudas","consulto dudas"],
  ["Apertura al diálogo","apertura al dialogo","abierto al dialogo","abierta al dialogo","escucha activa","saber escuchar","receptiv*","abierto a sugerencias","abierta a sugerencias","abierto a criticas","abierta a criticas"]]},''')
rep('''["Pensamiento analítico","analitic*","pensamiento logico","pensamiento critico"],["Responsabilidad","responsabilidad","responsable","compromiso","comprometid*"],''','''["Pensamiento analítico","analitic*","pensamiento logico","pensamiento critico"],''')
rep('''["Cursos","cursos","curso online","curso de","coursera","udemy","platzi","edx","coderhouse","freecodecamp"],["Bootcamp","bootcamp*"],["Certificaciones","certificac*","certified","certificate","oracle certified"],''','''["Cursos","cursos","curso online","curso de"],["Bootcamp","bootcamp*"],["Certificaciones","certificac*","certified","certificate"],''')

# ---- Plantillas de pesos por tipo de puesto
rep('''const DEFAULT_W={tec:35,soft:25,apt:20,edu:10,exp:10};''','''const DEFAULT_W={tec:35,soft:25,apt:20,edu:10,exp:10};
/* Pesos por tipo de puesto (bloque 3). Fuentes: WEF Future of Jobs 2025, LinkedIn Skills on the Rise 2026 y validación de Paula.
   "General" es el promedio de las nueve áreas y se usa cuando el puesto no encaja en ninguna. */
const AREAS=[
 {id:"gen",name:"General (promedio de todas las áreas)",w:{tec:25,soft:31,apt:23,edu:8,exp:13},kw:[]},
 {id:"sis",name:"Sistemas y tecnología",w:{tec:35,soft:25,apt:20,edu:10,exp:10},kw:["desarroll","programad","developer","software","sistemas","full stack","fullstack","frontend","backend","devops","datos","data ","qa ","tester","soporte it","soporte tecnico","infraestructura","ciberseguridad","informatic"]},
 {id:"rrhh",name:"Recursos humanos",w:{tec:15,soft:40,apt:25,edu:10,exp:10},kw:["recursos humanos","rr. hh","rrhh","rr.hh","seleccion de personal","reclutador","recruiter","talent","people","liquidacion de sueldos","relaciones laborales","capacitacion y desarrollo"]},
 {id:"ven",name:"Ventas y comercial",w:{tec:15,soft:45,apt:20,edu:5,exp:15},kw:["ventas","vendedor","vendedora","comercial","ejecutivo de cuentas","ejecutiva de cuentas","account","business development","preventa","asesor comercial","asesora comercial"]},
 {id:"ate",name:"Atención al cliente",w:{tec:10,soft:45,apt:25,edu:5,exp:15},kw:["atencion al cliente","call center","customer","mesa de ayuda","recepcionista","cajero","cajera","telemarketer"]},
 {id:"mkt",name:"Marketing y comunicación",w:{tec:30,soft:25,apt:25,edu:10,exp:10},kw:["marketing","comunicacion","community manager","contenido","disenador","disenadora","redes sociales","publicidad","seo","prensa"]},
 {id:"adm",name:"Administración y finanzas",w:{tec:40,soft:15,apt:25,edu:10,exp:10},kw:["administrativ","contab","contador","contadora","finanzas","financier","tesoreria","impuestos","auditor","facturacion","cuentas a pagar","cuentas a cobrar"]},
 {id:"ops",name:"Operaciones y logística",w:{tec:30,soft:20,apt:25,edu:5,exp:20},kw:["logistica","operaciones","deposito","supply","compras","produccion","almacen","chofer","mantenimiento","operario","operaria","planta"]},
 {id:"sal",name:"Salud",w:{tec:35,soft:30,apt:15,edu:15,exp:5},kw:["enfermer","medico","medica","salud","kinesiolog","farmac","odontolog","psicolog","instrumentador"]},
 {id:"ger",name:"Liderazgo y gerencia",w:{tec:15,soft:35,apt:25,edu:5,exp:20},kw:["gerente","director","directora","head of","jefe de","jefa de","coordinador","coordinadora","supervisor","supervisora","manager"]}];
function detectArea(text){const t=" "+norm(String(text||""))+" ";let best="gen",bs=0;for(const a of AREAS){if(!a.kw.length)continue;let n=0;for(const k of a.kw)if(t.includes(k))n++;if(a.id==="ger")n*=.6;if(n>bs){bs=n;best=a.id}}return best}
const areaById=id=>AREAS.find(a=>a.id===id)||AREAS[0];
/* Blandas que se confirman en la entrevista (bloque 3): sin prueba valen como máximo 2 de 5 (40 %). */
const SOFT_EVAL=[["emp","Empatía"],["resp","Responsabilidad"],["sin","Sinceridad y pedir ayuda"],["dia","Apertura al diálogo"]];
const SOFT_CAP=.4;
const PREST_RX=/(prestigios[oa]s?|de prestigio|de elite|elite|de primer nivel|reconocid[oa]s?)\\b[^.\\n]{0,60}\\b(universidad|escuela|colegio|instituto|facultad)|\\b(universidad|escuela|colegio|instituto|facultad)\\b[^.\\n]{0,60}\\b(prestigios[oa]s?|de prestigio|de elite|de primer nivel)/;''')

# ---- analyzeBase: tope de blandas sin entrevista, prestigio -1, cursos relevantes
rep('''  const s=tot?Math.min(1,got/tot+.05*extra.length):Math.min(1,(extra.length)/3);
  res.areas[c.id]={score:s,matched,missing,extra};''','''  let s=tot?Math.min(1,got/tot+.05*extra.length):Math.min(1,(extra.length)/3);
  if(c.id==="soft"){const ev=cv.softEval||{};const vals=SOFT_EVAL.map(([k])=>+ev[k]||0).filter(v=>v>0);
   if(vals.length){res.softCV=s;s=vals.reduce((a,b)=>a+b,0)/vals.length/5;res.softConf=vals.length}else{res.softCV=s;s=Math.min(s,SOFT_CAP);res.softConf=0}}
  res.areas[c.id]={score:s,matched,missing,extra};''')
rep(''' res.parts=CATS.map(c=>({id:c.id,v:W[c.id]/wsum*100*res.areas[c.id].score}));
 res.total=Math.round(res.parts.reduce((a,p)=>a+p.v,0));
 res.cursos=coursesOf(cv.text);''',''' res.parts=CATS.map(c=>({id:c.id,v:W[c.id]/wsum*100*res.areas[c.id].score}));
 res.prest=PREST_RX.test(txt);if(res.prest){const e=res.parts.find(x=>x.id==="edu");e.v=Math.max(0,e.v-1)}
 res.total=Math.round(res.parts.reduce((a,p)=>a+p.v,0));
 res.cursos=coursesOf(cv.text);
 const allT=Object.values(search.req).flat().flatMap(r=>r.ts);res.cursosRel=res.cursos.filter(l=>{const n=norm(l);return allT.some(t=>has(t,n))});''')
rep('''const k=JSON.stringify(W)+"|"+cv.name+"|"+cv.text.length+"|"+cv.text.slice(0,80);''','''const k=JSON.stringify(W)+"|"+cv.name+"|"+cv.text.length+"|"+cv.text.slice(0,80)+"|"+JSON.stringify(cv.softEval||{});''')
rep(''' const bonus=destaca?Math.min(BONUS_MAX,r.cursos.length):0;''',''' const rel=(r.cursosRel||[]).length,otros=r.cursos.length-rel;const bonus=destaca?Math.min(BONUS_MAX,Math.round(rel+otros*.25)):0;''')

# ---- Tipo de puesto en el panel de pesos
rep('''      <h3>Peso de cada área</h3>
      <div id="weights"></div>
      <button class="ghost" id="resetw" type="button">Volver a los pesos sugeridos</button>''','''      <h3>Peso de cada área</h3>
      <label for="areasel">Tipo de puesto</label><select id="areasel"></select>
      <p class="muted" id="areanote" style="margin:4px 0 10px;font-size:13.5px"></p>
      <div id="weights"></div>
      <button class="ghost" id="resetw" type="button">Volver a los pesos del tipo de puesto</button>''')
rep('''type="range" min="0" max="50" step="5" id="w-${c.id}"''','''type="range" min="0" max="50" step="1" id="w-${c.id}"''')
rep('''let focus=false,lastOrder=[],lastSel=null,picked=false,MAX=50,W={...DEFAULT_W},''','''let AREA="sis",areaManual=false;
let focus=false,lastOrder=[],lastSel=null,picked=false,MAX=50,W={...DEFAULT_W},''')
rep('''$("resetw").onclick=()=>{W={...DEFAULT_W};renderWeights();render()};''','''$("resetw").onclick=()=>{W={...areaById(AREA).w};renderWeights();render()};
$("areasel").innerHTML=AREAS.map(a=>`<option value="${a.id}">${a.name}</option>`).join("");
function areaNote(){const a=areaById(AREA);$("areasel").value=AREA;$("areanote").textContent=(areaManual?"Elegido a mano.":"Detectado según el puesto.")+` Pesos sugeridos: técnicos ${a.w.tec}, blandas ${a.w.soft}, competencias ${a.w.apt}, formación ${a.w.edu}, experiencia ${a.w.exp}.`}
function setArea(id,manual){AREA=areaById(id).id;if(manual!=null)areaManual=manual;W={...areaById(AREA).w};renderWeights();areaNote()}
function areaAuto(){if(areaManual)return;const id=detectArea([$("puesto").value,job?.puesto,job?.rubro].filter(Boolean).join(" "));if(id!==AREA){setArea(id,false);render()}else areaNote()}
$("areasel").addEventListener("change",()=>{setArea($("areasel").value,true);render();say(`Listo: pesos de ${areaById(AREA).name}. Podés ajustarlos con las barras.`,"happy")});
$("puesto").addEventListener("input",areaAuto);areaNote();''')
rep('''  job=r;$("puesto").value=String(r.puesto||$("puesto").value);''','''  job=r;$("puesto").value=String(r.puesto||$("puesto").value);areaManual=false;setTimeout(areaAuto,0);''')
# guardar/retomar
rep('''return{v:1,savedAt:Date.now(),puesto:$("puesto").value,''','''return{v:1,savedAt:Date.now(),area:AREA,areaManual,puesto:$("puesto").value,''')
rep('''W={...DEFAULT_W,...(o.W||{})};renderWeights();''','''AREA=areaById(o.area||detectArea(o.puesto||"")).id;areaManual=!!o.areaManual;W={...areaById(AREA).w,...(o.W||{})};renderWeights();areaNote();''')
rep('''estado:c.estado||"",entrevista:c.entrevista||null,vb:c.vb||null,''','''estado:c.estado||"",entrevista:c.entrevista||null,vb:c.vb||null,softEval:c.softEval||null,''')

# ---- Informe: blandas en la entrevista, prestigio, cursos que aportan
rep('''<div><span><span class="dot" style="--k:var(--miss)"></span>Le falta</span><span>${100-r.total}</span></div></div></div>''','''<div><span><span class="dot" style="--k:var(--miss)"></span>Le falta</span><span>${100-r.total}</span></div></div>${r.prest?`<p class="fair">−1 punto en Formación: el CV destaca el prestigio de la escuela o universidad. En TalentMatch vale lo que la persona sabe, con las mismas oportunidades para todos.</p>`:""}</div>''')
rep(''' <div>${glance(r,pc,lv,lc)}''',''' <div>${glance(r,pc,lv,lc)}${softBox(r)}''')
rep('''${r.cursos.length?`${r.cursos.length} detectados. ''','''${r.cursos.length?`${r.cursos.length} detectados, ${(r.cursosRel||[]).length} aportan a esta búsqueda. Valen por lo que aportan, no por quién los dictó. ''')
rep('''function glance(r,pc,lv,lc){''','''var softOpen=true;
function softBox(r){const c=cands[sel];if(!c)return"";const ev=c.softEval||{};const n=r.softConf||0;
 return `<details class="more softbox"${softOpen?" open":""}><summary>Blandas en la entrevista ${n?`<span class="tag" style="--k:var(--ok)">${n} de ${SOFT_EVAL.length} confirmadas</span>`:`<span class="tag" style="--k:var(--warn)">Sin confirmar: valen hasta 40 %</span>`}</summary>
 <p class="muted" style="margin:8px 0">Las habilidades blandas se demuestran en la entrevista con una prueba oral o escrita. Hasta que las evalúes, lo que dice el CV vale como máximo 2 de 5. <button type="button" class="linkbtn" data-kit="1">Ver el kit de pruebas</button></p>
 <div class="softgrid">${SOFT_EVAL.map(([k,l])=>`<label class="estado">${l} <select data-soft="${k}" aria-label="${l} de ${esc(c.name)}"><option value="">Sin evaluar</option>${[1,2,3,4,5].map(v=>`<option value="${v}"${+ev[k]===v?" selected":""}>${v} · ${["","Muy bajo","Bajo","Bueno","Muy bueno","Excelente"][v]}</option>`).join("")}</select></label>`).join("")}</div>
 <p class="fair">${n?`Blandas: ${Math.round(r.areas.soft.score*100)} % según la entrevista (el CV decía ${Math.round((r.softCV||0)*100)} %).`:`Según el CV: ${Math.round((r.softCV||0)*100)} %. Cuenta ${Math.round(r.areas.soft.score*100)} % hasta confirmarlo.`}</p></details>`}
function glance(r,pc,lv,lc){''')
# css
rep('''.fair{font-size:13px;color:var(--mute);margin-top:8px}''','''.fair{font-size:13px;color:var(--mute);margin-top:8px}
.softgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px 14px}.softgrid .estado{display:grid;gap:4px;align-items:start}.softgrid select{width:100%}.softbox{margin-top:12px}
#kitm h3{margin:16px 0 4px}#kitm li{margin:4px 0}#kitm .muted{font-size:13.5px}''')
# eventos
rep('''/* ===== p17: visto bueno del líder ===== */''','''/* ===== p18: blandas en la entrevista y kit ===== */
document.addEventListener("toggle",e=>{if(e.target.classList?.contains("softbox"))softOpen=e.target.open},true);
document.addEventListener("change",e=>{const t=e.target;if(t.dataset?.soft==null)return;const c=cands[sel];if(!c)return;c.softEval={...(c.softEval||{})};if(t.value)c.softEval[t.dataset.soft]=+t.value;else delete c.softEval[t.dataset.soft];if(!Object.keys(c.softEval).length)c.softEval=null;legalLog(user?.email||"","blandas-entrevista:"+c.name);render()});
document.addEventListener("click",e=>{if(e.target.closest("[data-kit]"))openModal("kitm")});
/* ===== p17: visto bueno del líder ===== */''')
# kit modal
rep('''<div class="modal" id="vbm" hidden>''','''<div class="modal" id="kitm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="kittitle" style="width:min(760px,100%)"><div class="mhead"><h2 id="kittitle">Kit de pruebas de habilidades blandas</h2><button class="xbtn" type="button" data-close="kitm">✕ Cerrar</button></div>
 <p class="muted">Usá la misma prueba con todos los candidatos de la búsqueda. Puntuá de 1 a 5 según lo que la persona demuestra, no lo que dice de sí misma. Los cuestionarios son orientativos (ítems del International Personality Item Pool, de uso libre) y nunca deciden solos.</p>
 <h3>Empatía</h3><ul><li><b>Prueba oral (rol):</b> “Un compañero te dice que está frustrado porque lo corrigieron delante de todos. Respondele como lo harías de verdad.” Escuchá si primero entiende y nombra lo que siente el otro antes de dar soluciones.</li><li><b>Cuestionario corto (de 1 a 5, de acuerdo a desacuerdo):</b> “Me doy cuenta cuando alguien está mal aunque no lo diga.” “Me tomo tiempo para escuchar a los demás.” “Me cuesta ponerme en el lugar del otro” (se invierte).</li></ul>
 <h3>Responsabilidad</h3><ul><li><b>Pregunta conductual:</b> “Contame una vez que te comprometiste con algo y no llegabas. ¿Qué hiciste y cuándo avisaste?” Escuchá si avisa a tiempo, se hace cargo y propone un plan.</li><li><b>Cuestionario corto:</b> “Termino lo que empiezo.” “Hago las tareas apenas puedo.” “Dejo las cosas para último momento” (se invierte).</li></ul>
 <h3>Sinceridad y pedir ayuda</h3><ul><li><b>Caso escrito:</b> “Te asignan una tarea que no sabés hacer y el plazo es mañana. ¿Qué hacés en la primera hora?” Valorá que reconozca lo que no sabe y pida ayuda temprano, en lugar de esconderlo.</li><li><b>Pregunta oral:</b> “Contame un error tuyo que haya tenido consecuencias. ¿Cómo lo comunicaste?”</li></ul>
 <h3>Apertura al diálogo</h3><ul><li><b>Prueba oral:</b> marcale una crítica concreta a su prueba técnica y pedile su opinión. Escuchá si pregunta, argumenta con respeto y acepta otra mirada, o se pone a la defensiva.</li><li><b>Caso escrito:</b> “Tu líder propone una solución que vos creés peor que la tuya. ¿Cómo lo planteás?”</li></ul>
 <h3>Escala</h3><ul><li>1 Muy bajo · 2 Bajo · 3 Bueno · 4 Muy bueno · 5 Excelente.</li><li>Anotá un ejemplo concreto de lo que dijo o hizo: queda como evidencia de la evaluación.</li></ul>
 <p class="muted">Ninguna prueba puede usar ni preguntar edad, género, religión, estado civil, nacionalidad, salud ni otros datos que no tienen que ver con el trabajo.</p>
</div></div>
<div class="modal" id="vbm" hidden>''')
# IA: criterios
rep('''- No uses ni menciones edad,''','''- No le des valor al prestigio de la escuela o universidad: importa lo que la persona sabe. Los cursos valen por lo que aportan a esta búsqueda, no por quién los dictó (AWS, una universidad o un centro de formación valen igual si enseñan lo mismo).
- Las habilidades blandas que solo están escritas en el CV son a confirmar en la entrevista: no las des por probadas.
- No uses ni menciones edad,''')
open(p,'w',encoding='utf-8').write(s)
print('ok')
