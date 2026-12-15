# 15/12 (o): ventajas y desventajas una sola vez: el cuadro de arriba pasa a llamarse "Ventajas" / "Desventajas" y se saca el bloque repetido.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,">Lo mejor<",">Ventajas<");s=rep(s,">A mirar<",">Desventajas<")
    a=s.index('<div class="pros" style="margin:14px 0 4px">');b=s.index('<details class="more"><summary>Ver detalle por área, cursos y más</summary>')
    s=s[:a]+s[b:]
    open(f,"w",encoding="utf-8").write(s)
