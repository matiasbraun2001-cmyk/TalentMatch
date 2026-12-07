import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# paleta: cursos en tierra oscura
rep(':root{--c5:#8E6BBF}',':root{--c5:#8A6A4F}')
if '"#8E6BBF"' in s: s=s.replace('"#8E6BBF"','"#8A6A4F"')
# ---- Cierre de búsqueda ----
rep('<button class="ghost" id="clear" type="button">Quitar todos</button>','<button class="ghost" id="clear" type="button">Quitar todos</button><button class="ghost" id="endsearch" type="button">Cerrar búsqueda</button>')
rep('      <input type="text" id="puesto" value="Desarrollador/a Full Stack Junior">',
    '      <input type="text" id="puesto" value="Desarrollador/a Full Stack Junior">\n      <label for="cierre">Fecha de cierre de la búsqueda</label>\n      <input type="date" id="cierre">\n      <p class="muted" style="margin:4px 0 0;font-size:13.5px">Ese día te preguntamos si querés borrar los CV de esta búsqueda o guardarlos en la base de datos.</p>')
rep('<div class="modal" id="poolok" hidden>',
 '''<div class="modal" id="closem" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="closetitle" style="width:min(560px,100%)"><div class="mhead"><h2 id="closetitle">Terminó la búsqueda</h2><button class="xbtn" type="button" data-close="closem">✕ Cerrar</button></div>
 <p id="closetxt" style="margin:0 0 8px"></p><p class="muted" style="margin:0 0 14px;font-size:14px">Guardar en la base de datos sirve para futuras búsquedas, con el consentimiento del candidato, y se borra solo a los 12 meses. Si los borrás, se eliminan de esta búsqueda.</p>
 <div class="row" style="justify-content:flex-end;gap:8px;flex-wrap:wrap"><button type="button" class="ghost" id="closelater">Recordármelo en 7 días</button><button type="button" id="closedel">Borrar los CV</button><button type="button" class="cta" id="closepool">Guardar en la base de datos</button></div></div></div>
<div class="modal" id="poolok" hidden>''')
rep('$("clear").onclick=()=>{cands=[];queue=[];$("msg").textContent="";render()};',
 '''$("clear").onclick=()=>{cands=[];queue=[];$("msg").textContent="";render()};
/* ===== Cierre de la búsqueda: borrar CV o pasarlos a la base ===== */
const CKEY=()=>"tm-cierre:"+(user?.email||"");
function cierreGet(){return ls.get(CKEY())||{}}
function cierreSet(o){ls.set(CKEY(),{...cierreGet(),...o})}
function closeOpen(){const own=cands.filter(c=>!c.ex);const pu=$("puesto").value||"esta búsqueda";
 if(!own.length)return info(`La búsqueda “${pu}” no tiene CV propios para borrar ni guardar.`);
 $("closetxt").textContent=`La búsqueda “${pu}” tiene ${own.length} ${own.length==1?"CV":"CV"}. ¿Querés borrar los CV de la búsqueda o los guardamos en la base de datos?`;openModal("closem")}
$("endsearch").onclick=closeOpen;
$("cierre").addEventListener("change",()=>cierreSet({fecha:$("cierre").value,puesto:$("puesto").value,pospuesto:""}));
$("closelater").onclick=()=>{const d=new Date(Date.now()+7*864e5);const p2=n=>String(n).padStart(2,"0");cierreSet({pospuesto:`${d.getFullYear()}-${p2(d.getMonth()+1)}-${p2(d.getDate())}`});$("closem").hidden=true;info("Listo, te lo vuelvo a preguntar en 7 días.")};
$("closedel").onclick=()=>{const own=cands.filter(c=>!c.ex);const pu=$("puesto").value||"búsqueda";cands=cands.filter(c=>c.ex);queue=[];sel=null;legalLog(user?.email||"","cierre-busqueda-borrado:"+pu+":"+own.length);cierreSet({fecha:"",pospuesto:"",cerrada:new Date().toISOString()});$("cierre").value="";$("closem").hidden=true;render();say(`Listo, borré los ${own.length} CV de la búsqueda “${pu}”.`,"happy")};
$("closepool").onclick=async()=>{const own=cands.filter(c=>!c.ex);const pu=$("puesto").value||"búsqueda";$("closem").hidden=true;legalLog(user?.email||"","cierre-busqueda-base:"+pu+":"+own.length);
 for(const c of own)if(!c.poolId)await poolSave(c,true);cands=cands.filter(c=>c.ex);queue=[];sel=null;cierreSet({fecha:"",pospuesto:"",cerrada:new Date().toISOString()});$("cierre").value="";render();say(`Listo, guardé los ${own.length} CV de “${pu}” en la base de datos y cerré la búsqueda.`,"happy")};
function cierreCheck(){const busyUI=[...document.querySelectorAll(".modal")].some(m=>!m.hidden)||!$("gate")?.hidden||!$("splash")?.hidden;if(busyUI)return setTimeout(cierreCheck,4000);const o=cierreGet();if(o.fecha)$("cierre").value=o.fecha;const hoy=localDate(new Date());const due=o.pospuesto||o.fecha;
 if(due&&hoy>=due&&cands.some(c=>!c.ex))closeOpen()}
window.__tmCierreCheck=()=>cierreCheck();''')
rep('user={email};$("whoami").textContent=email;','user={email};$("whoami").textContent=email;setTimeout(()=>{try{cierreCheck()}catch{}},7000);setTimeout(()=>{try{if($("closem").hidden)cierreCheck()}catch{}},20000);')
# ---- Devolución con IA ----
rep('<button type="button" id="fbcopy">Copiar</button>','<button type="button" id="fbai" class="ghost">✨ Redactar con IA</button><button type="button" id="fbcopy">Copiar</button>')
rep('$("fbsubj").value=fbSubj($("fbtone").value);','$("fbsubj").value=fbSubj($("fbtone").value);if(sampleFn)fbAI();',1)
rep('$("fbtone").onchange=()=>{$("fbtext").value=feedbackFor(fbI,$("fbtone").value);$("fbsubj").value=fbSubj($("fbtone").value)};',
 '''$("fbtone").onchange=()=>{$("fbtext").value=feedbackFor(fbI,$("fbtone").value);$("fbsubj").value=fbSubj($("fbtone").value);if(sampleFn)fbAI()};
let fbCtl=null;
async function fbAI(){if(!sampleFn){$("fberr").textContent="La redacción con IA funciona al abrir TalentMatch dentro de Claude. Mientras, tenés el texto base.";return}
 const i=fbI,c=cands[i];if(!c)return;fbCtl?.abort?.();fbCtl=new AbortController();const tone=$("fbtone").value;const base=feedbackFor(i,tone);
 $("fbai").disabled=true;$("fbai").textContent="Claude está escribiendo…";$("fberr").textContent="";
 const T={si:"fue seleccionada/o para el puesto",no:"no sigue en el proceso esta vez",sigue:"sigue en el proceso"};
 const p=`Sos de RR. HH. y escribís una devolución por mail a una persona que se postuló al puesto "${$("puesto").value||"la búsqueda"}". Resultado: ${T[tone]}.
Usá SOLO la información de este borrador (fortalezas y puntos a mejorar salen de la evaluación de su CV):
"""${base}"""
Reglas: español rioplatense, cálido, respetuoso y concreto; tuteo con "vos"; entre 120 y 220 palabras; empezá con "Hola, ${c.name.split(/\\s+/)[0]}:"; mencioná 2 o 3 fortalezas y, si corresponde, 2 sugerencias para crecer, con tono constructivo; no pongas puntajes, rankings ni compares con otras personas; no menciones edad, género, nacionalidad, estado civil, salud, religión, ni ningún dato personal; no prometas nada que no esté en el borrador; si no sigue, invitá a responder el mail para pedir que una persona revise su evaluación; cerrá con "Saludos," y una línea en blanco para la firma.
Respondé solo JSON: {"asunto":"...","mensaje":"..."}`;
 try{const r=await sampleFn.json(p,{signal:fbCtl.signal,modelTier:"default"});const o=r?.value??r?.data??r;
  if(fbI!==i||$("fbtone").value!==tone)return;
  if(o&&typeof o.mensaje==="string"&&o.mensaje.length>40){$("fbtext").value=o.mensaje.trim();if(typeof o.asunto==="string"&&o.asunto.trim())$("fbsubj").value=o.asunto.trim().slice(0,140);c.devolucionIA={tono:tone,at:Date.now()}}
  else $("fberr").textContent="La IA no devolvió un texto usable. Dejé el texto base."}
 catch(e){if(e?.code!=="cancelled"&&e?.name!=="AbortError")$("fberr").textContent="No pude redactar con IA ahora. Dejé el texto base: revisalo y mandalo igual."}
 finally{if(fbI===i){$("fbai").disabled=false;$("fbai").textContent="✨ Redactar con IA"}}}
$("fbai").onclick=()=>fbAI();''')
rep('<p class="muted" style="margin:0 0 10px">Un mensaje amable para que la persona sepa qué hizo bien y en qué puede mejorar, quede o no. Revisalo y cambiá lo que quieras antes de mandarlo.</p>',
    '<p class="muted" style="margin:0 0 10px">Claude redacta un mensaje amable para que la persona sepa qué hizo bien y en qué puede mejorar, quede o no. Revisalo y cambiá lo que quieras antes de mandarlo.</p>')
open(p,'w').write(s)
