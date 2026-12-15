import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('.top5 .t5v::after{content:"▾ Ver";font-weight:700;color:var(--c2,var(--ink));font-size:14px}','.top5 .t5v::after{content:"▾ Ver";font-weight:700;color:#1F7A6E;font-size:14px}')
rep('#clistno .cver::after{content:"▼ Ver";color:var(--c2,var(--ink));font-size:14px}','#clistno .cver::after{content:"▼ Ver";color:#1F7A6E;font-weight:700;font-size:14px}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 04:50',s)
open(p,'w').write(s)
