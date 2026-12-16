import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
n=len(re.findall(r'<div class="scrl" id="scrl">.*?</button></div>',s,flags=re.S));assert n==1
s=re.sub(r'<div class="scrl" id="scrl">.*?</button></div>','',s,count=1,flags=re.S)
a='help2=()=>say("¿Lo hago yo o te muestro cómo se hace?","help",'
assert s.count(a)==1
s=s.replace(a,'help2=()=>say("Con mucho gusto. ¿Lo hago yo o te muestro cómo se hace?","help",')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:10',s)
open(p,"w",encoding="utf8").write(s)
