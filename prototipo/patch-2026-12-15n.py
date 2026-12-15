# 15/12 (n): al enfocar un candidato: "Perfil para esta búsqueda" siempre abierto y ventajas/desventajas resumidas (máx. 3) a la vista; el detalle largo queda en "Ver detalle".
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<details class="more perfbox"${perfOpen?" open":""}>','<details class="more perfbox" open>')
    a=s.index('<details class="more"${focus?" open":""}><summary>Ver ventajas, desventajas y detalle por área</summary>')
    p0=s.index('<div class="pros" style="margin-top:12px">',a)
    p1=s.index('<h3 style="margin-top:16px">Por área</h3>',p0)
    pros=s[p0:p1]
    assert pros.count("pros.map")==1 and pros.count("cons.map")==1
    pros=pros.replace("pros.map","pros.slice(0,3).map").replace("cons.map","cons.slice(0,3).map").replace('style="margin-top:12px"','style="margin:14px 0 4px"')
    head='<details class="more"${focus?" open":""}><summary>Ver ventajas, desventajas y detalle por área</summary>'
    s=s[:a]+pros+'<details class="more"><summary>Ver detalle por área, cursos y más</summary>'+s[p1:]
    open(f,"w",encoding="utf-8").write(s)
