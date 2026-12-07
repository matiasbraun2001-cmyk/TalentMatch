import sys
p=sys.argv[1];s=open(p).read()
# 1) badge + button in agenda
a='${c.entrevista.gcal?" · invitación enviada por Google Calendar":""}</span>'
assert s.count(a)==1
s=s.replace(a,'${c.entrevista.gcal?" · invitación enviada por Google Calendar":""}</span>${c.entrevista.gcal?.id?` <span class="pill rsp rsp-${esc(c.entrevista.resp||"needsAction")}">${esc(RSP[c.entrevista.resp]||RSP.needsAction)}</span>`:""}')
b='<button type="button" class="linkbtn" data-agendar="${i}">Editar</button></div></li>`'
assert s.count(b)==1
s=s.replace(b,'${c.entrevista.gcal?.id?`<button type="button" class="linkbtn" data-gresp="${i}">¿Respondió?</button>`:""}<button type="button" class="linkbtn" data-agendar="${i}">Editar</button></div></li>`')
c=' $("agics").onclick=downloadIcs}'
assert s.count(c)==1
s=s.replace(c,' $("agics").onclick=downloadIcs;el.querySelectorAll("[data-gresp]").forEach(b=>b.onclick=()=>gcalCheck(+b.dataset.gresp,true))}')
# 2) status functions
d='/* ===== Google Calendar: crear el evento e invitar al candidato ===== */'
assert s.count(d)==1
s=s.replace(d,d+'''
const RSP={accepted:"✓ Aceptó la entrevista",declined:"✕ No puede asistir",tentative:"? Quizás asista",needsAction:"⏳ Esperando respuesta"};
async function gcalCheck(i,loud){const c=cands[i];const iv=c?.entrevista;if(!iv?.gcal?.id)return;
 try{const m=await window.claude?.use?.("mcp").catch(()=>null);if(!m)throw{message:"nomcp"};
  const r=await m.callTool(GCAL,"get_event",{eventId:iv.gcal.id},{cache:false});const pl=r?.payload??r;
  const lm=String(iv.mail||"").toLowerCase();const att=(Array.isArray(pl?.attendees)?pl.attendees:[]).find(x=>String(x?.email||"").toLowerCase()===lm);
  const st=att?.responseStatus||"needsAction";const prev=iv.resp;iv.resp=st;iv.respAt=Date.now();render();
  if(loud||prev!==st){if(st==="accepted")say(`${c.name} aceptó la entrevista del ${fmtIv(iv)}. ¡Todo listo!`,"happy");
   else if(st==="declined")say(`${c.name} respondió que no puede asistir el ${fmtIv(iv)}. ¿Buscamos otro horario?`,"oops",[["Reagendar",()=>{$("cbub").hidden=true;document.querySelector(`[data-agendar="${i}"]`)?.click()}]]);
   else if(st==="tentative")say(`${c.name} respondió "Quizás". Te conviene confirmar con un mensaje.`,"oops");
   else if(loud)say(`${c.name} todavía no respondió la invitación. Google le mandó el mail con los botones Sí, No y Quizás.`,"oops")}}
 catch(e){if(loud)say(gcalErr(e).replace("No pude crear el evento","No pude ver la respuesta"),"oops")}}
async function gcalCheckAll(){for(let i=0;i<cands.length;i++){const iv=cands[i]?.entrevista;if(iv?.gcal?.id&&iv.resp!=="accepted"&&iv.resp!=="declined")await gcalCheck(i,false)}}
''')
# 3) check all once when agenda first shows
e=' if(!its.length){el.hidden=true;return}el.hidden=false;'
assert s.count(e)==1
s=s.replace(e,' if(!its.length){el.hidden=true;return}el.hidden=false;if(!window.__tmRspChecked&&its.some(x=>x.c.entrevista.gcal?.id)){window.__tmRspChecked=true;setTimeout(gcalCheckAll,1500)}')
# 4) css
f='</style>'
s=s.replace(f,'.rsp{display:inline-block;font-size:13px;padding:2px 10px;border-radius:999px;margin-left:6px;background:var(--surface,#eee);color:var(--ink,#222)}.rsp-accepted{background:#E3F6EF;color:#1E6B53}.rsp-declined{background:#F7E4E9;color:#8E3A4E}.rsp-tentative{background:#FBF0D6;color:#6E5214}\n</style>',1)
# 5) success message mentions buttons
g='y vas a recibir un recordatorio por mail el día antes.`'
assert s.count(g)==1
s=s.replace(g,'con los botones Sí, No y Quizás para aceptar o no. Su respuesta aparece en la agenda (botón "¿Respondió?").`')
open(p,'w').write(s)
