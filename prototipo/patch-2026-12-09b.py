# Pedido de Matias (9/12): sacar la columna "Líder" (Pedir/Avisar) del tablero y
# la tarjeta "Criterios de RR. HH." del panel de búsqueda.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep('<th>Líder</th>','')
rep('<td data-l="Líder">${cands[i].evalTec?etecTag(cands[i]):`<button type="button" class="linkbtn" data-vb="${i}">Avisar</button>`}</td>','')
rep('#dmailoff,#savehist,#hsave{display:none!important}','#dmailoff,#savehist,#hsave,#critcard{display:none!important}')
open(p,"w",encoding="utf-8").write(s);print("ok",p)
