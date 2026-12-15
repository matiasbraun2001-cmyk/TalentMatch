# 15/12 (k): se saca el filtro "De dónde viene" del Tablero (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'${fltDD("org","De dónde viene",ORGO)}','')
    s=rep(s,',["org","De dónde viene"]]',']')
    s=rep(s,'if(FLT.org.length&&!FLT.org.includes(orgOf(c)))return false;','')
    open(f,"w",encoding="utf-8").write(s)
