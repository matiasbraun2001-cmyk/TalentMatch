import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# sin botones flotantes de subir y bajar en el desplegable de Etiquetas
rep('<div class="lside"><button type="button" data-fscr="-1" aria-label="Subir" title="Subir">▲</button><button type="button" data-fscr="1" aria-label="Bajar" title="Bajar">▼</button></div>','')
css='''/* zzzm: barras de desplazamiento verdes en los desplegables, sin flechas grises */
.fmenu,.fsc{scrollbar-width:thin;scrollbar-color:#2F8A63 transparent}
.fmenu::-webkit-scrollbar,.fsc::-webkit-scrollbar{width:10px}.fmenu::-webkit-scrollbar-track,.fsc::-webkit-scrollbar-track{background:#E3F3EA;border-radius:99px;margin:8px 0}
.fmenu::-webkit-scrollbar-thumb,.fsc::-webkit-scrollbar-thumb{background:#2F8A63;border-radius:99px;border:2px solid #E3F3EA}
.fmenu::-webkit-scrollbar-button,.fsc::-webkit-scrollbar-button,#agm .mbox::-webkit-scrollbar-button{display:none;width:0;height:0}
.lside{display:none!important}
'''
rep('.fmenu.fm-etq{left:auto!important;right:0}',css+'.fmenu.fm-etq{left:auto!important;right:0}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 10:20',s)
open(p,'w').write(s)
