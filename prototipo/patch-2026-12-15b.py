# 15/12 (b): campanita de notificaciones, estados de invitación, recordatorios y colores por tipo (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
BELL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 8H4c0-1 2-2 2-8z"/><path d="M10 21a2 2 0 0 0 4 0"/></svg>'
MARK=('<button type="button" id="nvbell" aria-label="Notificaciones" aria-expanded="false" aria-controls="nvpanel" title="Notificaciones">'+BELL+'<span id="nvbadge" hidden>0</span></button>\n'
'<section id="nvpanel" role="dialog" aria-label="Notificaciones" hidden><div class="npH"><h2>Notificaciones</h2><button type="button" class="linkbtn" id="nvall">Marcar todas como leídas</button><button type="button" class="xbtn" id="nvclose" aria-label="Cerrar notificaciones">✕</button></div>'
'<ul id="nvlist" class="nvlist"></ul>'
'<details id="nvsim"><summary>Probar respuestas del candidato <span class="muted">(solo en el prototipo)</span></summary><p class="muted" style="margin:6px 0">Como todavía no hay servidor, acá simulás lo que haría el candidato o el paso del tiempo para ver cómo llegan los avisos.</p><div id="nvsimlist"></div></details></section>\n')
CSS='''
/* 15/12 (b): campanita y notificaciones. Colores por tipo; siempre con ícono y texto. */
#nvbell,#nvpanel{display:none}body[data-role] #nvbell{display:inline-flex}
#nvbell{position:fixed;top:14px;right:18px;z-index:14;width:46px;height:46px;min-height:0;padding:0;border-radius:999px;align-items:center;justify-content:center;background:var(--card);color:var(--ink);border:1px solid var(--line);box-shadow:0 4px 14px -8px rgb(0 0 0/.35)}
#nvbell svg{width:22px;height:22px}#nvbadge{position:absolute;top:-4px;right:-4px;min-width:20px;height:20px;padding:0 5px;border-radius:99px;background:#DC2626;color:#fff;font:700 12px/20px Sora,sans-serif;text-align:center;box-shadow:0 0 0 2px var(--bg)}
#nvbell.nuevas svg{color:var(--cta)}#nvbell.ring svg{animation:nvring 1.1s ease-in-out 2;transform-origin:50% 8px}
@keyframes nvring{0%,100%{transform:rotate(0)}15%{transform:rotate(14deg)}30%{transform:rotate(-12deg)}45%{transform:rotate(8deg)}60%{transform:rotate(-5deg)}}
@media(prefers-reduced-motion:reduce){#nvbell.ring svg{animation:none}}
body[data-role] #nvpanel:not([hidden]){display:flex}
#nvpanel{position:fixed;top:68px;right:16px;z-index:30;width:min(410px,calc(100vw - 24px));max-height:calc(100vh - 90px);flex-direction:column;background:var(--card);border-radius:20px;box-shadow:0 0 0 1px var(--line),0 24px 50px -20px rgb(0 0 0/.45);overflow:hidden}
.npH{display:flex;align-items:center;gap:8px;padding:14px 16px 10px;border-bottom:1px solid var(--line)}.npH h2{flex:1;margin:0;font-size:18px}.npH .linkbtn{font-size:13.5px}.npH .xbtn{min-height:34px;width:34px;padding:0}
.nvlist{list-style:none;margin:0;padding:6px 8px;overflow:auto;flex:1;display:grid;gap:6px;align-content:start}
.nvlist .vacio{padding:26px 12px;text-align:center;color:var(--mute)}
.nit{display:flex;gap:12px;padding:10px;border-radius:14px;background:var(--bg);border-left:4px solid var(--nc)}.nit.nuevo{background:color-mix(in srgb,var(--nc) 9%,var(--card))}
.nic{flex:none;width:38px;height:38px;border-radius:12px;display:grid;place-items:center;background:color-mix(in srgb,var(--nc) 18%,var(--card));color:var(--nc)}.nic svg{width:20px;height:20px}
.nbd{min-width:0;display:grid;gap:3px}.nbd p{margin:0;font-size:14.5px}.nbd small{color:var(--mute);font-size:12.5px}
.nlab{justify-self:start;font-size:12px;font-weight:700;padding:2px 9px;border-radius:99px;background:color-mix(in srgb,var(--nc) 16%,var(--card));color:color-mix(in srgb,var(--nc) 55%,var(--ink))}
.nit.nuevo .nlab::before{content:"● ";color:var(--nc)}.nit.done .nbd p{opacity:.65}
.nact{display:flex;gap:6px;flex-wrap:wrap;margin-top:4px}.nact button{min-height:32px;padding:0 12px;font-size:13px;border-radius:99px}
#nvsim{border-top:1px solid var(--line);padding:8px 16px 12px;font-size:14px;max-height:34vh;overflow:auto}#nvsim summary{cursor:pointer;font-weight:700}
.nsimr{display:grid;gap:4px;margin:8px 0;padding-bottom:8px;border-bottom:1px dashed var(--line)}.nsimr .row{gap:4px;flex-wrap:wrap}.nsimr button{min-height:32px;padding:0 10px;font-size:12.5px;border-radius:99px}
#nvside .nvfoot .row>button{white-space:nowrap}#nvside .nvfoot #cfgbtn{flex:1 1 100%}
body[data-role=admin] #nvsim,body[data-role=lider] #nvsim{display:none}
.ichip{display:inline-block;font-size:12px;font-weight:700;padding:2px 9px;border-radius:99px;margin-left:6px;vertical-align:middle;background:color-mix(in srgb,var(--nc) 16%,var(--card));color:color-mix(in srgb,var(--nc) 55%,var(--ink))}
@media(max-width:900px){#nvbell{top:9px;right:112px;width:42px;height:42px;z-index:16}#nvpanel{top:60px;right:12px;left:12px;width:auto}}
'''
JS=r'''
/* ===== 15/12 (b): campanita, estados de invitación y recordatorios ===== */
const NI=(p)=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const NT={
 aceptada:{c:"#16A34A",l:"Aceptada",i:NI('<path d="M5 12.5l4.5 4.5L19 7"/>')},
 rechazada:{c:"#DC2626",l:"Rechazada",i:NI('<path d="M6 6l12 12M18 6L6 18"/>')},
 pendiente:{c:"#EAB308",l:"Pendiente",i:NI('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>')},
 confirmada:{c:"#2563EB",l:"Entrevista programada",i:NI('<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M9 15l2 2 4-4"/>')},
 recordatorio:{c:"#9333EA",l:"Recordatorio",i:NI('<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 8H4c0-1 2-2 2-8z"/><path d="M10 21a2 2 0 0 0 4 0"/>')},
 reprog:{c:"#EA5808",l:"Reprogramación solicitada",i:NI('<path d="M20 12a8 8 0 1 1-2.6-5.9M20 4v4.5h-4.5"/>')},
 cancelada:{c:"#6B7280",l:"Cancelada",i:NI('<circle cx="12" cy="12" r="8.5"/><path d="M6.5 17.5l11-11"/>')},
 sinresp:{c:"#9333EA",l:"Sin respuesta",i:NI('<circle cx="12" cy="12" r="8.5"/><path d="M8.5 12h7"/>')}
};
const INV_LAB={pendiente:"Pendiente",aceptada:"Aceptada",rechazada:"Rechazada",cancelada:"Cancelada",reprog:"Reprogramación solicitada",sinresp:"Sin respuesta"};
const nBox=()=>{const r=ROLE();return r==="full"?"rrhh":r};
const nGet=()=>ls.get("tm-notifs")||{};
let nUnread0=-1;
function nList(){return (nGet()[nBox()]||[]).slice().sort((a,b)=>b.at-a.at)}
function nPush(boxes,n){const all=nGet();let mine=false;
 for(const b0 of boxes){const b=b0==="full"?"rrhh":b0;const L=all[b]||(all[b]=[]);if(L.some(x=>x.k===n.k))continue;L.unshift({...n,id:"n"+Date.now().toString(36)+Math.random().toString(36).slice(2,6),at:Date.now(),read:false});all[b]=L.slice(0,80);if(b===nBox())mine=true}
 ls.set("tm-notifs",all);nRefresh(mine)}
function nResolve(nid){const all=nGet();for(const b of Object.keys(all))for(const n of all[b])if(n.nid===nid&&["pendiente","recordatorio","sinresp","reprog"].includes(n.t))n.done=true;ls.set("tm-notifs",all)}
const nNid=c=>c.nid||(c.nid="c"+Date.now().toString(36)+Math.random().toString(36).slice(2,5));
function invSet(c,est,o={}){const iv=c?.entrevista;if(!iv)return;const inv=iv.inv||(iv.inv={estado:null,hist:[]});if(inv.estado===est&&!o.force)return;
 inv.estado=est;inv.hist.push({e:est,at:Date.now()});nNid(c);
 const nm=c.name,when=fmtIv(iv),tec=iv.tipo==="tec",to=tec?["rrhh","lider"]:["rrhh"],base={nid:c.nid,nm,pz:$("puesto").value||"Puesto sin nombre",cuando:when},K=est+":"+c.nid+":"+inv.hist.length;
 const TX={pendiente:`La invitación enviada a ${nm} todavía no recibió respuesta.`,aceptada:`${nm} aceptó tu invitación para la entrevista${tec?" técnica":""}.`,rechazada:`${nm} rechazó la invitación a la entrevista${tec?" técnica":""}.`,cancelada:`La invitación a ${nm} fue cancelada.`,reprog:`${nm} solicitó modificar el horario de la entrevista.`,sinresp:`La invitación a ${nm} no recibió respuesta en el plazo de ${(+ls.get("tm-notif-plazo")||24)} horas.`};
 if(est==="pendiente"){nPush(to,{...base,k:"a:"+K,t:"confirmada",tx:`Se programó la entrevista${tec?" técnica":""} con ${nm} para el ${when}.${iv.quien?" Entrevistan: "+iv.quien+".":""}`});nPush(["rrhh"],{...base,k:K,t:"pendiente",tx:TX.pendiente})}
 else nPush(["aceptada","rechazada","cancelada"].includes(est)&&tec?["rrhh","lider"]:["rrhh"],{...base,k:K,t:est,tx:TX[est]});
 if(["aceptada","rechazada","cancelada"].includes(est))nResolve(c.nid)}
function invAfterSave(c,prev,prevF){const iv=c.entrevista;if(prev)iv.inv=prev;const F=iv.fecha+"|"+iv.hora;
 if(!prev)invSet(c,"pendiente");else if(prevF!==F){nResolve(nNid(c));invSet(c,"pendiente",{force:true})}
 renderBell()}
function invCancel(c){if(c?.entrevista?.inv&&c.entrevista.inv.estado!=="cancelada")invSet(c,"cancelada")}
function invFromGoogle(c,st){if(st==="accepted")invSet(c,"aceptada");else if(st==="declined")invSet(c,"rechazada")}
function invChip(c){const e=c.entrevista?.inv?.estado;if(!e)return "";const t=NT[e]||NT.pendiente;return `<span class="ichip" style="--nc:${t.c}">${INV_LAB[e]}</span>`}
function nWhenTxt(ms){const d=Date.now()-ms;if(d<6e4)return "ahora";if(d<36e5)return "hace "+Math.round(d/6e4)+" min";if(d<864e5)return "hace "+Math.round(d/36e5)+" h";return new Date(ms).toLocaleDateString("es-AR",{day:"numeric",month:"short"})}
function nCheck(force){if(!user)return;const fr=+ls.get("tm-notif-freq")||60,now=Date.now();if(!force&&window.__nLast&&now-window.__nLast<fr*60000)return;window.__nLast=now;
 const plazo=(+ls.get("tm-notif-plazo")||24)*36e5;
 cands.forEach(c=>{const iv=c.entrevista,inv=iv?.inv;if(!inv||["aceptada","rechazada","cancelada"].includes(inv.estado))return;nNid(c);
  const last=inv.hist.filter(h=>h.e==="pendiente").pop()?.at||inv.hist[0]?.at||now;
  if(inv.estado==="pendiente"&&now-last>plazo)invSet(c,"sinresp");
  const d=new Date(iv.fecha+"T"+(iv.hora||"09:00")),left=d-now;
  if(left>0&&left<48*36e5)nPush(["rrhh"],{nid:c.nid,nm:c.name,pz:$("puesto").value||"Puesto sin nombre",cuando:fmtIv(iv),k:"r:"+c.nid+":"+iv.fecha+iv.hora,t:"recordatorio",tx:`La entrevista con ${c.name} se aproxima (${fmtIv(iv)}) y todavía no tenés confirmación del candidato.`})});
 renderAgenda?.()}
function nRefresh(fresh){const un=nList().filter(n=>!n.read).length;const b=$("nvbell"),bd=$("nvbadge");bd.hidden=!un;bd.textContent=un>99?"99+":un;b.classList.toggle("nuevas",un>0);b.setAttribute("aria-label",un?`Notificaciones: ${un} sin leer`:"Notificaciones");
 if(fresh&&un>nUnread0&&nUnread0>=0){b.classList.remove("ring");void b.offsetWidth;b.classList.add("ring");nvBeep()}
 nUnread0=un;if(!$("nvpanel").hidden)nPanel()}
function nPanel(){const L=nList();$("nvlist").innerHTML=L.length?L.map(n=>{const t=NT[n.t]||NT.pendiente;return `<li class="nit${n.read?"":" nuevo"}${n.done?" done":""}" style="--nc:${t.c}"><span class="nic">${t.i}</span><div class="nbd"><span class="nlab">${t.l}${n.done?" · resuelta":""}</span><p>${esc(blindText(n.tx))}</p><small>${esc(blindText(n.nm))} · ${esc(n.pz||"")} · ${esc(n.cuando||"")} · ${nWhenTxt(n.at)}</small><div class="nact"><button type="button" class="cta" data-nver="${n.id}">Ver detalle</button>${n.read?"":`<button type="button" data-nread="${n.id}">Marcar como leída</button>`}</div></div></li>`}).join(""):'<li class="vacio">Todavía no hay notificaciones. Cuando agendes una entrevista, acá vas a ver las respuestas.</li>';
 const r=ROLE();if(r==="rrhh"||r==="full"){const its=cands.map((c,i)=>({c,i})).filter(x=>x.c.entrevista?.inv);$("nvsimlist").innerHTML=its.length?its.map(({c,i})=>`<div class="nsimr"><b>${esc(blindText(c.name))}</b> <span class="muted">· ${INV_LAB[c.entrevista.inv.estado]||""}</span><div class="row">${[["aceptada","Aceptó"],["rechazada","Rechazó"],["cancelada","Canceló"],["reprog","Pidió otro horario"],["pendiente","Sigue pendiente"],["sinresp","Pasó el plazo"]].map(([e,l])=>`<button type="button" data-nsim="${i}|${e}">${l}</button>`).join("")}<button type="button" data-nsim="${i}|rec">Forzar recordatorio</button></div></div>`).join(""):'<p class="muted">Agendá una entrevista para poder probar las respuestas.</p>'}}
function renderBell(){if(!$("nvbell"))return;nRefresh(false)}
function nOpen(on){const p=$("nvpanel");p.hidden=!on;$("nvbell").setAttribute("aria-expanded",String(on));if(on)nPanel()}
$("nvbell").onclick=e=>{e.stopPropagation();nOpen($("nvpanel").hidden)};$("nvclose").onclick=()=>nOpen(false);
$("nvall").onclick=()=>{const all=nGet(),L=all[nBox()]||[];L.forEach(n=>n.read=true);ls.set("tm-notifs",all);nRefresh(false)};
document.addEventListener("click",e=>{if(!e.target.isConnected)return;if(!$("nvpanel").hidden&&!e.target.closest("#nvpanel,#nvbell"))nOpen(false)});
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!$("nvpanel").hidden){nOpen(false);$("nvbell").focus()}});
$("nvpanel").addEventListener("click",e=>{
 const r=e.target.closest("[data-nread]");if(r){const all=nGet(),n=(all[nBox()]||[]).find(x=>x.id===r.dataset.nread);if(n){n.read=true;ls.set("tm-notifs",all);nRefresh(false)}return}
 const v=e.target.closest("[data-nver]");if(v){const all=nGet(),n=(all[nBox()]||[]).find(x=>x.id===v.dataset.nver);if(!n)return;n.read=true;ls.set("tm-notifs",all);nOpen(false);nRefresh(false);
  const i=cands.findIndex(c=>c.nid===n.nid);if(i<0){say("Esa persona ya no está en esta búsqueda.","oops");return}
  sel=i;picked=true;render();setTimeout(()=>{const a=$("agenda"),t=a&&!a.hidden&&getComputedStyle(a).display!=="none"?a:$("report");t.scrollIntoView({block:"start",behavior:"smooth"})},60);return}
 const s=e.target.closest("[data-nsim]");if(s){const [i,e2]=s.dataset.nsim.split("|"),c=cands[+i];if(!c)return;
  if(e2==="rec"){const iv=c.entrevista;nNid(c);nPush(["rrhh"],{nid:c.nid,nm:c.name,pz:$("puesto").value||"Puesto sin nombre",cuando:fmtIv(iv),k:"r:"+c.nid+":"+iv.fecha+iv.hora,t:"recordatorio",tx:`La entrevista con ${c.name} se aproxima (${fmtIv(iv)}) y todavía no tenés confirmación del candidato.`})}
  else{if(["aceptada","rechazada","cancelada"].includes(c.entrevista?.inv?.estado)&&e2!==c.entrevista.inv.estado&&e2!=="reprog"){oops("Esa invitación ya está cerrada. Para volver a probar, editá la entrevista y guardala de nuevo.");return}invSet(c,e2)}
  render();nPanel()}});
window.nNotifInit=()=>{renderBell();if(!window.__nTimer){window.__nTimer=setInterval(()=>nCheck(false),60000);setTimeout(()=>nCheck(true),2500)}};
'''
CFGHTML=('<label for="cfgplazo" style="margin-top:6px">Cuánto esperar una respuesta antes de avisar "Sin respuesta"</label><select id="cfgplazo"><option value="12">12 horas</option><option value="24">24 horas</option><option value="48">48 horas</option><option value="72">72 horas</option></select>'
'<label for="cfgfreq">Cada cuánto revisar las invitaciones pendientes</label><select id="cfgfreq"><option value="15">Cada 15 minutos</option><option value="60">Cada hora</option><option value="240">Cada 4 horas</option></select>'
'<p class="muted">Cuando se agenda una entrevista técnica, el aviso le llega a RR. HH., al líder técnico y a la persona que va a hacer la entrevista.</p></div>')
CFGJS='''
$("cfgplazo").value=String(+ls.get("tm-notif-plazo")||24);$("cfgfreq").value=String(+ls.get("tm-notif-freq")||60);
$("cfgplazo").onchange=e=>ls.set("tm-notif-plazo",+e.target.value);$("cfgfreq").onchange=e=>ls.set("tm-notif-freq",+e.target.value);
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<div class="modal" id="revm" hidden>',MARK+'<div class="modal" id="revm" hidden>')
    assert '</style>' in s; s=s.replace('</style>',CSS+'</style>',1)
    s=rep(s,'<p class="muted">Cuando se agenda una entrevista técnica, el aviso le llega a RR. HH., al líder técnico y a la persona que va a hacer la entrevista.</p></div>',CFGHTML)
    s=rep(s,'$("cfgbtn").onclick=()=>{cfgSync();cfgTab("pref");openModal("cfgm")};','$("cfgbtn").onclick=()=>{cfgSync();cfgTab("pref");openModal("cfgm")};'+CFGJS+JS)
    # enganches
    s=rep(s,'function applyRole(){const r=ROLE();','function applyRole(){const r=ROLE();setTimeout(()=>window.nNotifInit?.(),0);')
    s=rep(s,'const c=cands[agI];const prevG=c.entrevista?.gcal||null;','const c=cands[agI];const prevG=c.entrevista?.gcal||null,prevInv=c.entrevista?.inv||null,prevF=c.entrevista?c.entrevista.fecha+"|"+c.entrevista.hora:null;')
    s=rep(s,'preguntas:agQs.filter(x=>x.on).map(x=>x.q)};','preguntas:agQs.filter(x=>x.on).map(x=>x.q)};invAfterSave(c,prevInv,prevF);')
    s=rep(s,'if(c){delete c.entrevista;}','if(c){invCancel(c);delete c.entrevista;}')
    s=rep(s,'iv.resp=st;iv.respAt=Date.now();render();','iv.resp=st;iv.respAt=Date.now();invFromGoogle(c,st);render();')
    s=rep(s,'<b>${esc(c.name)}</b> <span class="muted">· ${esc(c.entrevista.mod)}','<b>${esc(c.name)}</b>${invChip(c)} <span class="muted">· ${esc(c.entrevista.mod)}')
    open(f,"w",encoding="utf-8").write(s)
