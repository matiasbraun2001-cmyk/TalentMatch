# 15/12 (s): en el informe, "Ver notas de análisis" (desplegable) con las 5 ventajas más importantes del candidato para el puesto (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.ancard details.anote{background:var(--soft);border-radius:10px;padding:10px 12px;font-size:13.5px;margin-top:10px}.ancard details.anote summary{cursor:pointer;font-weight:600}.ancard details.anote ol{margin:8px 0 0;padding-left:20px;display:grid;gap:4px}
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    a=s.index('<div class="anote">Notas de análisis:')
    b=s.index('</div></div></div>`}',a)
    new='''<details class="anote"><summary>Ver notas de análisis</summary><p class="muted" style="margin:8px 0 0;font-size:12.5px">Las 5 ventajas más importantes para este puesto:</p><ol>${(prosCons(r).pros.slice(0,5).map(x=>`<li>${esc(x)}</li>`).join(""))||"<li>No se detectaron coincidencias claras con la búsqueda.</li>"}</ol></details>'''
    s=s[:a]+new+s[b+len('</div>'):]
    open(f,"w",encoding="utf-8").write(s)
