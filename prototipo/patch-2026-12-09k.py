# 9/12 (k): "Los 5 que más encajan" solo muestra 7 o más; sin CV repetidos
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,''' const all=[...mine,...base].sort((a,b)=>b.score-a.score).slice(0,5);if(all.length<2)return;''',
''' const same=t=>norm(String(t||"")).replace(/\\s+/g," ").trim();const seen=new Set(cands.map(c=>same(c.text)));
 const baseU=base.filter(x=>{const t=same(poolItems.find(y=>y.id===x.id)?.text);if(seen.has(t))return false;seen.add(t);return true});
 const every=[...mine,...baseU].sort((a,b)=>b.score-a.score);const ok=every.filter(x=>x.score>=70);const all=ok.slice(0,5);const low=every.length-ok.length;''')
    s=rep(s,'''<h3 style="margin:0">Los ${all.length} que más encajan</h3><span class="muted">Mezcla esta búsqueda y tu base de datos · nadie queda descartado</span></div><ol>''',
'''<h3 style="margin:0">${all.length>1?`Los ${all.length} que más encajan`:all.length?"El que más encaja":"Todavía nadie llega a 7"}</h3><span class="muted">Solo los que tienen 7 o más · de esta búsqueda y de tu base de datos</span></div>${all.length?"":`<p class="muted" style="margin:8px 0 0">Ningún CV llega a 7 con esta búsqueda. Probá sumar más CV o revisá el texto del aviso.</p>`}<ol>''')
    s=rep(s,'''<p class="muted" style="margin:8px 0 0;font-size:13px">Es un orden sugerido, de 1 a 10. La decisión es tuya.</p></div>`;''',
'''<p class="muted" style="margin:8px 0 0;font-size:13px">${low?`${low} ${low==1?"CV no llega":"CV no llegan"} a 7 y no ${low==1?"aparece":"aparecen"} acá. No se borra nadie: siguen en el tablero y en tu base de datos. `:""}Es un orden sugerido. La decisión es tuya.</p></div>`;''')
    # no sumar dos veces el mismo CV desde la base
    s=rep(s,'if(cands.some(c=>c.poolId===x.id))return info(`${x.name} ya está en esta búsqueda.`);',
            'if(cands.some(c=>c.poolId===x.id||norm(String(c.text||"")).replace(/\\s+/g," ").trim()===norm(String(x.text||"")).replace(/\\s+/g," ").trim()))return info(`${x.name} ya está en esta búsqueda.`);')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)
