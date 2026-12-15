import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('#nvpanel .nvdel{color:#B3261E!important;font-weight:700}','#nvpanel .nvdel{color:#B3261E!important;font-weight:700}#nvpanel .npH{flex-wrap:wrap;gap:6px 14px}#nvpanel .npH h2{flex:1 0 60%;margin:0}#nvpanel .npH .xbtn{order:2}#nvpanel .npH .linkbtn{order:3}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 05:25',s)
open(p,'w').write(s)
