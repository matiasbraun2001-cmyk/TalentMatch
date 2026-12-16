# 9/12 (q): sacar el botón "Descargar informe" del informe de cada candidato (pedido de Matias)
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<button class="cta" type="button" data-pdf="one">Descargar informe</button>','')
    s=rep(s,'<button type="button" data-pdf="one">Descargar informe</button>','')
    open(f,"w",encoding="utf-8").write(s)
