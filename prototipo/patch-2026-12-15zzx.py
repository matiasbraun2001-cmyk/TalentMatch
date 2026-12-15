import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
# Etiquetas guardadas en versiones anteriores se descartan una sola vez (version 3)
rep('let ETQ=(()=>{const s=ls.get("tm-etiquetas");','let ETQ=(()=>{if(ls.get("tm-etiquetas-v")!==3){ls.set("tm-etiquetas",null);ls.set("tm-etiquetas-v",3)}const s=ls.get("tm-etiquetas");')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 06:25',s)
open(p,'w').write(s)
