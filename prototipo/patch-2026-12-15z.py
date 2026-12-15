# 15/12 (z): "Guardar para futuras búsquedas" también en el aviso No avanza (queda además en el informe); los CV que no encajan tienen "Ver informe".
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'data-cdel="${i}">Borrar</button>${dev}${ver}','data-cdel="${i}">Borrar</button><button type="button" class="ghost" data-csave="${i}">Guardar para futuras búsquedas</button>${dev}${ver}')
    s=rep(s,':`<button type="button" data-cvver="${i}">Ver CV</button><button class="cta" type="button" data-csave="${i}">',':`<button type="button" class="ghost" data-sel="${i}" data-go="1">Ver informe</button><button type="button" data-cvver="${i}">Ver CV</button><button class="cta" type="button" data-csave="${i}">')
    open(f,"w",encoding="utf-8").write(s)
