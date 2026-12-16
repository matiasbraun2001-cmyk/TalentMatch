import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('.ddo.on::after{content:" ✓";color:#1F7A6E}','.ddo.on::after{content:" ✓";color:#1F7A6E}\ninput[type=checkbox],input[type=radio],input[type=range],progress{accent-color:#1F9D63!important}\n.fmenu input[type=checkbox]{width:18px;height:18px;accent-color:#1F9D63!important}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 06:50',s)
open(p,'w').write(s)
