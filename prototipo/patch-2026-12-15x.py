# 15/12 (x): menú lateral con "Ver análisis de informe" siempre visible; lleva al informe del candidato (abre el mejor si no hay uno abierto).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'.nvstep[data-nvs=inf]{display:none}body.solo .nvstep[data-nvs=inf]{display:flex}','')
    s=rep(s,'<span>Informe</span></button>','<span>Ver análisis de informe</span></button>')
    s=rep(s,'inf:()=>go($("report")),','inf:()=>{if(document.body.classList.contains("solo")){go($("report"));return}const b=document.querySelector("#compare tbody tr[data-fi]:not([hidden]) [data-sel][data-go]")||document.querySelector("#compare [data-sel][data-go]");if(b){b.click();setTimeout(()=>go($("report")),150)}},')
    open(f,"w",encoding="utf-8").write(s)
