import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
a='<details class="anote" open>'
assert s.count(a)==1
s=s.replace(a,'<details class="anote"${anoteOpen?" open":""}>')
b='function softBox(r){'
assert s.count(b)==1
s=s.replace(b,'let anoteOpen=false;document.addEventListener("toggle",e=>{if(e.target.classList?.contains("anote"))anoteOpen=e.target.open},true);\n'+b)
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 05:20",s)
open(p,"w",encoding="utf8").write(s)
