# Pedido de Matias (9/12): sacar lo que quedaba del "visto bueno del líder"
# (botón "Avisarle al líder"). La evaluación del líder sigue en el informe.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep('${c?.evalTec?"":`<button type="button" data-vb="${sel}">Avisarle al líder</button>`}','')
rep('const su=`Visto bueno: ${c.name}','const su=`Evaluación técnica: ${c.name}')
open(p,"w",encoding="utf-8").write(s);print("ok",p)
