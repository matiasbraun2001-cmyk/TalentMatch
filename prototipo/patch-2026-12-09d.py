# Pedido de Matias (9/12): los pasos del menú muestran siempre el número, sin tildes.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep('b.querySelector("i").textContent=b.classList.contains("ok")?"✓":b.querySelector("i").dataset.n||(b.querySelector("i").dataset.n=b.querySelector("i").textContent)',
    'b.querySelector("i").textContent=b.querySelector("i").dataset.n||(b.querySelector("i").dataset.n=b.querySelector("i").textContent)')
rep('i.dataset.n=String(n);if(!b.classList.contains("ok"))i.textContent=n','i.dataset.n=String(n);i.textContent=n')
open(p,"w",encoding="utf-8").write(s);print("ok",p)
