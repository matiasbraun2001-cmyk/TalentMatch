# 9/12 (t), aprobado por Matias en la tarjeta ("Sí, hacelo así"):
# - Se saca el botón "Guardar los N CV de esta búsqueda" de la base de datos.
# - Al cerrar la búsqueda, cada CV aparece sin marcar, con "Guardar" o "Descartar". Hay que decidir uno por uno;
#   los que se marcan Descartar se descartan y solo entran a la base los que la persona marcó Guardar.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'${own?`<button type="button" id="poolall">Guardar los ${own} CV de esta búsqueda</button>`:""}','')
    s=rep(s,' if(e.target.id==="poolall"){const l=cands.filter(c=>!c.poolId);if(!l.length)return info("Todos los CV de esta búsqueda ya están en la base de datos.");poolAsk(l);return}\n','')
    # modal de cierre
    s=rep(s,'<p class="muted" style="margin:0 0 14px;font-size:14px">Guardar en la base de datos sirve para futuras búsquedas, con el consentimiento del candidato, y se borra solo a los 12 meses. Si los borrás, se eliminan de esta búsqueda.</p>\n <div class="row" style="justify-content:flex-end;gap:8px;flex-wrap:wrap"><button type="button" class="ghost" id="closelater">Recordármelo en 7 días</button><button type="button" id="closedel">Borrar los CV</button><button type="button" class="cta" id="closepool">Guardar en la base de datos</button></div>',
      '<ul class="closelist" id="closelist"></ul><p class="muted" style="margin:10px 0 14px;font-size:14px">Guardar sirve para futuras búsquedas, solo con el consentimiento del candidato, y se borra solo a los 12 meses. Ningún CV se guarda si no lo elegís vos.</p>\n <div class="row" style="justify-content:flex-end;gap:8px;flex-wrap:wrap"><button type="button" class="ghost" id="closelater">Recordármelo en 7 días</button><button type="button" class="cta" id="closego" disabled>Cerrar búsqueda</button></div>')
    s=rep(s,'$("closetxt").textContent=`La búsqueda “${pu}” tiene ${own.length} ${own.length==1?"CV":"CV"}. ¿Querés borrar los CV de la búsqueda o los guardamos en la base de datos?`;openModal("closem")}',
      '$("closetxt").textContent=`La búsqueda “${pu}” tiene ${own.length} CV. Elegí uno por uno cuáles guardar para futuras búsquedas y cuáles descartar.`;closeDec={};closeList();openModal("closem")}\n'
      'let closeDec={};\n'
      'function closeList(){const own=cands.map((c,i)=>[c,i]).filter(([c])=>!c.ex);const ul=$("closelist");\n'
      ' ul.innerHTML=own.map(([c,i])=>{const d=closeDec[i]||"";return `<li><span class="nm">${esc(BLIND?alias(i):c.name)}</span><span class="muted">Nota ${notaTot(analyze(c,search,W).total)}</span><span class="seg2" role="group" aria-label="Qué hacer con este CV"><button type="button" data-cdec="g" data-ci="${i}" aria-pressed="${d==="g"}">Guardar</button><button type="button" data-cdec="d" data-ci="${i}" aria-pressed="${d==="d"}">Descartar</button></span></li>`}).join("");\n'
      ' const falta=own.filter(([c,i])=>!closeDec[i]).length;const b=$("closego");b.disabled=!!falta;b.textContent=falta?`Cerrar búsqueda (${falta==1?"falta 1":"faltan "+falta} por decidir)`:"Cerrar búsqueda"}\n'
      '$("closelist").addEventListener("click",e=>{const b=e.target.closest("[data-cdec]");if(!b)return;const i=+b.dataset.ci;closeDec[i]=closeDec[i]===b.dataset.cdec?"":b.dataset.cdec;closeList()});')
    # acciones: reemplazar borrar/guardar todos por cerrar con lo elegido
    a=s.index('$("closedel").onclick=');b=s.index('\n',s.index('$("closepool").onclick='))
    b=s.index('happy")};',b-1 if False else s.index('$("closepool").onclick='))+len('happy")};')
    s=s[:a]+('$("closego").onclick=async()=>{const own=cands.map((c,i)=>[c,i]).filter(([c])=>!c.ex);if(own.some(([c,i])=>!closeDec[i]))return;const pu=$("puesto").value||"búsqueda";\n'
      ' const g=own.filter(([c,i])=>closeDec[i]==="g").map(([c])=>c);$("closem").hidden=true;for(const c of g)if(!c.poolId)await poolSave(c,true);\n'
      ' legalLog(user?.email||"","cierre-busqueda:"+pu+":guardados="+g.length+":descartados="+(own.length-g.length));cands=cands.filter(c=>c.ex);queue=[];sel=null;cierreSet({fecha:"",pospuesto:"",cerrada:new Date().toISOString()});$("cierre").value="";render();\n'
      ' say(g.length?`Listo, cerré “${pu}”: guardé ${g.length} ${g.length==1?"CV":"CV"} en la base de datos y descarté ${own.length-g.length}.`:`Listo, cerré “${pu}” y descarté los ${own.length} CV.`,"happy")};')+s[b:]
    # la base muestra la nota de 1 a 10, como el resto de la app
    s=rep(s,'${x.score}<small style="font-size:13px;color:var(--mute)">/100</small>','${notaTot(x.score)}<small style="font-size:13px;color:var(--mute)">/10</small>')
    # nunca guardar solo al cargar
    s=rep(s,'if(poolAuto&&!q.ex&&!q.fromPool)setTimeout(()=>poolSave(c,true),300);','')
    s=rep(s,'</head>','<style>/* cierre 9/12 (t) */.closelist{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:8px;max-height:46vh;overflow:auto}.closelist li{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:12px;background:var(--soft)}.closelist .nm{flex:1;font-weight:600}.closelist .seg2{display:inline-flex;gap:6px}.closelist .seg2 button{min-height:36px;padding:0 12px}.closelist .seg2 button[aria-pressed=true][data-cdec=g]{background:var(--cta);color:var(--ctaink);border-color:transparent}.closelist .seg2 button[aria-pressed=true][data-cdec=d]{background:var(--bad);color:var(--ctaink);border-color:transparent}@media(max-width:520px){.closelist li{flex-wrap:wrap}}</style></head>')
    open(f,"w",encoding="utf-8").write(s)
