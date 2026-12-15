import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# encabezado con iniciales + barra de pasos
rep('<div class="mhead"><h2 id="agtitle">Agendar entrevista</h2><button class="xbtn" type="button" data-close="agm">✕ Cerrar</button></div>\n <div class="agf"><div><label for="agdate">Día</label>',
'<div class="mhead aghd"><div class="agwho"><span class="agav" id="agav">?</span><div><small>Agendar entrevista</small><h2 id="agtitle">?</h2></div></div><span class="agtag">Con RR. HH.</span><button class="xbtn" type="button" data-close="agm">✕ Cerrar</button></div>\n <div class="agsteps" id="agsteps"><i></i><i></i><i></i></div>\n <div class="agsec"><span class="agn" data-n="1">1</span><div class="agbody"><p class="aglab">1 · Cuándo</p>\n <div class="agf"><div><label for="agdate">Día</label>')
rep('<input type="hidden" id="agtipo" value="rrhh"><div><label for="agmod">Modalidad</label><select id="agmod"><option>Videollamada</option><option>Presencial</option></select></div></div>\n <div id="aglinkw"><label for="aglink">Link de la videollamada</label><input type="text" id="aglink" placeholder="https://zoom.us/j/… o https://meet.google.com/…" inputmode="url"></div>',
'<input type="hidden" id="agtipo" value="rrhh"></div></div></div>\n <div class="agsec"><span class="agn" data-n="2">2</span><div class="agbody"><p class="aglab">2 · Dónde</p><select id="agmod" hidden><option>Videollamada</option><option>Presencial</option></select><div class="agseg" id="agseg" role="radiogroup" aria-label="Modalidad"><button type="button" role="radio" data-agm="Videollamada">🎥 Videollamada</button><button type="button" role="radio" data-agm="Presencial">📍 Presencial</button></div>\n <div id="aglinkw"><label for="aglink">Link de la videollamada</label><div class="aglinkrow"><input type="text" id="aglink" placeholder="https://zoom.us/j/… o https://meet.google.com/…" inputmode="url"><button type="button" id="agcopy" class="agcopy">Copiar link</button></div></div>')
rep('<label for="agnotes">Notas para la persona (le llegan en el correo)</label>','</div></div>\n <div class="agsec"><span class="agn" data-n="3">3</span><div class="agbody"><p class="aglab">3 · Avisar</p>\n <label for="agnotes">Notas para la persona (le llegan en el correo)</label>')
rep('<label style="display:flex;gap:8px;align-items:flex-start;font-weight:400"><input type="checkbox" id="aggcal" style="margin-top:4px"> Crear el evento','<label class="agtog"><input type="checkbox" id="aggcal"><span> Crear el evento')
rep('a tu propio correo Google no le manda invitación.</label>','a tu propio correo Google no le manda invitación.</span></label>')
rep('<input type="text" id="agwho" placeholder="por ejemplo: Paula (RR. HH.) y Mateo (desarrollo)">','<input type="text" id="agwho" placeholder="por ejemplo: Paula (RR. HH.) y Mateo (desarrollo)"></div></div>\n <div class="agsum" id="agsum"></div>')
# titulo con iniciales
rep('$("agtitle").textContent="Entrevista con "+blindText(c.name);','{const ini=String(BLIND?alias(i):c.name).trim().split(/\\s+/).map(w=>w[0]).slice(0,2).join("").toUpperCase()||"?";$("agtitle").textContent=ini;$("agav").textContent=ini}')
# logica: modalidad por botones, copiar link, progreso y resumen
js='''
/* zzzj: agendar por pasos con iniciales */
function agSync(){const m=$("agmod").value;document.querySelectorAll("[data-agm]").forEach(b=>b.setAttribute("aria-checked",String(b.dataset.agm===m)));
 const d=$("agdate").value,t=$("agtime").value,pres=m==="Presencial";const s1=!!(d&&t),s2=pres?!!$("agaddr").value.trim():true,s3=/.+@.+\\..+/.test($("agmail").value.trim());
 document.querySelectorAll("#agsteps i").forEach((x,k)=>x.className=[s1,s2,s3][k]?"on":"");document.querySelectorAll(".agn").forEach((x,k)=>{const ok=[s1,s2,s3][k];x.classList.toggle("ok",ok);x.textContent=ok?"✓":String(k+1)});
 let f="";try{if(d){const dt=new Date(d+"T"+(t||"10:00"));f=dt.toLocaleDateString("es-AR",{weekday:"long",day:"numeric",month:"long"})+" · "+(t||"")}}catch{}
 $("agsum").innerHTML=d?`📌 <b>${esc(f)}</b> · ${esc(m)}${$("aggcal").checked?" · le llega Sí / No / Quizás":""}`:""}
document.querySelectorAll("[data-agm]").forEach(b=>b.onclick=()=>{$("agmod").value=b.dataset.agm;agModUI();agSync()});
["agdate","agtime","agdur","agaddr","agmail","aggcal","aglink"].forEach(id=>{const e=$(id);e.addEventListener("input",agSync);e.addEventListener("change",agSync)});
$("agmod").addEventListener("change",agSync);
$("agcopy").onclick=async()=>{const v=$("aglink").value.trim();if(!v){$("agerr").textContent="Todavía no hay link para copiar.";return}$("agerr").textContent="";try{await navigator.clipboard.writeText(v)}catch{$("aglink").select();try{document.execCommand("copy")}catch{}}const b=$("agcopy");b.textContent="¡Copiado!";setTimeout(()=>b.textContent="Copiar link",1600)};
const _agOpen=openAg;openAg=function(i){_agOpen(i);setTimeout(agSync,30)};
'''
rep('function agModUI(){','function agModUI(){',1)
rep('$("agmod").addEventListener("change",agModUI);',js.replace('const _agOpen=openAg;openAg=function(i){_agOpen(i);setTimeout(agSync,30)};','')+'$("agmod").addEventListener("change",agModUI);',1)
rep('setTimeout(agModUI,0);','setTimeout(agModUI,0);setTimeout(agSync,30);')
css='''/* zzzj: agendar por pasos */
#agm .mbox{padding:0;overflow:hidden}#agm .mbox>*:not(.aghd):not(.agsteps){margin-left:30px;margin-right:30px}
.aghd{background:linear-gradient(120deg,#0F4D47,#1F7A5E);color:#fff;padding:22px 30px 14px;display:flex;align-items:center;gap:14px;margin:0!important}
.aghd h2{color:#fff;margin:0;font-size:24px}.aghd small{opacity:.8;font-size:13.5px}.agwho{display:flex;align-items:center;gap:14px;flex:1}
.agav{width:52px;height:52px;border-radius:50%;background:#E8DCC6;color:#0F4D47;display:grid;place-items:center;font:700 19px Sora,sans-serif;flex:none}
.agtag{background:rgba(255,255,255,.16);border-radius:99px;padding:7px 14px;font-weight:700;font-size:13.5px}
.aghd .xbtn{background:rgba(255,255,255,.16);color:#fff;border-color:transparent}
.agsteps{display:flex;gap:10px;background:#1F7A5E;padding:0 30px 16px;margin:0!important;background:linear-gradient(120deg,#0F4D47,#1F7A5E)}
.agsteps i{flex:1;height:6px;border-radius:9px;background:rgba(255,255,255,.25)}.agsteps i.on{background:#E8DCC6}
.agsec{display:flex;gap:14px;align-items:flex-start;padding:16px 0;border-top:1px solid #EEE7D6}.agsteps+.agsec{border-top:0}
.agn{width:32px;height:32px;border-radius:50%;background:#E3F3EA;color:#1F5C4A;font-weight:700;display:grid;place-items:center;flex:none;margin-top:2px}.agn.ok{background:#2F8A63;color:#fff}
.agbody{flex:1;min-width:0}.aglab{font-size:12.5px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#4a4a44;margin:0 0 8px}
.agseg{display:inline-flex;background:#F1E8D4;border-radius:99px;padding:4px;margin-bottom:8px}.agseg button{border:0;background:transparent;padding:9px 20px;border-radius:99px;font-weight:700;font-size:14.5px;color:#1d1d1f;cursor:pointer}.agseg button[aria-checked="true"]{background:#0F4D47;color:#fff}
.aglinkrow{display:flex;gap:8px;align-items:center}.aglinkrow input{flex:1}.agcopy{background:#E3F3EA;color:#0F4D47;border:0;border-radius:99px;padding:11px 18px;font-weight:700;white-space:nowrap;cursor:pointer}
.agtog{display:flex;gap:12px;align-items:flex-start;font-weight:400;margin-top:12px}.agtog input{appearance:none;-webkit-appearance:none;width:44px;height:26px;border-radius:99px;background:#D9CFB6;position:relative;flex:none;margin-top:2px;cursor:pointer;transition:background .2s}.agtog input:after{content:"";position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:left .2s}.agtog input:checked{background:#2F8A63}.agtog input:checked:after{left:21px}
.agsum{background:linear-gradient(120deg,#EEF6F1,#F6EFDC);border:1.5px solid #D6E7DC;border-radius:20px;padding:12px 18px;margin-top:6px!important;font-size:15px}.agsum:empty{display:none}
#agm .row:last-of-type{padding-bottom:24px}
'''
rep('.agf{display:grid;',css+'.agf{display:grid;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:40',s)
open(p,'w').write(s)
