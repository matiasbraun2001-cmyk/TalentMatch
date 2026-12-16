import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
rep('<div class="card" id="jobcard">','<div class="card tplcard" id="tplcard"><h3>📄 Empezar desde una plantilla</h3><p class="muted" style="margin:4px 0 8px">Reusá los requisitos de una búsqueda parecida. Solo se guardan los requisitos y las etiquetas, nunca CV ni nombres.</p><div id="tpllist"></div></div>\n    <div class="card" id="jobcard">')
rep('''<button type="button" class="cta" id="rqok"${ok?" disabled":""}>${ok?"Requisitos confirmados":"Confirmar requisitos"}</button></div>`}''','''<button type="button" class="cta" id="rqok"${ok?" disabled":""}>${ok?"Requisitos confirmados":"Confirmar requisitos"}</button><button type="button" class="ghost" id="tplsave">📄 Guardar como plantilla</button></div>${TPLASK?`<div class="row tplask" style="margin-top:8px;gap:8px"><input type="text" id="tplnm" maxlength="60" placeholder="Nombre de la plantilla (ej.: Desarrollador/a Junior)" aria-label="Nombre de la plantilla" value="${esc(($("puesto")?.value||"").trim())}"><button type="button" class="cta" id="tplok">Guardar</button><button type="button" class="ghost" id="tplno">Cancelar</button></div>`:""}`}
let TPLASK=false;
const TKEY=()=>"tm-plantillas:"+(user?.email||"");
function tplGet(){const a=ls.get(TKEY());return Array.isArray(a)?a:[]}
function tplSet(a){ls.set(TKEY(),a.slice(0,30))}
function tplMeta(){let n=0;try{for(const c of CATS){if(c.id==="exp"||c.id==="soft")continue;n+=(search.req[c.id]||[]).length}if(search.expReq)n++}catch{}
 const t=norm($("puesto").value+" "+$("req").value+" "+$("jobtext").value),m=/remot/.test(t)?"remoto":/hibrid/.test(t)?"híbrido":/presencial/.test(t)?"presencial":"",i=/ingles|english/.test(t)?"inglés":/portugues/.test(t)?"portugués":"";
 return [n+" requisito"+(n===1?"":"s"),m,i].filter(Boolean).join(" · ")}
function tplDraw(){const el=$("tpllist");if(!el)return;const a=tplGet();
 el.innerHTML=a.length?a.map(x=>`<div class="tplrow"><div><b>${esc(x.nombre)}</b><small>${esc(x.meta)}</small></div><span class="row" style="gap:6px"><button type="button" class="cta" data-tplusar="${esc(x.id)}">Usar</button><button type="button" class="linkbtn" data-tpldel="${esc(x.id)}" aria-label="Borrar plantilla ${esc(x.nombre)}">Borrar</button></span></div>`).join(""):`<p class="muted" style="margin:0">Todavía no tenés plantillas. Armá una búsqueda y tocá “Guardar como plantilla”.</p>`}
document.addEventListener("click",e=>{const t=e.target;if(!t.closest)return;
 if(t.closest("#tplsave")){TPLASK=true;renderDetected();setTimeout(()=>$("tplnm")?.focus(),30);return}
 if(t.closest("#tplno")){TPLASK=false;renderDetected();return}
 if(t.closest("#tplok")){const nm=($("tplnm").value||"").trim();if(nm.length<2){$("tplnm").focus();return}
  const it={id:"tpl-"+Date.now().toString(36),nombre:nm,meta:tplMeta(),puesto:$("puesto").value,req:$("req").value.slice(0,30000),jobtext:$("jobtext").value.slice(0,20000),job:job||null,ov:SRCS.ov,del:SRCS.del,extra:SRCS.extra,tie:SRCS.tie,savedAt:Date.now()};
  tplSet([it,...tplGet().filter(x=>norm(x.nombre)!==norm(nm))]);TPLASK=false;tplDraw();renderDetected();info("Guardé la plantilla “"+nm+"”.");return}
 const u=t.closest("[data-tplusar]");if(u){const x=tplGet().find(y=>y.id===u.dataset.tplusar);if(!x)return;
  job=x.job||null;$("puesto").value=x.puesto||"";$("req").value=x.req||"";$("jobtext").value=x.jobtext||"";$("joburl").value="";$("jobq").value="";
  SRCS.ov=JSON.parse(JSON.stringify(x.ov||{}));SRCS.del=[...(x.del||[])];SRCS.extra=JSON.parse(JSON.stringify(x.extra||[]));SRCS.tie=x.tie||SRCS.tie;SRCS.okKey="";srcSave();
  $("req").dispatchEvent(new Event("input"));render();info("Listo: cargué la plantilla “"+x.nombre+"”. Revisá los requisitos y confirmalos.");return}
 const d=t.closest("[data-tpldel]");if(d){tplSet(tplGet().filter(y=>y.id!==d.dataset.tpldel));tplDraw();return}});''')
rep('const openD=()=>{lastFocus=document.activeElement;','const openD=()=>{try{tplDraw()}catch{}lastFocus=document.activeElement;')
css='''.tplcard{border:1.5px dashed #2f9e5b!important;background:#f4faf6}.tplcard h3{margin:0}.tplrow{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border:1.5px solid #BFDCCA;border-radius:14px;padding:9px 12px;margin:0 0 6px}.tplrow small{display:block;color:#5b6b60;font-size:13px}.tplask input{flex:1;min-width:12em}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 19:15',s)
open(p,'w').write(s)
