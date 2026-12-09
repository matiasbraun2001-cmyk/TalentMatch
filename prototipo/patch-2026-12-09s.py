# 9/12 (s), pedido de Matias:
# 1) La base de datos para futuras búsquedas arranca vacía: se borran una sola vez los CV que ya estaban guardados
#    (eran pruebas). Desde ahí, solo entra lo que la persona decide guardar.
# 2) Se saca del informe del candidato el botón "Guardar en la base de datos" (Agendar y Escribir devolución quedan).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<div class="row" style="gap:8px;margin-top:12px"><button type="button" data-agendar="${sel}">${iv?`Entrevista: ${esc(fmtIv(iv))}`:"Agendar entrevista"}</button><button type="button" data-devol="${sel}">Escribir devolución</button>${c?(c.poolId?`<span class="tag" style="--k:var(--ok)">En la base de datos</span>`:`<button type="button" data-poolsave="${sel}">Guardar en la base de datos</button>`):""}</div></div>`}',
            '<div class="row" style="gap:8px;margin-top:12px"><button type="button" data-agendar="${sel}">${iv?`Entrevista: ${esc(fmtIv(iv))}`:"Agendar entrevista"}</button><button type="button" data-devol="${sel}">Escribir devolución</button></div></div>`}')
    s=rep(s,'async function poolLoad(){try{const st=await histStore();poolItems=(await st.list()).filter(x=>x.kind==="pool");poolLoaded=true}',
            'async function poolLoad(){try{const st=await histStore();poolItems=(await st.list()).filter(x=>x.kind==="pool");'
            'if(!ls.get("tm-poolvacia-0912")){for(const x of poolItems)await st.del(x.id).catch(()=>{});poolItems=[];ls.set("tm-poolvacia-0912",1)}poolLoaded=true}')
    s=rep(s,'Todavía no hay CV guardados. Cuando cargues CV propios, tocá “Guardar en la base de datos” en el informe de cada candidato o al cerrar la búsqueda.',
            'Todavía no hay CV guardados. Vos decidís cuáles guardar: con “Guardar para futuras búsquedas” en los que no encajan, o al cerrar la búsqueda.')
    open(f,"w",encoding="utf-8").write(s)
