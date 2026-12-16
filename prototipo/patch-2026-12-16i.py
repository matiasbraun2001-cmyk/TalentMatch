# 16/12 (i): Agendar y Devolución ya no piden correo ni mandan nada: abren una vista previa (Google Calendar / mensaje) con aviso de demo y Nuvi
import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
NVIB='<svg viewBox="0 0 200 200" width="40" height="40" aria-hidden="true"><rect width="200" height="200" rx="44" fill="#0F4D47"/><path d="M56 156V100a44 44 0 0 1 88 0v56" fill="none" stroke="#D4AF7C" stroke-width="18"/><circle cx="84" cy="108" r="9" fill="#F1F5F6"/><circle cx="116" cy="108" r="9" fill="#F1F5F6"/><path d="M82 130q18 15 36 0" fill="none" stroke="#F1F5F6" stroke-width="7" stroke-linecap="round"/></svg>'
# modal
rep('<div class="modal" id="kitm" hidden>','<div class="modal" id="dpm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="dptitle" style="width:min(860px,100%)"><div class="dpdemo">'+NVIB+'<div><b>Todavía es una demo</b><span>Así se vería, pero no se envía ningún correo ni se crea nada en tu calendario.</span></div></div><div class="mhead"><h2 id="dptitle"></h2><button class="xbtn" type="button" data-close="dpm">✕ Cerrar</button></div><div id="dpbody"></div><div class="row" style="justify-content:flex-end;gap:8px;margin-top:14px" id="dpacts"></div></div></div>\n<div class="modal" id="kitm" hidden>')
# agendar sin correo
rep('const mail=$("agmail").value.trim(),wantG=$("aggcal").checked;','const mail="",wantG=false;')
rep('$("agm").hidden=true;render();chispaDo("t-wave");say("¡Listo, entrevista agendada! ¿Querés ver las entrevistas agendadas?","happy",[["Ver entrevistas agendadas",()=>{$("cbub").hidden=true;setTimeout(()=>nOpen(true),0)}],["Ahora no",()=>$("cbub").hidden=true]])};',
    '$("agm").hidden=true;render();chispaDo("t-wave");try{demoPrev("cal",agI)}catch(e){console.error(e)}};')
# devolución: estado Sigue / No sigue y botón Escribir devolución
rep('cands[i].estado=t.value;render();\n }});','cands[i].estado=t.value;render();if(t.value==="Sigue"||t.value==="No sigue")demoPrev("dev",i,t.value==="Sigue"?"sigue":"no");\n }});')
rep('function openFb(i,tone){fbI=i;','function openFb(i,tone){demoPrev("dev",i,tone||"sigue");return;fbI=i;')
helper='''
function demoPrev(kind,i,tone){const c=cands[i];if(!c)return;const nm=esc(BLIND?alias(i):c.name);const b=$("dpbody"),a=$("dpacts");a.innerHTML='<button class="cta" type="button" data-close="dpm">Entendido</button>';
 if(kind==="cal"){const iv=c.entrevista;if(!iv)return;$("dptitle").textContent="Así se vería en Google Calendar";
  const d=new Date(iv.fecha+"T"+(iv.hora||"10:00")),[h0,m0]=(iv.hora||"10:00").split(":").map(Number),dur=iv.dur||45;
  const mon=new Date(d);mon.setDate(d.getDate()-((d.getDay()+6)%7));const DN=["Lun","Mar","Mié","Jue","Vie","Sáb","Dom"],col=(d.getDay()+6)%7;
  const start=Math.max(7,h0-1),RH=56,hours=[0,1,2,3,4].map(k=>start+k);
  const top=((h0-start)*60+m0)/60*RH,ht=Math.max(34,dur/60*RH);
  const days=DN.map((n,k)=>{const x=new Date(mon);x.setDate(mon.getDate()+k);return `<span>${n}<b>${x.getDate()}</b></span>`}).join("");
  const fin=new Date(d.getTime()+dur*60000),hh=x=>String(x.getHours()).padStart(2,"0")+":"+String(x.getMinutes()).padStart(2,"0");
  const when=d.toLocaleDateString("es-AR",{weekday:"long",day:"numeric",month:"long"});const WHEN=when.charAt(0).toUpperCase()+when.slice(1)+" · "+hh(d)+" – "+hh(fin);
  const pres=iv.mod==="Presencial";const link=iv.link||"https://meet.google.com/abc-defg-hij";
  const where=pres?`<div class="dpl"><span>📍</span><div><b>${esc(iv.dir||"Dirección a confirmar")}</b></div></div>`:`<div class="dpl"><span>🎥</span><div><span class="dpmeet">Unirse con Google Meet</span><small>${esc(link.replace(/^https?:\\/\\//,""))}</small></div></div>`;
  const guests=[["RR. HH. (organiza)",true],...(iv.quien?iv.quien.split(/\\s*(?:,| y )\\s*/).filter(Boolean).map(x=>[x]):[]),[BLIND?alias(i):c.name]];
  b.innerHTML=`<div class="dpcal"><div class="dpgrid"><div class="dpdays"><i></i>${days}</div><div class="dprows" style="--rh:${RH}px">${hours.map(h=>`<div class="dpr"><span>${h}:00</span></div>`).join("")}<div class="dpev" style="top:${top}px;height:${ht}px;left:calc(44px + ${col}*((100% - 44px)/7) + 2px);width:calc((100% - 44px)/7 - 4px)"><b>Entrevista con ${nm}</b><br>${hh(d)} – ${hh(fin)}</div></div></div>
  <div class="dppop"><div class="dph"><i class="dpdot"></i><div><h3>Entrevista con ${nm}</h3><small>${esc(WHEN)}</small></div></div>${where}
  <div class="dpl"><span>👥</span><div>${guests.map(g=>`<div class="dpg"><u>${esc(g[0].slice(0,2).toUpperCase())}</u>${esc(g[0])}</div>`).join("")}</div></div>
  ${iv.notas?`<div class="dpl"><span>📝</span><div>${esc(iv.notas)}<small>Notas para la persona</small></div></div>`:""}
  <span class="dptag">Creado con NUVORA · ${esc($("puesto").value||"Búsqueda")}</span></div></div>`;
 }else{const tn=tone==="si"?"si":tone==="no"?"no":"sigue";$("dptitle").textContent=tn==="no"?"Así sería la devolución · No avanza":"Así sería la devolución · Avanza";
  const txt=feedbackFor(i,tn),sj=fbSubj(tn);
  b.innerHTML=`<span class="dppill ${tn==="no"?"no":"ok"}">${tn==="no"?"No avanza esta vez":"✓ Avanza"}</span><h3 style="margin:10px 0 2px">Devolución para ${nm}</h3><div class="dpsj">Asunto: ${esc(sj)}</div><div class="dpmsg">${esc(txt).replace(/\\n/g,"<br>")}</div>`;
  a.innerHTML='<button type="button" id="dpcopy">Copiar mensaje</button><button class="cta" type="button" data-close="dpm">Entendido</button>';
  $("dpcopy").onclick=async()=>{try{await navigator.clipboard.writeText(txt);$("dpcopy").textContent="✓ Copiado"}catch{$("dpcopy").textContent="Seleccioná y copiá a mano"}}}
 openModal("dpm")}
'''
rep('\n/* ===== p16: estado, devolución, agenda ===== */','\n/* ===== p16: estado, devolución, agenda ===== */'+helper)
css='''/* 16/12 (i): vistas previas demo */
#agmail,label[for=agmail],label.agtog{display:none!important}
.dpdemo{display:flex;gap:12px;align-items:center;background:color-mix(in srgb,#D4AF7C 22%,var(--card));border:1px solid color-mix(in srgb,#D4AF7C 55%,transparent);border-radius:14px;padding:10px 14px;margin:0 0 12px}.dpdemo svg{flex:none;border-radius:10px}.dpdemo b{display:block;color:var(--ink)}.dpdemo span{color:var(--mute);font-size:13.5px}
.dpcal{display:flex;gap:16px;align-items:flex-start;flex-wrap:wrap}.dpgrid{flex:1 1 380px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px}
.dpdays{display:grid;grid-template-columns:44px repeat(7,1fr);text-align:center;font-size:11px;color:var(--mute)}.dpdays b{display:block;font-size:16px;color:var(--ink)}
.dprows{position:relative;margin-top:6px}.dpr{height:var(--rh);border-top:1px solid var(--line);font-size:11px;color:var(--mute)}.dpr span{display:block;width:44px}
.dpev{position:absolute;background:var(--cta);color:var(--ctaink);border-radius:8px;padding:4px 6px;font-size:11.5px;line-height:1.25;overflow:hidden;box-sizing:border-box}
.dppop{flex:0 1 330px;background:var(--card);border-radius:16px;padding:16px 18px;box-shadow:0 14px 34px -16px rgb(0 0 0/.45);border:1px solid var(--line)}
.dph{display:flex;gap:10px;align-items:flex-start}.dpdot{width:14px;height:14px;border-radius:4px;background:var(--cta);margin-top:6px;flex:none}.dph h3{margin:0;font-size:18px}.dph small,.dpl small{display:block;color:var(--mute);font-size:13px}
.dpl{display:flex;gap:10px;margin-top:12px;font-size:14px}.dpl>span:first-child{width:20px;flex:none;text-align:center}.dpmeet{display:inline-block;background:var(--cta);color:var(--ctaink);border-radius:99px;padding:7px 14px;font-weight:700;font-size:13.5px}
.dpg{display:flex;align-items:center;gap:8px;margin-top:4px}.dpg u{text-decoration:none;width:24px;height:24px;border-radius:50%;background:var(--soft);display:grid;place-items:center;font-size:10px;font-weight:700;color:var(--ink)}
.dptag{display:inline-block;margin-top:14px;font-size:12px;font-weight:600;background:var(--soft);border-radius:99px;padding:4px 12px;color:var(--ink)}
.dppill{display:inline-block;border-radius:99px;padding:5px 14px;font-weight:700;font-size:13px}.dppill.ok{background:color-mix(in srgb,#3FB68B 22%,var(--card));color:var(--ink)}.dppill.no{background:color-mix(in srgb,#E6C06A 25%,var(--card));color:var(--ink)}
.dpsj{color:var(--mute);font-size:13px;margin-bottom:8px}.dpmsg{background:var(--soft);border-radius:14px;padding:14px 16px;line-height:1.55;font-size:14.5px;max-height:46vh;overflow:auto}
'''
i=s.rindex('</style>',0,s.index('<script'));s=s[:i]+css+s[i:]
open(p,'w').write(s)
