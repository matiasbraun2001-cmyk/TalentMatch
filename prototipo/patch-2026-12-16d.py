# 16/12 (d): subtítulo coherente en "Los N que más encajan", pestañas del historial en oscuro, animaciones suaves al abrir ventanas
import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep('<span class="muted">Cumplen los excluyentes · de esta búsqueda y de tu base de datos</span>','<span class="muted">${all.some(x=>x.f.g==="ok")?"Cumplen los excluyentes":"Les falta confirmar algo"} · de esta búsqueda y de tu base de datos</span>')
css='''/* 16/12 (d) */
:root[data-mode=dark] .htabs button{background:color-mix(in srgb,var(--dt) 8%,var(--card));color:var(--ink);border-color:color-mix(in srgb,var(--dt) 35%,transparent)}
:root[data-mode=dark] .htabs button[aria-selected=true]{background:color-mix(in srgb,var(--dt) 26%,var(--card));color:var(--ink);border-color:var(--dt)}
@keyframes nvpop{from{opacity:0;transform:translateY(10px) scale(.98)}to{opacity:1;transform:none}}
@keyframes nvslide{from{opacity:0;transform:translateX(24px)}to{opacity:1;transform:none}}
.modal:not([hidden]) .mbox{animation:nvpop .22s ease both}
aside.panel:not([hidden]){animation:nvslide .24s ease both}
.hero,#compare{animation:nvpop .35s ease both}
@media(prefers-reduced-motion:reduce){.modal:not([hidden]) .mbox,aside.panel,.hero,#compare{animation:none!important}}
'''
i=s.rindex('</style>');s=s[:i]+css+s[i:]
open(p,'w').write(s)
