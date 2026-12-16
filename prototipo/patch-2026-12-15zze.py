import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
css='''.mascot:not(.open){top:340px!important;bottom:auto!important;right:0!important;flex-direction:row!important;align-items:flex-start!important}
.mascot:not(.open) .cbody{writing-mode:vertical-rl;width:42px!important;height:auto!important;flex-direction:column!important;gap:8px!important;padding:8px 6px 12px!important;border-radius:14px 0 0 14px!important;border-right:0!important}
.mascot:not(.open) .cbody svg{width:28px!important;height:34px!important;writing-mode:horizontal-tb}
.mascot.open{flex-direction:row!important;align-items:flex-end!important;gap:10px!important}
.mascot.open .cbody{width:74px!important;height:92px!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;border-radius:20px!important;display:block!important}
.mascot.open .cbody:hover{background:none!important}
.mascot.open .cbody svg{width:100%!important;height:100%!important;background:none!important;padding:0!important;border-radius:0!important}
.mascot.open .clab{display:none}
.mascot.open .bubble{border-radius:20px 20px 6px 20px}
@media(max-width:600px){.mascot:not(.open){top:260px!important}.mascot.open .cbody{width:56px!important;height:70px!important}}'''
i=s.index("</style>");s=s[:i]+css+s[i:]
rep('$("cbody").onclick=()=>{','new MutationObserver(()=>{$("chispa").classList.toggle("open",!$("cbub").hidden)}).observe($("cbub"),{attributes:true,attributeFilter:["hidden"]});$("cbody").onclick=()=>{')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 08:50',s)
open(p,"w",encoding="utf8").write(s)
