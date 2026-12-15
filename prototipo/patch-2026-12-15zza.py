import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
pat=r'<button type="button" class="ghost" id="fdir" aria-label="Cambiar el sentido del orden">.*?</button>'
assert len(re.findall(pat,s))==1
s=re.sub(pat,'',s,count=1)
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:35',s)
open(p,"w",encoding="utf8").write(s)
