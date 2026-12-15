import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
rep('<span>Ver análisis de informe</span></button>','<span>Ver análisis de informe</span></button><button type="button" class="nvstep" data-nvs="rec"><i>·</i><span>Recordatorios de entrevista</span></button>')
rep('const act={busq:later','const act={rec:()=>recOpen(),busq:later')
rep('<div class="modal" id="pubm" hidden>','<div class="modal" id="recm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="rectitle" style="width:min(820px,100%)"><div class="mhead"><h2 id="rectitle">Recordatorios de entrevista</h2><button class="xbtn" type="button" data-close="recm">✕ Cerrar</button></div><div id="recbody"></div></div></div>\n<div class="modal" id="pubm" hidden>')
rep(' renderAgenda?.()}\nfunction nRefresh',''' {const lead=+ls.get("tm-rec-lead")||60;cands.forEach(c=>{const iv=c.entrevista;if(!iv||["rechazada","cancelada"].includes(iv.inv?.estado))return;const left=new Date(iv.fecha+"T"+(iv.hora||"09:00"))-now;
  if(left>0&&left<=lead*60000){nNid(c);nPush(["rrhh","lider"],{nid:c.nid,nm:c.name,pz:$("puesto").value||"Puesto sin nombre",cuando:fmtIv(iv),k:"rl:"+c.nid+":"+iv.fecha+iv.hora+":"+lead,t:"recordatorio",tx:`${recLeadTxt(lead,iv)} · entrevista con ${initials(c.name)}.`})}})}
 renderAgenda?.()}
const recLeadTxt=(m,iv)=>m>=1440?"Mañana "+(iv.hora||""):m>=60?"En "+(m/60)+" hora":"En "+m+" minutos";
function recWho(i){const c=cands[i];return BLIND?alias(i):c.name}
function recChip(c){const e=c.entrevista?.inv?.estado;const m={aceptada:["ok","Aceptó"],pendiente:["wait","Sin respuesta"],sinresp:["wait","Sin respuesta"],rechazada:["no","Rechazó"],reprog:["wait","Pidió otra hora"],cancelada:["no","Cancelada"]}[e];return m?`<span class="recchip ${m[0]}">${m[1]}</span>`:`<span class="recchip">Sin invitación</span>`}
function recOpen(){const lead=+ls.get("tm-rec-lead")||60;const its=cands.map((c,i)=>({c,i})).filter(x=>x.c.entrevista?.fecha).sort((a,b)=>(a.c.entrevista.fecha+(a.c.entrevista.hora||"")).localeCompare(b.c.entrevista.fecha+(b.c.entrevista.hora||"")));
 const today=new Date();today.setHours(0,0,0,0);const dow=(today.getDay()+6)%7;const mon=new Date(today);mon.setDate(today.getDate()-dow);
 const iso=d=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");const DN=["Lun","Mar","Mié","Jue","Vie"];
 const week=DN.map((n,k)=>{const d=new Date(mon);d.setDate(mon.getDate()+k);const f=iso(d),ev=its.filter(x=>x.c.entrevista.fecha===f);return `<div class="recday${f===iso(new Date())?" hoy":""}"><b>${n} ${d.getDate()}</b>${ev.length?ev.map(x=>`<span class="recev">${esc(x.c.entrevista.hora||"")} · ${esc(initials(x.c.name))}</span>`).join(""):'<small>—</small>'}</div>`}).join("");
 const nowT=Date.now(),next=its.filter(x=>new Date(x.c.entrevista.fecha+"T"+(x.c.entrevista.hora||"09:00"))>=nowT-36e5);
 const LS=[[15,"15 minutos antes"],[60,"1 hora antes"],[1440,"1 día antes"]];
 $("recbody").innerHTML=`<h3 class="rech">Esta semana</h3><div class="recweek">${week}</div>
 <h3 class="rech">Cuándo te aviso</h3><div class="reclead" role="radiogroup" aria-label="Cuándo te aviso">${LS.map(([m,l])=>`<button type="button" role="radio" aria-checked="${m===lead}" data-reclead="${m}">${l}</button>`).join("")}</div><p class="muted" id="recsaved" style="margin:6px 0 0;font-size:13px">El aviso te llega en la campanita. Se guarda solo.</p>
 <h3 class="rech">Próximas entrevistas</h3>${next.length?next.map(x=>`<div class="recrow"><span class="avt">${esc(initials(x.c.name))}</span><div><b>${esc(recWho(x.i))}</b><small>${esc(fmtIv(x.c.entrevista))}${x.c.entrevista.mod?" · "+esc(x.c.entrevista.mod):""}</small></div>${recChip(x.c)}</div>`).join(""):'<p class="muted">Todavía no hay entrevistas agendadas. Cuando agendes una, aparece acá.</p>'}`;
 openModal("recm");try{nCheck(true)}catch{}}
document.addEventListener("click",e=>{const b=e.target.closest?.("[data-reclead]");if(!b)return;ls.set("tm-rec-lead",+b.dataset.reclead);document.querySelectorAll("[data-reclead]").forEach(x=>x.setAttribute("aria-checked",String(x===b)));const m=$("recsaved");if(m)m.textContent="✓ Guardado: te aviso "+b.textContent.toLowerCase()+".";try{nCheck(true)}catch{}})
function nRefresh''')
css='''.recweek{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.recday{background:#f4faf6;border:1.5px solid #BFDCCA;border-radius:14px;padding:8px;min-height:84px;display:flex;flex-direction:column;gap:4px}.recday.hoy{border-color:#2f9e5b;background:#e5f4ea}.recday b{font-size:13px;color:#1f6b3a}.recday small{color:#8a9a8f}.recev{background:#2f9e5b;color:#fff;border-radius:99px;padding:2px 8px;font-size:12.5px;font-weight:700;align-self:flex-start}
.rech{margin:16px 0 8px;font-size:15px}.reclead{display:flex;gap:8px;flex-wrap:wrap}.reclead button{border-radius:99px;border:1.5px solid #BFDCCA;background:#fff;color:#1d1d1f;padding:8px 14px;font-weight:600;cursor:pointer}.reclead button[aria-checked=true]{background:#e5f4ea;border-color:#2f9e5b;color:#1f6b3a}
.recrow{display:flex;align-items:center;gap:10px;background:#fff;border:1.5px solid #e7dfcb;border-radius:14px;padding:9px 12px;margin:0 0 6px}.recrow>div{flex:1}.recrow small{display:block;color:#5b6b60;font-size:13px}.recchip{border-radius:99px;padding:3px 11px;font-size:13px;font-weight:700;background:#efe9da;color:#4a4a45}.recchip.ok{background:#d8f0e0;color:#1f6b3a}.recchip.wait{background:#fbeccb;color:#7a5a10}.recchip.no{background:#f3d9d5;color:#8a2f25}
@media(max-width:620px){.recweek{grid-template-columns:1fr 1fr}}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 19:30',s)
open(p,'w').write(s)
