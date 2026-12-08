# Celular (Matias, Samsung A015 ~360 px, 2026-12-08): la barra de pasos se pisaba y Empresa/Historial se cortaban.
# En pantallas angostas: logo + botón de menú arriba; los pasos solo como números en una fila pareja,
# con el nombre del paso actual debajo; Empresa, Historial, link para candidatos, modo y sesión en un menú.
# Uso: python3 patch-2026-12-08af.py template.html [...]
import sys
CSS=r'''
/* ===== Celular: pasos como números + menú (2026-12-08af) ===== */
#nvmenu,#nvcur{display:none}
@media(max-width:900px){
 #nvside{display:grid!important;grid-template-columns:1fr auto;grid-template-areas:"logo menu" "steps steps" "cur cur";align-items:center;gap:6px 8px!important;padding:10px 14px 8px!important;overflow:visible!important;position:sticky!important;top:0;z-index:15}
 #nvside .nvlogo{grid-area:logo;margin:0!important;min-height:32px}#nvside .nvlogo svg.nvsym{width:22px;height:27px}#nvside .nvlogo svg.nvwm{width:120px;height:23px}
 #nvmenu{grid-area:menu;display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:6px 14px;border-radius:999px;background:var(--soft);color:var(--ink);border:0;font:600 14px Sora,sans-serif}
 #nvmenu svg{width:18px;height:18px}
 #nvside nav{grid-area:steps;display:flex!important;justify-content:space-between;align-items:center;position:relative;padding:2px 4px}
 #nvside nav::before{content:"";position:absolute;left:24px;right:24px;top:50%;height:2px;background:color-mix(in srgb,var(--ink) 15%,transparent);z-index:0}
 .nvstep{width:auto!important;padding:4px!important;min-height:44px;background:none!important;position:relative;z-index:1}
 .nvstep span{display:none!important}
 .nvstep i{width:34px;height:34px;background:var(--card);font-size:14px}
 .nvstep.on i{box-shadow:0 0 0 3px var(--nv-luz)}
 #nvcur{grid-area:cur;display:block;text-align:center;font:600 13px Sora,sans-serif;color:var(--mute);margin:0}
 #nvcur b{color:var(--ink)}
 #nvside .nvq,#nvside .sp{display:none!important}
 #nvside .nvfoot{display:none!important}
 #nvside.abierto .nvfoot{display:flex!important;flex-direction:column!important;gap:10px;position:absolute;right:10px;top:56px;width:min(290px,calc(100vw - 20px));background:var(--card);border-radius:18px;padding:14px;box-shadow:0 18px 40px -12px rgb(0 0 0/.45);z-index:30;animation:nvin .2s ease both}
 #nvside.abierto .nvfoot .row{flex-wrap:wrap}
 #nvside.abierto .who{display:flex!important;flex-direction:row;flex-wrap:wrap;align-items:center;gap:8px}
}
'''
JS=r'''
/* ===== Celular: pasos como números + menú (2026-12-08af) ===== */
(function(){const side=$("nvside");if(!side)return;const nav=side.querySelector("nav");if(!nav)return;
 nav.style.display="";const MENU='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
 const mb=document.createElement("button");mb.type="button";mb.id="nvmenu";mb.setAttribute("aria-expanded","false");mb.setAttribute("aria-controls","nvfoot");mb.innerHTML=MENU+"<span>Menú</span>";side.querySelector(".nvlogo").after(mb);
 const cur=document.createElement("p");cur.id="nvcur";cur.setAttribute("aria-live","polite");nav.after(cur);
 const toggle=o=>{side.classList.toggle("abierto",o);mb.setAttribute("aria-expanded",String(o))};
 mb.onclick=e=>{e.stopPropagation();toggle(!side.classList.contains("abierto"))};
 document.addEventListener("click",e=>{if(side.classList.contains("abierto")&&!e.target.closest("#nvfoot"))toggle(false)});
 $("nvfoot").addEventListener("click",e=>{if(e.target.closest("button:not([data-nvmode])"))setTimeout(()=>toggle(false),0)});
 document.addEventListener("keydown",e=>{if(e.key==="Escape")toggle(false)});
 const steps=[...nav.querySelectorAll(".nvstep")];
 const upd=()=>{const on=steps.find(b=>b.classList.contains("on"))||steps.find(b=>!b.classList.contains("ok"))||steps[0];const n=steps.indexOf(on)+1;cur.innerHTML=`Paso ${n} de ${steps.length} · <b>${on.querySelector("span").textContent}</b>`;steps.forEach(b=>b.setAttribute("aria-label",`Paso ${steps.indexOf(b)+1}: ${b.querySelector("span").textContent}`))};
 new MutationObserver(upd).observe(nav,{subtree:true,attributes:true,attributeFilter:["class"]});upd();
})();
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'id="nvmenu"' in s or 'nvmenu' in s: print(f,'ya tenía af'); continue
    s=s.replace('</style>',CSS+'</style>',1)
    m=s.rindex('\n}\n</script>');s=s[:m]+'\n'+JS+s[m:]
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
