# 15/12 (za): sello de versión visible en el menú lateral, para confirmar que se está viendo la última.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<div class="nvfoot" id="nvfoot">','<div class="muted" id="verstamp" style="font-size:11px;padding:4px 12px;opacity:.7">Versión 15/12 · 01:45</div><div class="nvfoot" id="nvfoot">')
    open(f,"w",encoding="utf-8").write(s)
