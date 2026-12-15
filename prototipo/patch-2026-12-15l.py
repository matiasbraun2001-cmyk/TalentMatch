# 15/12 (l): sin "torta" (ni en el informe ni en las listas); resumen por área en su lugar; el orden de la lista se puede cambiar (también con nombres ocultos);
# etiquetas: RR. HH. también las edita y el filtro muestra todas las etiquetas.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.nsc{flex:none;min-width:44px;text-align:center;font:700 20px Sora,sans-serif}
.pareas h3{margin:14px 0 8px;font-size:16px}.prow{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:8px 0;border-top:1px solid var(--line);font-size:14px}.prow:first-of-type{border-top:0}
.prow b{font-family:Sora,sans-serif}.prow .pbar{grid-column:1/-1;height:5px;border-radius:99px;background:var(--soft);overflow:hidden}.prow .pbar i{display:block;height:100%;background:var(--ink);border-radius:99px}
.prow small{grid-column:1/-1;color:var(--mute);font-size:12.5px;line-height:1.35}
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    # sin torta en listas
    a=s.index("const nvRing=t=>{");b=s.index("\n",a)
    s=s[:a]+"const nvRing=t=>`<span class=\"nsc\">${notaTot(t)}</span>`;"+s[b:]
    s=rep(s,"${_ring(r.total)}","<span class=\"nsc\">${notaTot(r.total)}</span>")
    # informe: resumen por área en lugar de la torta
    a=s.index("${pie(r.parts,r.total)}<div class=\"pl\">");b=s.index("${r.prest?`<p class=\"fair\">El CV menciona el prestigio",a)
    new='''<div class="pareas"><h3>Resumen por área</h3>${CATS.map(c=>{const a=r.areas[c.id];const ok=a.matched.slice(0,3).map(esc).join(", "),no=a.missing.slice(0,3).map(esc).join(", ");return `<div class="prow"><span>${c.short}</span><b>${n10(a.score)}</b><div class="pbar"><i style="width:${pct(a.score)}"></i></div>${ok||no?`<small>${ok?"Tiene: "+ok:""}${ok&&no?" · ":""}${no?"Le falta: "+no:""}</small>`:""}</div>`}).join("")}${r.bonus?`<div class="prow"><span>Diferencial: cursos</span><b>+${r.bonus}</b></div>`:""}</div>'''
    s=s[:a]+new+s[b:]
    # orden: usar el nombre que se ve en pantalla
    s=rep(s,'FLT.ord==="nombre"?String(cands[+a.dataset.fi].name).localeCompare(String(cands[+b.dataset.fi].name),"es")','FLT.ord==="nombre"?(a.querySelector(".linkbtn")?.textContent||"").localeCompare(b.querySelector(".linkbtn")?.textContent||"","es")')
    # etiquetas
    s=rep(s,'const etqCan=()=>["admin","full"].includes(ROLE());','const etqCan=()=>["admin","full","rrhh"].includes(ROLE());')
    s=rep(s,".filter(x=>x[1]>0);if(!ts.length)continue;",";if(!ts.length)continue;")
    open(f,"w",encoding="utf-8").write(s)
