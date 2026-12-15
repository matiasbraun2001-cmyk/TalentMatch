import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
# Propuesta A
i=s.index('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4"')
j=s.index('<input type="file" id="files"')
s=s[:i]+'<span class="dzi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 16V5M7 10l5-5 5 5"/><path d="M5 19h14"/></svg></span><span class="dzt"><b>Subí los CV de las personas candidatas</b><span class="muted">Archivos PDF o TXT · hasta 50 por búsqueda</span></span><span class="fake">Elegir archivos</span>\n      '+s[j:]
css=".drop{display:flex!important;align-items:center;gap:18px;text-align:left!important;padding:22px 26px!important;border:1.5px solid var(--line)!important;border-radius:18px!important}.drop .dzi{width:52px;height:52px;border-radius:14px;background:#E3F1EA;color:#0F6B4F;display:grid;place-items:center;flex:none}.drop .dzi svg{width:26px;height:26px;animation:none!important;color:#0F6B4F}.drop .dzt{flex:1}.drop .dzt b{margin:0;font-size:18px}.drop .dzt .muted{font-size:14px}.drop .fake{margin-top:0!important;background:#0F4C45!important;color:#fff!important;white-space:nowrap}.drop:hover,.drop.on{border-color:#1F9D63!important;background:color-mix(in srgb,#1F9D63 7%,var(--card))!important}@media(max-width:560px){.drop{flex-wrap:wrap}}"
# etiquetas
rep('const jg=g("Jornada");if(jg){(jg.tags||[]).filter(x=>etqOk(x)&&etqHas(c,x)).slice(0,2).forEach(x=>t.push(etqShort(x)))}',
 'const jg=g("Jornada");if(jg){(jg.tags||[]).filter(x=>etqOk(x)&&etqHas(c,x)).slice(0,3).forEach(x=>t.push(etqShort(x)))}\n ["Ubicaci","Disponibilidad","Idiomas"].forEach(gn=>{const gg=g(gn);if(gg)(gg.tags||[]).filter(x=>etqOk(x)&&!/^Inglés|^Básico|^Intermedio|^Avanzado|^Biling/.test(x)&&etqHas(c,x)).slice(0,2).forEach(x=>{const y=etqShort(x);if(!t.includes(y))t.push(y)})});')
rep('<small>${candTags(cands[i]).map(esc).join(" · ")}</small>','<small class="cts">${candTags(cands[i]).map(x=>`<span class="ct${FLT.etq.some(v=>v.split(": ").slice(1).join(": ")===x)?" on":""}">${esc(x)}</span>`).join("")}</small>')
rep('rows.forEach(r=>r.classList.toggle("fmatch"','document.querySelectorAll(".board .ct").forEach(x=>x.classList.toggle("on",FLT.etq.some(v=>v.split(": ").slice(1).join(": ")===x.textContent)));rows.forEach(r=>r.classList.toggle("fmatch"')
css+=".cts{display:flex;flex-wrap:wrap;gap:5px;margin:4px 0}.ct{background:var(--soft);border-radius:99px;padding:2px 9px;font-size:12.5px;color:var(--ink)}.ct.on{background:#1F9D63;color:#fff;font-weight:700}"
s=s.replace("</style>",css+"</style>",1)
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 04:50",s)
open(p,"w",encoding="utf8").write(s)
