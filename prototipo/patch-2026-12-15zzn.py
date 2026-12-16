import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('<span class="muted">Archivos PDF o TXT · hasta 50 por búsqueda</span></span><span class="fake">','<span class="dzchips"><i>PDF</i><i>TXT</i><i>hasta 50 por búsqueda</i></span><span class="muted dzdrag">Los leemos de a uno y vas viendo cómo avanza</span></span><span class="fake">')
rep('@media(prefers-reduced-motion:reduce){#drop.drop,#drop .dzi,#drop .dzi svg{animation:none!important}}','''@keyframes dzring{0%{transform:scale(.9);opacity:.55}100%{transform:scale(1.9);opacity:0}}
#drop .dzi{position:relative;overflow:visible}#drop .dzi::before,#drop .dzi::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid rgba(47,138,99,.45);animation:dzring 2.8s ease-out infinite;pointer-events:none}#drop .dzi::after{animation-delay:1.4s}
#drop.drop{border-color:rgba(47,138,99,.55)!important}
#drop .dzchips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}#drop .dzchips i{font-style:normal;background:#E7EFE9;color:#2A5A49;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:700}
#drop .fake{box-shadow:0 6px 16px -6px rgba(15,76,64,.55)}
#drop .dzdrag{display:none}
#drop.on{background:#E6F3EC!important;animation:none!important;border-color:#2F8A63!important;transform:scale(1.015)}
#drop.on .dzt b{font-size:0}#drop.on .dzt b::after{content:"Soltá acá los archivos";font-size:20px}#drop.on .dzchips{display:none}#drop.on .dzdrag{display:block}
@media(prefers-reduced-motion:reduce){#drop.drop,#drop .dzi,#drop .dzi svg,#drop .dzi::before,#drop .dzi::after{animation:none!important}}''')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 04:10',s)
open(p,'w').write(s)
