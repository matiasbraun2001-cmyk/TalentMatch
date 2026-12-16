# 15/12 (e): iconos en los modos de color: sol (día), luna (oscuro), cama (descanso) (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
SV=lambda p:'<svg class="cfgic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'
SUN=SV('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>')
MOON=SV('<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>')
BED=SV('<path d="M3 19V6M3 15h18v4M21 15v-2.5A2.5 2.5 0 0 0 18.5 10H11v5"/><circle cx="7" cy="11.5" r="1.8"/>')
CSS='.cfgopts button .cfgic{width:26px;height:26px;margin-bottom:2px;color:var(--cta)}\n'
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'data-cfgmode="light"><b>Claro</b><span>Fondo claro</span>','data-cfgmode="light">'+SUN+'<b>Día</b><span>Fondo claro</span>')
    s=rep(s,'data-cfgmode="dark"><b>Oscuro</b>','data-cfgmode="dark">'+MOON+'<b>Oscuro</b>')
    s=rep(s,'data-cfgmode="rest"><b>Descanso</b>','data-cfgmode="rest">'+BED+'<b>Descanso</b>')
    s=rep(s,'aria-label="Modo de color"><button type="button" role="radio" data-cfgmode="light">','aria-label="Modo de color"><button type="button" role="radio" data-cfgmode="light">') if False else s
    s=rep(s,'MODEN={light:"Claro",dark:"Oscuro",rest:"Descanso"}','MODEN={light:"Día",dark:"Oscuro",rest:"Descanso"}')
    assert '</style>' in s; s=s.replace('</style>',CSS+'</style>',1)
    open(f,"w",encoding="utf-8").write(s)
