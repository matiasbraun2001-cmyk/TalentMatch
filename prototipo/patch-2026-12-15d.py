# 15/12 (d): el modo daltónico ahora se nota (paleta azul/naranja en áreas, puntajes, notificaciones y estados) y claro/oscuro quedan con colores explícitos (sin depender de light-dark()).
import sys,re
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    pairs=re.findall(r'(--[a-z0-9-]+):light-dark\((#[0-9A-Fa-f]{3,8}),(#[0-9A-Fa-f]{3,8})\)',s.split('</style>')[0])
    assert len(pairs)>=19,len(pairs)
    light="".join(f"{k}:{a};" for k,a,b in pairs);dark="".join(f"{k}:{b};" for k,a,b in pairs)
    CSS=('\n/* 15/12 (d): colores explícitos por modo y paleta para daltonismo */\n'
     ':root[data-mode=light]{'+light+'}:root[data-mode=dark]{'+dark+'}\n'
     ':root[data-mode=rest]{--c0:#0F4D47}\n'
     ':root[data-cb=on]{--ok:#0072B2;--bad:#D55E00;--warn:#B07A00;--c0:#0072B2;--c1:#E69F00;--c2:#56B4E9;--c3:#D55E00;--c4:#CC79A7;--nv-arco:#0072B2}\n'
     ':root[data-mode=dark][data-cb=on]{--ok:#56B4E9;--bad:#F0A05A;--warn:#F0C040;--c0:#56B4E9;--nv-arco:#56B4E9}\n')
    s=s.replace('</style>',CSS+'</style>',1)
    # puntajes: de rojo a verde -> de naranja a azul
    s=rep(s,'const battStyle=p=>`width:${Math.max(4,p)}%;background:hsl(${Math.round(p*1.3)} 68% ${50-Math.round(p*.06)}%)`;','const battStyle=p=>`width:${Math.max(4,p)}%;background:hsl(${document.documentElement.dataset.cb==="on"?Math.round(28+p*1.8):Math.round(p*1.3)} 68% ${50-Math.round(p*.06)}%)`;')
    # notificaciones y estados: colores aptos para daltonismo
    s=rep(s,'const INV_LAB={','const NCB={aceptada:"#0072B2",rechazada:"#882255",pendiente:"#E69F00",confirmada:"#56B4E9",recordatorio:"#CC79A7",reprog:"#D55E00",cancelada:"#6B7280",sinresp:"#CC79A7"};const ncol=k=>document.documentElement.dataset.cb==="on"?NCB[k]:(NT[k]||NT.pendiente).c;\nconst INV_LAB={')
    s=rep(s,'style="--nc:${t.c}"><span class="nic">','style="--nc:${ncol(n.t)}"><span class="nic">')
    s=rep(s,'style="--nc:${t.c}">${INV_LAB[e]}</span>','style="--nc:${ncol(e)}">${INV_LAB[e]}</span>')
    # al cambiar el interruptor se vuelve a dibujar todo
    s=rep(s,'$("cfgcb").onchange=e=>{CB=e.target.checked;ls.set("tm-cb",CB);applyCb(CB)};','$("cfgcb").onchange=e=>{CB=e.target.checked;ls.set("tm-cb",CB);applyCb(CB);try{render()}catch{}try{nRefresh(false)}catch{}};')
    open(f,"w",encoding="utf-8").write(s)
