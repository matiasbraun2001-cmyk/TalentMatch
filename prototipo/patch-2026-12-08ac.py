# Logotipo final NUVORA (2026-12-08): el nombre NUVORA deja de escribirse con Sora y pasa a ser
# el logotipo dibujado a medida (trazo geométrico, A en arco), en verde profundo (claro) o marfil (oscuro),
# con la misma proporción y distancia que la versión horizontal oficial (docs/marca/svg/).
# Otras empresas siguen mostrando su nombre escrito. Uso: python3 patch-2026-12-08ac.py archivo.html [...]
import sys
WM=[(0,'M7 100V0L73 100V0'),(110,'M7 0V60A33 33 0 0 0 73 60V0'),(220,'M7 0L42 100L77 0'),(334,'M50 7A43 43 0 1 1 49.99 7Z'),(464,'M7 100V7H38A25.5 25.5 0 0 1 38 58H7M36 58L70 100'),(570,'M7 100V40A33 33 0 0 1 73 40V100M7 66H73')]
def wm(i):
    p=''.join(f'<path transform="translate({x} 0)" d="{d}"/>' for x,d in WM)
    # viewBox alineado con el símbolo de 34 px: letras de la misma altura relativa que en la versión horizontal oficial
    return (f'<svg class="nvwm" viewBox="-2 -14.6 652 124.1" role="img" aria-label="NUVORA"><clipPath id="nvwmc{i}"><rect x="-5" y="0" width="660" height="100"/></clipPath>'
            f'<g fill="none" stroke-width="14" stroke-linejoin="miter" stroke-miterlimit="10" clip-path="url(#nvwmc{i})">{p}</g></svg>')
def patch(s):
    if 'class="nvwm"' in s: return s
    k=0
    for tag in ('<div class="logo"><svg','<div class="logo"><svg','<div class="logo" id="barlogo"><svg'):
        a=s.index(tag, s.index(tag)+1 if k==1 else 0) if tag!='<div class="logo" id="barlogo"><svg' else s.index(tag)
        e=s.index('</svg>NUVORA</div>',a)
        assert e-a<600,'logo'
        repl='</svg>'+wm(k)+('<span class="orgname" hidden>NUVORA</span></div>' if 'barlogo' in tag else '</div>')
        s=s[:e]+repl+s[e+len('</svg>NUVORA</div>'):]
        k+=1
    css='.logo svg{width:34px;height:34px}.logo svg.nvsym{width:28px;height:34px}'
    assert css in s,'css'
    s=s.replace(css,css+'.logo svg.nvwm{width:178.6px;height:34px;margin-left:5px;stroke:light-dark(#0F4D47,#F7F4EE)}',1)
    mq='.bar .logo{font-size:0;gap:0}'
    assert mq in s,'mq'
    s=s.replace(mq,mq+'.bar .logo svg.nvwm{display:none}.bar .logo .orgname{display:none}',1)
    old=' L.lastChild.textContent=o.name;'
    assert old in s,'applyOrg'
    new=(' const own=o.logo&&o.logoAuth,nvw=o.id==="tm"&&!own;L.querySelector(".nvwm").style.display=nvw?"":"none";'
         'const nm=L.querySelector(".orgname");nm.textContent=o.name;nm.hidden=nvw;')
    s=s.replace(old,new,1)
    return s
for f in sys.argv[1:]:
    s=open(f,encoding='utf8').read(); open(f,'w',encoding='utf8').write(patch(s)); print('ok',f)
