import sys
p='/tmp/tm/template.html'; h=open(p).read()
def rep(a,b,n=1):
    global h
    c=h.count(a)
    if c!=n: sys.exit(f"count {c} for: {a[:90]}")
    h=h.replace(a,b)

# --- 50 CV ---
rep('MAX=10,','MAX=50,')
rep('PDF o TXT · hasta 10 candidatos','PDF o TXT · hasta 50 candidatos')
rep('Podés comparar hasta 10 personas a la vez.','Podés comparar hasta 50 personas a la vez.')
rep(' const lim=cands.length>6?8000:15000;',' const lim=cands.length>20?3500:cands.length>6?8000:15000;')

# --- Puntaje: competencias, tecnologías y habilidades; cursos como diferencial ---
rep('const DEFAULT_W={tec:35,soft:20,apt:15,edu:20,exp:10};','const DEFAULT_W={tec:35,soft:25,apt:20,edu:10,exp:10};')
rep('{id:"apt",name:"Aptitudes",short:"Aptitudes",','{id:"apt",name:"Aptitudes y competencias",short:"Competencias",')
rep('{id:"tec",name:"Conocimientos técnicos",short:"Técnicos",','{id:"tec",name:"Tecnologías y habilidades técnicas (hard)",short:"Técnicos",')
rep('{id:"soft",name:"Habilidades blandas",short:"Blandas",','{id:"soft",name:"Habilidades blandas (soft)",short:"Blandas",')
rep('function analyze(cv,search,W){\n','function analyzeBase(cv,search,W){\n')
rep(''' res.parts=CATS.map(c=>({id:c.id,v:W[c.id]/wsum*100*res.areas[c.id].score}));
 res.total=Math.round(res.parts.reduce((a,p)=>a+p.v,0));
 return res;
}''',''' res.parts=CATS.map(c=>({id:c.id,v:W[c.id]/wsum*100*res.areas[c.id].score}));
 res.total=Math.round(res.parts.reduce((a,p)=>a+p.v,0));
 res.cursos=coursesOf(cv.text);
 return res;
}
/* Cursos y capacitaciones adicionales: no entran en la comparación base (que es igual para todos);
   suman como diferencial, hasta +5, solo para quienes se destacan (a 10 puntos o menos del mejor). */
const COURSE_RX=/\\b(curso|cursos|certificaci[oó]n|certificad[oa]|certified|bootcamp|capacitaci[oó]n|diplomatura|workshop|taller)\\b/i;
const DEGREE_RX=/\\b(licenciatura|ingenier[ií]a|tecnicatura|carrera|universidad|secundari[oa]|bachiller)\\b/i;
function coursesOf(text){const out=[];for(const l of String(text).split(/\\n/)){const s=l.replace(/^[\\s•·\\-*]+/,"").trim();if(s.length<6||s.length>160)continue;if(COURSE_RX.test(s)&&!DEGREE_RX.test(s)&&!/^(cursos|certificaciones|capacitaciones)\\s*:?\\s*$/i.test(s))out.push(s.slice(0,90))}return [...new Set(out)].slice(0,10)}
const BONUS_MAX=5,STANDOUT=10;
let baseMemo=new WeakMap();
function baseOf(cv,search,W){let m=baseMemo.get(search);if(!m){m=new Map();baseMemo.set(search,m)}const k=JSON.stringify(W)+"|"+cv.name+"|"+cv.text.length+"|"+cv.text.slice(0,80);let r=m.get(k);if(!r){r=analyzeBase(cv,search,W);if(m.size>400)m.clear();m.set(k,r)}return r}
function analyze(cv,search,W){
 const r=baseOf(cv,search,W);const pool=(typeof cands!=="undefined"&&Array.isArray(cands))?cands:[];
 const inPool=pool.some(c=>c===cv||(c.name===cv.name&&c.text===cv.text));
 if(!inPool||pool.length<2)return{...r,bonus:0,destaca:false};
 const best=Math.max(...pool.map(c=>baseOf(c,search,W).total));const destaca=r.total>=best-STANDOUT;
 const bonus=destaca?Math.min(BONUS_MAX,r.cursos.length):0;
 return{...r,parts:bonus?[...r.parts,{id:"bonus",v:bonus}]:r.parts,total:Math.min(100,r.total+bonus),base:r.total,bonus,destaca};
}''')
# CSS color for bonus
rep(':root[data-mode=light]{color-scheme:light}',':root{--c5:#8E6BBF}\n:root[data-mode=light]{color-scheme:light}')
# Legend & detail
rep('''<div><span><span class="dot" style="--k:var(--miss)"></span>Le falta</span><span>${100-r.total}</span></div></div></div>''',
 '''${r.bonus?`<div><span><span class="dot" style="--k:var(--c5)"></span>Diferencial: cursos</span><span>+${r.bonus}</span></div>`:""}<div><span><span class="dot" style="--k:var(--miss)"></span>Le falta</span><span>${100-r.total}</span></div></div></div>''')
rep('''${c.id==="exp"?`<span class="muted">${yr(r.years)} detectados</span>`:""}</div>`}).join("")}''',
 '''${c.id==="exp"?`<span class="muted">${yr(r.years)} detectados</span>`:""}</div>`}).join("")}<h3 style="margin-top:16px">Cursos y capacitaciones adicionales</h3><p class="muted" style="margin:4px 0">${r.cursos.length?`${r.cursos.length} detectados. ${r.bonus?`Suman +${r.bonus} como diferencial porque está entre quienes más se destacan.`:r.destaca?"Está entre quienes más se destacan, pero no se detectaron cursos que sumen.":"Solo suman como diferencial cuando la persona está entre quienes más se destacan (a 10 puntos o menos del mejor)."}`:"No se detectaron cursos ni capacitaciones adicionales."}</p>${r.cursos.length?`<ul style="margin:4px 0 0;padding-left:18px">${r.cursos.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`:""}''')

# --- Google Calendar: crear el evento e invitar al candidato ---
rep('''<label for="agwho">Quiénes entrevistan</label>''','''<label for="agmail">Mail del candidato (para la invitación)</label><input type="email" id="agmail" placeholder="nombre@ejemplo.com" autocomplete="off">
 <label style="display:flex;gap:8px;align-items:flex-start;font-weight:400"><input type="checkbox" id="aggcal" style="margin-top:4px"> Crear el evento en mi Google Calendar e invitar al candidato (le llega un aviso por mail de Google).</label>
 <label for="agwho">Quiénes entrevistan</label>''')
rep('''$("agwho").value=iv?.quien||"";$("aglink").value=iv?.link||"";''','''$("agwho").value=iv?.quien||"";$("aglink").value=iv?.link||"";$("agmail").value=iv?.mail||"";$("aggcal").checked=!iv?.gcal;''')
rep('''$("agsave").onclick=()=>{if(!$("agdate").value){$("agerr").textContent="Elegí el día de la entrevista.";return}
 const c=cands[agI];c.entrevista={fecha:$("agdate").value,hora:$("agtime").value,dur:+$("agdur").value,mod:$("agmod").value,quien:$("agwho").value.trim(),link:/^https:\\/\\//i.test($("aglink").value.trim())?$("aglink").value.trim():"",preguntas:agQs.filter(x=>x.on).map(x=>x.q)};''',
'''$("agsave").onclick=async()=>{if(!$("agdate").value){$("agerr").textContent="Elegí el día de la entrevista.";return}
 const mail=$("agmail").value.trim(),wantG=$("aggcal").checked;
 if(mail&&!mailOk(mail)){$("agerr").textContent="El mail del candidato no parece válido.";$("agmail").focus();return}
 if(wantG&&!mail){$("agerr").textContent="Para invitar al candidato desde Google Calendar, escribí su mail.";$("agmail").focus();return}
 const c=cands[agI];const prevG=c.entrevista?.gcal||null;c.entrevista={fecha:$("agdate").value,hora:$("agtime").value,dur:+$("agdur").value,mod:$("agmod").value,quien:$("agwho").value.trim(),link:/^https:\\/\\//i.test($("aglink").value.trim())?$("aglink").value.trim():"",mail,gcal:prevG,preguntas:agQs.filter(x=>x.on).map(x=>x.q)};
 if(wantG){$("agsave").disabled=true;$("agerr").textContent="Creando el evento en Google Calendar…";
  try{const g=await gcalCreate(c);c.entrevista.gcal=g;if(user?.email)legalLog(user.email,"invitacion-calendar");}
  catch(e){$("agsave").disabled=false;$("agerr").textContent=gcalErr(e);return}
  $("agsave").disabled=false;$("agerr").textContent="";
  if(!c.estado||c.estado==="Por revisar")c.estado="Entrevista";$("agm").hidden=true;render();chispaDo("t-wave");
  say(`¡Listo! Creé el evento en tu Google Calendar e invité a ${c.name} (${mail}). Google le avisa por mail.`,"happy",[...(c.entrevista.gcal?.link?[["Ver el evento",()=>{$("cbub").hidden=true;window.open(c.entrevista.gcal.link,"_blank","noopener")}]]:[]),["Ver agenda",()=>{$("cbub").hidden=true;$("agenda").scrollIntoView({block:"start"})}]]);return}''')
gjs=r'''
/* ===== Google Calendar: crear el evento e invitar al candidato ===== */
const GCAL="Google Calendar";
function gcalErr(e){const c=e?.code;
 if(c==="server_not_connected"||c==="not_connected")return "Google Calendar no está conectado. Conectalo en claude.ai → Configuración → Conectores y probá de nuevo.";
 if(c==="needs_reauth")return "Tu conexión con Google Calendar venció. Volvé a conectarla en claude.ai → Configuración → Conectores.";
 if(c==="not_in_manifest"||c==="approval_required"||c==="consent_required")return "No se dio el permiso para crear eventos desde TalentMatch. Tocá Guardar de nuevo y elegí “Permitir”.";
 if(c==="blocked_by_policy")return "Tu organización no permite usar Google Calendar desde esta app.";
 if(c==="selection_required")return "Tenés más de una cuenta de Google Calendar: elegí una en el aviso de Claude.";
 if(c==="not_granted"||c==="capability_disabled"||e?.message==="nomcp")return "Esta vista no puede usar conectores. Abrí TalentMatch dentro de Claude, o usá el botón “Agregar a Google Calendar” de la agenda.";
 if(c==="server_unavailable")return "Google Calendar no responde ahora. Probá de nuevo en un rato.";
 return "No pude crear el evento"+(e?.message?": "+String(e.message).slice(0,140):"")+". Podés usar “Agregar a Google Calendar” en la agenda."}
function tzOff(d){const o=-d.getTimezoneOffset(),s=o>=0?"+":"-",a=Math.abs(o);return s+String(Math.floor(a/60)).padStart(2,"0")+":"+String(a%60).padStart(2,"0")}
function isoLocal(d){const p2=n=>String(n).padStart(2,"0");return `${d.getFullYear()}-${p2(d.getMonth()+1)}-${p2(d.getDate())}T${p2(d.getHours())}:${p2(d.getMinutes())}:00${tzOff(d)}`}
async function gcalCreate(c){const m=await window.claude?.use?.("mcp").catch(()=>null);if(!m)throw{message:"nomcp"};
 let sch=null;try{sch=(await m.describeTool(GCAL,"create_event"))?.inputSchema||null}catch(e){if(e?.code)throw e}
 const P=sch?.properties||{};const keys=Object.keys(P);const pick=re=>keys.find(k=>re.test(k));
 const [a,b]=ivTimes(c.entrevista);const tz=Intl.DateTimeFormat().resolvedOptions().timeZone||"America/Argentina/Buenos_Aires";
 const title=`Entrevista: ${c.name} (${$("puesto").value||"búsqueda"})`;
 const desc=`${c.entrevista.mod}${c.entrevista.link?"\nLink: "+c.entrevista.link:""}${c.entrevista.quien?"\nEntrevistan: "+c.entrevista.quien:""}\n\nInvitación enviada con TalentMatch.`;
 const when=(k,d)=>{const t=P[k];if(t&&(t.type==="object"||t.properties))return{dateTime:isoLocal(d),timeZone:tz};return isoLocal(d)};
 const inp={};
 if(!keys.length){Object.assign(inp,{summary:title,description:desc,start:{dateTime:isoLocal(a),timeZone:tz},end:{dateTime:isoLocal(b),timeZone:tz},attendees:[{email:c.entrevista.mail}],location:c.entrevista.link||c.entrevista.mod,sendUpdates:"all"})}
 else{
  const kT=pick(/^(summary|title|name|subject)$/i)||pick(/summary|title/i),kS=pick(/^start/i),kE=pick(/^end/i),kD=pick(/^(description|details|body|notes?)$/i),kL=pick(/^location$/i),kA=pick(/attendee|guest|invitee|participant/i),kZ=pick(/time_?zone/i),kN=pick(/send_?updates|send_?notifications|notify/i),kC=pick(/^calendar_?id$/i);
  if(kT)inp[kT]=title;if(kS)inp[kS]=when(kS,a);if(kE)inp[kE]=when(kE,b);if(kD)inp[kD]=desc;if(kL)inp[kL]=c.entrevista.link||c.entrevista.mod;if(kZ&&!(P[kS]?.type==="object"))inp[kZ]=tz;
  if(kA){const it=P[kA]?.items;inp[kA]=it&&(it.type==="object"||it.properties)?[{email:c.entrevista.mail}]:P[kA]?.type==="string"?c.entrevista.mail:[c.entrevista.mail]}
  if(kN){const t=P[kN];inp[kN]=t?.type==="boolean"?true:(t?.enum?.includes("all")?"all":"all")}
  if(kC)inp[kC]="primary";
  const req=sch?.required||[];const miss=req.filter(k=>!(k in inp));if(miss.length)throw{message:"faltan datos que pide Google Calendar ("+miss.join(", ")+")"}}
 const r=await m.callTool(GCAL,"create_event",inp,{cache:false});const pl=r?.payload??r;
 const link=pickS(pl,/^(html_?link|htmlLink|url|link|event_?url)$/i);const id=pickS(pl,/^(id|event_?id|eventId)$/i);
 return{id,link:/^https:\/\//.test(link)?link:"",at:Date.now()}}
'''
idx=h.index('function openModal(id)');end=h.index('</script>',idx);end=h.rindex('\n}',idx,end)+1
h=h[:end]+gjs+h[end:]
# agenda list: mark invited
rep('''<span class="muted">· ${esc(c.entrevista.mod)} · ${esc(c.entrevista.dur)} min${c.entrevista.quien?" · "+esc(c.entrevista.quien):""}</span>''',
 '''<span class="muted">· ${esc(c.entrevista.mod)} · ${esc(c.entrevista.dur)} min${c.entrevista.quien?" · "+esc(c.entrevista.quien):""}${c.entrevista.gcal?" · invitación enviada por Google Calendar":""}</span>''')
open(p,'w').write(h);print("ok2")
h=open(p).read()
def rep2(a,b):
    global h
    c=h.count(a)
    if c!=1: sys.exit(f"count {c} for: {a[:90]}")
    h=h.replace(a,b)
rep2('const PAL=["#B5573A","#6CC1A2","#2B3A5E","#E2B23A","#E0873A"];','const PAL=["#B5573A","#6CC1A2","#2B3A5E","#E2B23A","#E0873A","#8E6BBF"];')
rep2('const r=baseOf(cv,search,W);const pool=(typeof cands!=="undefined"&&Array.isArray(cands))?cands:[];','const r=baseOf(cv,search,W);const pool=(window.__tmCands&&window.__tmCands())||[];')
rep2('let focus=false,lastOrder=[],lastSel=null,picked=false,MAX=50,','window.__tmCands=()=>cands;\nlet focus=false,lastOrder=[],lastSel=null,picked=false,MAX=50,')
open(p,'w').write(h);print("ok3")
h=open(p).read()
h=h.replace("sort((a,b)=>rs[b].total-rs[a].total)","sort((a,b)=>(rs[b].total-rs[a].total)||((rs[b].cursos?.length||0)-(rs[a].cursos?.length||0)))")
h=h.replace("if(r.total>rs[b].total)b=i","if(r.total>rs[b].total||(r.total===rs[b].total&&r.cursos.length>rs[b].cursos.length))b=i")
open(p,'w').write(h);print("ok4")
