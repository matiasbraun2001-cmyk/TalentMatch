# 15/12 (q): en el informe el CV se ve también con el modo ciego (sin nombre, correo ni teléfono).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'${BLIND?"El CV está oculto en modo ciego.":esc(cands[sel].text||"")}','${esc(BLIND?mLabel(mScrub(sel)).replace(/\\b(?:github|linkedin|gitlab)\\.com\\/\\S+/gi,\"[link]\"):(cands[sel].text||""))}')
    open(f,"w",encoding="utf-8").write(s)
