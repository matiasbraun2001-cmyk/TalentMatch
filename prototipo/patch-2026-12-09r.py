# 9/12 (r): logo nuevo de NUVORA (opción T, aprobado por Matias). Símbolo completo en la portada y el inicio,
# símbolo simple (arco y flecha) en la barra, el menú y el favicon. Nombre en Sora SemiBold pasado a trazos.
# Los trazos salen de docs/marca/logo-2026-12-09/svg/datos.json (generar.py).
import sys, re, json, os, urllib.parse
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../docs/marca/logo-2026-12-09/svg/datos.json")))
WM=D["wordmark_path"]
A='style="stroke:var(--nv-arco)"'; O='var(--nv-oro)'
FULL=('<svg viewBox="110 274 266 240" aria-hidden="true" class="nvsym nvfull" style="aspect-ratio:266/240">'
 f'<path d="M164.5 491V372a78 78 0 0 1 156 0v119" fill="none" {A} stroke-width="32"/>'
 '<path d="M242.5 476V352" style="stroke:var(--nv-luz)" stroke-width="7.5"/>'
 f'<path d="M242.5 312L261 354H224z" style="fill:{O}"/>'
 f'<g style="stroke:{O}" stroke-linecap="round" stroke-width="7"><path d="M117 417l26-9M368 417l-26-9M177 486l12-21M308 486l-12-21"/><path d="M242.5 478v26" stroke-width="9"/></g>'
 f'<path d="M242.5 479L225 509M242.5 479L260 509" style="stroke:{O}" stroke-width="4"/></svg>')
SIMPLE=('<svg viewBox="156 286 174 210" aria-hidden="true" class="nvsym nvsimple" style="aspect-ratio:174/210">'
 f'<path d="M164.5 492V372a78 78 0 0 1 156 0v120" fill="none" {A} stroke-width="34"/>'
 f'<path d="M242.5 482V348" style="stroke:{O}" stroke-width="15" stroke-linecap="round"/>'
 f'<path d="M242.5 304L268 356H217z" style="fill:{O};stroke:{O}" stroke-width="4" stroke-linejoin="round"/></svg>')
WMSVG=('<svg class="nvwm" viewBox="494 314 672 118" role="img" aria-label="NUVORA">'
 f'<path d="{WM}" stroke="none" style="fill:light-dark(#0F4D47,#F7F4EE)"/></svg>')
OLD='<svg viewBox="18 18 64 78" aria-hidden="true" class="nvsym"><path d="M24 90V50a26 26 0 0 1 52 0v40" fill="none" stroke="var(--nv-arco)" stroke-width="11"/><rect x="45" y="54" width="10" height="36" rx="5" fill="var(--nv-luz)"/></svg>'
fav=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../docs/marca/logo-2026-12-09/svg/favicon.svg")).read().strip()
FAV='<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,'+urllib.parse.quote(fav,safe=" =:/;,.#()-{}")+'">'
CSS=('<style>/* logo 9/12 (r) */:root{--nv-oro:light-dark(#7D5F27,#7C9CFF)}'
 '.logo svg.nvsym{width:auto!important}.logo svg.nvwm{stroke:none!important}'
 '.nvbrand .logo svg.nvsym{height:108px!important}.nvbrand .logo{align-items:center}'
 '@media(max-width:860px){.nvbrand .logo svg.nvsym{height:70px!important}}</style>')
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    # portada (gate) y pantalla de inicio (splash): símbolo completo; barra: símbolo simple
    i=s.index('<header class="bar">')
    head,tail=s[:i],s[i:]
    head=rep(head,OLD,FULL,2); tail=rep(tail,OLD,SIMPLE,1); s=head+tail
    s,n=re.subn(r'<svg class="nvwm" viewBox="-2 -14\.6 652 124\.1" role="img" aria-label="NUVORA">.*?</svg>',WMSVG,s,flags=re.S); assert n==3,n
    s=rep(s,'</head>',FAV+CSS+'</head>')
    open(f,"w",encoding="utf-8").write(s)
