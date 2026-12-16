# 16/12 (g): espacios vacíos con Nuvi (tablero, filtros, historial, plantillas, avisos, recordatorios, base) e ícono B (carita de Nuvi)
import sys,re,urllib.parse
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# ícono B
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" rx="44" fill="#0F4D47"/><path d="M56 156V100a44 44 0 0 1 88 0v56" fill="none" stroke="#D4AF7C" stroke-width="18"/><circle cx="84" cy="108" r="9" fill="#F1F5F6"/><circle cx="116" cy="108" r="9" fill="#F1F5F6"/><path d="M82 130q18 15 36 0" fill="none" stroke="#F1F5F6" stroke-width="7" stroke-linecap="round"/></svg>'
m=re.search(r'<link rel="icon" type="image/svg\+xml" href="data:image/svg\+xml,[^"]*">',s);assert m
s=s.replace(m.group(0),'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,'+urllib.parse.quote(svg,safe="/:=,;")+'">')
# ayudante
helper='''window.nvEmpty=function(k,t,x,a){const face=k==="h"?'<circle cx="42" cy="68" r="5"/><circle cx="68" cy="68" r="5"/><path d="M44 84q11 9 22 0" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>':'<path d="M36 68h12M62 68h12" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M46 88h18" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>';
 return '<div class="nve"><svg viewBox="0 0 110 130" aria-hidden="true"><path d="M18 122V62a37 37 0 0 1 74 0v60" style="fill:var(--nv-cuerpo);stroke:var(--nv-arco)" stroke-width="12"/><g style="color:var(--nv-arco);fill:var(--nv-arco)">'+face+'</g><path d="M92 20l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" style="fill:var(--nv-luz)"/></svg><h3>'+t+'</h3><p>'+x+'</p>'+(a?'<div class="acts">'+a+'</div>':'')+'</div>'};
document.addEventListener("click",e=>{const b=e.target.closest?.("[data-empty]");if(!b)return;if(b.dataset.empty==="upload")$("files").click();else if(b.dataset.empty==="sample")$("sample").click()});
'''
rep('function render(){\n',helper+'function render(){\n')
rep('`<div class="empty"><h2>Todavía no hay candidatos</h2><p>Soltá entre 3 y 10 CV en PDF o TXT, o volvé a los de ejemplo.</p></div>`',
 '`${nvEmpty("h","Todavía no hay candidatos","Subí los CV de las personas y NUVORA te muestra quién encaja mejor con el puesto.",\'<button class="cta" type="button" data-empty="upload">Subir CV</button><button class="ghost" type="button" data-empty="sample">Probar con 5 CV de ejemplo</button>\')}`')
rep('em.querySelector("td").textContent=fits?"Ningún CV cumple estas condiciones. Probá con «Limpiar filtros».":"Todavía nadie encaja: mirá el grupo de abajo."',
 'em.querySelector("td").innerHTML=fits?nvEmpty("n","Nadie coincide con estos filtros","Probá sacar algún filtro o buscar con otras palabras.",\'<button class="ghost" type="button" data-fclr="1">Limpiar filtros</button>\'):nvEmpty("n","Todavía nadie encaja","Mirá el grupo de abajo: ahí están las personas a las que les falta algo.","")')
rep("'<li class=\"muted\">Todavía no hay búsquedas guardadas. Se guardan solas cuando cargás CV.</li>'",
 "'<li>'+nvEmpty(\"h\",\"Todavía no hay búsquedas guardadas\",\"Se guardan solas cuando cargás CV.\",\"\")+'</li>'")
rep("'<li class=\"muted\">Todavía no hay plantillas. Cuando cierres una búsqueda y toques Aceptar en “¿Guardar los criterios?”, aparecen acá.</li>'",
 "'<li>'+nvEmpty(\"h\",\"Todavía no hay plantillas\",\"Cuando cierres una búsqueda y toques Aceptar en “¿Guardar los criterios?”, aparecen acá.\",\"\")+'</li>'")
rep("'<li class=\"vacio\">Todavía no hay notificaciones. Cuando agendes una entrevista, acá vas a ver las respuestas.</li>'",
 "'<li class=\"vacio\">'+nvEmpty(\"h\",\"Todavía no hay avisos\",\"Cuando agendes una entrevista, acá vas a ver las respuestas.\",\"\")+'</li>'")
rep("'<p class=\"muted\">Todavía no hay entrevistas agendadas. Cuando agendes una, aparece acá.</p>'",
 "nvEmpty(\"h\",\"Todavía no hay entrevistas agendadas\",\"Cuando agendes una, aparece acá.\",\"\")")
rep('`<p class="muted" id="plist" style="margin:12px 0 0">Todavía no hay CV guardados. Vos decidís cuáles guardar: con “Guardar para futuras búsquedas” en los que no encajan, o al cerrar la búsqueda.</p>`',
 '`<div id="plist">${nvEmpty("h","Todavía no hay CV guardados","Vos decidís cuáles guardar: con “Guardar para futuras búsquedas” en los que no encajan, o al cerrar la búsqueda.","")}</div>`',2)
i=s.rindex('</style>',0,s.index('<script'))
css='''/* 16/12 (g): espacios vacíos */
.nve{display:grid;justify-items:center;gap:6px;padding:26px 16px;text-align:center;white-space:normal}.nve svg{width:84px;height:100px;animation:nvfloat 3.4s ease-in-out infinite}.nve h3{margin:6px 0 0;font-size:19px;color:var(--ink)}.nve p{margin:0;color:var(--mute);max-width:44ch;font-size:15px}.nve .acts{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-top:10px}
@keyframes nvfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@media(prefers-reduced-motion:reduce){.nve svg{animation:none}}
'''
s=s[:i]+css+s[i:]
open(p,'w').write(s)
