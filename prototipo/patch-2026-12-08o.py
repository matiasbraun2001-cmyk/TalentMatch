# Motor de competencias dinámicas (pedido de Matias, 2026-12-08): las competencias salen del aviso
# (PDF, texto o link) y de su rubro; nada de listas fijas de sistemas para todos los puestos.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'template.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f'esperaba {n}, encontré {c}: {a[:90]}')
    s=s.replace(a,b)

# ---------- 1. Léxicos por rubro (de los documentos de Matias: Compendio, Radiografía 2021-2027) ----------
rep('''for(const c of CATS)for(const t of c.terms)t.rx=t.slice(1).map(rx);''','''/* Las tecnologías de sistemas solo valen como "extra" en búsquedas de sistemas. */
for(const t of CATS[0].terms)t.r=["sis"];
for(const t of CATS[3].terms)if(t[0]==="Carrera en sistemas")t.r=["sis"];
/* Herramientas y conocimientos propios de cada rubro (Compendio de herramientas por área y Radiografía del mercado laboral 2021-2027). */
const RUBRO_TERMS={
 sis:[["Spring Boot","spring boot"],["Microservicios","microservicio*"],["Kubernetes","kubernetes","k8s"],["CI/CD","ci/cd","github actions","gitlab ci","jenkins"],["GraphQL","graphql"],["Arquitectura de software","arquitectura de software","clean architecture","arquitectura hexagonal","ddd"],["Machine learning","machine learning","aprendizaje automatico","scikit-learn","pytorch","tensorflow"],["Pandas","pandas","numpy"],["LLM / IA generativa","llm","rag","langchain","ia generativa"]],
 adm:[["Excel avanzado","excel","tablas dinamicas","power query","power pivot","macros","vba"],["SAP","sap","s/4hana"],["Tango","tango gestion","tango"],["ERP","erp","bejerman","calipso","odoo","xubio","colppy","netsuite","dynamics"],["Facturación","facturacion","factura electronica","facturas"],["Conciliaciones bancarias","conciliaciones bancarias","conciliacion bancaria","conciliaciones"],["Cuentas corrientes","cuentas corrientes","cuenta corriente"],["Cuentas a pagar y cobrar","cuentas a pagar","cuentas a cobrar","cobranzas","pagos a proveedores"],["Gestión de proveedores","proveedores"],["Gestión documental","gestion documental","archivo","documentacion"],["Impuestos","impuestos","iva","ingresos brutos","ganancias","retenciones","percepciones","afip","arca"],["Contabilidad","contabilidad","asientos contables","balances","libro diario"],["Power BI","power bi","tableau","looker"],["Presupuestos","presupuesto*","control presupuestario"],["Tesorería","tesoreria","home banking"]],
 rrhh:[["Reclutamiento y selección","reclutamiento","seleccion de personal","busquedas laborales","entrevistas por competencias","hunting"],["ATS","ats","linkedin recruiter","greenhouse","teamtailor","hiring room","workday"],["HRIS","hris","successfactors","bamboohr","factorial","humand","meta4"],["Liquidación de sueldos","liquidacion de sueldos","liquidacion de haberes","payroll","tango sueldos","f.931","cargas sociales"],["Convenios colectivos","convenio colectivo","convenios colectivos","cct"],["Legislación laboral","legislacion laboral","ley de contrato de trabajo","lct","relaciones laborales"],["Evaluación de desempeño","evaluacion de desempeno","evaluaciones 360","desempeno"],["Capacitación","capacitacion","plan de capacitacion","lms","moodle"],["Clima laboral","clima laboral","encuestas de clima"],["People analytics","people analytics","rotacion","ausentismo"],["Onboarding","onboarding","induccion"],["Evaluaciones psicotécnicas","psicotecnico*","pda","hogan"]],
 sal:[["Evaluación clínica","evaluacion clinica","examen fisico","semiologia"],["Historia clínica","historia clinica","historias clinicas","hce","historia clinica electronica"],["Anamnesis","anamnesis"],["Diagnóstico diferencial","diagnostico diferencial","diagnostico*"],["Protocolos médicos","protocolos medicos","protocolos clinicos","guias clinicas","protocolo*"],["Atención y seguimiento de pacientes","atencion de pacientes","seguimiento de pacientes","pacientes"],["Triage y urgencias","triage","guardia","urgencias","emergencias"],["Toma de decisiones clínicas","decisiones clinicas","toma de decisiones clinicas"],["Medicina basada en evidencia","medicina basada en la evidencia","medicina basada en evidencia","uptodate","pubmed"],["Receta electrónica","receta electronica"],["Farmacovigilancia","farmacovigilancia","farmacologia"],["Electrocardiograma","electrocardiogram*","ecg"],["Ecografía","ecografia","ecografo","point-of-care"],["Bioética","bioetica","secreto profesional"],["Bioseguridad","bioseguridad"],["Psicodiagnóstico","psicodiagnostico","dsm-5","cie-11","entrevista clinica"]],
 ate:[["CRM","crm","salesforce","hubspot","zoho"],["Ticketing","zendesk","freshdesk","jira service","servicenow","tickets"],["Omnicanalidad","omnicanal*","whatsapp business","chat","telefonia ip","call center"],["SLA","sla","acuerdos de nivel de servicio"],["Gestión de reclamos","reclamos","quejas","posventa"],["Punto de venta","pos","caja","punto de venta"],["Métricas de servicio","csat","nps","tmo"]],
 ven:[["CRM","crm","salesforce","hubspot"],["Prospección","prospeccion","prospectar","generacion de leads"],["Cierre de ventas","cierre de ventas","cerrar ventas"],["Cartera de clientes","cartera de clientes","cuentas clave","key account"],["Objetivos comerciales","objetivos comerciales","metas de venta","cuota"],["Venta consultiva","venta consultiva","ventas b2b","b2b","b2c"]],
 mkt:[["Meta Ads","meta ads","facebook ads","instagram ads"],["Google Ads","google ads","sem"],["Google Analytics","google analytics","ga4","analitica web"],["SEO","seo","semrush","ahrefs"],["Email marketing","email marketing","mailchimp","brevo"],["Diseño gráfico","figma","canva","photoshop","illustrator"],["Redes sociales","redes sociales","community","contenido"]],
 ops:[["WMS","wms","sap ewm","manhattan"],["Picking y packing","picking","packing","preparacion de pedidos"],["Control de stock","stock","inventario*"],["Autoelevador","autoelevador*","clark","zorra hidraulica"],["Recepción de mercadería","remitos","recepcion de mercaderia"],["Seguridad e higiene","seguridad e higiene","normas de seguridad","epp"],["Licencia de conducir profesional","licencia profesional","licencia de conducir","carnet profesional"],["Ruteo y GPS","ruteo","gps","simpliroute"]],
 gas:[["Manipulación de alimentos","manipulacion de alimentos","carnet de manipulador","manipulador de alimentos"],["HACCP y BPM","haccp","bpm","buenas practicas de manufactura"],["Cadena de frío","cadena de frio"],["Rotación FIFO/FEFO","fifo","fefo"],["Recetas y gramajes","recetas","gramajes","escandallos"],["Comandas","comandas","comandera*","maxirest","fudo"],["Caja y cobros","caja","arqueo","mercado pago point","cobros"],["Food cost","food cost","mermas","costo de mercaderia"]],
 limp:[["Protocolos de desinfección","desinfeccion","protocolos de limpieza","limpieza hospitalaria","limpieza industrial"],["Dilución de químicos","dilucion","productos quimicos","sanitizantes","msds"],["Maquinaria de limpieza","lustradora*","fregadora*","hidrolavadora*","aspiradora*"],["Código de colores","codigo de colores"],["Mantenimiento preventivo","mantenimiento preventivo","mantenimiento basico"]],
 doc:[["Planificación didáctica","planificacion curricular","planificacion didactica","secuencias didacticas","planificaciones"],["Evaluación formativa","evaluacion formativa","rubricas"],["Plataformas educativas","moodle","google classroom","canvas lms"],["Herramientas interactivas","genially","kahoot","mentimeter","miro"]],
 quim:[["HPLC","hplc","uhplc","cromatografia"],["GC-MS","gc-ms","espectrometria de masas"],["Espectroscopía","ftir","uv-vis","icp-oes","espectroscopia"],["LIMS","lims","labware"],["ISO 17025","iso 17025","iso/iec 17025"],["GMP y GLP","gmp","glp","buenas practicas de laboratorio"],["Validación de métodos","validacion de metodos"],["Simulación de procesos","aspen plus","aspen hysys","chemcad","comsol"]],
 est:[["Bioseguridad y esterilización","esterilizacion","autoclave","bioseguridad"],["Colorimetría","colorimetria","tinturas","decoloracion"],["Manicuría","manicuria","esculpido","kapping","polygel"],["Masajes","masaje*","drenaje linfatico"],["Agenda de turnos","agendapro","booksy","fresha","turnos"]],
 ger:[["Planificación estratégica","planificacion estrategica","plan estrategico"],["Estados financieros","p&l","estados financieros","eerr"],["KPIs y OKRs","kpi*","okr*","indicadores de gestion"],["Gestión de riesgos","gestion de riesgos","riesgos"],["Gestión del cambio","gestion del cambio","transformacion"]]};
const RUBRO_EDU={sal:[["Título de médico","medico","medica","medicina","titulo de medico"],["Matrícula profesional","matricula","matricula nacional","matricula provincial"],["Residencia o especialidad","residencia completa","especialista en","especialidad"]],
 adm:[["Título contable o administrativo","contador publico","contadora publica","licenciatura en administracion","ciencias economicas","tecnicatura en administracion"]],
 rrhh:[["Título en RR. HH.","licenciatura en recursos humanos","relaciones laborales","psicologia laboral","recursos humanos"]],
 gas:[["Formación gastronómica","gastronomia","cocinero profesional","chef"]],doc:[["Título docente","profesorado","titulo docente","docente"]],quim:[["Título en química","licenciatura en quimica","ingenieria quimica","quimico","quimica"]]};
for(const [r,arr] of Object.entries(RUBRO_TERMS))for(const t of arr){t.r=[r];CATS[0].terms.push(t)}
for(const [r,arr] of Object.entries(RUBRO_EDU))for(const t of arr){t.r=[r];CATS[3].terms.push(t)}
/* Blandas y aptitudes que pide el mercado por rubro (Radiografía 2021-2027). */
CATS[1].terms.push(["Orientación al servicio","orientacion al servicio","vocacion de servicio","amabilidad","atencion al cliente","atencion al publico"],["Paciencia","paciencia"],["Confidencialidad y ética","confidencialidad","discrecion","etica profesional","integridad"],["Negociación","negociacion","negociar"]);
CATS[2].terms.push(["Atención al detalle","atencion al detalle","detallista","meticulos*","prolijidad","prolij*"],["Puntualidad","puntualidad","puntual"],["Autonomía","autonomia","autogestion"],["Pensamiento sistémico","pensamiento sistemico","vision sistemica"]);
for(const c of CATS)for(const t of c.terms)t.rx=t.slice(1).map(rx);''')

# ---------- 2. Lector estructurado del aviso (sin IA) ----------
rep('''function analyzeBase(cv,search,W){''','''/* ---- Lectura del aviso por secciones: excluyentes, deseables, conocimientos, responsabilidades ---- */
const OFF_STOP=new Set("de del la las los el en y o u con para por un una uno al a se que su sus como manejo conocimiento conocimientos dominio experiencia experiencias anos ano minimo minima excluyente excluyentes deseable deseables valorable requisito requisitos nivel avanzado avanzada intermedio intermedia basico basica buen buena buenos buenas manejar saber capacidad habilidad habilidades tener contar poseer indispensable preferentemente similar similares afines afin tareas puesto etc otros otras areas area excelente solidos solida solido comprobable comprobada demostrable lo las tu sus mas muy bien".split(" "));
const OFF_H=[[/excluyente|indispensable|imprescindible|obligatori/,"ex"],[/deseable|se valora|valoramos|valorable|plus|sumara|suma /,"des"],[/^(responsabilidades|tareas|funciones|principales tareas|que vas a hacer|tu dia a dia|mision del puesto|rol)\\b/,"resp"],[/^(requisitos|requerimientos|requisito|lo que buscamos|que buscamos|buscamos|perfil buscado|perfil requerido|perfil|competencias|habilidades|aptitudes)\\b/,"req"],[/^(conocimientos|conocimientos tecnicos|herramientas|tecnologias|stack|sistemas)\\b/,"con"],[/^(formacion|estudios|educacion|titulo)\\b/,"edu"],[/^(experiencia)\\b/,"req"],[/^(ofrecemos|beneficios|condiciones|que ofrecemos|modalidad|lugar de trabajo|horario|sobre nosotros|quienes somos|la empresa|acerca de|postulate|como postularte)\\b/,"skip"]];
function offTokens(t){return [...new Set((norm(t).match(/[a-z0-9#+.]+/g)||[]).map(w=>w.replace(/[.]+$/,"")).filter(w=>w.length>=3&&!OFF_STOP.has(w)&&!/^\\d+$/.test(w)))].slice(0,6)}
function tokRx(w){const st=w.length>5?w.slice(0,w.length-2):w;return new RegExp("(?:^|[^a-z0-9])"+st.replace(/[.*+?^${}()|[\\]\\\\\\/]/g,"\\\\$&")+"[a-z0-9]*","m")}
const EDU_RX=/\\b(titulo|licenciad|licenciatura|carrera|universitari|terciari|tecnicatura|graduad|estudiante|matricula|posgrado|maestria|doctorado|secundario completo|profesorado|residencia)/;
function parseOffer(text){
 const out={puesto:"",items:[],resp:[]};let sec="";const lines=String(text||"").split(/\\n/);
 for(const raw of lines){const l=raw.replace(/^[\\s•·\\-*–—>\\d.)]+/,"").trim();if(!l)continue;const n=norm(l);
  const pm=n.match(/^(puesto|cargo|posicion|vacante|busqueda)\\s*:\\s*(.+)$/);if(pm&&!out.puesto){out.puesto=l.slice(l.indexOf(":")+1).trim().slice(0,80);continue}
  const caps=l.length<70&&/[A-ZÁÉÍÓÚÑ]{3}/.test(l)&&l===l.toUpperCase();
  let isH=(l.length<60&&(/:$/.test(l)||caps||!/[.,;]/.test(l)))&&OFF_H.find(([r])=>r.test(n.replace(/^\\W+/,"")));
  if(!isH&&caps)isH=[null,"skip"];
  if(isH){sec=isH[1];const rest=l.includes(":")?l.slice(l.indexOf(":")+1).trim():"";if(!rest)continue;
   for(const part of rest.split(/,|;| y (?=[a-záéíóúñ])/))if(part.trim().length>1)out.items.push({text:part.trim(),sec});continue}
  if(!sec||sec==="skip")continue;if(sec==="resp"){out.resp.push(l);continue}
  const parts=l.split(/,|;| y (?=[a-záéíóúñ])/).map(x=>x.trim()).filter(Boolean);
  if(parts.length>1&&parts.every(x=>x.split(/\\s+/).length<=4)&&(sec==="con"||/^(conocimientos?|manejo|dominio)\\b/.test(n))){for(const x of parts)out.items.push({text:x.replace(/^(conocimientos? (de|en)|manejo de|dominio de)\\s+/i,""),sec,line:n})}
  else out.items.push({text:l,sec,line:n})}
 if(!out.puesto){const f=lines.map(x=>x.trim()).find(x=>x.length>3&&x.length<70&&!/:$/.test(x));if(f&&!OFF_H.some(([r])=>r.test(norm(f))))out.puesto=f}
 return out}
function offerReqs(text,s){const o=parseOffer(text);const known=CATS.flatMap(c=>c.terms);
 for(const it of o.items){const n=norm(it.text);if(n.length<3||n.length>160)continue;
  const ln=it.line||n;const ex=/excluyente|indispensable|imprescindible|obligatori/.test(ln)?true:/deseable|se valora|valorable|plus/.test(ln)?false:it.sec==="des"?false:true;
  if(known.some(t=>has(t,n))){continue}
  const toks=offTokens(it.text);if(!toks.length)continue;
  const lab=it.text.replace(/\\(?(excluyente|deseable|indispensable|valorable)\\)?/ig,"").replace(/\\s+/g," ").trim().replace(/[.:;]+$/,"");if(!lab)continue;
  const cat=EDU_RX.test(n)||it.sec==="edu"?"edu":CATS[1].terms.some(t=>has(t,n))||/\\b(capacidad de|habilidad para|actitud|vocacion|predisposicion|trato|orientacion a|atencion al (cliente|publico))/.test(n)?"soft":CATS[2].terms.some(t=>has(t,n))?"apt":"tec";
  const label=(lab[0].toUpperCase()+lab.slice(1)).slice(0,60);if(s.req[cat].some(r=>norm(r.label)===norm(label)))continue;
  const t=[label];t.rx=[];s.req[cat].push({label,w:ex?1:.5,ts:[t],toks:toks.map(tokRx),ex,custom:1,kind:it.sec==="con"?"herr":""})}
 s.resp=o.resp;s.offerPuesto=o.puesto;return s}
/* Dónde aparece cada requisito en el CV: con experiencia o proyecto (acreditada), solo mencionada (declarada) o en parte (parcial). */
function evidenceText(text){const n=norm(text);const lines=n.split(/\\n/);let on=false,out=[];
 const H=/^\\s*(educacion|formacion|estudios|cursos|certificaciones|habilidades|conocimientos|idiomas|aptitudes|sobre mi|perfil|referencias|datos personales|contacto)\\b/;
 for(const l of lines){if(/^\\s*(experiencia|proyectos|logros|trayectoria|antecedentes laborales)\\b/.test(l)&&l.trim().length<45){on=true;continue}if(on&&H.test(l)&&l.trim().length<45)on=false;if(on)out.push(l)}
 return out.join("\\n")}
function reqState(r,txt,ev){
 if(r.custom){const tot=r.toks.length;const hit=r.toks.filter(x=>x.test(txt)).length;const hitE=r.toks.filter(x=>x.test(ev)).length;
  const full=tot<=2?hit===tot:hit/tot>=.6;if(full)return (tot<=2?hitE===tot:hitE/tot>=.6)?"acreditada":"declarada";return hit>=1&&tot>=2?"parcial":null}
 if(!r.ts.some(t=>has(t,txt)))return null;return r.ts.some(t=>has(t,ev))?"acreditada":"declarada"}
const ST_V={acreditada:1,declarada:.85,parcial:.5};
function analyzeBase(cv,search,W){''')
# ---------- 3. Puntaje: estados por requisito y extras solo del rubro ----------
rep('''  const req=search.req[c.id];const matched=[],missing=[];let got=0,tot=0;
  for(const r of req){tot+=r.w;if(r.ts.some(t=>has(t,txt))){got+=r.w;matched.push(r.label)}else missing.push(r.label)}
  const extra=c.terms.filter(t=>!req.some(r=>r.ts.includes(t))&&has(t,txt)).map(t=>t[0]);''','''  const req=search.req[c.id];const matched=[],missing=[],states=[];let got=0,tot=0;const ev=evT||(evT=evidenceText(cv.text));
  for(const r of req){tot+=r.w;const st=reqState(r,txt,ev);
   if(st){got+=r.w*ST_V[st];matched.push(r.label)}else missing.push(r.label);
   states.push({label:r.label,st:st?(c.id==="soft"&&st!=="parcial"?"a validar":st):"falta",ex:r.w>=1,kind:r.kind||"",cat:c.id})}
  const area=search.area||"gen";
  const extra=(c.id==="tec"||c.id==="edu"?c.terms.filter(t=>t.r?t.r.includes(area):c.id==="edu"):(req.length?[]:c.terms)).filter(t=>!req.some(r=>r.ts.includes(t))&&has(t,txt)).map(t=>t[0]);''')
rep(''' const txt=norm(cv.text);const res={name:cv.name,areas:{}};''',''' const txt=norm(cv.text);const res={name:cv.name,areas:{}};let evT="";''')
rep('''  res.areas[c.id]={score:s,matched,missing,extra};''','''  res.areas[c.id]={score:s,matched,missing,extra,states};''')
rep('''res.areas.exp={score:s,matched:[],missing:[],extra:[]};continue}''','''res.areas.exp={score:s,matched:[],missing:[],extra:[],states:[]};continue}''')
rep('''const k=JSON.stringify(W)+"|"+cv.name''','''const k=JSON.stringify(W)+"|"+(search.area||"")+"|"+cv.name''')

# ---------- 4. computeSearch: rubro + aviso estructurado ----------
rep(''' const s=parseSearch($("puesto").value+"\\n"+$("req").value);''',''' const s=parseSearch($("puesto").value+"\\n"+$("req").value);s.area=AREA;
 if(!job)offerReqs($("req").value,s);else{s.resp=L(job.responsabilidades).concat(L(job.tareas))}''')
rep('''  s.req[id].push({label,w:r.obligatorio===false?.5:1,ts:[t]})}}''','''  s.req[id].push({label,w:r.obligatorio===false?.5:1,ts:[t],kind:k==="herramientas"?"herr":k==="conocimientos"?"con":""})}}''')
rep('''const CK={tecnicos:"tec",blandas:"soft",aptitudes:"apt",formacion:"edu"};''','''const CK={tecnicos:"tec",conocimientos:"tec",herramientas:"tec",blandas:"soft",aptitudes:"apt",formacion:"edu"};''')
# IA: esquema y reglas del aviso
rep('''"requisitos":{"tecnicos":[{"nombre":"habilidad o conocimiento concreto del rubro","sinonimos":["variantes cortas en minúscula"],"obligatorio":true}],"blandas":[...],"aptitudes":[...],"formacion":[...]},''','''"especialidad":"especialidad dentro del rubro o null","nivel":"trainee|junior|semi senior|senior|especialista|jefatura|gerencia o null","requisitos":{"tecnicos":[{"nombre":"competencia técnica concreta del puesto","sinonimos":["variantes cortas en minúscula"],"obligatorio":true}],"conocimientos":[...],"herramientas":[...],"blandas":[...],"aptitudes":[...],"formacion":[...]},''')
rep('''Usá "tecnicos" para conocimientos propios del rubro (no solo informática). Nombres de 1 a 4 palabras. Los pesos suman 100.`;''','''Usá "tecnicos" para competencias propias del rubro (no solo informática), "conocimientos" para saberes específicos (normas, protocolos, materias) y "herramientas" para sistemas, software, equipos o maquinaria. Nombres de 1 a 4 palabras. "obligatorio":true es excluyente y false es deseable. Los pesos suman 100.
Reglas: incluí solo competencias que pide este aviso o que son propias de este puesto, su especialidad y su nivel. No agregues habilidades genéricas ni de otros rubros (por ejemplo, nada de programación en un puesto de salud ni de limpieza en uno de sistemas) si el aviso no las pide.`;''')

# ---------- 5. Rubros nuevos en las plantillas de pesos ----------
rep(''' {id:"ger",name:"Liderazgo y gerencia",''',''' {id:"gas",name:"Gastronomía",w:{tec:30,soft:25,apt:20,edu:5,exp:20},kw:["cocin","gastronom","mozo","moza","camarer","chef","bachero","pastel","panader","bartender","barista","restaurante"]},
 {id:"limp",name:"Limpieza y mantenimiento",w:{tec:25,soft:30,apt:20,edu:5,exp:20},kw:["limpieza","maestranza","mucama","ordenanza","mantenimiento edilicio","encargado de edificio","encargada de edificio"]},
 {id:"doc",name:"Docencia y formación",w:{tec:30,soft:35,apt:20,edu:10,exp:5},kw:["docente","profesor","profesora","maestro","maestra","tutor","capacitador","capacitadora"]},
 {id:"quim",name:"Química y laboratorio",w:{tec:40,soft:15,apt:20,edu:15,exp:10},kw:["quimic","laboratorio","control de calidad","analista de calidad","bioquimic","farmaceutic"]},
 {id:"est",name:"Estética y cuidado personal",w:{tec:40,soft:30,apt:15,edu:10,exp:5},kw:["estetic","manicur","peluquer","barber","masajista","cosmetolog","maquillad"]},
 {id:"ger",name:"Liderazgo y gerencia",''')
rep('''"General (promedio de todas las áreas)",w:{tec:25,soft:31,apt:23,edu:8,exp:13}''','''"General (promedio de todas las áreas)",w:{tec:27,soft:29,apt:21,edu:9,exp:14}''')
rep('''{id:"sal",name:"Salud",w:{tec:35,soft:30,apt:15,edu:15,exp:5},kw:["enfermer","medico","medica","salud","kinesiolog","farmac","odontolog","psicolog","instrumentador"]}''','''{id:"sal",name:"Salud",w:{tec:35,soft:30,apt:15,edu:15,exp:5},kw:["enfermer","medico","medica","medicina","clinic","salud","kinesiolog","odontolog","psicolog","instrumentador","pediatr","cardiolog","radiolog"]}''')
rep('''function areaAuto(){if(areaManual)return;const id=detectArea([$("puesto").value,job?.puesto,job?.rubro].filter(Boolean).join(" "));''','''function areaAuto(){if(areaManual)return;let id=detectArea([$("puesto").value,job?.puesto,job?.rubro,job?.especialidad].filter(Boolean).join(" "));if(id==="gen")id=detectArea($("req").value.slice(0,1500));''')
rep('''$("req").addEventListener("input",render);$("puesto").addEventListener("input",render);''','''$("req").addEventListener("input",()=>{areaAuto();render()});$("puesto").addEventListener("input",render);''')

# ---------- 6. Aviso en PDF: lectura estructurada + IA si está ----------
rep('''$("reqfile").addEventListener("change",async e=>{const f=e.target.files[0];if(!f)return;try{$("req").value=await readFile(f);render()}catch(err){warn(err.message)}e.target.value=""});''','''$("reqfile").addEventListener("change",async e=>{const f=e.target.files[0];if(!f)return;try{const t=await readFile(f);job=null;$("req").value=t;const o=parseOffer(t);if(o.puesto)$("puesto").value=o.puesto;areaManual=false;areaAuto();render();
  if(sampleFn&&t.trim().length>=80){$("jobtext").value=t.slice(0,20000);$("joburl").value="";$("jobq").value="";say(`Leí el aviso “${o.puesto||f.name}”. Ahora Claude lo analiza para sacar las competencias del puesto…`,"happy");runJob()}
  else say(`Leí el aviso “${o.puesto||f.name}” y armé las competencias con lo que pide. Rubro: ${areaById(AREA).name}.`,"happy")}catch(err){warn(err.message)}e.target.value=""});''')

# ---------- 7. Perfil para esta búsqueda ----------
rep('''var softOpen=true;''','''var softOpen=true,perfOpen=true;
const ST_K={acreditada:"var(--ok)",declarada:"var(--c2)",parcial:"var(--warn)","a validar":"var(--warn)",falta:"var(--bad)",transferible:"var(--c4)"};
const ST_N={acreditada:"acreditada",declarada:"declarada",parcial:"parcial","a validar":"a validar",falta:"falta",transferible:"transferible"};
function pkey(){const t=$("puesto").value+"|"+$("req").value;let h=5381;for(let i=0;i<t.length;i++)h=(h*33+t.charCodeAt(i))|0;return (h>>>0).toString(36)}
function stChip(x){return `<span class="chip st" style="--k:${ST_K[x.st]}">${esc(x.label)} <small>· ${ST_N[x.st]}${x.ex===false?" · deseable":""}</small></span>`}
function relevantExp(cv){const ev=evidenceText(cv.text).split(/\\n/).map(x=>x.trim()).filter(x=>x.length>12);const reqs=Object.values(search.req).flat();const resp=(search.resp||[]).flatMap(offTokens).map(tokRx);
 const sc=ev.map(l=>({l,n:reqs.filter(r=>r.custom?r.toks.some(x=>x.test(l)):r.ts.some(t=>has(t,l))).length+resp.filter(x=>x.test(l)).length*.5})).filter(x=>x.n>0).sort((a,b)=>b.n-a.n).slice(0,5);
 const orig=cv.text.split(/\\n/);return sc.map(x=>{const o=orig.find(y=>norm(y).trim()===x.l);return (o||x.l).trim().replace(/^[\\s•·\\-*]+/,"")})}
function perfBox(r){const c=cands[sel];if(!c)return"";const all=CATS.filter(x=>x.id!=="exp").flatMap(x=>r.areas[x.id].states||[]);
 const pa=c.perfiles?.[pkey()]||null;const ai=pa?.competencias||[];
 const byCat=id=>all.filter(x=>x.cat===id&&x.st!=="falta");const tools=all.filter(x=>x.kind==="herr"&&x.st!=="falta");
 const falt=all.filter(x=>x.st==="falta").sort((a,b)=>(b.ex?1:0)-(a.ex?1:0));const val=all.filter(x=>x.st==="a validar"||x.st==="parcial");
 const exp=relevantExp(c);const sec=(t,a,e)=>`<div class="psec"><h4>${t}</h4>${a.length?`<div class="chips">${a.map(stChip).join("")}</div>`:`<p class="muted">${e}</p>`}</div>`;
 return `<details class="more perfbox"${perfOpen?" open":""}><summary>Perfil para esta búsqueda <span class="tag" style="--k:var(--c0)">${esc(areaById(AREA).name)}</span></summary>
 <p class="muted" style="margin:8px 0">Se arma con lo que pide la búsqueda y lo que dice el CV. Cambia en cada búsqueda y no modifica el CV original. <b>Acreditada</b>: aparece en su experiencia o proyectos. <b>Declarada</b>: solo la menciona. <b>Parcial</b>: tiene una parte. <b>A validar</b>: se confirma en la entrevista.</p>
 ${pa?.perfil?`<div class="psec"><h4>Perfil profesional (IA, con datos del CV)</h4><p style="margin:4px 0">${esc(pa.perfil)}</p></div>`:""}
 <div class="pgrid">${sec("Competencias técnicas y conocimientos",byCat("tec").filter(x=>x.kind!=="herr"),"No coincide ninguna de las que pide la búsqueda.")}
 ${sec("Herramientas y sistemas",tools,"La búsqueda no pide herramientas o el CV no las menciona.")}
 ${sec("Habilidades blandas",byCat("soft"),"Ninguna de las que pide la búsqueda aparece en el CV.")}
 ${sec("Aptitudes",byCat("apt"),"Ninguna de las que pide la búsqueda aparece en el CV.")}
 ${sec("Formación pedida",byCat("edu"),"No coincide la formación que pide la búsqueda.")}
 <div class="psec"><h4>Experiencia relevante</h4>${exp.length?`<ul>${exp.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`:`<p class="muted">No hay experiencia relacionada con lo que pide la búsqueda.</p>`}</div>
 ${ai.filter(x=>x.estado==="transferible").length?`<div class="psec"><h4>Habilidades transferibles (IA)</h4><ul>${ai.filter(x=>x.estado==="transferible").map(x=>`<li><b>${esc(x.nombre)}</b>${x.desde?` · desde ${esc(x.desde)}`:""}${x.evidencia?`<br><small class="muted">“${esc(x.evidencia)}”</small>`:""}</li>`).join("")}</ul></div>`:""}
 ${sec("A validar en la entrevista",val,"Nada pendiente de validar.")}
 ${sec("Le falta",falt,"Cumple todo lo que pide la búsqueda.")}</div>
 ${sampleFn?`<div class="row" style="gap:8px;margin-top:10px"><button type="button" data-perfai="${sel}">${pa?"Volver a adaptar con IA":"Adaptar el perfil con IA"}</button><span class="muted" id="perfst" style="font-size:13.5px">${pa?`Adaptado el ${new Date(pa.at).toLocaleString("es-AR",{dateStyle:"short",timeStyle:"short"})}${pa.descartados?` · se descartaron ${pa.descartados} datos sin respaldo en el CV`:""}`:"Suma un resumen del perfil y las habilidades transferibles, siempre con una cita del CV."}</span></div>`:""}</details>`}
async function perfAI(i){const c=cands[i];if(!c||!sampleFn)return;const r=analyze(c,search,W);const reqs=CATS.filter(x=>x.id!=="exp").flatMap(x=>(search.req[x.id]||[]).map(q=>`- [${x.short}${q.w<1?", deseable":", excluyente"}] ${q.label}`));
 $("perfst")&&($("perfst").textContent="Claude está adaptando el perfil… suele tardar menos de un minuto.");
 try{const o=await sampleFn.json(`Adaptá el perfil de un candidato a una búsqueda laboral para un equipo de RR. HH. Usá SOLO lo que dice el CV: no inventes conocimientos, experiencias, certificaciones ni habilidades. Cada dato tiene que llevar una cita textual corta del CV como evidencia. No uses ni menciones edad, género, estado civil, nacionalidad, domicilio, salud, religión ni foto.
PUESTO: ${$("puesto").value} · RUBRO: ${areaById(AREA).name}${job?.especialidad?" · ESPECIALIDAD: "+job.especialidad:""}${job?.nivel?" · NIVEL: "+job.nivel:""}
REQUISITOS DE LA BÚSQUEDA:
${reqs.join("\\n").slice(0,6000)}
RESPONSABILIDADES:
${(search.resp||[]).slice(0,12).join("\\n")}
CV:
${c.text.slice(0,15000)}

Respondé SOLO con JSON: {"perfil":"3 o 4 oraciones en tercera persona, en español rioplatense, que presenten lo que esta persona aporta a ESTE puesto, solo con hechos del CV","competencias":[{"nombre":"requisito de la búsqueda o habilidad del CV que sirve para el puesto","estado":"acreditada|declarada|parcial|transferible|falta|a validar","desde":"para transferible: de qué experiencia o rubro viene, si no null","evidencia":"cita textual del CV de hasta 160 caracteres, o null si falta"}]}
Usá "transferible" solo cuando el CV muestra una habilidad de otro contexto que sirve claramente para este puesto.`,{modelTier:"default"});
  const nt=norm(c.text).replace(/\\s+/g," ");let drop=0;
  const ok=x=>{if(!x||typeof x!=="object")return false;if(x.estado==="falta")return true;const e=norm(String(x.evidencia||"")).replace(/\\s+/g," ").trim();if(!e){drop++;return false}if(nt.includes(e))return true;const tk=(e.match(/[a-z0-9]{4,}/g)||[]);const hit=tk.filter(w=>nt.includes(w)).length;if(tk.length&&hit/tk.length>=.8)return true;drop++;return false};
  const comp=(Array.isArray(o?.competencias)?o.competencias:[]).filter(ok).slice(0,40);
  c.perfiles={...(c.perfiles||{}),[pkey()]:{perfil:String(o?.perfil||"").slice(0,900),competencias:comp,at:Date.now(),descartados:drop}};
  legalLog(user?.email||"","perfil-ia:"+c.name);render();say(`Listo: adapté el perfil de ${c.name} a esta búsqueda${drop?` y descarté ${drop} datos que no tenían respaldo en el CV`:""}.`,"happy")}
 catch(e){$("perfst")&&($("perfst").textContent="");oops("No pude adaptar el perfil: "+(ERR[e?.code]||ERR.upstream_error))}}
document.addEventListener("click",e=>{const b=e.target.closest("[data-perfai]");if(b)perfAI(+b.dataset.perfai)});
document.addEventListener("toggle",e=>{if(e.target.classList?.contains("perfbox"))perfOpen=e.target.open},true);''')
rep(''' <div>${glance(r,pc,lv,lc)}${softBox(r)}''',''' <div>${glance(r,pc,lv,lc)}${perfBox(r)}${softBox(r)}''')
rep('''estado:c.estado||"",entrevista:c.entrevista||null,vb:c.vb||null,softEval:c.softEval||null,''','''estado:c.estado||"",entrevista:c.entrevista||null,vb:c.vb||null,softEval:c.softEval||null,perfiles:c.perfiles||null,''')
rep('''.softgrid{display:grid;''','''.perfbox{margin-top:12px}.pgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px 18px}.psec h4{margin:6px 0 6px;font-size:14px}.psec ul{margin:0;padding-left:18px;font-size:14px}.psec li{margin:3px 0}.chip.st small{opacity:.8;font-weight:600}
.softgrid{display:grid;''')
# Informe del aviso: especialidad, nivel, conocimientos, herramientas
# ---------- 8. Precisión ----------
rep('"1er puesto","diagnostic*",','"1er puesto",')
rep('["Título de médico","medico","medica","medicina","titulo de medico"]','["Título de médico","titulo de medic*","medico cirujano","medica cirujana","licenciatura en medicina","facultad de medicina","carrera de medicina","medico clinico","medica clinica","medico especialista","medica especialista"]')
rep('["Atención y seguimiento de pacientes","atencion de pacientes","seguimiento de pacientes","pacientes"]','["Atención y seguimiento de pacientes","atencion de pacientes","seguimiento de pacientes","atencion medica","pacientes internados","atencion y seguimiento de pacientes"]')
rep('["Protocolos médicos","protocolos medicos","protocolos clinicos","guias clinicas","protocolo*"]','["Protocolos médicos","protocolos medicos","protocolos clinicos","guias clinicas","protocolo de sepsis","protocolos de sepsis"]')
rep('for(const c of CATS)for(const t of c.terms)t.rx=t.slice(1).map(rx);\nconst has=','for(const c of CATS)for(const t of c.terms){t.rx=t.slice(1).map(rx);t.rxS=t.slice(1).filter(x=>!x.endsWith("*")).map(rx)}\nlet PS_AREA="gen";\nconst hitT=(t,l)=>(t.r&&PS_AREA!=="gen"&&!t.r.includes(PS_AREA)?t.rxS:t.rx).some(r=>r.test(l));\nconst has=')
rep('for(const t of c.terms){let w=0;for(const l of lines)if(has(t,l))w=','for(const t of c.terms){let w=0;for(const l of lines)if(hitT(t,l))w=')
rep('function offerReqs(text,s){',r'''function offerScope(text){let sec="";const out=[];for(const raw of String(text||"").split(/\n/)){const l=raw.replace(/^[\s•·\-*–—>\d.)]+/,"").trim();const n=norm(l);
  const caps=l.length<70&&/[A-ZÁÉÍÓÚÑ]{3}/.test(l)&&l===l.toUpperCase();let h=l&&(l.length<60&&(/:$/.test(l)||caps||!/[.,;]/.test(l)))&&OFF_H.find(([r])=>r.test(n.replace(/^\W+/,"")));if(!h&&caps)h=[null,"skip"];
  if(h){sec=h[1];if(sec!=="skip")out.push(raw);continue}if(sec==="skip")continue;out.push(sec==="des"&&!/deseable/i.test(raw)?raw+" (deseable)":raw)}return out.join("\n")}
function offerReqs(text,s){''')
rep(' const s=parseSearch($("puesto").value+"\\n"+$("req").value);s.area=AREA;',' PS_AREA=AREA;const s=parseSearch($("puesto").value+"\\n"+offerScope($("req").value));s.area=AREA;')
open(p,'w',encoding='utf-8').write(s)
print('ok')
