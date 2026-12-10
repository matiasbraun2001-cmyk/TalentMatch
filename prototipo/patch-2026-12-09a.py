# Limpieza de pantallas aprobada por Matias (9/12): 26 puntos del documento
# "Prototipo NUVORA: qué sacar, unificar y mejorar". Sacar textos de más, un solo
# camino por acción (mail incluido), una sola escala de 1 a 10 y textos más claros.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)

# ---------- SACAR ----------
# 1) Párrafo legal del pie -> adentro de "Mis datos" (mismo texto)
i=s.index('<p class="aaip">');j=s.index('</p>',i)+4;aaip=s[i:j];s=s[:i]+s[j:]
rep('<p class="muted" style="font-size:13.5px;margin:12px 0 0">Para corregir un dato,',aaip.replace('class="aaip"','class="muted" style="font-size:13px;margin:12px 0 0"')+'\n <p class="muted" style="font-size:13.5px;margin:12px 0 0">Para corregir un dato,')
# 2) Marco comparativo: si no hay IA, no se muestra la tarjeta vacía
rep('if(!sampleFn){el.innerHTML=h+`<p class="muted" style="margin-top:10px">La comparación con IA funciona al abrir NUVORA dentro de Claude. El PDF del marco se puede descargar igual, sin la parte de IA.</p>`;return}','if(!sampleFn){el.hidden=true;el.innerHTML="";return}')
# 3) Métricas técnicas, 4) lista repetida debajo de la torta, 11) recuadro y casilla extra de la base,
# 12) barra del aviso y tarjeta del link, 17) "Desconectar mi mail" repetido en Mis datos
rep('</style>','''/* Limpieza 2026-12-09 */
#metrics,#report .pl,#dbadd,label:has(#cvokpool),#jobbtn,#jobcard,#dmailoff,#savehist,#hsave{display:none!important}
body[data-role=lider] .nvstep:is([data-nvs=busq],[data-nvs=cv],[data-nvs=fin]),body[data-role=admin] .nvstep:is([data-nvs=cv],[data-nvs=fin]){display:none!important}
</style>''',1)
# 5) "A validar en la entrevista" repetía las blandas
rep(' ${sec("A validar en la entrevista",val,"Nada pendiente de validar.")}\n','')
# 6) y 9) Devolución: solo Copiar y Enviar (Redactar con IA sigue según D12)
rep('<button type="button" id="fbcopy">Copiar</button><button type="button" id="fbdl">Descargar</button><button type="button" id="fbmailapp">Abrir en mi programa de mail</button><button class="cta" type="button" id="fbgmail">Enviar por Gmail</button>',
    '<button type="button" id="fbcopy">Copiar</button><button class="cta" type="button" id="fbgmail">Enviar</button>')
rep('$("fbgmail").onclick=()=>{const r=fbReady();','const fbGmail=()=>{const r=fbReady();')
rep('"No se pudo abrir Gmail. Probá con “Abrir en mi programa de mail” o Copiar."','"No se pudo abrir Gmail. Probá con Copiar y pegalo en tu mail."')
rep('$("fbmailapp").onclick=()=>{const r=fbReady();','const fbMailApp=()=>{const r=fbReady();')
rep('$("fbcopy").onclick=async()=>','$("fbgmail").onclick=()=>{if(mailSrv==="Gmail")fbGmail();else fbMailApp()};\n$("fbcopy").onclick=async()=>')
rep('$("fbdl").onclick=async()=>','window.__fbdl=async()=>')
# 7) Pasos por rol: renumerar los que quedan
rep('function applyRole(){const r=ROLE();document.body.dataset.role=r;',
    'function applyRole(){const r=ROLE();document.body.dataset.role=r;{const hide={lider:["busq","cv","fin"],admin:["cv","fin"]}[r]||[];let n=0;document.querySelectorAll("#nvside .nvstep").forEach(b=>{const i=b.querySelector("i");if(hide.includes(b.dataset.nvs))return;n++;i.dataset.n=String(n);if(!b.classList.contains("ok"))i.textContent=n})}')
# 8) Panel de búsqueda: una sola línea sobre quién define pesos y criterios
rep('<p class="muted ronly ronly-noadm" style="margin:4px 0 0">Los pesos los define el administrador. Acá los ves para saber cómo se calcula el puntaje.</p>','<p class="muted ronly ronly-noadm" style="margin:4px 0 0">Los pesos y criterios los define el administrador.</p>')
rep('<p class="muted ronly ronly-noadm" style="margin:4px 0 0">Los criterios los carga el administrador.</p>','')
rep('<p class="muted" style="margin:6px 0 0">La IA los usa para evaluar. Son los criterios preparados para Paula, en borrador hasta que ella los valide.</p>','<p class="muted" style="margin:6px 0 0">En borrador hasta que Paula los valide.</p>')

# ---------- UNIFICAR ----------
# 10) Visto bueno: el líder evalúa en la app; RR. HH. solo le avisa
rep('<button type="button" data-vb="${sel}">Visto bueno del líder</button>','${c?.evalTec?"":`<button type="button" data-vb="${sel}">Avisarle al líder</button>`}')
rep('data-l="Líder"><button type="button" class="linkbtn" data-vb="${i}">${cands[i].vb?.estado?vbName(cands[i].vb.estado):"Pedir"}</button></td>',
    'data-l="Líder">${cands[i].evalTec?etecTag(cands[i]):`<button type="button" class="linkbtn" data-vb="${i}">Avisar</button>`}</td>')
rep('$("vbtitle").textContent="Visto bueno del líder: "+c.name;','$("vbtitle").textContent="Avisarle al líder: "+blindText(c.name);')
rep('id="vbtitle">Visto bueno del líder</h2>','id="vbtitle">Avisarle al líder</h2>')
rep('La decisión es de RR. HH. junto con el líder del equipo. Mandale el resumen y anotá acá su respuesta: queda guardada con la búsqueda y en el registro.',
    'El líder técnico evalúa la entrevista técnica dentro de NUVORA. Mandale un aviso para que la cargue: cuando lo haga, su evaluación aparece en el informe.')
i=s.index('<button type="button" id="vbmailapp">');j=s.index('</div>',i)+6
k=s.index('<p class="err" id="vberr"') if '<p class="err" id="vberr"' in s else s.index('id="vberr"')
k=s.rfind('<p',0,k)
rest=s[j:k]
s=s[:i]+'<button class="cta" type="button" id="vbgmail">Enviar aviso</button></div><div hidden><button type="button" id="vbmailapp"></button>'+rest+'</div>'+s[k:]
rep('$("vbgmail").onclick=()=>vbSend(false);','$("vbgmail").onclick=()=>vbSend(mailSrv!=="Gmail");')
rep('info("Listo: mandalo desde tu mail. Cuando el líder responda, anotá acá su respuesta.")','info("Listo: mandalo desde tu mail. Cuando el líder cargue su evaluación, la ves en el informe.")')
# 11) Base de datos: texto sin la casilla de carga
rep('tocá “Guardar en la base de datos” en el informe de cada candidato, o marcá la opción al adjuntarlos.','tocá “Guardar en la base de datos” en el informe de cada candidato o al cerrar la búsqueda.')
# 12) Aviso: un solo lugar, pegar el texto y NUVORA saca los requisitos
rep('<label for="req">Qué se busca</label>\n      <textarea id="req"></textarea>\n      <div class="row" style="margin-top:10px"><label class="drop small">Cargar búsqueda desde PDF o TXT<input type="file" id="reqfile" accept=".pdf,.txt,application/pdf,text/plain"></label></div>',
    '<label for="req">Texto del aviso</label>\n      <textarea id="req" placeholder="Copiá y pegá acá el texto completo del aviso. NUVORA saca los requisitos solo."></textarea>\n      <div class="row" style="margin-top:10px" hidden><label class="drop small">Cargar búsqueda desde PDF o TXT<input type="file" id="reqfile" accept=".pdf,.txt,application/pdf,text/plain"></label></div>')
rep('job:()=>say("Pegá el link del aviso en “Aviso de empleo” y tocá “Investigar”. Claude lee la página o, si el sitio la bloquea, busca el mismo aviso en la web (con el conector Parallel Search). Si no lo encuentra, pegá el texto con “Pegar texto”.","help",[["Ir al link",()=>{$("cbub").hidden=true;$("jobq").focus()}]])',
    'job:()=>say("Tocá el paso 1, “Búsqueda”, y pegá el texto del aviso en “Texto del aviso”. NUVORA saca los requisitos solo y ordena los CV según eso.","help",[["Ir al aviso",()=>{$("cbub").hidden=true;openD();setTimeout(()=>$("req").focus(),80)}]])')
# 13) Historial: se guarda solo
rep('await st.put("actual",s);lastSaved=j}catch{}},2000)}','await st.put("actual",s);await st.put("b-auto-"+(norm($("puesto").value||"sin nombre").replace(/[^a-z0-9]+/g,"-").slice(0,60)),{...s,savedAt:Date.now()});lastSaved=j}catch{}},2000)}')
rep('$("hwhere").textContent=st.where+" Las búsquedas se borran solas a los 6 meses de guardadas.";','$("hwhere").textContent=st.where+" Cada búsqueda se guarda sola mientras trabajás y se borra a los 6 meses.";')
rep('Todavía no guardaste búsquedas. Tocá “Guardar la búsqueda actual”.','Todavía no hay búsquedas guardadas. Se guardan solas cuando cargás CV.')
# 14) Pestañas por puesto y sin "Ver solo a este candidato"
rep('<button type="button" data-pdf="one">Descargar PDF</button><button type="button" data-solo="${sel}">Ver solo a este candidato</button>','<button type="button" data-pdf="one">Descargar PDF</button>')
rep('<div class="tabs" role="group" aria-label="Elegir candidato">${cands.map((c,i)=>`<button type="button" data-sel="${i}" aria-pressed="${i===sel}">${esc(c.name)}</button>`).join("")}</div>',
    '<div class="tabs" role="group" aria-label="Elegir candidato">${(lastOrder.length===cands.length?lastOrder:cands.map((c,i)=>i)).map(i=>`<button type="button" data-sel="${i}" aria-pressed="${i===sel}">${esc(cands[i].name)}</button>`).join("")}</div>')
# 15) Comparar: sin el gráfico de barras del medio (y su leyenda)
i=s.index('\n <div class="legend">${CATS.map((c,i)=>`<span><span class="dot"');j=s.index('</button>`).join("")}</div>',i)+len('</button>`).join("")}</div>');assert j-i<900,j-i
s=s[:i]+s[j:]
# 16) Una sola escala de 1 a 10
rep('<span id="scoreNum">${r.total}</span><small>/100</small>','<span id="scoreNum">${notaTot(r.total)}</span><small>/10</small>')
rep('sn.textContent=Math.round(end*(1-(1-k)**3));','sn.textContent=k<1?(Math.round(end*(1-(1-k)**3))/10).toLocaleString("es-AR",{maximumFractionDigits:1}):notaTot(end);')
rep('data-l="Total"><b>${rs[i].total}</b> <span class="muted">(${notaTot(rs[i].total)}/10)</span></td>','data-l="Total"><b>${notaTot(rs[i].total)}</b></td>')
rep('<th>Ajuste técnico</th>','<th>Nota técnica</th>')
rep('<span class="tag" style="--k:var(--c0)">Ajuste técnico ${sc(sel)}</span>','<span class="tag" style="--k:var(--c0)">Nota técnica ${notaTot(sc(sel))}/10</span>')
rep('El ajuste técnico pondera técnicos y competencias','La nota técnica (de 1 a 10) pondera solo técnicos y competencias')
i=s.index('<td class="ar" data-l="Ajuste técnico">') if '<td class="ar" data-l="Ajuste técnico">' in s else -1
if i>=0:
    j=s.index('</td>',i);seg=s[i:j]
    s=s[:i]+seg.replace('${sc(i)}','${notaTot(sc(i))}')+s[j:]
rep(' const nf=v=>v.toLocaleString("es-AR",{maximumFractionDigits:1});\n const segs=',' const nf=v=>(v/10).toLocaleString("es-AR",{maximumFractionDigits:1});\n const segs=')
# 17) Mail: un solo botón "Mi mail" en el menú
rep('#modebtn,#helpbtn,#mailbtn,#pubbtn,#blindbtn{display:none!important}','#modebtn,#helpbtn,#pubbtn,#blindbtn{display:none!important}')
rep('id="mailbtn" title="Buscar CV en tu mail">Mail</button>','id="mailbtn" title="Conectar, cambiar o desconectar tu mail">Mi mail</button>')
rep('for(const id of ["orgbtn","histbtn"])','for(const id of ["orgbtn","histbtn","mailbtn"])')
rep('Si después querés buscar CV en tu mail, tocá “Mail” arriba.','Si después querés buscar CV en tu mail, tocá “Mi mail” en el menú.')

# ---------- MEJORAR ----------
# 18) "Le falta" quiere decir requisitos; los puntos que no suma se llaman distinto
rep('{v:Math.max(0,100-total),c:"var(--miss)",t:"Le falta"}','{v:Math.max(0,100-total),c:"var(--miss)",t:"Sin sumar"}')
rep('${sec("Le falta",falt,"Cumple todo lo que pide la búsqueda.")}','${sec("Le falta",falt,"No le falta ningún requisito. Los puntos que no suma vienen de lo que hay que validar en la entrevista o de la experiencia.")}')
# 19) Modo ciego también en los títulos de las ventanas
rep('$("fbtitle").textContent="Devolución para "+cands[i].name;','$("fbtitle").textContent="Devolución para "+blindText(cands[i].name);')
rep('$("agtitle").textContent="Entrevista con "+c.name;','$("agtitle").textContent="Entrevista con "+blindText(c.name);')
# 20) Estados más claros
rep('const ESTADOS=["Por realizar","Entrevista hecha"];\nconst estOf=c=>["Entrevista hecha","Finalista","Seleccionado","No sigue"].includes(c?.estado)?"Entrevista hecha":"Por realizar";',
    'const ESTADOS=["Nuevo","Entrevista agendada","Entrevista hecha","Sigue","No sigue"];\nconst estOf=c=>ESTADOS.includes(c?.estado)?c.estado:c?.estado==="Seleccionado"||c?.estado==="Finalista"?"Sigue":c?.entrevista?"Entrevista agendada":"Nuevo";')
# 21) Escala 1 a 10 en la evaluación del líder y en el kit de blandas
rep('const opt=(v)=>`<option value="">No se vio</option>${[1,2,3,4,5].map(n=>`<option value="${n}"${+v===n?" selected":""}>${n} de 5</option>`).join("")}`;',
    'const opt=(v)=>`<option value="">No se vio</option>${[1,2,3,4,5,6,7,8,9,10].map(n=>`<option value="${n}"${+v===n?" selected":""}>${n} de 10</option>`).join("")}`;')
rep('de 1 (no lo sabe) a 5 (lo domina)','de 1 (no lo sabe) a 10 (lo domina)')
rep('<small>· ${v}/5</small>','<small>· ${v}/10</small>')
rep('${e.nivel?" · "+e.nivel+"/5":""}','${e.nivel?" · "+e.nivel+"/10":""}')
rep('Puntuá de 1 a 5 según lo que la persona demuestra','Puntuá de 1 a 10 según lo que la persona demuestra')
rep('<li>1 Muy bajo · 2 Bajo · 3 Bueno · 4 Muy bueno · 5 Excelente.</li>','<li>1-2 Muy bajo · 3-4 Bajo · 5-6 Bueno · 7-8 Muy bueno · 9-10 Excelente.</li>')
# 23) Metodologías ágiles y Proyectos propios pasan de Formación a Competencias
mp='["Metodologías ágiles","agil*","scrum","kanban","dailies"],["Proyectos propios","proyectos propios","proyectos destacados","proyecto final","hackat*"],'
rep(mp,'')
rep('["Trabajo bajo presión","bajo presion","tolerancia a la frustracion","resiliencia"],["Creatividad","creatividad","creativ*"]]},',
    '["Trabajo bajo presión","bajo presion","tolerancia a la frustracion","resiliencia"],["Creatividad","creatividad","creativ*"],\n  '+mp.rstrip(',')+']},')
# 24) Experiencia: frases completas (se unen los renglones cortados del PDF)
rep('const orig=cv.text.split(/\\n/);return sc.map(x=>{const o=orig.find(y=>norm(y).trim()===x.l);return (o||x.l).trim().replace(/^[\\s•·\\-*]+/,"")})}',
    'const orig=cv.text.split(/\\n/);const cont=z=>/^[a-záéíóúñü(0-9]/.test(String(z||"").trim());const seen=new Set();return sc.map(x=>{let k=orig.findIndex(y=>norm(y).trim()===x.l);if(k<0)return x.l.trim();let a=k,b=k;while(a>0&&cont(orig[a]))a--;while(b+1<orig.length&&cont(orig[b+1]))b++;return orig.slice(a,b+1).map(z=>z.trim()).join(" ").replace(/^[\\s•·\\-*\\uE000-\\uF8FF]+/,"")}).filter(t=>!seen.has(t)&&seen.add(t))}')
# 25) Palabras simples y plural
rep('name:"Tecnologías y habilidades técnicas (hard)"','name:"Tecnologías y habilidades técnicas"')
rep('name:"Habilidades blandas (soft)"','name:"Habilidades blandas"')
rep('<p class="fair">Se ocultaron ${cands[sel].omit} datos personales del CV','<p class="fair">${cands[sel].omit==1?"Se ocultó 1 dato personal":`Se ocultaron ${cands[sel].omit} datos personales`} del CV')
rep('talentmatch.demo','nuvora.demo',3)
# 26) Cerrar búsqueda
rep('id="closetitle">Terminó la búsqueda</h2>','id="closetitle">¿Cerrar esta búsqueda?</h2>')
open(p,"w",encoding="utf-8").write(s);print("ok",p)
# (10b) Mensaje al líder: pedirle que cargue la evaluación en NUVORA, puntaje en escala de 10
s=open(p,encoding="utf-8").read()
rep('Te paso para tu visto bueno a ${c.name}, para la búsqueda de ${$("puesto").value||"este puesto"}.\\n\\n- Puntaje en NUVORA: ${r.total}/100${',
    'Te pido que cargues en NUVORA la evaluación de la entrevista técnica de ${c.name}, para la búsqueda de ${$("puesto").value||"este puesto"}.\\n\\n- Nota en NUVORA: ${notaTot(r.total)}/10${')
rep('El puntaje es una recomendación: la decisión la tomamos nosotros. ¿Te parece que siga?','Entrá a NUVORA, abrí su perfil técnico y completá “Evaluar la entrevista técnica”.')
rep(':"Todavía no se pidió."}',':""}')
open(p,"w",encoding="utf-8").write(s);print("ok2")
# (16b) Historial: nota de 1 a 10 y modo ciego en "mejor:"
s=open(p,encoding="utf-8").read()
rep('return rs[b].name+" ("+rs[b].total+")"}','return rs[b].name+" ("+notaTot(rs[b].total)+"/10)"}')
rep('${x.top?" · mejor: "+esc(x.top):""}','${x.top?" · mejor: "+esc(blindText(x.top)):""}')
open(p,"w",encoding="utf-8").write(s);print("ok3")
# (16c) Diferencia entre el 1.º y el 2.º también en escala de 10
s=open(p,encoding="utf-8").read()
rep('${gap} ${gap==1?"punto":"puntos"} sobre','${(gap/10).toLocaleString("es-AR",{maximumFractionDigits:1})} ${gap==10?"punto":"puntos"} sobre')
open(p,"w",encoding="utf-8").write(s);print("ok4")
# (16d) Columna de la nota técnica del líder en escala de 10
s=open(p,encoding="utf-8").read()
rep('<td data-l="Ajuste técnico"><b>${sc(i)}</b></td>','<td data-l="Nota técnica"><b>${notaTot(sc(i))}</b></td>')
open(p,"w",encoding="utf-8").write(s);print("ok5")
