# Pedido de Matias (9/12): el menú de pasos sin números ni tildes, solo los nombres.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep('</style>','''/* Pasos solo con nombre (2026-12-09e) */
.nvstep i{display:none!important}
@media(max-width:900px){#nvside nav{overflow-x:auto;justify-content:flex-start!important;gap:4px}#nvside nav::before{display:none}.nvstep span{display:inline!important;font-size:13px}.nvstep{padding:6px 10px!important;border-radius:999px}.nvstep.on{background:var(--soft)!important}#nvcur{display:none!important}}
</style>''',1)
open(p,"w",encoding="utf-8").write(s);print("ok",p)
