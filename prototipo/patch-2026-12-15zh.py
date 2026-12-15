import sys,re
f=sys.argv[1];s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# interruptor: tilde verde = excluyente, solo una X = no excluyente
rep('''`<label class="rqsw"><input type="checkbox" data-rqx="${esc(key)}"${ex?" checked":""}><span>${ex?"Excluyente":"No excluyente"}</span></label>`''',
    '''`<button type="button" class="rqtg ${ex?"on":"off"}" role="switch" aria-checked="${ex?"true":"false"}" data-rqx="${esc(key)}" title="${ex?"Excluyente: si el CV no lo cumple, no encaja":"No excluyente: suma, pero no deja a nadie afuera"}" aria-label="${ex?"Excluyente":"No excluyente"}: ${esc(label)}"><span class="rqi">${ex?"✓":"✕"}</span>${ex?"<span>Excluyente</span>":""}</button>`''')
rep(' if(t.matches?.("[data-rqx]")){const k=t.dataset.rqx,v=t.checked;reqChange(()=>{SRCS.ov[k]=v});return}\n','')
rep(' const dl=t.closest("[data-rqdel]");',' const tg=t.closest("[data-rqx]");if(tg){const k=tg.dataset.rqx,v=tg.getAttribute("aria-checked")!=="true";reqChange(()=>{SRCS.ov[k]=v});return}\n const dl=t.closest("[data-rqdel]");')
rep('<button type="button" class="ghost rqd" data-rqdel="${esc(key)}" aria-label="Borrar ${esc(label)}">✕</button>','<button type="button" class="linkbtn rqd" data-rqdel="${esc(key)}" aria-label="Borrar ${esc(label)}">Borrar</button>')
# Chispa quieta: sin mensajes al cambiar requisitos
rep('if(!ks.length){srcSave();render();info("Ningún candidato cambia de grupo.");return}','if(!ks.length){srcSave();render();return}')
rep('renderDetected();say("¡Listo! Requisitos confirmados. Ya podés cargar CV.","happy",[["Ok",()=>$("cbub").hidden=true]]);return}','renderDetected();return}')
CSS='''
.rqd{min-height:32px;width:auto;padding:0 6px;font-size:13px}
.rqtg{display:inline-flex;align-items:center;gap:8px;min-height:36px;padding:4px 14px 4px 4px;border-radius:99px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font-weight:700;font-size:13.5px;cursor:pointer;white-space:nowrap}
.rqtg .rqi{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:15px;font-weight:800;line-height:1}
.rqtg.on{border-color:#1F9D63;color:#0F6B4F;background:color-mix(in srgb,#1F9D63 9%,var(--card))}.rqtg.on .rqi{background:#1F9D63;color:#fff}
.rqtg.off{padding:4px;border-color:transparent;background:none}.rqtg.off .rqi{background:#E4DDCF;color:#6b5a45}
'''
i=s.rindex('</style>');s=s[:i]+CSS+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 02:55',s)
open(f,"w",encoding="utf-8").write(s)
