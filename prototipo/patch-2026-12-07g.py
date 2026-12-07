import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# ---- A) Ocultar preguntas (SHOW_Q=false) ----
rep(' <h3 style="margin-top:16px">Preguntas para esta persona</h3>',' <div id="agqwrap" hidden><h3 style="margin-top:16px">Preguntas para esta persona</h3>')
rep(' <p class="err" id="agerr" role="alert"></p>',' </div>\n <p class="err" id="agerr" role="alert"></p>')
rep('${askT.length?`<br><b>Preguntas sugeridas','${SHOW_Q&&askT.length?`<br><b>Preguntas sugeridas')
rep('${lst("Preguntas para la entrevista",c.preguntas_entrevista)}','${SHOW_Q?lst("Preguntas para la entrevista",c.preguntas_entrevista):""}')
rep('  if(L(a.preguntas_entrevista).length){P.p(','  if(SHOW_Q&&L(a.preguntas_entrevista).length){P.p(')
rep(' }else if(pc.askT.length){P.h2(',' }else if(SHOW_Q&&pc.askT.length){P.h2(')
rep('<ul style="margin:6px 0 4px;padding-left:18px">${c.entrevista.preguntas.map(','${SHOW_Q?`<ul style="margin:6px 0 4px;padding-left:18px">${c.entrevista.preguntas.map(')
# close that ternary: find the end of the ul in agenda
i=s.index('${SHOW_Q?`<ul style="margin:6px 0 4px;padding-left:18px">${c.entrevista.preguntas.map(')
j=s.index('</ul>',i)+len('</ul>')
s=s[:i]+s[i:j]+'`:""}'+s[j:]
rep('cada una con sus preguntas.','${SHOW_Q?"cada una con sus preguntas.":"con la respuesta de cada candidato."}')
rep('function ivText(c){const iv=c.entrevista;return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}\\n\\nPreguntas:\\n${iv.preguntas.map(',
    'function ivText(c){const iv=c.entrevista;if(!SHOW_Q)return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}`;return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}\\n\\nPreguntas:\\n${iv.preguntas.map(')
# agenda save: no questions when hidden
rep('function drawBank(){','function drawBank(){if(!SHOW_Q)return;')
# ---- B) Devolución por mail ----
rep(' <textarea id="fbtext" style="min-height:300px"></textarea>',
 ' <label for="fbmail">Mail de la persona</label><input type="email" id="fbmail" placeholder="nombre@ejemplo.com" autocomplete="off">\n <label for="fbsubj">Asunto</label><input type="text" id="fbsubj">\n <textarea id="fbtext" style="min-height:280px;margin-top:10px"></textarea>\n <p class="err" id="fberr" role="alert"></p>')
rep('<button type="button" id="fbcopy">Copiar</button><button class="cta" type="button" id="fbdl">Descargar</button>',
 '<button type="button" id="fbcopy">Copiar</button><button type="button" id="fbdl">Descargar</button><button type="button" id="fbmailapp">Abrir en mi programa de mail</button><button class="cta" type="button" id="fbgmail">Enviar por Gmail</button>')
rep('function openFb(i,tone){fbI=i;$("fbtone").value=tone||"sigue";$("fbtext").value=feedbackFor(i,$("fbtone").value);',
 'function openFb(i,tone){fbI=i;$("fbtone").value=tone||"sigue";$("fbtext").value=feedbackFor(i,$("fbtone").value);$("fberr").textContent="";$("fbmail").value=fbMailOf(cands[i]);$("fbsubj").value=fbSubj($("fbtone").value);')
rep('$("fbtone").onchange=()=>{$("fbtext").value=feedbackFor(fbI,$("fbtone").value)};',
 '''$("fbtone").onchange=()=>{$("fbtext").value=feedbackFor(fbI,$("fbtone").value);$("fbsubj").value=fbSubj($("fbtone").value)};
const SHOW_Q=false; /* preguntas de entrevista: ocultas por pedido de Matias (2026-12-07), vuelven más adelante */
function fbMailOf(c){if(!c)return"";if(c.entrevista?.mail)return c.entrevista.mail;const m=String(c.text||"").match(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}/);return m?m[0]:""}
function fbSubj(t){const pu=$("puesto").value||"la búsqueda";const org=(window.tmOrgName&&window.tmOrgName())||"";return (t==="si"?"¡Buenas noticias! ":t==="no"?"Gracias por participar: ":"Seguís en el proceso: ")+pu+(org?" · "+org:"")}
function fbReady(){const to=$("fbmail").value.trim();if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(to)){$("fberr").textContent="Poné un mail válido de la persona.";$("fbmail").focus();return null}
 const c=cands[fbI];c.devolucion={tono:$("fbtone").value,mail:to,at:Date.now()};if(user?.email)legalLog(user.email,"devolucion-mail");render();return{to,su:$("fbsubj").value.trim(),body:$("fbtext").value}}
$("fbgmail").onclick=()=>{const r=fbReady();if(!r)return;const u="https://mail.google.com/mail/?view=cm&fs=1&to="+encodeURIComponent(r.to)+"&su="+encodeURIComponent(r.su)+"&body="+encodeURIComponent(r.body);
 const w=window.open(u,"_blank","noopener");say(w===null?"No se pudo abrir Gmail. Probá con “Abrir en mi programa de mail” o Copiar.":`Te abrí Gmail con la devolución lista para ${r.to}. Revisala y tocá Enviar.`,w===null?"oops":"happy")};
$("fbmailapp").onclick=()=>{const r=fbReady();if(!r)return;const u="mailto:"+encodeURIComponent(r.to)+"?subject="+encodeURIComponent(r.su)+"&body="+encodeURIComponent(r.body);
 const w=window.open(u,"_blank","noopener");if(w===null)location.href=u;say(`Abrí tu programa de mail con la devolución para ${r.to}. Revisala y mandala.`,"happy")};''')
open(p,'w').write(s)
# mover SHOW_Q al inicio (evita TDZ)
s=open(p).read()
a='const SHOW_Q=false; /* preguntas de entrevista: ocultas por pedido de Matias (2026-12-07), vuelven más adelante */\n'
s=s.replace(a,'');i=s.index('<script>');s=s[:i+8]+'\nvar SHOW_Q=false; /* preguntas de entrevista: ocultas por ahora (Matias, 2026-12-07); vuelven más adelante */\n'+s[i+8:]
open(p,'w').write(s)
