# 10/12 (a): "Ver CV" en cada CV que no encaja con la búsqueda (pedido de Matias), al lado de Guardar y Borrar.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,':`<button class="cta" type="button" data-nofitsave="${i}">',':`<button type="button" data-cvver="${i}">Ver CV</button><button class="cta" type="button" data-nofitsave="${i}">')
    open(f,"w",encoding="utf-8").write(s)
