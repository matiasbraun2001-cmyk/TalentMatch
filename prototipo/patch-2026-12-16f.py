# 16/12 (f): la demo no pregunta por el correo al entrar; etiqueta de versión
import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep('function openMailAsk(){if(!user||window.NV_SERVIDOR)return;','function openMailAsk(){if(!user||window.NV_SERVIDOR||window.__demo)return;')
rep('$("demogo").onclick=()=>{','$("demogo").onclick=()=>{window.__demo=true;')
rep('Versión 15/12 · 02:05','Versión 16/12 · 00:00')
open(p,'w').write(s)
