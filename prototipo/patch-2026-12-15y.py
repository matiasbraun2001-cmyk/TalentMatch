# 15/12 (y): aviso bajo la fila del candidato cuando avanza / no avanza (agendar, devolución, borrar, ver análisis) + mensajes sugeridos.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.avrow td{padding:0 8px 10px!important;border:0!important;background:none!important}.avrow[hidden]{display:none}.aviso{display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:10px 14px;border-radius:12px;background:var(--soft);border:1px solid color-mix(in srgb,var(--ink) 12%,transparent);font-size:14px}.aviso>span{min-width:200px}.aviso .avb{display:flex;gap:8px;flex-wrap:wrap}.aviso .avb button{min-height:36px;padding:0 14px}
'''
FN='''function avisoRow(i,nm){if(ROLE()!=="rrhh"&&ROLE()!=="full")return "";const c=cands[i],e=estOf(c);if(e!=="Sigue"&&e!=="No sigue")return "";const av=e==="Sigue";
 const ver=`<button type="button" class="ghost" data-sel="${i}" data-go="1">Ver análisis de informe</button>`,dev=`<button type="button" class="${av?"ghost":"cta"}" data-devol="${i}">Dar devolución</button>`;
 return `<tr class="avrow" data-avfor="${i}"><td colspan="12"><div class="aviso"><span><b>${esc(nm)} ${av?"avanza en el proceso.":"no avanza."}</b> ${av?"¿Qué querés hacer ahora?":"¿Deseás borrarlo?"}</span><div class="avb">${av?`<button type="button" class="cta" data-agendar="${i}">${c.entrevista?"Entrevista: "+esc(fmtIv(c.entrevista)):"Agendar entrevista"}</button>${dev}${ver}`:`<button type="button" class="ghost" style="color:var(--bad);border-color:var(--bad)" data-cdel="${i}">Borrar</button>${dev}${ver}`}</div></div></td></tr>`}
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    s=rep(s,'Ver informe</button></td></tr>`).join("")}<tr id="fempty"','Ver informe</button></td></tr>${avisoRow(i,rs[i].name)}`).join("")}<tr id="fempty"')
    s=rep(s,'rows.forEach(r=>tb.appendChild(r));','rows.forEach(r=>{tb.appendChild(r);const a=tb.querySelector(`tr.avrow[data-avfor="${r.dataset.fi}"]`);if(a){a.hidden=r.hidden;tb.appendChild(a)}});')
    s=rep(s,'function fltApply(){',FN+'function fltApply(){')
    # mensajes sugeridos
    s=rep(s,':`Gracias por postularte para ${puesto}. Queremos contarte cómo vemos tu perfil hasta ahora.`;',':`¡Buenas noticias! Seguís en el proceso para ${puesto}: lo que vimos en tu perfil nos gustó y queremos conocerte mejor.`;')
    s=rep(s,':"Te vamos a avisar los próximos pasos. Si tenés dudas, respondé este correo.";',':"En los próximos días te escribimos para coordinar la entrevista. Si tenés dudas, respondé este correo.";')
    s=rep(s,'Esta vez decidimos avanzar con otro perfil, y queremos contarte por qué y en qué te puede ir mejor la próxima.','Esta vez decidimos avanzar con otros perfiles, y queremos contarte qué valoramos de tu postulación y en qué podés seguir creciendo.')
    open(f,"w",encoding="utf-8").write(s)
