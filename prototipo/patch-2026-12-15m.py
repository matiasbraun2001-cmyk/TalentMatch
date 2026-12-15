# 15/12 (m): el informe muestra solo a la persona elegida: se saca la fila con todos los candidatos (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'''<div class="tabs" role="group" aria-label="Elegir candidato">${(lastOrder.length===cands.length?lastOrder:cands.map((c,i)=>i)).map(i=>`<button type="button" data-sel="${i}" aria-pressed="${i===sel}">${esc(cands[i].name)}</button>`).join("")}</div>''','')
    open(f,"w",encoding="utf-8").write(s)
