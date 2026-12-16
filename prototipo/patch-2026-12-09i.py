# 9/12 (i): base de datos en un clic (sin subir PDF) + recuadro "Los 5 que más encajan"
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    # 1) guardar con un clic tambien los CV de ejemplo (en el prototipo) desde el informe y la lista
    s=rep(s,'${c&&!c.ex?(c.poolId?','${c?(c.poolId?')
    s=rep(s,'Quitar</button>${c.ex?"":c.poolId?','Quitar</button>${c.poolId?')
    s=rep(s,'${c.ex||c.poolId?"":` draggable','${c.poolId?"":` draggable')
    s=rep(s,'if(e.target.id==="poolall"){const l=cands.filter(c=>!c.ex&&!c.poolId);if(!l.length)return info("Todos los CV propios de esta búsqueda ya están en la base. Los de ejemplo no se guardan.");',
            'if(e.target.id==="poolall"){const l=cands.filter(c=>!c.poolId);if(!l.length)return info("Todos los CV de esta búsqueda ya están en la base de datos.");')
    s=rep(s,'const own=cands.filter(c=>!c.ex&&!c.poolId).length;','const own=cands.filter(c=>!c.poolId).length;')
    # sin subir PDF a la base: fuera la zona "Soltá acá para la base de datos"
    s=rep(s,'#metrics,#report .pl,#dbadd,','#dropov [data-z=pool],#metrics,#report .pl,#dbadd,')
    # 2) Los 5 que más encajan
    a=s.index('function renderSug(){'); b=s.index('const MOUTH=',a)
    s=s[:a]+r'''function top5Why(r){const t=r.areas?.tec;const m=(t?.matched||[]).map(x=>typeof x==="string"?x:(x?.label||x?.name||"")).filter(Boolean);
 const miss=(t?.missing||[]).length;const best=CATS.filter(c=>r.areas?.[c.id]).sort((x,y)=>r.areas[y.id].score-r.areas[x.id].score)[0];
 return (m.length?"Tiene "+m.slice(0,3).join(", "):"Fuerte en "+(best?.short||"").toLowerCase())+(miss?` · le ${miss==1?"falta 1 requisito":"faltan "+miss+" requisitos"}`:" · cumple los requisitos técnicos")}
function renderSug(){const el=$("compare");if(!el||!user||!cands.length)return;
 const mine=cands.map((c,i)=>{const r=analyze(c,search,W);return{k:"c",i,name:BLIND?alias(i):c.name,score:r.total,why:top5Why(r)}});
 const base=(poolLoaded?poolItems:[]).filter(x=>!cands.some(c=>c.poolId===x.id)).map((x,j)=>{const r=analyze({name:x.name,text:x.text},search,W);return{k:"p",id:x.id,name:x.name,score:r.total,why:top5Why(r)}});
 const all=[...mine,...base].sort((a,b)=>b.score-a.score).slice(0,5);if(all.length<2)return;
 let bn=0;const nm=x=>x.k==="p"&&BLIND?"Perfil de la base "+(++bn):x.name;
 const html=`<div class="top5"><div class="row" style="justify-content:space-between;align-items:baseline"><h3 style="margin:0">Los ${all.length} que más encajan</h3><span class="muted">Mezcla esta búsqueda y tu base de datos · nadie queda descartado</span></div><ol>${all.map(x=>`<li><span class="t5n">${notaTot(x.score)}</span><span class="t5b"><b>${esc(nm(x))}</b> <span class="t5s">${x.k==="c"?"En esta búsqueda":"De tu base de datos"}</span><br><span class="muted">${esc(x.why)}</span></span>${x.k==="c"?`<button type="button" class="ghost" data-sel="${x.i}" data-go="1">Ver informe</button>`:`<button type="button" class="cta" data-pooladd="${esc(x.id)}">Sumar a esta búsqueda</button>`}</li>`).join("")}</ol><p class="muted" style="margin:8px 0 0;font-size:13px">Es un orden sugerido, de 1 a 10. La decisión es tuya.</p></div>`;
 const p=el.querySelector(":scope>p");if(p)p.insertAdjacentHTML("afterend",html);else el.insertAdjacentHTML("afterbegin",html)}
'''+s[b:]
    s=rep(s,'.sugpool{margin-top:14px;','.top5{margin-top:16px;padding:14px 16px;border-radius:18px;background:var(--soft);border:1px solid var(--line)}.top5 ol{list-style:none;margin:10px 0 0;padding:0}.top5 li{display:flex;gap:12px;align-items:center;padding:8px 0;border-top:1px solid var(--line)}.top5 li:first-child{border-top:0}.top5 .t5b{flex:1;min-width:0}.top5 .t5n{min-width:44px;text-align:center;font-weight:800;font-size:18px;color:var(--c2)}.top5 .t5s{font-size:12px;padding:2px 8px;border-radius:99px;background:var(--card);border:1px solid var(--line);white-space:nowrap}.top5 button{white-space:nowrap}body[data-role=lider] .top5,body[data-role=admin] .top5{display:none!important}\n.sugpool{margin-top:14px;')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)
