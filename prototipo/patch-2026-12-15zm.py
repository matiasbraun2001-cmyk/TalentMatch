import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:50]
    s=s.replace(a,b)
rep('<span class="rqi">${ex?"✓":"✕"}</span>${ex?"<span>Excluyente</span>":""}</button>','<span class="rqi">${ex?"✓":"–"}</span><span>${ex?"Excluyente":"No excluyente"}</span></button>')
rep(".rqtg.off{padding:4px;border-color:transparent;background:none}",".rqtg.off{border-color:#7C8BA3;color:#46556E;background:color-mix(in srgb,#7C8BA3 10%,var(--card))}")
rep(".rqtg.off .rqi{background:#E4DDCF;color:#6b5a45}",".rqtg.off .rqi{background:#7C8BA3;color:#fff}")
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 03:55",s)
open(p,"w",encoding="utf8").write(s)
