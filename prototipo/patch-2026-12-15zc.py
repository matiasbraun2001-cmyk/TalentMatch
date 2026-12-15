# 15/12 (zc): Chispa no dice "Carga lista" con los CV de ejemplo; "Cancelar" en el aviso No avanza deja a la persona como nueva.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'const n=burst.length,last=burst[n-1];burst=[];','const n=burst.length,last=burst[n-1],_ex=burst.every(x=>x&&x.ex);burst=[];if(_ex)return;')
    s=rep(s,'data-cdel="${i}">Borrar</button><button type="button" class="ghost" data-csave="${i}">Guardar para futuras búsquedas</button>${dev}${ver}','data-cdel="${i}">Borrar</button><button type="button" class="ghost" data-csave="${i}">Guardar para futuras búsquedas</button>${dev}${ver}<button type="button" class="ghost" data-estreset="${i}">Cancelar</button>')
    s=rep(s,'function avisoRow(i,nm){','document.addEventListener("click",e=>{const b=e.target.closest?.("[data-estreset]");if(!b)return;const c=cands[+b.dataset.estreset];if(!c)return;c.estado="Nuevo";render()});\nfunction avisoRow(i,nm){')
    open(f,"w",encoding="utf-8").write(s)
