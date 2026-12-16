import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep("${evOf(cands[i],f,cols)}",'${tieneTxt(f)?`<small class="tiene">${esc(tieneTxt(f))}</small>`:""}')
rep("function cmpOpen(){","function tieneTxt(f){const t=f.rows.filter(r=>r.st==='ok'&&r.cat!=='soft').map(r=>r.label).slice(0,4);return t.length?'Tiene '+t.join(', '):''}\nfunction cmpOpen(){")
rep('const sv=document.getElementById("fsave");','rows.forEach(r=>r.classList.toggle("fmatch",pills.length>0&&!r.hidden));const sv=document.getElementById("fsave");')
s=s.replace("</style>",".board tr.fmatch td{background:color-mix(in srgb,#1F9D63 9%,var(--card))}.board tr.fmatch td:first-child{box-shadow:inset 4px 0 #1F9D63}.fpill{background:#E3F1EA!important;border-color:#1F9D63!important;color:#0F6B4F!important}.tiene{display:block;color:var(--ink);margin-top:2px}</style>",1)
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 04:35",s)
open(p,"w",encoding="utf8").write(s)
