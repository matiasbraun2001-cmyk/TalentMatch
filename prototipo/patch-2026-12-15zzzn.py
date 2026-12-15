import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# se saca el selector "Tono" de la devolucion: el tono sale solo del estado (Avanza o No avanza)
rep('<div class="row" style="gap:8px;margin-bottom:10px"><label class="estado" style="margin:0">Tono <select id="fbtone"><option value="sigue">Sigue en el proceso</option><option value="no">No sigue esta vez</option><option value="si">Fue seleccionada/o</option></select></label></div>','<select id="fbtone" hidden><option value="sigue">Sigue en el proceso</option><option value="no">No sigue esta vez</option><option value="si">Fue seleccionada/o</option></select>')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 10:35',s)
open(p,'w').write(s)
