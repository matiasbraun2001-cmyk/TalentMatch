import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('.fmenu label{display:flex;','.fmenu.fm-etq{left:auto!important;right:0}\n.fmenu label{display:flex;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 06:35',s)
open(p,'w').write(s)
