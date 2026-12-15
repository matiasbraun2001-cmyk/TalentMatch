import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
SC='<div class="fscr"><button type="button" data-fscr="-1" aria-label="Subir" title="Subir">▲</button><button type="button" data-fscr="1" aria-label="Bajar" title="Bajar">▼</button></div>'
rep('<div class="fmenu">${opts.map','<div class="fmenu">'+SC+'${opts.map')
rep('<div class="fmenu">${any?h:','<div class="fmenu">'+SC+'${any?h:')
css='.fmenu{overflow-x:hidden!important}.fscr{position:sticky;top:-8px;z-index:3;display:flex;justify-content:flex-end;gap:6px;background:var(--card);padding:2px 0 4px}.fscr button{width:34px;height:30px;border-radius:8px;border:1.5px solid var(--line);background:var(--card);color:#0F4C45;cursor:pointer;font-size:13px;padding:0}.fscr button:hover{background:#E8F4F1}.board:not(.det) .cts{display:contents}.board:not(.det) .ct:not(.on){display:none}.board:not(.det) .tiene{display:none}.detbtn{margin:0 0 8px;padding:6px 12px;font-size:13px}'
i=s.index("</style>");s=s[:i]+css+s[i:]
rep('<div class="scroll"><table class="board stack">','<button type="button" class="ghost detbtn" id="detbtn">${ls.get("tm-det")?"Ocultar detalles de cada candidato":"Ver detalles de cada candidato"}</button><div class="scroll"><table class="board stack${ls.get("tm-det")?" det":""}">')
js='''document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-fscr]");if(b){e.preventDefault();const m=b.closest(".fmenu");m.scrollBy({top:+b.dataset.fscr*140,behavior:"smooth"});return}const d=e.target.closest&&e.target.closest("#detbtn");if(d){const t=document.querySelector("table.board");if(!t)return;const on=t.classList.toggle("det");ls.set("tm-det",on?1:"");d.textContent=on?"Ocultar detalles de cada candidato":"Ver detalles de cada candidato"}});
'''
rep("document.addEventListener(\"input\",e=>{if(e.target.id===\"fq\")",js+"document.addEventListener(\"input\",e=>{if(e.target.id===\"fq\")")
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:25',s)
open(p,"w",encoding="utf8").write(s)
