# Pasa la app a la marca NUVORA (Matias, 2026-12-08): claro = Verde y energía dorada, oscuro = Hora azul,
# símbolo Umbral que cambia con el modo, Sora + Atkinson Hyperlegible. Uso: python3 patch-2026-12-08ab.py archivo.html [...]
import re,sys
UMB='<svg viewBox="18 18 64 78" aria-hidden="true" class="nvsym"><path d="M24 90V50a26 26 0 0 1 52 0v40" fill="none" stroke="var(--nv-arco)" stroke-width="11"/><rect x="45" y="54" width="10" height="36" rx="5" fill="var(--nv-luz)"/></svg>'
ROOT=(':root{color-scheme:light dark;--bg:light-dark(#F4EEE3,#0E1226);--card:light-dark(#fff,#1B2347);--soft:light-dark(#E8DCC6,#232C55);'
 '--ink:light-dark(#1F1F24,#F7F4EE);--mute:light-dark(#55555E,#A9AEC8);--line:light-dark(#E2D7C3,#2A345E);--dash:light-dark(#C9BBA3,#46507A);'
 '--logo:light-dark(#0F4D47,#F7F4EE);--pri:light-dark(#1F1F24,#F7F4EE);--cta:light-dark(#0F4D47,#7C9CFF);--ctah:light-dark(#0B3B36,#9AB3FF);--ctaink:light-dark(#fff,#0E1226);'
 '--nv-arco:light-dark(#0F4D47,#C9AE84);--nv-luz:light-dark(#D4AF7C,#7C9CFF);'
 '--ok:light-dark(#3C7A4E,#8FCB9E);--warn:light-dark(#9A6A12,#e6c06a);--bad:light-dark(#A3402F,#ec9a87);'
 '--c0:light-dark(#0F4D47,#3FA79B);--c1:#00B4A6;--c2:#7C9CFF;--c3:#D4AF7C;--c4:#C9AE84;--miss:light-dark(#EAE1D0,#232C55);--sh:0 0 0 1px var(--line),0 1px 0 rgb(30 30 40/.04)}')
MAP={'#2F5D46':'#0F4D47','#244A37':'#0B3B36','#E0877E':'#00B4A6','#5B3A75':'#7C9CFF','#B07D3B':'#D4AF7C','#E39B36':'#C9AE84','#7F8F4E':'#1B2347','#F6F1E7':'#F4EEE3','#241F2E':'#1F1F24'}
def patch(s):
    n0=s.count('TalentMatch')
    s=re.sub(r'https://fonts.googleapis.com/css2\?family=Fraunces[^"]*','https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&display=swap',s)
    s=s.replace('font:800 22px "Plus Jakarta Sans",sans-serif;letter-spacing:-.02em','font:600 20px Sora,sans-serif;letter-spacing:.16em')
    s=s.replace('"Plus Jakarta Sans"','Sora')
    s=s.replace('Fraunces','Sora').replace('Nunito Sans','Atkinson Hyperlegible')
    s=re.sub(r':root\{color-scheme:light dark;--bg:light-dark\(#F6F1E7.*?--sh:[^}]*\}',lambda m:ROOT,s,count=1,flags=re.S)
    s=s.replace(':root{--c5:#7F8F4E}',':root{--c5:light-dark(#1B2347,#A9AEC8)}')
    for a,b in MAP.items(): s=re.sub(re.escape(a),b,s,flags=re.I)
    s=s.replace('background:var(--cta);color:#fff','background:var(--cta);color:var(--ctaink)')
    s=s.replace('.tabs button[aria-pressed=true]{background:var(--cta);color:#fff}','.tabs button[aria-pressed=true]{background:var(--cta);color:var(--ctaink)}')
    old='set("--cta",o.cta);set("--ctah",shade(o.cta,.85));set("--c0",o.cta);set("--c1",o.acc);\n set("--logo",`light-dark(${o.ink},#E6E1EC)`);set("--pri",`light-dark(${o.ink},#C9D6CE)`);set("--bg",`light-dark(${o.bg},#14141A)`);'
    assert old in s, 'applyOrg'
    new=('const NV=o.id==="tm";set("--cta",NV?`light-dark(${o.cta},#7C9CFF)`:o.cta);set("--ctah",NV?`light-dark(${shade(o.cta,.85)},#9AB3FF)`:shade(o.cta,.85));'
         'set("--ctaink",NV?"light-dark(#fff,#0E1226)":"#fff");set("--c0",NV?`light-dark(${o.cta},#3FA79B)`:o.cta);set("--c1",o.acc);\n'
         ' set("--logo",`light-dark(${o.ink},#F7F4EE)`);set("--pri",`light-dark(${o.ink},#F7F4EE)`);set("--bg",`light-dark(${o.bg},#0E1226)`);')
    s=s.replace(old,new)
    s=re.sub(r'<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="12" fill="currentColor"/>.*?</svg>',lambda m:UMB,s,flags=re.S)
    s=s.replace('.logo svg{width:34px;height:34px}','.logo svg{width:34px;height:34px}.logo svg.nvsym{width:28px;height:34px}')
    s=s.replace('TalentMatch','NUVORA')
    s=s.replace('<title>NUVORA prototipo','<title>NUVORA')
    s=s.replace('<option value="Sora">Sora (NUVORA)','<option value="Sora">Sora (NUVORA)')
    print('TalentMatch reemplazado:',n0)
    return s
for f in sys.argv[1:]:
    s=open(f).read();open(f,'w').write(patch(s));print('ok',f)
