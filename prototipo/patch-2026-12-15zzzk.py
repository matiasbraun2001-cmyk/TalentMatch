import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep('return `<span class="enc ${g==="ok"?"ok":g==="conf"?"par":"no"}">${g==="ok"&&x&&x.best?"Mejor encaje":GL[g]}</span>`};','return `<span class="enc ${g==="ok"?"ok":g==="conf"?"par":"no"}${g==="ok"&&x&&x.best?" best":""}">${g==="ok"&&x&&x.best?"★ Mejor encaje":GL[g]}</span>`};')
rep('.agf{display:grid;','.enc.best{background:#2F8A63!important;color:#fff!important;border-color:#2F8A63!important;box-shadow:0 2px 10px rgba(47,138,99,.35)}\n.agf{display:grid;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:50',s)
open(p,'w').write(s)
