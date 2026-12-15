import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# sin numeros ni tildes de pasos y sin barra de progreso
for n in "123":
    rep(f'<span class="agn" data-n="{n}">{n}</span>','')
rep('\n <div class="agsteps" id="agsteps"><i></i><i></i><i></i></div>','')
rep('<p class="aglab">1 · Cuándo</p>','<p class="aglab">Cuándo</p>')
rep('<p class="aglab">2 · Dónde</p>','<p class="aglab">Dónde</p>')
rep('<p class="aglab">3 · Avisar</p>','<p class="aglab">Avisar</p>')
# el JS ya no toca numeros ni barra
rep('document.querySelectorAll("#agsteps i").forEach((x,k)=>x.className=[s1,s2,s3][k]?"on":"");document.querySelectorAll(".agn").forEach((x,k)=>{const ok=[s1,s2,s3][k];x.classList.toggle("ok",ok);x.textContent=ok?"✓":String(k+1)});','')
# barra para subir y bajar dentro de la ventana, verde y siempre visible
css='''/* zzzl: la ventana de agendar se desplaza con barra verde visible */
#agm .mbox{max-height:min(92vh,100%);overflow-y:scroll!important;overflow-x:hidden;scrollbar-width:thin;scrollbar-color:#2F8A63 #E3F3EA}
#agm .mbox::-webkit-scrollbar{width:14px}#agm .mbox::-webkit-scrollbar-track{background:#E3F3EA;border-radius:99px;margin:14px 0}#agm .mbox::-webkit-scrollbar-thumb{background:#2F8A63;border-radius:99px;border:3px solid #E3F3EA}
.aghd{position:sticky;top:0;z-index:3;padding-bottom:20px}
.agsec{padding:18px 0}.agsteps,.agn{display:none!important}
'''
rep('.agf{display:grid;',css+'.agf{display:grid;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 10:05',s)
open(p,'w').write(s)
