# 16/12 (b): botón "Probar demo", pantalla de carga limpia, cartel de aviso prolijo, saludo de Nuvi y título del tablero
import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# 1. Probar demo
rep('<h2 class="nvhola" id="lhead">Hola de nuevo</h2><p class="muted" style="margin:0 0 6px">Entrá para seguir con tus búsquedas.</p>',
 '<h2 class="nvhola" id="lhead">Hola de nuevo</h2><p class="muted" style="margin:0 0 6px">Entrá para seguir con tus búsquedas.</p>\n    <button class="cta" type="button" id="demogo" style="width:100%;margin:10px 0 4px">▶ Probar demo</button><p class="muted" id="demonote" style="margin:0 0 4px;font-size:13px;text-align:center">Entrás directo como RR. HH., con datos de ejemplo. Sin correo ni contraseña.</p><div class="demosep" aria-hidden="true"><span>o ingresá con tu correo</span></div>')
rep('document.addEventListener("click",e=>{const b=e.target.closest("[data-demo]");',
 '$("demogo").onclick=()=>{$("lmail").value=DEMO.rrhh;$("lpass").value="demo";$("lterms").checked=true;$("login").requestSubmit()};\ndocument.addEventListener("click",e=>{const b=e.target.closest("[data-demo]");')
rep('<p class="muted" style="margin:14px 0 0">Prototipo: entra cualquier mail válido con cualquier contraseña.</p>','<p class="muted" style="margin:14px 0 0">Al entrar aceptás los Términos y la Política. Es una demo: entra cualquier mail válido con cualquier contraseña.</p>')
# 2. pantalla de carga: sola y centrada; cartel prolijo
rep('.prog i{display:block;height:100%;width:0;background:var(--c1);',
    '.prog i{display:block;height:100%;width:0;background:var(--cta);')
s=s.replace('</style>','''/* 16/12 (b) */
#gate:has(#splash:not([hidden])){grid-template-columns:1fr;place-items:center}#gate:has(#splash:not([hidden])) .nvbrand{display:none}#gate>#splash{justify-self:center;animation:nvin .4s ease both}
.demosep{display:flex;align-items:center;gap:10px;margin:12px 0 0;color:var(--mute);font-size:13px}.demosep::before,.demosep::after{content:"";flex:1;height:1px;background:var(--line)}
#nosave{background:var(--card);color:var(--ink);border:1px solid var(--line);border-left:5px solid var(--cta);box-shadow:0 10px 28px -12px rgb(0 0 0/.35);font-size:14px;line-height:1.4}
#nosave button{flex:none;width:auto;min-width:max-content;background:var(--cta);color:var(--ctaink);padding:8px 16px}
</style>''',1) if False else s
i=s.rindex('</style>');s=s[:i]+'''/* 16/12 (b) */
#gate:has(#splash:not([hidden])){grid-template-columns:1fr;place-items:center}#gate:has(#splash:not([hidden])) .nvbrand{display:none}#gate>#splash{justify-self:center;animation:nvin .4s ease both}
.demosep{display:flex;align-items:center;gap:10px;margin:12px 0 0;color:var(--mute);font-size:13px}.demosep::before,.demosep::after{content:"";flex:1;height:1px;background:var(--line)}
#nosave{background:var(--card);color:var(--ink);border:1px solid var(--line);border-left:5px solid var(--cta);box-shadow:0 10px 28px -12px rgb(0 0 0/.35);font-size:14px;line-height:1.4}
#nosave button{flex:none;width:auto;min-width:max-content;background:var(--cta);color:var(--ctaink);padding:8px 16px}
'''+s[i:]
rep('<span><b>Ojo:</b> fuera de Claude, lo que cargás y guardás se pierde si cerrás o recargás esta página. Abrí NUVORA dentro de Claude para que quede guardado en tu cuenta.</span>',
    '<span><b>Es una demo.</b> Los datos son de ejemplo y no se guardan: si cerrás o recargás la página, vuelve a empezar.</span>')
# 3. Nuvi saluda con la frase nueva
HI='Hola, soy Nuvi, estoy para ayudarte'
rep('window.__hola=false;document.addEventListener("pointerdown"','window.NVHI="%s";window.__hola=false;document.addEventListener("pointerdown"'%HI)
rep('if(window.__hola&&text!=="¡Hola!")return;','if(window.__hola&&text!==window.NVHI)return;')
rep('say("¡Hola!","happy")}catch{}},300)','say(window.NVHI,"happy")}catch{}},300)')
rep('$("ctext").textContent.startsWith("¡Hola!")','$("ctext").textContent.startsWith("Hola, soy Nuvi")')
# título del tablero cuando nadie cumple todo pero hay encajes parciales
rep('"Todavía nadie cumple todos los requisitos excluyentes"}</h2>',
    'main.length?`${main.length} ${main.length==1?"persona encaja":"personas encajan"} en parte: confirmá lo que falta en la entrevista`:"Todavía nadie cumple todos los requisitos excluyentes"}</h2>')
open(p,'w').write(s)
