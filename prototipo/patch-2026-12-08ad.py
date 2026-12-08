# Propuesta B "Fluida" (Matias, 2026-12-08): pasos al costado, Chispa nueva con la identidad NUVORA
# (el arco Umbral con cara; la franja de luz es su chispa) que cambia de color con el modo,
# solo modos claro y oscuro, sin "?", sin Mail ni Mis publicaciones, tarjetas con puntaje en anillo,
# textos más cortos y más fluidez. En la web (fuera de Claude) se ocultan lo que depende de Claude.
# Uso: python3 patch-2026-12-08ad.py template.html [...]
import sys,re
def rep(s,a,b,n=1):
    if a not in s: raise SystemExit('no encontré: '+a[:80])
    return s.replace(a,b,n)
CSS=r'''
/* ===== Ingreso más fluido, con NUVORA a la vista (2026-12-08ad) ===== */
#gate{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(20px,5vw,72px);place-items:center;padding:clamp(16px,5vw,64px)}
#gate>#login{justify-self:start;animation:nvin .5s .15s ease both}
.nvbrand{justify-self:end;display:flex;flex-direction:column;align-items:flex-start;gap:22px;max-width:520px;animation:nvin .5s ease both}
.nvbrand .logo svg.nvsym{width:54px;height:66px}.nvbrand .logo svg.nvwm{width:340px;height:65px;margin-left:10px}
.nvbrand blockquote{margin:0;font:italic 400 clamp(22px,2.4vw,30px)/1.3 "Instrument Serif",Georgia,serif;color:var(--ink)}
.nvbrand .sub{color:var(--mute);margin:0;font-size:15px}
#face.nvface{width:150px;height:188px;margin:0;overflow:visible;animation:nvfloat 3.2s ease-in-out infinite}
#face.nvface.happy{animation:pop .5s,nvfloat 3.2s .5s ease-in-out infinite}#face.nvface.sad{animation:shake .45s}
#face.nvface .ey{fill:var(--nv-arco)}#face.nvface #mouth{stroke:var(--nv-arco);stroke-width:3}
#face .nvpup{transition:transform .12s linear}
@keyframes nvfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
#login .nvhola{margin:0 0 4px;font:600 24px Sora,sans-serif}
#login .gbox-logo-hide{display:none}
@media(max-width:860px){#gate{grid-template-columns:1fr;align-content:start}.nvbrand{justify-self:center;align-items:center;text-align:center;gap:12px}.nvbrand .logo svg.nvwm{width:220px;height:42px}.nvbrand .logo svg.nvsym{width:36px;height:44px}#face.nvface{width:96px;height:120px}.nvbrand blockquote{font-size:20px}#gate>#login{justify-self:center}}
@media(prefers-reduced-motion:reduce){#face.nvface,.nvbrand,#gate>#login{animation:none!important}}

/* ===== Propuesta B: pasos al costado (2026-12-08ad) ===== */
:root{--nv-cuerpo:light-dark(#E8DCC6,#1B2347);--nvw:252px}
html{scroll-behavior:smooth}
#nvside{position:fixed;left:0;top:0;bottom:0;width:var(--nvw);z-index:15;background:var(--card);border-right:1px solid var(--line,color-mix(in srgb,var(--ink) 12%,transparent));display:flex;flex-direction:column;gap:2px;padding:20px 14px 16px;overflow:auto}
#nvside .nvlogo{display:flex;align-items:center;gap:8px;margin:0 6px 18px;min-height:40px}#nvside .nvlogo>*{max-height:34px}
#nvside .nvq{font-size:12.5px;color:var(--mute);margin:0 12px 6px;overflow-wrap:anywhere}
.nvstep{display:flex;gap:12px;align-items:center;width:100%;text-align:left;background:none;border:0;border-radius:14px;padding:10px 12px;min-height:44px;color:var(--ink);font:inherit;cursor:pointer;transition:background .2s}
.nvstep:hover{background:color-mix(in srgb,var(--soft) 70%,transparent)}.nvstep.on{background:var(--soft);font-weight:700}
.nvstep i{font-style:normal;flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:600 13px Sora,sans-serif;border:1.5px solid color-mix(in srgb,var(--ink) 22%,transparent);color:var(--mute);transition:.25s}
.nvstep.ok i{background:var(--cta,var(--nv-arco));border-color:transparent;color:var(--ctx,#fff)}
#nvside .sp{flex:1;min-height:110px}
#nvside .nvfoot{display:flex;flex-direction:column;gap:8px}
#nvside .nvfoot .row{display:flex;gap:6px;align-items:center}#nvside .nvfoot .row{flex-wrap:wrap}#nvside .nvfoot .row>button{flex:1;padding-inline:10px}#nvside #nvlink{flex-basis:100%}
#nvside .nvfoot button{min-height:40px}
.nvtg{display:inline-flex;background:var(--soft);border-radius:999px;padding:3px;flex:none}
.nvtg button{width:38px;min-height:32px!important;height:32px;padding:0;border-radius:999px;background:none;border:0;display:grid;place-items:center;color:var(--ink)}
.nvtg button[aria-pressed=true]{background:var(--card);box-shadow:0 1px 3px rgb(0 0 0/.2)}.nvtg svg{width:17px;height:17px}
#nvside .who{display:flex;flex-direction:column;align-items:flex-start;gap:2px;font-size:13px}
body.nvb header.bar{display:none}
body.nvb main.wrap,body.nvb footer.legalbar{margin-left:var(--nvw)}
body.nvb .mascot{left:16px;right:auto;bottom:118px;flex-direction:row-reverse}
body.nvb .mascot .bubble{border-radius:18px 18px 18px 6px}
#modebtn,#helpbtn,#mailbtn,#pubbtn,#blindbtn{display:none!important}
.hero h1{font-size:clamp(24px,3vw,32px)}
/* Tarjetas con puntaje en anillo */
.nvhd{display:flex;align-items:center;gap:12px}.nvhd .nm{display:block}.nvring{flex:none;width:62px;height:62px}
.nvring text{font:600 16px Sora,sans-serif;fill:var(--ink)}
.nvbars{display:grid;gap:5px;font-size:12.5px}.nvbars div{display:grid;grid-template-columns:96px 1fr 26px;gap:8px;align-items:center}
.nvbars s{text-decoration:none;color:var(--mute)}.nvbars u{display:block;height:6px;border-radius:6px;background:var(--soft);overflow:hidden;text-decoration:none}
.nvbars u b{display:block;height:100%;border-radius:6px;background:var(--k);transition:width .6s cubic-bezier(.2,.8,.2,1)}.nvbars em{font-style:normal;font-weight:700;text-align:right}
#clist li.nvtop{box-shadow:inset 0 0 0 2px var(--nv-luz),var(--sh)}
/* Fluidez */
.list li,.card{transition:transform .2s ease,box-shadow .2s ease}
.list li:hover{transform:translateY(-2px)}
@keyframes nvin{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.results>.card:not([hidden]),.list li{animation:nvin .35s ease both}
.modal:not([hidden]) .mbox{animation:nvin .25s ease both}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.results>.card,.list li,.modal .mbox{animation:none!important}.list li:hover{transform:none}}
/* Fuera de Claude: se oculta lo que depende de Claude (IA, mail, leer avisos por link) */
body.nvweb :is(#jobq,label[for=jobq],#jobbtn button[type=submit],#fbai,[data-marcoai],[data-perfai],[data-runai]){display:none!important}
body.nvweb #jobbtn{max-width:max-content!important;padding:0!important;background:none!important;box-shadow:none!important}
@media(max-width:900px){
 #nvside{position:sticky;top:0;bottom:auto;width:auto;height:auto;flex-direction:row;align-items:center;gap:4px;padding:8px 10px;overflow-x:auto;border-right:0;border-bottom:1px solid color-mix(in srgb,var(--ink) 12%,transparent)}
 #nvside .nvlogo{margin:0 8px 0 0}#nvside .nvq,#nvside .sp,#nvside .who{display:none}
 .nvstep{width:auto;white-space:nowrap;padding:8px 10px}.nvstep span{font-size:13px}
 #nvside .nvfoot{flex-direction:row}
 body.nvb main.wrap,body.nvb footer.legalbar{margin-left:0}
 body.nvb .mascot{left:auto;right:12px;bottom:12px;flex-direction:row}
}
'''
SUN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
ASIDE=('<aside id="nvside" aria-label="Pasos de la búsqueda"><div class="nvlogo logo" id="nvlogo"></div><div class="nvq" id="nvq"></div>'
 '<nav style="display:contents">'
 '<button type="button" class="nvstep" data-nvs="busq"><i>1</i><span>Búsqueda</span></button>'
 '<button type="button" class="nvstep" data-nvs="cv"><i>2</i><span>Cargar CV</span></button>'
 '<button type="button" class="nvstep" data-nvs="comp"><i>3</i><span>Comparar</span></button>'
 '<button type="button" class="nvstep" data-nvs="ent"><i>4</i><span>Entrevistas</span></button>'
 '<button type="button" class="nvstep" data-nvs="fin"><i>5</i><span>Cerrar búsqueda</span></button></nav>'
 '<div class="sp"></div><div class="nvfoot" id="nvfoot"><div class="row" id="nvrow"><span class="nvtg" role="group" aria-label="Modo de color">'
 f'<button type="button" data-nvmode="light" aria-label="Modo claro" aria-pressed="false">{SUN}</button><button type="button" data-nvmode="dark" aria-label="Modo oscuro" aria-pressed="false">{MOON}</button></span></div></div></aside>')
CHISPA='''<svg viewBox="0 0 74 92" aria-hidden="true">
<ellipse cx="37" cy="88" rx="22" ry="4" fill="rgb(20 20 30/.16)"/>
<path d="M14 84V36a23 23 0 0 1 46 0v48" fill="var(--nv-cuerpo)"/>
<path d="M14 84V36a23 23 0 0 1 46 0v48" fill="none" stroke="var(--nv-arco)" stroke-width="10" stroke-linecap="round"/>
<g id="ceyes"><circle cx="29" cy="35" r="4.3" fill="var(--nv-arco)"/><circle cx="45" cy="35" r="4.3" fill="var(--nv-arco)"/><circle class="pup" cx="30" cy="33.8" r="1.5" fill="var(--nv-cuerpo)"/><circle class="pup" cx="46" cy="33.8" r="1.5" fill="var(--nv-cuerpo)"/></g>
<path class="m-happy" d="M31.5 43q5.5 4.5 11 0" stroke="var(--nv-arco)" stroke-width="2.6" fill="none" stroke-linecap="round"/><path class="m-grin" d="M30 42q7 9 14 0z" fill="var(--nv-arco)"/><g class="m-grin"><circle cx="23" cy="41" r="2.4" fill="var(--nv-luz)" opacity=".8"/><circle cx="51" cy="41" r="2.4" fill="var(--nv-luz)" opacity=".8"/></g>
<g class="m-oops"><ellipse cx="37" cy="45" rx="3" ry="3.6" fill="var(--nv-arco)"/><path d="M24 27l8 3M50 27l-8 3" stroke="var(--nv-arco)" stroke-width="2.4" stroke-linecap="round"/></g>
<rect x="32" y="52" width="10" height="32" rx="5" fill="var(--nv-luz)"/>
<path d="M64 6l2.2 5.3 5.3 2.2-5.3 2.2L64 21l-2.2-5.3-5.3-2.2 5.3-2.2z" fill="var(--nv-luz)"/>
<path id="arm" d="M9 60q-7-3-6-13" stroke="var(--nv-arco)" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M65 60q7 4 4 12" stroke="var(--nv-arco)" stroke-width="5" fill="none" stroke-linecap="round"/>
</svg></button></div>'''
JS=r'''
/* Ingreso: los ojos de Chispa siguen el puntero */
(function(){const f=$("face");if(!f)return;addEventListener("pointermove",e=>{if($("gate").hidden)return;const r=f.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height*.3,dx=e.clientX-cx,dy=e.clientY-cy,d=Math.hypot(dx,dy)||1,k=Math.min(1.6,d/80);f.querySelectorAll(".nvpup").forEach(p=>p.style.transform=`translate(${(dx/d*k).toFixed(2)}px,${(dy/d*k).toFixed(2)}px)`)},{passive:true})})();

/* ===== Propuesta B: pasos al costado (2026-12-08ad) ===== */
(function(){const side=$("nvside");if(!side)return;document.body.classList.add("nvb");if(window.NV_SERVIDOR)document.body.classList.add("nvweb");
 const lg=$("barlogo");if(lg)$("nvlogo").append(...[...lg.childNodes].map(n=>n.cloneNode(true)));
 const foot=$("nvfoot"),r2=document.createElement("div");r2.className="row";foot.prepend(r2);for(const id of ["orgbtn","histbtn"]){const b=$(id);if(b){b.classList.add("ghost");r2.append(b)}}
 const ch=$("chispa"),fix=()=>{ch.style.bottom=innerWidth>900?Math.max(16,innerHeight-foot.getBoundingClientRect().top+10)+"px":""};addEventListener("resize",fix);side.addEventListener("scroll",fix,{passive:true});new ResizeObserver(fix).observe(foot);new MutationObserver(fix).observe(foot,{childList:true,subtree:true});setTimeout(fix,0);
 const who=document.querySelector("header.bar .who");if(who)foot.append(who);
 const go=el=>{if(!el)return;el.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"})};
 const act={busq:()=>$("opensearch").click(),cv:()=>go($("drop")),comp:()=>go($("compare")),ent:()=>go($("agenda").hidden?$("compare"):$("agenda")),fin:()=>$("endsearch").click()};
 side.querySelectorAll("[data-nvs]").forEach(b=>b.onclick=()=>act[b.dataset.nvs]());
 const st=k=>side.querySelector(`[data-nvs="${k}"]`);
 const sync=()=>{const q=$("pillname")?.textContent||"";$("nvq").textContent=q;st("busq").classList.toggle("ok",!!q);const n=document.querySelectorAll("#clist li").length;st("cv").classList.toggle("ok",n>0);st("comp").classList.toggle("ok",n>1);
  st("ent").classList.toggle("ok",!$("agenda").hidden);for(const k of ["busq","cv","comp","ent"]){const b=st(k);b.querySelector("i").textContent=b.classList.contains("ok")?"✓":b.querySelector("i").dataset.n||(b.querySelector("i").dataset.n=b.querySelector("i").textContent)}};
 side.querySelectorAll(".nvstep i").forEach(i=>i.dataset.n=i.textContent);
 new MutationObserver(sync).observe(document.querySelector("main.wrap"),{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});sync();
 const map=[["drop","cv"],["compare","comp"],["agenda","ent"]];const io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){const m=map.find(x=>x[0]===e.target.id);if(m){side.querySelectorAll(".nvstep").forEach(b=>b.classList.toggle("on",b.dataset.nvs===m[1]))}}},{rootMargin:"-30% 0px -60% 0px"});
 for(const [id] of map){const el=$(id);if(el)io.observe(el)}
})();
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'id="nvside"' in s: print(f,'ya tenía el parche ad'); continue
    s=rep(s,'</style>',CSS+'</style>')
    s=rep(s,'</header>\n<main class="wrap">','</header>\n'+ASIDE+'\n<main class="wrap">')
    # Chispa nueva: reemplaza el SVG de la batería
    i=s.index('<button class="cbody" type="button" id="cbody"');j=s.index('<svg',i);k=s.index('</svg></button></div>',j)+len('</svg></button></div>')
    s=s[:j]+CHISPA+s[k:]
    # Solo claro y oscuro
    s=rep(s,'const MODES=["auto","light","dark"],MODEN={auto:"Auto",light:"Claro",dark:"Oscuro"};','const MODES=["light","dark"],MODEN={light:"Claro",dark:"Oscuro"};')
    s=rep(s,'function applyMode(m){if(m==="auto")delete document.documentElement.dataset.mode;else document.documentElement.dataset.mode=m;',
            'function applyMode(m){document.documentElement.dataset.mode=m;document.querySelectorAll("[data-nvmode]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.nvmode===m)));')
    s=rep(s,'let MODE=ls.get("tm-mode");if(!MODES.includes(MODE))MODE="auto";applyMode(MODE);',
            'let MODE=ls.get("tm-mode");if(!MODES.includes(MODE))MODE=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";applyMode(MODE);\nconst setMode=m=>{if(m===MODE)return;MODE=m;ls.set("tm-mode",MODE);applyMode(MODE);chispaDo?.("t-spin");say(`Modo ${MODEN[MODE].toLowerCase()}.`,"happy")};document.querySelectorAll("[data-nvmode]").forEach(b=>b.onclick=()=>setMode(b.dataset.nvmode));')
    s=rep(s,'$("modebtn").onclick=()=>{MODE=MODES.at((MODES.indexOf(MODE)+1)%3);ls.set("tm-mode",MODE);applyMode(MODE);say(MODE==="auto"?"Modo automático: sigo la configuración de tu dispositivo.":`Modo ${MODEN[MODE].toLowerCase()} activado. Lo recuerdo para la próxima.`,"happy")};',
            '$("modebtn").onclick=()=>setMode(MODE==="dark"?"light":"dark");')
    # Tarjetas: anillo con nota /10 y barras por área, ordenadas por encaje
    s=rep(s,'$("clist").innerHTML=cands.map((c,i)=>`<li class="${c.fresh?"rise":""}"',
            'const _rs=cands.map(c=>analyze(c,search,W)),_ord=_rs.map((r,i)=>i).sort((a,b)=>_rs[b].total-_rs[a].total),_pos=[];_ord.forEach((i,k)=>_pos[i]=k);\n const _ring=t=>{const r=25,C=2*Math.PI*r,v=Math.max(10,Math.min(100,t))/100;return `<svg class="nvring" viewBox="0 0 62 62" aria-hidden="true"><circle cx="31" cy="31" r="${r}" fill="none" stroke="var(--soft)" stroke-width="7"/><circle cx="31" cy="31" r="${r}" fill="none" stroke="var(--nv-arco)" stroke-width="7" stroke-linecap="round" stroke-dasharray="${(C*v).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 31 31)"/><text x="31" y="37" text-anchor="middle">${notaTot(t)}</text></svg>`};\n $("clist").innerHTML=cands.map((c,i)=>`<li style="order:${_pos[i]}" class="${c.fresh?"rise":""}${_pos[i]===0&&cands.length>1?" nvtop":""}"')
    a=s.index('$("clist").innerHTML=cands.map((c,i)=>');b0=s.index('<span class="st"><span class="cell sm"',a);b1=s.index('<span class="nm">${esc(c.name)}</span>',b0)+len('<span class="nm">${esc(c.name)}</span>')
    s=s[:b0]+'<span class="nvhd">${_ring(_rs[i].total)}<span><span class="nm">${esc(c.name)}</span><span class="muted" style="font-size:13px">${_pos[i]===0&&cands.length>1?"Mejor encaje":"Puesto "+(_pos[i]+1)}</span></span></span><span class="nvbars">${CATS.map((k,j)=>`<div><s>${k.short}</s><u><b style="width:${Math.round(_rs[i].areas[k.id].score*100)}%;--k:${col(j)}"></b></u><em>${nota10(_rs[i].areas[k.id].score).toLocaleString("es-AR")}</em></div>`).join("")}</span>'+s[b1:]
    # Textos más cortos
    s=rep(s,'Adjuntá los CV y NUVORA los lee, los evalúa y te muestra fortalezas, puntos a mejorar y qué aporta cada persona. Abre con 5 CV ficticios de ejemplo.','Cargá los CV y mirá quién encaja mejor. Empieza con 5 CV de ejemplo.')
    s=rep(s,'Vista del administrador: ves todo lo de cada búsqueda y cada candidato, pero no cargás ni borrás CV, no agendás ni evaluás. Eso lo hacen RR. HH. y el líder técnico.','Vista de administrador: mirás todo, sin cargar, agendar ni evaluar.')
    s=rep(s,'Vista del líder técnico: ves las competencias y habilidades técnicas de cada candidato, adjuntás la entrevista técnica y la evaluás. El CV completo, los datos de contacto y la agenda los maneja RR. HH.','Vista de líder técnico: ves lo técnico de cada persona y evaluás su entrevista técnica.')
    s=rep(s,'<span class="muted">Arrastralos desde tu carpeta o elegilos · PDF o TXT · hasta 50 candidatos</span>','<span class="muted">PDF o TXT · hasta 50</span>')
    s=rep(s,'<b>Adjuntá los CV</b>','<b>Soltá los CV acá</b>')
    s=rep(s,'<span class="muted">Arrastrá acá archivos o tarjetas de CV · con el consentimiento del candidato</span>','<span class="muted">Con el consentimiento del candidato</span>')
    s=rep(s,'>Pegar texto<','>Pegar aviso<')
    # Tutorial (lo hace Chispa): sin pasos de lo que ya no está
    s=rep(s,' ["#jobbtn","Avisos de cualquier rubro","Pegá solo el link de un aviso de LinkedIn, Computrabajo, ZonaJobs, Indeed o cualquier sitio y tocá “Investigar”: Claude arma un informe de qué busca, tareas, responsabilidades y perfil."],\n',' ["#nvside","Los pasos","Seguí los pasos de arriba hacia abajo. Tocá uno para ir directo."],\n')
    s=rep(s,'"Arrastrá acá los currículums en PDF o TXT, o tocá “Elegir archivos”. Podés comparar hasta 50 personas a la vez."','"Soltá acá los CV en PDF o TXT. Hasta 50 por búsqueda."')
    s=rep(s,'"Acá ves el puesto. Con “Editar búsqueda y criterios” cambiás los requisitos, el peso de cada área y los criterios de RR. HH. que usa la IA."','"El puesto que buscás. Desde acá cambiás requisitos y pesos."')
    s=rep(s,'["#clist","Cada CV se analiza a la vista","La batería arranca en rojo y se llena hasta verde mientras el CV se carga, se evalúa y se calcula su porcentaje. Cuando está lista, tocá “Ver análisis”."]','["#clist","Una tarjeta por persona","El anillo es su nota de 1 a 10 y las barras, cada área. Están ordenadas de mejor a peor encaje."]')
    s=rep(s,'"Ranking de todos los candidatos: cada color es un área (técnicos, blandas, aptitudes, formación, experiencia). Tocá una fila para abrir su informe."','"El ranking de todos. Tocá una fila para abrir su informe."')
    s=rep(s,'"La torta muestra de qué está hecho el puntaje y cuánto falta. Debajo, ventajas, desventajas, cada área y el lugar para adjuntar la prueba técnica."','"De qué está hecho el puntaje, ventajas, desventajas y la prueba técnica."')
    s=rep(s,'["#cbody","Chispa te ayuda","Si algo sale mal, como un CV que no se puede leer, Chispa aparece para explicarte qué pasó. Tocalo cuando quieras pedir ayuda."]','["#cbody","Soy Chispa","Te aviso si algo sale mal. Tocame cuando necesites ayuda o quieras ver este tutorial de nuevo."]')
    # Ingreso: Chispa grande en vez de la carita, NUVORA a la vista y la frase de la marca
    s=rep(s,'family=Sora:wght@500;600;700&','family=Instrument+Serif:ital@1&family=Sora:wght@500;600;700&')
    i=s.index('<svg class="face" id="face"');j=s.index('</svg>',i)+6
    s=s[:i]+s[j:]
    s=rep(s,'<h2 style="margin-top:10px;text-align:center" id="lhead">Ingresar</h2>','<h2 class="nvhola" id="lhead">Hola de nuevo</h2><p class="muted" style="margin:0 0 6px">Entrá para seguir con tus búsquedas.</p>')
    lg_i=s.index('<form class="gbox" id="login" novalidate>');lg_j=s.index('<div class="logo">',lg_i);lg_k=s.index('<h2 class="nvhola"',lg_j)
    logo=s[lg_j:lg_k].strip()
    s=s[:lg_j]+s[lg_k:]
    brand=('<div class="nvbrand" aria-hidden="false">'+logo.replace('nvwmc0','nvwmcB')+
      '<svg class="face nvface" id="face" viewBox="0 0 64 80" aria-hidden="true">'
      '<path d="M8 76V30a24 24 0 0 1 48 0v46" style="fill:var(--nv-cuerpo);stroke:none"/>'
      '<path d="M8 76V30a24 24 0 0 1 48 0v46" style="fill:none;stroke:var(--nv-arco);stroke-width:9;stroke-linecap:round"/>'
      '<circle class="ey" cx="23" cy="26" r="3.5"/><circle class="ey" cx="41" cy="26" r="3.5"/>'
      '<circle class="nvpup" cx="23.8" cy="25" r="1.2" style="fill:var(--nv-cuerpo)"/><circle class="nvpup" cx="41.8" cy="25" r="1.2" style="fill:var(--nv-cuerpo)"/>'
      '<path id="mouth" d="M22 42 L42 42" style="fill:none;stroke-linecap:round"/>'
      '<rect x="27.5" y="50" width="9" height="26" rx="4.5" style="fill:var(--nv-luz)"/>'
      '<path d="M57 2l2 4.8 4.8 2-4.8 2L57 15.6l-2-4.8-4.8-2 4.8-2z" style="fill:var(--nv-luz);stroke:none"/></svg>'
      '<blockquote>«Cada persona tiene un talento, una historia que merece ser escuchada, más allá de un currículum.»</blockquote>'
      '<p class="sub">Las oportunidades empiezan cuando aprendemos a mirar más allá.</p></div>')
    s=rep(s,'<div id="gate">\n  <form class="gbox" id="login" novalidate>','<div id="gate">\n  '+brand+'\n  <form class="gbox" id="login" novalidate>')
    s=rep(s,'Prototipo: por ahora entra cualquier mail con formato válido y cualquier contraseña. El mail no se verifica y la contraseña no se guarda.','Prototipo: entra cualquier mail válido con cualquier contraseña.')
    s=rep(s,'Usuarios de prueba, uno por rol. Elegí uno, escribí cualquier contraseña y aceptá los términos. Con tu propio mail entrás con acceso completo.','Probá un rol:')
    s=rep(s,'function openMailAsk(){if(!user)return;','function openMailAsk(){if(!user||window.NV_SERVIDOR)return;')
    # JS al final del bloque principal
    m=s.rindex('\n}\n</script>')
    s=s[:m]+'\n'+JS+s[m:]
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
