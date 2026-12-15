import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
rep('let SND=ls.get("tm-sound");','let VOL=parseFloat(ls.get("tm-vol"));if(!(VOL>=0&&VOL<=1))VOL=.6;\nlet SND=ls.get("tm-sound");')
rep('const last=k===2,dur=last?.55:.3;[[1,.16],[4,.05]].forEach(([m,v])=>{','const last=k===2,dur=last?.55:.3;[[1,.16],[4,.05]].forEach(([m,v0])=>{const v=Math.max(.0002,v0*VOL*1.6);')
rep('<div class="row" style="gap:8px"><button type="button" id="cfgsndtest">Probar el sonido</button></div>','<div class="volrow"><span aria-hidden="true">🔈</span><input type="range" id="cfgvol" min="0" max="100" step="5" aria-label="Volumen del sonido"><span aria-hidden="true">🔊</span><b id="cfgvolv"></b></div><div class="row" style="gap:8px"><button type="button" id="cfgsndtest">Probar el sonido</button></div>')
rep('$("cfgsndtest").onclick=()=>nvBeep(true);','''$("cfgsndtest").onclick=()=>nvBeep(true);
{const r=$("cfgvol"),vv=$("cfgvolv"),sh=()=>{vv.textContent=Math.round(VOL*100)+" %";r.style.setProperty("--p",Math.round(VOL*100)+"%")};r.value=Math.round(VOL*100);sh();
 r.oninput=()=>{VOL=r.value/100;ls.set("tm-vol",VOL);sh()};r.onchange=()=>{if(VOL>0)nvBeep(true)}}''')
css='''.volrow{display:flex;align-items:center;gap:10px;margin:4px 0 8px}.volrow b{min-width:44px;text-align:right;color:#1f6b3a}
.volrow input[type=range]{flex:1;-webkit-appearance:none;appearance:none;height:8px;border-radius:99px;border:0;padding:0;background:linear-gradient(90deg,#2f9e5b var(--p,60%),#e7dfcb var(--p,60%))}
.volrow input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:22px;height:22px;border-radius:50%;background:#fff;border:3px solid #2f9e5b;box-shadow:0 1px 4px rgba(0,0,0,.2);cursor:pointer}
.volrow input[type=range]::-moz-range-thumb{width:18px;height:18px;border-radius:50%;background:#fff;border:3px solid #2f9e5b;cursor:pointer}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 18:55',s)
open(p,'w').write(s)
