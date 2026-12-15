import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
a='${dev}${ver}`:`<button type="button" class="ghost" style="color:var(--bad)'
assert s.count(a)==1
s=s.replace(a,'${dev}${ver}<button type="button" class="ghost" data-estreset="${i}">Cancelar</button>`:`<button type="button" class="ghost" style="color:var(--bad)')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 03:35",s)
open(p,"w",encoding="utf8").write(s)
