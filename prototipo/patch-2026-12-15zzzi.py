import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# nombres: Encaje parcial (antes "Encaja a confirmar") y Mejor encaje para el primero que cumple todo lo excluyente
rep('conf:"Encaja a confirmar"','conf:"Encaje parcial"')
rep(' idx.sort((a,b)=>cmp(a,b)||a-b);return{idx,cmp}}',' idx.sort((a,b)=>cmp(a,b)||a-b);fis.forEach(f=>{if(f)f.best=false});if(idx.length&&fis[idx[0]]&&fis[idx[0]].g==="ok")fis[idx[0]].best=true;return{idx,cmp}}')
rep('return `<span class="enc ${g==="ok"?"ok":g==="conf"?"par":"no"}">${GL[g]}</span>`};','return `<span class="enc ${g==="ok"?"ok":g==="conf"?"par":"no"}">${g==="ok"&&x&&x.best?"Mejor encaje":GL[g]}</span>`};')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:20',s)
open(p,'w').write(s)
