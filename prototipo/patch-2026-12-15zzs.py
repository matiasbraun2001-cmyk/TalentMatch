import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('<button type="button" class="linkbtn" id="nvall">Marcar todas como leídas</button>','<button type="button" class="linkbtn" id="nvall">Marcar todas como leídas</button><button type="button" class="linkbtn nvdel" id="nvdel">Borrar notificaciones</button>')
rep('$("nvall").onclick=','$("nvdel").onclick=()=>{const L=nList();if(!L.length){nRefresh(false);return}cfmBox(`¿Borrar las ${L.length} notificaciones?`,"Se borran todas las notificaciones de la lista. No se puede deshacer.",`Borrar ${L.length}`,()=>{const all=nGet();all[nBox()]=[];ls.set("tm-notifs",all);nRefresh(false)})};\n$("nvall").onclick=')
rep('@media(prefers-reduced-motion:reduce){.pill{animation:none}','''#nvbell{background:linear-gradient(145deg,#FFF6D6,#F7DE8E)!important;border:1.5px solid #D9A526!important;color:#B07D0A!important;box-shadow:0 6px 16px -8px rgba(176,125,10,.7)!important;transition:transform .2s,box-shadow .2s}
#nvbell:hover{transform:translateY(-2px) scale(1.05);box-shadow:0 12px 22px -10px rgba(176,125,10,.8)!important}
#nvbell svg,#nvbell.nuevas svg{color:#B07D0A!important}
#nvbell.nuevas{animation:nvgold 2.4s ease-in-out infinite}@keyframes nvgold{0%,100%{box-shadow:0 0 0 0 rgba(217,165,38,.0),0 6px 16px -8px rgba(176,125,10,.7)}50%{box-shadow:0 0 0 7px rgba(217,165,38,.22),0 6px 16px -8px rgba(176,125,10,.7)}}
#nvpanel .nvdel{color:#B3261E!important;font-weight:700}
@media(prefers-reduced-motion:reduce){#nvbell.nuevas{animation:none}}
@media(prefers-reduced-motion:reduce){.pill{animation:none}''')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 05:20',s)
open(p,'w').write(s)
