# 9/12 (o): lista compacta (una línea por CV); arriba los que encajan (7 o más), abajo grupo cerrado "No encajan con esta búsqueda (N)"
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    a=s.index('$("clist").innerHTML=cands.map((c,i)=>`<li style="order:${_pos[i]}"')
    b=s.index('\n +queue.map((q,i)=>q.stage==="err"',a)
    s=s[:a]+r'''const _row=(i,k,ok)=>{const c=cands[i],r=_rs[i];return `<li class="crow${ok&&k===0?" nvtop":""}${c.fresh?" rise":""}" style="order:${k}"><span class="cpos">${_ord.indexOf(i)+1}</span>${_ring(r.total)}<span class="cnm"><span class="nm">${esc(c.name)}</span>${ok&&k===0?'<span class="ctag">Mejor encaje</span>':""}<small>${ok?"":"No encaja con esta búsqueda · "}${esc(top5Why(r))}${c.test?" · con prueba técnica":""}</small></span><span class="cbt">${ok?`<button class="cta" type="button" data-sel="${i}" data-go="1">Ver análisis</button><button class="ghost" type="button" data-del="${i}" aria-label="Quitar ${esc(c.name)}">Quitar</button>`:`<button class="cta" type="button" data-nofitsave="${i}">Guardar para futuras búsquedas</button><button class="ghost" type="button" data-nofitdel="${i}">Borrar</button>`}</span></li>`};
 const _fit=_ord.filter(i=>_rs[i].total>=70),_low=_ord.filter(i=>_rs[i].total<70);
 {let g=$("clistno");if(!g){g=document.createElement("details");g.id="clistno";$("clist").after(g);g.addEventListener("toggle",()=>{window.__tmNoOpen=g.open})}
  g.hidden=!_low.length;g.open=!!window.__tmNoOpen;g.innerHTML=_low.length?`<summary><span>No encajan con esta búsqueda (${_low.length})</span><span class="cver"></span></summary><p class="muted">Tienen menos de 7. Elegí con cada uno: guardarlo para futuras búsquedas o borrarlo. La app no borra nada sola.</p><ul class="clow">${_low.map((i,k)=>_row(i,k,false)).join("")}</ul>`:""}
 $("clist").innerHTML=(cands.length?`<li class="chead"><b>${_fit.length?"Encajan con esta búsqueda":"Todavía nadie llega a 7 con esta búsqueda"}</b><span class="muted">${_fit.length?`${_fit.length} CV · 7 o más`:"Sumá más CV o revisá el texto del aviso"}</span></li>`:"")+_fit.map((i,k)=>_row(i,k,true)).join("")'''+s[b:]
    s=rep(s,'.dbask{display:grid;',r'''#clist{display:block;background:var(--card);border-radius:20px;padding:4px 18px;box-shadow:var(--sh)}#clist:empty{display:none}
#clist li,#clistno li{display:flex;align-items:center;gap:12px;background:none;box-shadow:none;border-radius:0;padding:10px 2px;border-top:1px solid var(--line);font-size:14px}
#clist li:first-child{border-top:0}#clist li.chead{justify-content:space-between;align-items:baseline;padding:12px 2px 8px}#clist li.chead b{font-size:17px}
#clist li.nvtop{box-shadow:none!important}.crow .cpos{width:22px;text-align:right;color:var(--mute);font-size:13px;flex:none}.crow .nvring{width:44px;height:44px}.crow .nvring text{font-size:17px}
.crow .cnm{flex:1;min-width:0}.crow .cnm .nm{font-weight:700;font-size:15px}.crow .cnm small{display:block;color:var(--mute);font-size:13px}
.crow .ctag{margin-left:8px;font-size:11.5px;padding:2px 8px;border-radius:99px;background:color-mix(in srgb,var(--ok,#2e7d5b) 15%,var(--card));font-weight:600;white-space:nowrap}
.crow .cbt{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}.crow .cbt button{min-height:38px;font-size:13.5px;white-space:nowrap}
#clistno{margin-top:12px;border:1px solid color-mix(in srgb,var(--warn,#d9822b) 40%,transparent);background:color-mix(in srgb,var(--warn,#d9822b) 7%,var(--card));border-radius:20px;padding:12px 18px}#clistno[hidden]{display:none}
#clistno summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;font-weight:700;font-size:16px}#clistno summary::-webkit-details-marker{display:none}
#clistno .cver::after{content:"▼ Ver";color:var(--c2,var(--ink));font-size:14px}#clistno[open] .cver::after{content:"▲ Cerrar"}#clistno p{margin:6px 0 4px;font-size:13.5px}.clow{list-style:none;margin:0;padding:0}.clow li:first-child{border-top:0!important}
@media(max-width:700px){.crow{flex-wrap:wrap}.crow .cbt{width:100%;justify-content:flex-start;padding-left:34px}}
body[data-role=admin] #clistno .cbt{display:none}
.dbask{display:grid;''')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)

# (o2) modo ciego también en el grupo "No encajan"
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,'<span class="nm">${esc(c.name)}</span>${ok&&k===0?','<span class="nm">${esc(BLIND?alias(i):c.name)}</span>${ok&&k===0?');open(f,"w",encoding="utf-8").write(s)
