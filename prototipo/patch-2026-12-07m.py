# Bloque 2: casilla de mail por búsqueda + visto bueno del líder (Matias, 2026-12-07).
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'template.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f'esperaba {n}, encontré {c}: {a[:80]}')
    s=s.replace(a,b)

# ---- A. Casilla por búsqueda (panel de mail)
rep('''  <p class="muted" id="mdscope" style="margin:0;font-size:13.5px"></p>
''','''  <p class="muted" id="mdscope" style="margin:0;font-size:13.5px"></p>
  <div class="mitem" id="mdbox" style="gap:8px"><b>Casilla de esta búsqueda</b>
   <p class="muted" style="margin:0;font-size:13.5px">Poné esta dirección en el aviso del portal (Computrabajo, ZonaJobs, Bumeran u otro) como mail para recibir postulaciones, o reenviá ahí los CV. Llega a tu mismo correo: Gmail y Microsoft 365 aceptan direcciones con “+”. Cada búsqueda tiene la suya, así los CV no se mezclan.</p>
   <div class="row" style="gap:8px;flex-wrap:nowrap"><input type="text" id="mdalias" readonly style="flex:1;min-width:0" aria-label="Casilla de esta búsqueda"><button type="button" id="mdcopy">Copiar</button></div>
   <label for="mdbase" style="font-size:13.5px">Tu correo, donde llega la casilla</label><input id="mdbase" type="email" autocomplete="off">
   <label class="estado" style="font-weight:600"><input type="checkbox" id="mdonly" checked> Leer solo lo que llega a esta casilla</label></div>
''')
rep('''function mailQuery(){const lab=ls.get("tm-maillabel"),x=$("mdq").value.trim().replace(/["()]/g,"");
''','''function mailAlias(){const b=String(ls.get("tm-mailbase")||user?.email||"").trim().toLowerCase();const m=b.match(/^([^@+\\s]+)(?:\\+[^@\\s]*)?@([^@\\s]+\\.[^@\\s]+)$/);if(!m)return"";let t=slug($("puesto").value||"busqueda").toLowerCase();if(t.length>36)t=t.slice(0,36).replace(/-[^-]*$/,"");return `${m[1]}+tm-${t}@${m[2]}`}
function mailOnly(){return ls.get("tm-mailonly")!==false&&!!mailAlias()}
function mdScope(){const lab=ls.get("tm-maillabel"),al=mailOnly()?mailAlias():"";$("mdscope").textContent=al?`Solo se leen los correos que llegan a ${al}.`:lab?`Solo se leen los correos con la etiqueta “${lab}”.`:"Solo se leen los correos que tienen un CV adjunto."}
function mdBoxFill(){$("mdbase").value=ls.get("tm-mailbase")||user?.email||"";$("mdalias").value=mailAlias()||"Escribí un mail válido";$("mdonly").checked=ls.get("tm-mailonly")!==false;mdScope()}
$("mdbase").addEventListener("input",()=>{ls.set("tm-mailbase",$("mdbase").value.trim());$("mdalias").value=mailAlias()||"Escribí un mail válido";mdScope()});
$("mdonly").addEventListener("change",()=>{ls.set("tm-mailonly",$("mdonly").checked);mdScope()});
$("mdcopy").onclick=async()=>{const a=mailAlias();if(!a)return oops("Escribí tu correo para armar la casilla.");try{await navigator.clipboard.writeText(a);info("Casilla copiada: "+a)}catch{$("mdalias").select();info("Seleccioné la casilla: copiala con Ctrl+C.")}};
function mailQuery(){const lab=ls.get("tm-maillabel"),x=$("mdq").value.trim().replace(/["()]/g,"");
 if(mailOnly()){const al=mailAlias();return `to:${al}`+(x?" "+x:"")}
''')
rep('''function openMailPanel(first){const lab=ls.get("tm-maillabel");$("mdstat").textContent=`Correo: ${mailSrv}. Solo lectura.`;''','''function openMailPanel(first){const lab=ls.get("tm-maillabel");$("mdstat").textContent=`Correo: ${mailSrv}. Solo lectura.`;setTimeout(mdBoxFill,0);''')

rep('<input id="mdq" style=','<input type="text" id="mdq" style=')
# ---- B. Visto bueno del líder
rep('''<div class="modal" id="agm" hidden>''','''<div class="modal" id="vbm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="vbtitle" style="width:min(660px,100%)"><div class="mhead"><h2 id="vbtitle">Visto bueno del líder</h2><button class="xbtn" type="button" data-close="vbm">✕ Cerrar</button></div>
 <p class="muted" style="margin:0 0 10px">La decisión es de RR. HH. junto con el líder del equipo. Mandale el resumen y anotá acá su respuesta: queda guardada con la búsqueda y en el registro.</p>
 <label for="vbname">Nombre del líder</label><input type="text" id="vbname" autocomplete="off">
 <label for="vbmail">Mail del líder</label><input id="vbmail" type="email" autocomplete="off" placeholder="lider@empresa.com">
 <label for="vbnote">Mensaje para el líder</label><textarea id="vbnote" style="min-height:190px"></textarea>
 <div class="row" style="justify-content:flex-end;gap:8px;margin-top:10px"><button type="button" id="vbmailapp">Abrir en mi programa de mail</button><button class="cta" type="button" id="vbgmail">Pedir por Gmail</button></div>
 <h3 style="margin:18px 0 6px">Respuesta del líder</h3>
 <label for="vbcom">Comentario del líder</label><input type="text" id="vbcom" autocomplete="off">
 <div class="row" style="gap:8px;margin-top:10px"><button type="button" data-vbres="aprobado">Aprobó</button><button type="button" data-vbres="rechazado">No aprobó</button><button type="button" data-vbres="pedido">Todavía no respondió</button></div>
 <p class="muted" id="vbstate" style="margin:10px 0 0"></p>
 <p class="err" id="vberr" role="alert"></p>
</div></div>
<div class="modal" id="agm" hidden>''')
# botón y etiqueta en el informe del candidato
rep('''</select></label></div>
 <div class="row" style="gap:8px;margin-top:12px"><button type="button" data-agendar="${sel}">${iv?`Entrevista: ${esc(fmtIv(iv))}`:"Agendar entrevista"}</button><button type="button" data-devol="${sel}">Escribir devolución</button>''','''</select></label>${vbTag(c)}</div>
 <div class="row" style="gap:8px;margin-top:12px"><button type="button" data-agendar="${sel}">${iv?`Entrevista: ${esc(fmtIv(iv))}`:"Agendar entrevista"}</button><button type="button" data-vb="${sel}">Visto bueno del líder</button><button type="button" data-devol="${sel}">Escribir devolución</button>''')
# columna en el tablero
rep('''<th>Estado</th><th>Entrevista</th></tr></thead>''','''<th>Estado</th><th>Líder</th><th>Entrevista</th></tr></thead>''')
rep('''</select></td><td data-l="Entrevista">''','''</select></td><td data-l="Líder"><button type="button" class="linkbtn" data-vb="${i}">${cands[i].vb?.estado?vbName(cands[i].vb.estado):"Pedir"}</button></td><td data-l="Entrevista">''')
# guardar con la búsqueda
rep('''estado:c.estado||"",entrevista:c.entrevista||null,''','''estado:c.estado||"",entrevista:c.entrevista||null,vb:c.vb||null,''')
# aviso al marcar Seleccionado sin visto bueno
rep(''' if(t.value==="Entrevista"&&!cands[i].entrevista)openAg(i)}});''',''' if(t.value==="Entrevista"&&!cands[i].entrevista)openAg(i);
 if(t.value==="Seleccionado"&&cands[i].vb?.estado!=="aprobado")say(`Falta el visto bueno del líder para ${cands[i].name}. La decisión es de RR. HH. junto con el líder.`,"help",[["Pedirlo",()=>{$("cbub").hidden=true;openVb(i)}]])}});''')
# lógica
rep('''/* ===== p16: estado, devolución, agenda ===== */''','''/* ===== p17: visto bueno del líder ===== */
var vbI=null;
function vbName(e){return({pedido:"Esperando al líder",aprobado:"Aprobado por el líder",rechazado:"No aprobado por el líder"})[e]||""}
function vbTag(c){const v=c?.vb;if(!v||!v.estado)return"";const k=({pedido:"var(--warn)",aprobado:"var(--ok)",rechazado:"var(--bad)"})[v.estado];return `<span class="tag" style="--k:${k}">${vbName(v.estado)}${v.lider?" · "+esc(v.lider):""}</span>`}
function vbMsg(i){const c=cands[i];const r=analyze(c,search,W);const top=CATS.map(k=>({k,s:r.areas[k.id].score})).sort((a,b)=>b.s-a.s).slice(0,3).map(x=>x.k.short.toLowerCase()).join(", ");
 const pos=lastOrder.indexOf(i)+1,lid=$("vbname").value.trim().split(/\\s+/)[0];const iv=c.entrevista;
 return `Hola${lid?", "+lid:""}:\\n\\nTe paso para tu visto bueno a ${c.name}, para la búsqueda de ${$("puesto").value||"este puesto"}.\\n\\n- Puntaje en TalentMatch: ${r.total}/100${pos>0?` (puesto ${pos} de ${cands.length})`:""}.\\n- Lo más fuerte: ${top}.\\n- Estado en RR. HH.: ${c.estado||"Por revisar"}.${iv?`\\n- Entrevista: ${fmtIv(iv)}.`:""}\\n\\nEl puntaje es una recomendación: la decisión la tomamos nosotros. ¿Te parece que siga?\\n\\nGracias.`}
function vbStateText(){const v=cands[vbI]?.vb;$("vbstate").textContent=v?.estado?`${vbName(v.estado)}${v.lider?" ("+v.lider+")":""} · ${new Date(v.at).toLocaleString("es-AR",{dateStyle:"medium",timeStyle:"short"})}${v.com?" · “"+v.com+"”":""}`:"Todavía no se pidió."}
function openVb(i){vbI=i;const c=cands[i];if(!c)return;const last=ls.get("tm-lider:"+(user?.email||""))||{};$("vbtitle").textContent="Visto bueno del líder: "+c.name;
 $("vbname").value=c.vb?.lider||last.lider||"";$("vbmail").value=c.vb?.mail||last.mail||"";$("vbcom").value=c.vb?.com||"";$("vbnote").value=c.vb?.note||vbMsg(i);$("vberr").textContent="";vbStateText();openModal("vbm")}
function vbRead(needMail){const lider=$("vbname").value.trim(),mail=$("vbmail").value.trim();
 if(!lider){$("vberr").textContent="Escribí el nombre del líder.";$("vbname").focus();return null}
 if(needMail&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(mail)){$("vberr").textContent="Escribí un mail válido para el líder.";$("vbmail").focus();return null}
 $("vberr").textContent="";ls.set("tm-lider:"+(user?.email||""),{lider,mail});return{lider,mail}}
function vbSet(estado,extra){const c=cands[vbI];c.vb={...(c.vb||{}),...extra,estado,at:Date.now()};legalLog(user?.email||"","visto-bueno-lider:"+estado+":"+c.name);render();vbStateText()}
function vbSend(app){const r=vbRead(true);if(!r)return;const c=cands[vbI];const su=`Visto bueno: ${c.name} · ${$("puesto").value||"búsqueda"}`,body=$("vbnote").value;
 if(!c.vb||c.vb.estado!=="aprobado"&&c.vb.estado!=="rechazado")vbSet("pedido",{...r,note:body});else c.vb.note=body;
 const u=app?"mailto:"+encodeURIComponent(r.mail)+"?subject="+encodeURIComponent(su)+"&body="+encodeURIComponent(body):"https://mail.google.com/mail/?view=cm&fs=1&to="+encodeURIComponent(r.mail)+"&su="+encodeURIComponent(su)+"&body="+encodeURIComponent(body);
 if(app)location.href=u;else window.open(u,"_blank","noopener");info("Listo: mandalo desde tu mail. Cuando el líder responda, anotá acá su respuesta.")}
$("vbgmail").onclick=()=>vbSend(false);$("vbmailapp").onclick=()=>vbSend(true);
$("vbname").addEventListener("change",()=>{if(!cands[vbI]?.vb?.note)$("vbnote").value=vbMsg(vbI)});
document.addEventListener("click",e=>{const b=e.target.closest("[data-vb]");if(b){openVb(+b.dataset.vb);return}
 const r=e.target.closest("[data-vbres]");if(r&&vbI!=null&&cands[vbI]){const x=vbRead(false);if(!x)return;const res=r.dataset.vbres;vbSet(res,{...x,com:$("vbcom").value.trim()});
  const c=cands[vbI];if(res==="aprobado"){if(c.estado==="Seleccionado"||c.estado==="No sigue")say(`¡Bien! ${c.name} tiene el visto bueno de ${x.lider}.`,"happy");else say(`¡Bien! ${c.name} tiene el visto bueno de ${x.lider}. ¿La/lo marcamos como Seleccionado?`,"happy",[["Marcar",()=>{$("cbub").hidden=true;c.estado="Seleccionado";render()}]])}
  else if(res==="rechazado")say(`Anotado: ${x.lider} no aprobó a ${c.name}.`,"help",[["Escribir devolución",()=>{$("cbub").hidden=true;$("vbm").hidden=true;openFb(vbI,"no")}]])}});
/* ===== p16: estado, devolución, agenda ===== */''')
open(p,'w',encoding='utf-8').write(s)
print('ok')
