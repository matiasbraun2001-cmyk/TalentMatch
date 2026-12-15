import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('.nvstep.on::after{display:none!important}','.nvstep.on::after{display:none!important}\nsummary:focus,summary:focus-visible,details:focus,details>summary:active{outline:none!important;box-shadow:none}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:20',s)
open(p,'w').write(s)
