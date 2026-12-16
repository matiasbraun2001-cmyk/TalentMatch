# 9/12 (m): la pilita de base de datos de cada CV pregunta: Guardar en la base de datos / Descartar CV
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<button class="dbb" type="button" data-poolsave="${i}" title="Guardar en la base de datos (el candidato ya dio su consentimiento)" aria-label="Guardar ${esc(c.name)} en la base de datos">',
            '<button class="dbb" type="button" data-dbask="${i}" aria-expanded="false" title="Guardar o descartar este CV" aria-label="Guardar o descartar el CV de ${esc(c.name)}">')
    a='stroke="currentColor" stroke-width="1.9"/></svg></button>`}</span></li>`).join("")'
    s=rep(s,a,a.replace('}</span></li>`','}</span>${c.poolId?"":`<div class="dbask" hidden data-dbaskp="${i}"><b>¿Qué hacemos con este CV?</b><span class="row" style="gap:6px"><button type="button" class="cta" data-poolsave="${i}">Guardar en la base de datos</button><button type="button" class="ghost" data-nofitdel="${i}">Descartar CV</button></span></div>`}</li>`'))
    s=rep(s,'.nofit{display:grid;','.dbask{display:grid;gap:8px;margin-top:8px;padding:10px 12px;border-radius:14px;background:var(--soft);border:1px solid var(--line);font-size:14px}.dbask[hidden]{display:none}.dbask button{min-height:38px;font-size:13.5px}body[data-role=admin] .dbask{display:none!important}\n.nofit{display:grid;')
    s=rep(s,'''document.addEventListener("click",async e=>{const nf=e.target.closest("[data-nofitsave],[data-nofitdel]");''',
'''document.addEventListener("click",async e=>{const da=e.target.closest("[data-dbask]");if(da){const p=document.querySelector(`[data-dbaskp="${da.dataset.dbask}"]`);if(p){p.hidden=!p.hidden;da.setAttribute("aria-expanded",String(!p.hidden))}return}
 const nf=e.target.closest("[data-nofitsave],[data-nofitdel]");''')
    s=rep(s,'''if(nf.dataset.nofitdel!=null&&nf.dataset.sure!=="1"){nf.dataset.sure="1";nf.textContent="¿Seguro? Tocá de nuevo";setTimeout(()=>{if(nf.isConnected){nf.dataset.sure="";nf.textContent="Borrar"}},4000);return}''',
'''if(nf.dataset.nofitdel!=null&&nf.dataset.sure!=="1"){nf.dataset.sure="1";nf.dataset.lbl=nf.textContent;nf.textContent="¿Seguro? Tocá de nuevo";setTimeout(()=>{if(nf.isConnected){nf.dataset.sure="";nf.textContent=nf.dataset.lbl||"Borrar"}},4000);return}''')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)
