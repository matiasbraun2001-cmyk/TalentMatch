import sys,re
f=sys.argv[1];s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# Chispa abajo a la derecha (no tapa el menú ni el sello); el globo se abre hacia la izquierda
rep("body.nvb .mascot{left:16px;right:auto;bottom:118px;flex-direction:row-reverse}\nbody.nvb .mascot .bubble{border-radius:18px 18px 18px 6px}",
    "body.nvb .mascot{left:auto;right:18px;bottom:16px;flex-direction:row}")
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 02:05',s)
open(f,"w",encoding="utf-8").write(s)
