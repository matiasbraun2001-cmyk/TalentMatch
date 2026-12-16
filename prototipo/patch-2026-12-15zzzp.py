import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# Comparar solo cuando la persona toca el boton: se saca el aviso automatico de Nuvi
rep('function cmpHint(fi,order){clearTimeout(HINTT);','function cmpHint(fi,order){clearTimeout(HINTT);return;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 11:20',s)
open(p,'w').write(s)
