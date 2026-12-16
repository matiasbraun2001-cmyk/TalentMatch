import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# 1) nombre: Chispa -> Nuvi en todo lo que se ve
s=s.replace("Chispa","Nuvi")
# 2) dibujo mas cercano: mejillas y accesorios segun la hora
rep('<rect x="32" y="52" width="10" height="32" rx="5" fill="var(--nv-luz)"/>',
'''<g class="nv-cheeks"><ellipse cx="22.5" cy="41.5" rx="3.6" ry="2.3" fill="#E9A48F" opacity=".7"/><ellipse cx="51.5" cy="41.5" rx="3.6" ry="2.3" fill="#E9A48F" opacity=".7"/></g>
 <rect x="32" y="52" width="10" height="32" rx="5" fill="var(--nv-luz)"/>
 <g class="tm-man"><path d="M24 66h26v8a9 9 0 0 1-9 9h-8a9 9 0 0 1-9-9z" fill="#fff" stroke="var(--nv-arco)" stroke-width="2"/><path d="M24 69h-3.5a4 4 0 0 0 0 8H24" fill="none" stroke="var(--nv-arco)" stroke-width="2"/><path d="M26 69h22" stroke="#8a5a2e" stroke-width="3.6" stroke-linecap="round"/><path d="M31 62q-2-4 0-7M37 62q-2-4 0-7M43 62q-2-4 0-7" fill="none" stroke="#9fb8ad" stroke-width="1.8" stroke-linecap="round"/><circle cx="18.5" cy="73" r="4.4" fill="var(--nv-arco)"/><circle cx="51" cy="75" r="4.2" fill="var(--nv-arco)"/></g>
 <g class="tm-tar"><rect x="19" y="30.5" width="16.5" height="11" rx="4.6" fill="#1d1d1f"/><rect x="38.5" y="30.5" width="16.5" height="11" rx="4.6" fill="#1d1d1f"/><path d="M35 34h3" stroke="#1d1d1f" stroke-width="2"/><path d="M22 34h4M41.5 34h4" stroke="#fff" stroke-width="1.6" opacity=".5" stroke-linecap="round"/><g transform="translate(2 2)"><circle cx="8" cy="8" r="5.4" fill="#F3C65A"/><g stroke="#F3C65A" stroke-width="1.6" stroke-linecap="round"><path d="M8 -1v2.2M8 14.8V17M-1 8h2.2M14.8 8H17M1.8 1.8l1.5 1.5M12.7 12.7l1.5 1.5M14.2 1.8l-1.5 1.5M1.8 14.2l1.5-1.5"/></g></g></g>
 <g class="tm-noc"><path d="M13 31Q19 3 50 9Q64 13 62 31Q38 24 13 31Z" fill="#2F6F8F"/><path d="M12 28Q38 22 63 28v5Q38 27 12 33z" fill="#F6EFDC" stroke="#E6DAC0" stroke-width=".8"/><path d="M50 9Q61 10 66 21" fill="none" stroke="#2F6F8F" stroke-width="6" stroke-linecap="round"/><circle cx="67" cy="24" r="5" fill="#F6EFDC" stroke="#E6DAC0" stroke-width=".8"/><path d="M24 36q5 4.5 10 0M40 36q5 4.5 10 0" fill="none" stroke="var(--nv-arco)" stroke-width="2.6" stroke-linecap="round"/><text x="60" y="8" font-family="Sora,sans-serif" font-weight="700" font-size="8" fill="#6a8fa3">z</text><text x="66" y="2" font-family="Sora,sans-serif" font-weight="700" font-size="6" fill="#8aa9ba">z</text></g>''')
css='''/* zzzo: Nuvi cambia segun la hora (manana, tarde, noche) */
.tm-man,.tm-tar,.tm-noc{display:none}
.mascot[data-fr="man"] .tm-man,.mascot[data-fr="tar"] .tm-tar,.mascot[data-fr="noc"] .tm-noc{display:inline}
.mascot[data-fr="noc"] #ceyes,.mascot[data-fr="tar"] #ceyes{display:none}
.mascot[data-fr="noc"] .cspark{display:none}
.mascot[data-fr="man"] .cbody svg,.mascot[data-fr="tar"] .cbody svg,.mascot[data-fr="noc"] .cbody svg{overflow:visible}
'''
rep('.mascot[hidden]{display:none}',css+'.mascot[hidden]{display:none}')
rep('<path d="M64 6l2.2 5.3 5.3 2.2-5.3 2.2L64 21l-2.2-5.3-5.3-2.2 5.3-2.2z" fill="var(--nv-luz)"/>','<path class="cspark" d="M64 6l2.2 5.3 5.3 2.2-5.3 2.2L64 21l-2.2-5.3-5.3-2.2 5.3-2.2z" fill="var(--nv-luz)"/>')
# 3) franja horaria: 7 a 11:59 manana, 12 a 19:59 tarde, 20 a 6:59 noche; se actualiza cada minuto
js='''
/* zzzo: Nuvi segun la hora de la computadora */
function nvFranja(){const h=new Date().getHours();return h>=7&&h<12?"man":h>=12&&h<20?"tar":"noc"}
function nvHora(){const m=document.getElementById("chispa");if(m)m.dataset.fr=nvFranja()}
nvHora();setInterval(nvHora,60000);
'''
rep('/* ---------- Nuvi ---------- */',js+'/* ---------- Nuvi ---------- */')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 11:00',s)
open(p,'w').write(s)
