import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
av='<svg viewBox="0 0 74 92" width="22" height="28" aria-hidden="true"><path d="M14 84V36a23 23 0 0 1 46 0v48" fill="#E8DCC6"/><path d="M14 84V36a23 23 0 0 1 46 0v48" fill="none" stroke="#0F4D47" stroke-width="10" stroke-linecap="round"/><circle cx="29" cy="35" r="4.3" fill="#0F4D47"/><circle cx="45" cy="35" r="4.3" fill="#0F4D47"/><rect x="32" y="52" width="10" height="32" rx="5" fill="#D4AF7C"/></svg>'
rep('</nav><div class="sp"></div><div class="muted" id="verstamp"','</nav><button type="button" class="chbtn" id="chbtn">'+av+'<span>Chispa · Asistente</span></button><div class="sp"></div><div class="muted" id="verstamp"')
css='.chbtn{display:flex;align-items:center;gap:10px;margin:16px 8px 0;padding:6px 16px 6px 8px;border:1px solid #d9d2c3;border-radius:999px;background:var(--card);color:#0F4C45;font:inherit;font-size:13.5px;font-weight:600;cursor:pointer;min-height:0;align-self:flex-start}.chbtn:hover{background:#E8F4F1;border-color:#0F4C45}.chbtn svg{background:#E8DCC6;border-radius:50%;padding:3px;width:32px;height:38px}.mascot:not(.open){display:none!important}'
i=s.index("</style>");s=s[:i]+css+s[i:]
rep('$("cbody").onclick=()=>{','$("chbtn").onclick=()=>{if($("chispa").classList.contains("open")){$("cbub").hidden=true}else $("cbody").click()};$("cbody").onclick=()=>{')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:10',s)
open(p,"w",encoding="utf8").write(s)
