import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('<span class="dzchips"><i>PDF</i><i>TXT</i><i>hasta 50 por búsqueda</i></span>','<span class="muted dznorm">Subí solo los CV de las personas seleccionadas</span>')
rep('#drop.on .dzchips{display:none}','#drop.on .dznorm{display:none}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 04:20',s)
open(p,'w').write(s)
