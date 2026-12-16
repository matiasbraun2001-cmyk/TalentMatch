import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
a='"horario fijo","horario flexible","fines de semana y feriados"]'
assert s.count(a)==1
s=s.replace(a,'"horario fijo","horario flexible","fines de semana y feriados","freelance o monotributo"]')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:40',s)
open(p,"w",encoding="utf8").write(s)
