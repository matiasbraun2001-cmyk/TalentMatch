# Pedido de Matias (9/12): sacar el marco comparativo (tarjeta y botón de PDF).
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep('<div class="row" style="margin-top:12px"><button class="cta" type="button" data-pdf="all">Descargar marco comparativo (PDF)</button><button type="button" id="savehist">Guardar en el historial</button></div>','<button type="button" id="savehist" hidden>Guardar en el historial</button>')
rep('</style>','#marco{display:none!important}\n</style>',1)
open(p,"w",encoding="utf-8").write(s);print("ok",p)
# (h2) Sin marco ni IA, el recuadro "ranking IA revisado" no aplica
s=open(p,encoding="utf-8").read()
rep('<div><b>${ai?.revision?"Sí":"No"}</b><span>ranking IA revisado</span></div>','')
open(p,"w",encoding="utf-8").write(s);print("ok2")
