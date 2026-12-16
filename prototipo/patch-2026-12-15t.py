# 15/12 (t): Ordenar con sentido (mayor/menor) y años de experiencia; paso "Informe" en el menú; etiquetas de idioma/jornada/contrato/certificación; competencias en las notas de análisis.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.nvstep[data-nvs=inf]{display:none}body.solo .nvstep[data-nvs=inf]{display:flex}.ancard details.anote .comps{margin:10px 0 0;padding-left:18px;display:grid;gap:4px}.ancard details.anote h5{margin:12px 0 0;font-size:13px}#fdir{min-height:40px;padding:0 12px;white-space:nowrap}
'''
ETQA='''const ETQA={"full-time":/full[\\s-]?time|tiempo completo|jornada completa/i,"part-time":/part[\\s-]?time|medio tiempo|media jornada|jornada reducida/i,"por horas o por proyecto":/por horas|por proyecto|proyecto a proyecto/i,"horario fijo":/horario fijo|lunes a viernes/i,"horario flexible":/horario flexible|flexibilidad horaria/i,"turnos rotativos":/turnos? rotativos?|horario rotativo/i,"efectivo":/contrato efectivo|relaci[oó]n de dependencia|planta permanente|tiempo indeterminado/i,"temporal o eventual":/temporal|eventual|plazo fijo/i,"freelance o monotributo":/freelance|monotribut/i,"ingles intermedio":/ingl[eé]s[^\\n]{0,40}\\b(b1|b2|intermedio)\\b|\\b(b1|b2)\\b[^\\n]{0,20}ingl[eé]s|intermediate/i,"intermedio":/ingl[eé]s[^\\n]{0,40}\\b(b1|b2|intermedio)\\b|\\b(b1|b2)\\b[^\\n]{0,20}ingl[eé]s|intermediate/i,"ingles avanzado":/ingl[eé]s[^\\n]{0,40}\\b(c1|c2|avanzado|biling[uü]e|nativo|fluido)\\b|\\b(c1|c2)\\b[^\\n]{0,20}ingl[eé]s|advanced|fluent/i,"avanzado":/ingl[eé]s[^\\n]{0,40}\\b(c1|c2|avanzado)\\b|\\b(c1|c2)\\b[^\\n]{0,20}ingl[eé]s|advanced/i,"basico":/ingl[eé]s[^\\n]{0,40}\\b(a1|a2|b[aá]sico)\\b/i,"ingles tecnico":/ingl[eé]s t[eé]cnico|technical english/i,"certificacion":/certificaci[oó]n|certificad[oa]|toefl|ielts|cambridge|\\bfce\\b|\\bcae\\b/i,"certificacion internacional":/toefl|ielts|cambridge|\\bfce\\b|\\bcae\\b|certificaci[oó]n internacional/i};
const etqHas=(c,t)=>{const k=norm(etqShort(t)),tx=String(c.text||"");return ETQA[k]?ETQA[k].test(tx):norm(tx).includes(k)};
'''
ETQX='''const ETQX={"Idiomas":["Inglés intermedio","Inglés avanzado","Inglés técnico","Certificación"]};
const etqFix=a=>{a=a.filter(g=>g.name!=="Ubicación");for(const g0 of ETQ0){if(g0.name!=="Ubicación"&&!a.some(g=>g.name===g0.name))a.push(JSON.parse(JSON.stringify(g0)))}
 for(const g of a){for(const t of ETQX[g.name]||[]){if(!(g.tags||[]).some(x=>etqShort(x).toLowerCase()===t.toLowerCase()))(g.tags=g.tags||[]).push(t)}}
 const o=["Modalidad","Nivel de experiencia","Idiomas","Jornada y tipo de contrato","Disponibilidad"];return a.sort((x,y)=>{const i=o.indexOf(x.name),j=o.indexOf(y.name);return (i<0?9:i)-(j<0?9:j)})};
'''
COMP='''function compHTML(r){const A=r.areas,ord=[...CATS.filter(c=>c.id==="apt"),...CATS.filter(c=>c.id!=="apt"&&c.id!=="exp")];
 const li=ord.map(c=>{const a=A[c.id],it=[...a.matched,...a.extra];return it.length?`<li><b>${esc(c.id==="apt"?"Competencias":c.short)}:</b> ${it.map(esc).join(", ")}</li>`:c.id==="apt"?`<li><b>Competencias:</b> no se detectó ninguna de las que pide la búsqueda.</li>`:""}).join("");
 const f=A.apt.missing.length?`<li class="muted">Competencias que no aparecen: ${A.apt.missing.map(esc).join(", ")}.</li>`:"";
 return `<h5>Lo que dice su CV, por criterio</h5><ul class="comps">${li}${f}</ul>`}
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    # A. ordenar
    s=rep(s,'data-tot="${Math.round(rs[i].total)}" data-s=','data-tot="${Math.round(rs[i].total)}" data-yrs="${rs[i].years||0}" data-s=')
    s=rep(s,'...CATS.map(c=>[c.id,c.short])];','...CATS.map(c=>[c.id,c.id==="exp"?"Años de experiencia":c.short])];')
    s=rep(s,'${o[1]}</option>`).join("")}</select></label></div>','${o[1]}</option>`).join("")}</select></label><button type="button" class="ghost" id="fdir" aria-label="Cambiar el sentido del orden">${FLT.dir===-1?(FLT.ord==="nombre"?"Z → A":"↑ Menor primero"):(FLT.ord==="nombre"?"A → Z":"↓ Mayor primero")}</button></div>')
    s=rep(s,'const key=tr=>FLT.ord==="nombre"?0:ci>=0?+tr.dataset.s.split(",")[ci]:+tr.dataset.tot;','const dir=FLT.dir===-1?-1:1,nm=tr=>tr.querySelector(".linkbtn")?.textContent||"",key=tr=>FLT.ord==="nombre"?0:FLT.ord==="exp"?+tr.dataset.yrs:ci>=0?+tr.dataset.s.split(",")[ci]:+tr.dataset.tot;')
    s=rep(s,'rows.sort((a,b)=>FLT.ord==="nombre"?(a.querySelector(".linkbtn")?.textContent||"").localeCompare(b.querySelector(".linkbtn")?.textContent||"","es"):(key(b)-key(a))||(+b.dataset.tot-+a.dataset.tot));','rows.sort((a,b)=>FLT.ord==="nombre"?dir*nm(a).localeCompare(nm(b),"es"):dir*(key(b)-key(a))||dir*(+b.dataset.tot-+a.dataset.tot));')
    s=rep(s,'let FLT={q:"",est:[],ent:[],etq:[],org:[],ord:"total"};','let FLT={q:"",est:[],ent:[],etq:[],org:[],ord:"total",dir:1};')
    s=rep(s,'ord:FLT.ord};fltRedo();return}','ord:FLT.ord,dir:FLT.dir};fltRedo();return}')
    s=rep(s,'if(e.target.id==="ford"){FLT.ord=e.target.value;fltApply()}});','if(e.target.id==="ford"){FLT.ord=e.target.value;FLT.dir=1;fltRedo()}});document.addEventListener("click",e=>{if(e.target.closest?.("#fdir")){FLT.dir=FLT.dir===-1?1:-1;fltRedo()}});')
    # E. filtros: sin Estado; nuevos Prueba técnica y Años de experiencia
    s=rep(s,'${fltDD("est","Estado",ESTADOS.filter(e=>e!=="Nuevo").map(e=>ELBL[e]))}${fltDD("ent","Entrevista",ENTO)}','${fltDD("ent","Entrevista",ENTO)}${fltDD("pru","Prueba técnica",PRUO)}${fltDD("anio","Experiencia",ANIO)}')
    s=rep(s,'const FKEYS=[["est","Estado"],["ent","Entrevista"],["etq","Etiqueta"]];','const PRUO=["Con prueba técnica","Sin prueba técnica"],ANIO=["Menos de 2 años","De 2 a 5 años","Más de 5 años"];const FKEYS=[["ent","Entrevista"],["pru","Prueba"],["anio","Experiencia"],["etq","Etiqueta"]];')
    s=rep(s,' if(FLT.est.length&&!FLT.est.includes(ELBL[estOf(c)]))return false;\n',' if(FLT.pru.length&&!FLT.pru.includes(c.test?"Con prueba técnica":"Sin prueba técnica"))return false;\n if(FLT.anio.length){const y=years(c.text||"");const o=y<2?"Menos de 2 años":y<=5?"De 2 a 5 años":"Más de 5 años";if(!FLT.anio.includes(o))return false}\n')
    s=rep(s,'let FLT={q:"",est:[],ent:[],etq:[],org:[],ord:"total",dir:1};','let FLT={q:"",est:[],ent:[],pru:[],anio:[],etq:[],org:[],ord:"total",dir:1};')
    s=rep(s,'FLT={q:"",est:[],ent:[],etq:[],org:[],ord:FLT.ord,dir:FLT.dir};','FLT={q:"",est:[],ent:[],pru:[],anio:[],etq:[],org:[],ord:FLT.ord,dir:FLT.dir};')
    s=rep(s,'FLT={...JSON.parse(JSON.stringify(s.f)),ord:s.f.ord||"total"}','FLT={pru:[],anio:[],dir:1,...JSON.parse(JSON.stringify(s.f)),est:[],ord:s.f.ord||"total"}')
    # B. paso Informe
    s=rep(s,'<span>Entrevistas</span></button><button type="button" class="nvstep" data-nvs="fin">','<span>Entrevistas</span></button><button type="button" class="nvstep" data-nvs="inf"><i>·</i><span>Informe</span></button><button type="button" class="nvstep" data-nvs="fin">')
    s=rep(s,'ent:()=>go($("agenda").hidden?$("compare"):$("agenda")),fin:','ent:()=>go($("agenda").hidden?$("compare"):$("agenda")),inf:()=>go($("report")),fin:')
    s=rep(s,'const spy=()=>{if(Date.now()<lock)return;','const spy=()=>{if(Date.now()<lock)return;if(document.body.classList.contains("solo")){mark("inf");return}')
    s=rep(s,' act.ent=()=>go(entEl());',' act.ent=()=>go(entEl());new MutationObserver(()=>{lock=0;spy()}).observe(document.body,{attributes:true,attributeFilter:["class"]});')
    # C. etiquetas
    s=rep(s,'const etqHas=(c,t)=>norm(String(c.text||"")).includes(norm(etqShort(t)));',ETQA.rstrip("\n"))
    a=s.index('const etqFix=a=>{');b=s.index('\n',a)+1
    s=s[:a]+ETQX+s[b:]
    old=s[s.index(' const en=/ingl[eé]s'):s.index(' const ne=g("Nivel de experiencia")')]
    new=''' const en=/ingl[eé]s[^\\n.;,]{0,25}?\\b([abc][12])\\b/i.exec(String(c.text||""));const ing=etqHas(c,"Inglés avanzado")?"Inglés avanzado":etqHas(c,"Inglés intermedio")?"Inglés intermedio":en?(/^[ab]1|^a2/i.test(en[1])?"Inglés básico":"Inglés "+en[1].toUpperCase()):"";if(ing)t.push(ing);
 if(etqHas(c,"Inglés técnico"))t.push("Inglés técnico");if(etqHas(c,"Certificación"))t.push("Certificación");
 const jg=g("Jornada");if(jg){(jg.tags||[]).filter(x=>etqOk(x)&&etqHas(c,x)).slice(0,2).forEach(x=>t.push(etqShort(x)))}
'''
    s=s.replace(old,new)
    # D. competencias en las notas
    s=rep(s,'</ol></details></div></div>`}','</ol>${compHTML(r)}</details></div></div>`}')
    s=rep(s,'function reportHTML(r){',COMP+'function reportHTML(r){')
    open(f,"w",encoding="utf-8").write(s)
