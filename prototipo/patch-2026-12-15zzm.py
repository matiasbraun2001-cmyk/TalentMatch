import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
# Guardar en las filas de No encajan
rep('''Darlo por cumplido</button>`:""}<button class="ghost" type="button" data-cdel="${i}">Borrar</button>`}</span></li>`};''','''Darlo por cumplido</button>`:""}<button class="gsave" type="button" data-csave="${i}">Guardar</button><button class="gdel" type="button" data-cdel="${i}">Borrar</button>`}</span></li>`};''')
# Los N que más encajan: recuadro cerrado que se abre al tocar
rep('''const html=`<div class="top5"><div class="row" style="justify-content:space-between;align-items:baseline"><h3 style="margin:0">''','''const html=`<details class="top5" id="top5d"${window.__tmT5?" open":""}><summary class="row" style="justify-content:space-between;align-items:baseline"><h3 style="margin:0">''')
rep('''de tu base de datos</span></div>${all.length?"":''','''de tu base de datos</span><span class="t5v"></span></summary>${all.length?"":''')
rep('''Es un orden sugerido. La decisión es tuya.</p></div>`;''','''Es un orden sugerido. La decisión es tuya.</p></details>`;''')
rep('''else el.insertAdjacentHTML("afterbegin",html)}''','''else el.insertAdjacentHTML("afterbegin",html);{const d=document.getElementById("top5d");if(d)d.addEventListener("toggle",()=>{window.__tmT5=d.open})}}''')
rep('#clist:empty{display:none}','#clist:empty{display:none}.top5>summary{list-style:none;cursor:pointer}.top5>summary::-webkit-details-marker{display:none}.top5 .t5v::after{content:"▾ Ver";font-weight:700;color:var(--c2,var(--ink));font-size:14px}.top5[open] .t5v::after{content:"▴ Cerrar"}#clist .gsave,#clistno .gsave{background:#e6f3ec;color:#1f6b4a;border:1px solid #9fd0b5;font-weight:700}#clist .gdel,#clistno .gdel{background:#fdeceb;color:#b3261e;border:1px solid #e3a9a4;font-weight:700}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 03:55',s)
open(p,'w').write(s)
