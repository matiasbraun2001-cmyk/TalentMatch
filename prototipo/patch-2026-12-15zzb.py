import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
SC='<div class="fscr"><button type="button" data-fscr="-1" aria-label="Subir" title="Subir">▲</button><button type="button" data-fscr="1" aria-label="Bajar" title="Bajar">▼</button></div>'
rep('<div class="fmenu">${opts.map','<div class="fmenu">'+SC+'${opts.map')
rep('<div class="fmenu">${any?h:','<div class="fmenu">'+SC+'${any?h:')
css='.fmenu{overflow-x:hidden!important}.fscr{position:sticky;top:-8px;z-index:3;display:flex;justify-content:flex-end;gap:6px;background:var(--card);padding:2px 0 4px}.fscr button{width:34px;height:30px;border-radius:8px;border:1.5px solid var(--line);background:var(--card);color:#0F4C45;cursor:pointer;font-size:13px;padding:0}.fscr button:hover{background:#E8F4F1}.board td:not(.open) .cts{display:contents}.board td:not(.open) .ct:not(.on){display:none}.board td:not(.open) .tiene{display:none!important}.morebtn{display:block;margin:4px 0 0;padding:0;border:0;background:none;color:#0F4C45;font-weight:600;font-size:13px;cursor:pointer}'
i=s.index("</style>");s=s[:i]+css+s[i:]
rep('</small><span class="racts"><button type="button"','</small><button type="button" class="morebtn" data-more>Ver más ▾</button><span class="racts"><button type="button"')
js='''document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-fscr]");if(b){e.preventDefault();b.closest(".fmenu").scrollBy({top:+b.dataset.fscr*140,behavior:"smooth"});return}const d=e.target.closest&&e.target.closest("[data-more]");if(d){const td=d.closest("td");const on=td.classList.toggle("open");d.textContent=on?"Ver menos ▴":"Ver más ▾"}});
'''
rep("document.addEventListener(\"input\",e=>{if(e.target.id===\"fq\")",js+"document.addEventListener(\"input\",e=>{if(e.target.id===\"fq\")")
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:45',s)
open(p,"w",encoding="utf8").write(s)
