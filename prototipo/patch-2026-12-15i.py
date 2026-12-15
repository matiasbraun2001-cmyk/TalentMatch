# 15/12 (i): etiqueta de encaje según la nota: 7 o más "Mejor encaje", de 5 a menos de 7 "Encaje parcial", menos de 5 "No encaja" (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.enc{display:inline-block;margin-left:8px;font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:99px;white-space:nowrap;vertical-align:middle;background:color-mix(in srgb,var(--c) 16%,var(--card));color:var(--ink);border:1px solid color-mix(in srgb,var(--c) 45%,transparent)}
.enc.ok{--c:var(--ok,#2e7d5b)}.enc.par{--c:var(--warn,#d9822b)}.enc.no{--c:var(--bad,#c0392b)}
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    s=rep(s,"function render(){\n search=computeSearch();","const encK=t=>t>=70?"+'"ok"'+":t>=50?"+'"par"'+":"+'"no"'+";const encL=t=>({ok:"+'"Mejor encaje"'+",par:"+'"Encaje parcial"'+",no:"+'"No encaja"'+"})[encK(t)];const encB=t=>`<span class=\"enc ${encK(t)}\">${encL(t)}</span>`;\nfunction render(){\n search=computeSearch();")
    s=rep(s,'${ok?"":"No encaja con esta búsqueda · "}','${ok?"":encL(r.total)+" · "}')
    s=rep(s,'data-sel="${i}" data-go="1">${esc(rs[i].name)}</button></td>','data-sel="${i}" data-go="1">${esc(rs[i].name)}</button>${encB(rs[i].total)}</td>')
    open(f,"w",encoding="utf-8").write(s)
