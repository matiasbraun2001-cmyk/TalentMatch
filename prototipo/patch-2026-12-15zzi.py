import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
a='for(const g of a){const d=ETQDROP[g.name];if(d)g.tags=(g.tags||[]).filter(x=>!d.includes(etqShort(x).toLowerCase()))}'
assert s.count(a)==1
b='for(const g of a){const d=ETQDROP[g.name];if(d)g.tags=(g.tags||[]).filter(x=>!d.includes(etqShort(x).toLowerCase()));if(g.name==="Formación")g.tags=(g.tags||[]).filter(x=>["secundario","terciario","universitario"].includes(etqShort(x).toLowerCase()));if(g.name==="Idiomas")g.tags=(g.tags||[]).filter(x=>!/^ingl[eé]s\\s+(?!t[eé]cnico)/i.test(etqShort(x)));{const seen=new Set();g.tags=(g.tags||[]).filter(x=>{const k=etqShort(x).toLowerCase();if(seen.has(k))return false;seen.add(k);return true})}}'
s=s.replace(a,b)
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:55',s)
open(p,"w",encoding="utf8").write(s)
