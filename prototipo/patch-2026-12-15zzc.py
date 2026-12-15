import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
assert s.count('["Mostrame cómo",guide]')==2
s=s.replace('["Mostrame cómo",guide]','["Mostrame un tutorial",guide]')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:55',s)
open(p,"w",encoding="utf8").write(s)
