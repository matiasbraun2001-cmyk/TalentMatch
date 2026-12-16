# 15/12 (a): engranaje de Configuración (Preferencias, Notificaciones, Etiquetas) y "Mi mail" -> "Mi correo" (pedido de Matias).
import sys,re
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
GEAR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>'
TAGS=[("Modalidad",["Remoto","Híbrido","Presencial","Remoto con reuniones esporádicas"]),
("Ubicación",["Zona geográfica o localidad","Cercanía (5, 10 o 25 km)","Disponibilidad para viajar","Disponibilidad para mudarse","Trabajo en campo o rutero"]),
("Jornada y tipo de contrato",["Full-time","Part-time","Por horas o por proyecto","Horario fijo","Horario flexible","Turnos rotativos","Fines de semana y feriados","Nocturno","Efectivo","Temporal o eventual","Pasantía","Freelance o monotributo"]),
("Disponibilidad",["Disponibilidad inmediata","Contratación urgente","Con preaviso (15 o 30 días)","En búsqueda activa"]),
("Idiomas",["Inglés","Portugués","Italiano","Francés","Alemán","Chino mandarín","Básico (A1-A2)","Intermedio (B1-B2)","Avanzado (C1)","Bilingüe o nativo (C2)","Inglés técnico","Certificación internacional"]),
("Nivel de experiencia",["Sin experiencia o primer empleo","Trainee o pasante","Junior (0 a 2 años)","Semi senior (2 a 5 años)","Senior (más de 5 años)","Team leader","Supervisor o coordinador","Jefe o gerente","Director"])]
tags="".join(f'<div class="cfgtg"><h4>{g}</h4><div class="cfgchips">'+"".join(f'<span class="chip" style="--k:var(--c0)">{t}</span>' for t in ts)+'</div></div>' for g,ts in TAGS)
MODAL=('<div class="modal" id="cfgm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="cfgtitle" style="width:min(720px,100%)"><div class="mhead"><h2 id="cfgtitle">Configuración</h2><button class="xbtn" type="button" data-close="cfgm">✕ Cerrar</button></div>'
'<div class="cfgtabs" role="tablist" aria-label="Secciones de Configuración"><button type="button" role="tab" data-cfgtab="pref" aria-selected="true">Preferencias</button><button type="button" role="tab" data-cfgtab="notif" aria-selected="false">Notificaciones</button><button type="button" role="tab" data-cfgtab="etiq" aria-selected="false">Etiquetas</button></div>'
'<div class="cfgpane" data-cfgpane="pref"><p class="muted" style="margin:0 0 4px">Son solo tuyas: cada persona, con cualquier rol, elige las suyas. Se guardan para la próxima vez que entres.</p>'
'<h3>Modo de color</h3><div class="cfgopts" role="radiogroup" aria-label="Modo de color"><button type="button" role="radio" data-cfgmode="light"><b>Claro</b><span>Fondo claro</span></button><button type="button" role="radio" data-cfgmode="dark"><b>Oscuro</b><span>Fondo oscuro</span></button><button type="button" role="radio" data-cfgmode="rest"><b>Descanso</b><span>Colores cálidos y suaves, cansan menos la vista</span></button></div>'
'<label class="cfgsw"><input type="checkbox" id="cfgcb"><span><b>Colores para daltonismo</b><span class="muted">Cambia verde y rojo por azul y naranja, y suma símbolos. Funciona con cualquier modo.</span></span></label>'
'<h3>Tamaño de letra</h3><div class="cfgopts" role="radiogroup" aria-label="Tamaño de letra"><button type="button" role="radio" data-cfgfs="s"><b>Pequeña</b><span>10 % más chica</span></button><button type="button" role="radio" data-cfgfs="n"><b>Normal</b><span>Como venía</span></button><button type="button" role="radio" data-cfgfs="m"><b>Mediana</b><span>12 % más grande</span></button><button type="button" role="radio" data-cfgfs="l"><b>Grande</b><span>25 % más grande</span></button></div>'
'<p class="cfgsample" id="cfgsample"><b>Así se ve el texto.</b> Este renglón cambia al instante con el tamaño que elijas, para que veas cómo queda antes de cerrar.</p></div>'
'<div class="cfgpane" data-cfgpane="notif" hidden><p class="muted" style="margin:0 0 4px">Qué querés que suene o se vea cuando pasa algo en tus búsquedas.</p>'
'<label class="cfgsw"><input type="checkbox" id="cfgsnd"><span><b>Sonido de las notificaciones</b><span class="muted">Un sonido corto y suave cuando llega un aviso. Podés activarlo o desactivarlo cuando quieras.</span></span></label>'
'<div class="row" style="gap:8px"><button type="button" id="cfgsndtest">Probar el sonido</button></div>'
'<p class="muted">Cuando se agenda una entrevista técnica, el aviso le llega a RR. HH., al líder técnico y a la persona que va a hacer la entrevista.</p></div>'
'<div class="cfgpane" data-cfgpane="etiq" hidden><p class="muted" style="margin:0 0 6px">Estos son los 6 grupos de etiquetas que elegiste. Cómo se cargan y cómo se usan para filtrar lo definimos juntos.</p>'+tags+'</div>'
'</div></div>\n')
CSS=('''
/* 15/12 (a): Configuración, modo Descanso, daltonismo, tamaño de letra */
:root[data-mode=rest]{color-scheme:light;--bg:#EADFC8;--card:#F6EEDC;--soft:#DDCFB2;--ink:#2B2820;--mute:#5A5445;--line:#D3C4A5;--dash:#B9A983;--miss:#DDCFB2;--cta:#6B4A2B;--ctah:#553A21;--ctaink:#fff;--logo:#4A3A25;--pri:#2B2820}
:root[data-cb=on]{--ok:light-dark(#1F5FA8,#7DB7F0);--bad:light-dark(#B04A00,#F4A15A);--warn:light-dark(#8A6D00,#E6C06A)}
#cfgbtn{display:inline-flex;align-items:center;justify-content:center;gap:6px}#cfgbtn svg{width:18px;height:18px;flex:none}
.cfgtabs{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 14px;border-bottom:1px solid var(--line);padding-bottom:10px}.cfgtabs button{min-height:40px;border-radius:999px;font-weight:600}.cfgtabs button[aria-selected=true]{background:var(--cta);color:var(--ctaink)}
.cfgpane{display:grid;gap:12px}.cfgpane h3{margin:8px 0 0}
.cfgopts{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px}.cfgopts button{display:grid;gap:2px;text-align:left;justify-items:start;padding:10px 14px;min-height:64px;border-radius:16px;background:var(--soft);border:2px solid transparent}.cfgopts button span{font-size:13px;color:var(--mute);font-weight:400}.cfgopts button[aria-checked=true]{border-color:var(--cta);background:color-mix(in srgb,var(--cta) 10%,var(--card))}.cfgopts button[aria-checked=true] b::after{content:" ✓"}
.cfgsw{display:flex;gap:12px;align-items:flex-start;cursor:pointer;margin:0}.cfgsw input{width:22px;height:22px;margin-top:2px;flex:none;accent-color:var(--cta)}.cfgsw>span{display:grid;gap:2px}.cfgsw .muted{font-weight:400}
.cfgsample{margin:0;padding:12px 14px;border-radius:14px;background:var(--soft)}
.cfgtg h4{margin:8px 0 6px;font-size:14px}.cfgchips{display:flex;flex-wrap:wrap;gap:6px}.cfgchips .chip{white-space:normal}
:root[data-cb=on] .ctag::before,:root[data-cb=on] .nofit b::before{content:"● "}
''')
JS=r'''
/* ===== 15/12 (a): Configuración: modo (claro, oscuro, descanso), daltonismo, tamaño de letra y sonido ===== */
const FSZ={s:.9,n:1,m:1.12,l:1.25};
function applyFs(k){document.body.style.zoom=FSZ[k]===1?"":FSZ[k];document.querySelectorAll("[data-cfgfs]").forEach(b=>b.setAttribute("aria-checked",String(b.dataset.cfgfs===k)))}
let FS=ls.get("tm-fs");if(!FSZ[FS])FS="n";applyFs(FS);
function applyCb(on){document.documentElement.dataset.cb=on?"on":"off";$("cfgcb").checked=!!on}
let CB=!!ls.get("tm-cb");applyCb(CB);
let SND=ls.get("tm-sound");if(SND==null)SND=true;$("cfgsnd").checked=SND;
window.nvBeep=(force)=>{if(!force&&!SND)return;try{const C=window.AudioContext||window.webkitAudioContext,a=new C(),o=a.createOscillator(),g=a.createGain();o.type="sine";o.frequency.setValueAtTime(660,a.currentTime);o.frequency.setValueAtTime(880,a.currentTime+.12);g.gain.setValueAtTime(.0001,a.currentTime);g.gain.exponentialRampToValueAtTime(.18,a.currentTime+.02);g.gain.exponentialRampToValueAtTime(.0001,a.currentTime+.4);o.connect(g);g.connect(a.destination);o.start();o.stop(a.currentTime+.42);setTimeout(()=>a.close?.(),600)}catch{}};
function cfgSync(){document.querySelectorAll("[data-cfgmode]").forEach(b=>b.setAttribute("aria-checked",String(b.dataset.cfgmode===MODE)))}
function cfgTab(k){document.querySelectorAll("[data-cfgtab]").forEach(b=>b.setAttribute("aria-selected",String(b.dataset.cfgtab===k)));document.querySelectorAll("[data-cfgpane]").forEach(p=>p.hidden=p.dataset.cfgpane!==k)}
document.querySelectorAll("[data-cfgtab]").forEach(b=>b.onclick=()=>cfgTab(b.dataset.cfgtab));
document.querySelectorAll("[data-cfgmode]").forEach(b=>b.onclick=()=>{setMode(b.dataset.cfgmode);cfgSync()});
document.querySelectorAll("[data-cfgfs]").forEach(b=>b.onclick=()=>{FS=b.dataset.cfgfs;ls.set("tm-fs",FS);applyFs(FS)});
$("cfgcb").onchange=e=>{CB=e.target.checked;ls.set("tm-cb",CB);applyCb(CB)};
$("cfgsnd").onchange=e=>{SND=e.target.checked;ls.set("tm-sound",SND);if(SND)nvBeep(true)};
$("cfgsndtest").onclick=()=>nvBeep(true);
$("cfgbtn").onclick=()=>{cfgSync();cfgTab("pref");openModal("cfgm")};
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    # modo Descanso
    s=rep(s,'const MODES=["light","dark"],MODEN={light:"Claro",dark:"Oscuro"};','const MODES=["light","dark","rest"],MODEN={light:"Claro",dark:"Oscuro",rest:"Descanso"};')
    s=rep(s,'$("modebtn").onclick=()=>setMode(MODE==="dark"?"light":"dark");','$("modebtn").onclick=()=>setMode(MODE==="dark"?"light":"dark");'+JS)
    # botón en el menú, en el lugar del sol y la luna
    s,n=re.subn(r'<span class="nvtg".*?</span></div></div></aside>','</div></aside>',s,count=1,flags=re.S);assert n==1
    s=rep(s,'<button type="button" id="mailbtn"','<button type="button" id="cfgbtn" title="Configuración: preferencias, notificaciones y etiquetas">'+GEAR+'<span>Configuración</span></button><button type="button" id="mailbtn"')
    s=rep(s,'for(const id of ["orgbtn","histbtn","mailbtn"])','for(const id of ["orgbtn","histbtn","mailbtn","cfgbtn"])')
    s=rep(s,'<div class="modal" id="revm" hidden>',MODAL+'<div class="modal" id="revm" hidden>')
    s=rep(s,'"orgm","revm"].forEach','"orgm","revm","cfgm"].forEach')
    assert '</style>' in s; s=s.replace('</style>',CSS+'</style>',1)
    # "Mi mail" -> "Mi correo" (solo textos que se ven)
    s=re.sub(r'\b(Mi|mi|tu|su|el|un|este|ese|del|por|de|al) mail\b',lambda m:m.group(1)+' correo',s)
    s=re.sub(r'\bmails\b','correos',s);s=s.replace('Mail leído','Correo leído').replace('>Mail<','>Correo<')
    for a,b in [("El mail tiene","El correo tiene"),("Ese mail","Ese correo"),("tu propio mail","tu propio correo"),("como mail para","como correo para"),("[mail de privacidad","[correo de privacidad"),("[mail de contacto]","[correo de contacto]"),("[mail]","[correo]"),("nombre, mail,","nombre, correo,"),("El mail del candidato","El correo del candidato"),("Este mail no","Este correo no"),("(IA, mail,","(IA, correo,"),("?\"Mail\":/^texto","?\"Correo\":/^texto"),("Te faltó escribir el mail","Te faltó escribir el correo"),("Poné un mail","Poné un correo"),("Escribí un mail","Escribí un correo"),("un mail válido","un correo válido"),("Sin espacios ni tildes en el mail","Sin espacios ni tildes en el correo"),("escribí su mail","escribí su correo"),("No encontré mails","No encontré correos"),("Pegala en tu mail","Pegala en tu correo"),("respondé este mail","respondé este correo"),("con el mail del","con el correo del"),("el mail (el de","el correo (el de"),("mail (el de la cuenta","correo (el de la cuenta")]:
        s=s.replace(a,b)
    open(f,"w",encoding="utf-8").write(s)
