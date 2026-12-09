# 9/12 (l): en cada CV que no llega a 7: "No encaja con esta búsqueda" + Guardar para futuras búsquedas / Borrar (decide una persona)
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'''"Mejor encaje":"Puesto "+(_pos[i]+1)}</span></span></span><span class="nvbars">''',
'''"Mejor encaje":"Puesto "+(_pos[i]+1)}</span></span></span>${_rs[i].total<70?`<div class="nofit" role="group" aria-label="No encaja con esta búsqueda"><b>No encaja con esta búsqueda</b><span>Tiene ${notaTot(_rs[i].total)} y el mínimo es 7. ¿Qué hacemos con este CV?</span><span class="row" style="gap:6px"><button type="button" class="cta" data-nofitsave="${i}">Guardar para futuras búsquedas</button><button type="button" class="ghost" data-nofitdel="${i}">Borrar</button></span></div>`:""}<span class="nvbars">''')
    s=rep(s,'.top5{margin-top:16px;','.nofit{display:grid;gap:6px;margin:8px 0;padding:10px 12px;border-radius:14px;background:color-mix(in srgb,var(--warn,#d9822b) 12%,var(--card));border:1px solid color-mix(in srgb,var(--warn,#d9822b) 45%,transparent);font-size:14px}.nofit b{font-size:14.5px}.nofit button{min-height:38px;font-size:13.5px}body[data-role=admin] .nofit .row,body[data-role=lider] .nofit{display:none!important}\n.top5{margin-top:16px;')
    s=rep(s,'''document.addEventListener("click",async e=>{const sv=e.target.closest("[data-poolsave]");''',
'''document.addEventListener("click",async e=>{const nf=e.target.closest("[data-nofitsave],[data-nofitdel]");if(nf){if(ROLE()!=="rrhh"&&ROLE()!=="full")return;const i=+(nf.dataset.nofitsave??nf.dataset.nofitdel);const c=cands[i];if(!c)return;const nm=BLIND?alias(i):c.name;
  if(nf.dataset.nofitdel!=null&&nf.dataset.sure!=="1"){nf.dataset.sure="1";nf.textContent="¿Seguro? Tocá de nuevo";setTimeout(()=>{if(nf.isConnected){nf.dataset.sure="";nf.textContent="Borrar"}},4000);return}
  const save=nf.dataset.nofitsave!=null;if(save&&!c.poolId){nf.disabled=true;await poolSave(c,true);if(!c.poolId){nf.disabled=false;return}}
  const k=cands.indexOf(c);if(k>=0)cands.splice(k,1);picked=false;focus=false;if(sel>=cands.length)sel=Math.max(0,cands.length-1);legalLog(user?.email||"",(save?"no-encaja-guardado:":"no-encaja-borrado:")+c.name);render();
  info(save?`Listo: guardé a ${nm} en la base de datos para futuras búsquedas y lo saqué de esta.`:`Listo, borré el CV de ${nm}.`);return}
 const sv=e.target.closest("[data-poolsave]");''')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)

# (l2) texto al pie del recuadro
A='${low?`${low} ${low==1?"CV no llega":"CV no llegan"} a 7 y no ${low==1?"aparece":"aparecen"} acá. No se borra nadie: siguen en el tablero y en tu base de datos. `:""}'
B='${low?`${low} ${low==1?"CV no llega":"CV no llegan"} a 7 y no ${low==1?"aparece":"aparecen"} acá. En Cargar CV, en la tarjeta de cada uno, elegís si guardarlo para futuras búsquedas o borrarlo. `:""}'
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,A,B);open(f,"w",encoding="utf-8").write(s)
