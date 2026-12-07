import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep(' <label for="aglink">Link de la videollamada (opcional)</label><input type="text" id="aglink" placeholder="https://zoom.us/j/… o https://meet.google.com/…" inputmode="url">',
 ''' <div id="aglinkw"><label for="aglink">Link de la videollamada (opcional)</label><input type="text" id="aglink" placeholder="https://zoom.us/j/… o https://meet.google.com/…" inputmode="url"></div>
 <div id="agaddrw" hidden><label for="agaddr">Dirección de la entrevista</label><input type="text" id="agaddr" placeholder="Calle y número, piso u oficina, ciudad" autocomplete="street-address"><div style="margin-top:4px;font-size:14px"><a id="agmap" href="#" target="_blank" rel="noopener" style="color:var(--cta);font-weight:700" hidden>Ver en Google Maps ↗</a></div></div>
 <label for="agnotes">Notas para la persona (opcional, le llegan en el mail)</label><textarea id="agnotes" style="min-height:70px" placeholder="Por ejemplo: preguntar por Paula en recepción, traer DNI, hay estacionamiento en la esquina"></textarea>''')
# open: fill fields
rep('$("aglink").value=iv?.link||"";','$("aglink").value=iv?.link||"";$("agaddr").value=iv?.dir||"";$("agnotes").value=iv?.notas||"";setTimeout(agModUI,0);')
# validation + save
rep(' if(wantG&&!mail){$("agerr").textContent="Para invitar',' const dir=$("agaddr").value.trim(),notas=$("agnotes").value.trim();\n if($("agmod").value==="Presencial"&&!dir){$("agerr").textContent="Escribí la dirección de la entrevista presencial.";$("agaddr").focus();return}\n if(wantG&&!mail){$("agerr").textContent="Para invitar')
rep('mail,gcal:prevG,preguntas:agQs','mail,dir:$("agmod").value==="Presencial"?dir:"",notas,gcal:prevG,preguntas:agQs')
# helpers + mod toggle (after drawBank def)
rep('function drawBank(){if(!SHOW_Q)return;','''function mapsUrl(a){return "https://www.google.com/maps/search/?api=1&query="+encodeURIComponent(a)}
function ivLoc(iv){return iv.mod==="Presencial"?(iv.dir||"Presencial"):(iv.link||iv.mod)}
function ivExtra(iv){return `${iv.dir?"\\nDirección: "+iv.dir+"\\nCómo llegar (Google Maps): "+mapsUrl(iv.dir):""}${iv.notas?"\\n\\nNotas: "+iv.notas:""}`}
function agModUI(){const pres=$("agmod").value==="Presencial";$("agaddrw").hidden=!pres;$("aglinkw").hidden=pres;const a=$("agaddr").value.trim();$("agmap").hidden=!a;if(a)$("agmap").href=mapsUrl(a)}
$("agmod").addEventListener("change",agModUI);$("agaddr").addEventListener("input",agModUI);
function drawBank(){if(!SHOW_Q)return;''')
# ivText
rep('function ivText(c){const iv=c.entrevista;if(!SHOW_Q)return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}`;return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}',
    'function ivText(c){const iv=c.entrevista;if(!SHOW_Q)return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}${ivExtra(iv)}`;return `${iv.mod}${iv.quien?" · Entrevistan: "+iv.quien:""}${iv.link?"\\nLink: "+iv.link:""}${ivExtra(iv)}')
rep('location:c.entrevista.link||c.entrevista.mod,ctz','location:ivLoc(c.entrevista),ctz')
rep('body:ivText(c),location:c.entrevista.link||c.entrevista.mod}','body:ivText(c),location:ivLoc(c.entrevista)}')
# gcalCall desc + location
rep('const desc=`${c.entrevista.mod}${c.entrevista.link?"\\nLink: "+c.entrevista.link:""}${c.entrevista.quien?"\\nEntrevistan: "+c.entrevista.quien:""}\\n\\nInvitación enviada con TalentMatch.`;',
    'const desc=`${c.entrevista.mod}${c.entrevista.link?"\\nLink: "+c.entrevista.link:""}${c.entrevista.quien?"\\nEntrevistan: "+c.entrevista.quien:""}${ivExtra(c.entrevista)}\\n\\nInvitación enviada con TalentMatch.`;')
rep('if(c.entrevista.link||c.entrevista.mod!=="Videollamada")inp.location=c.entrevista.link||c.entrevista.mod;','if(c.entrevista.link||c.entrevista.mod!=="Videollamada")inp.location=ivLoc(c.entrevista);')
rep('if(kL)inp[kL]=c.entrevista.link||c.entrevista.mod;','if(kL)inp[kL]=ivLoc(c.entrevista);')
# ics location
if 'LOCATION:${esI(iv.link||iv.mod)}' in s: rep('LOCATION:${esI(iv.link||iv.mod)}','LOCATION:${esI(ivLoc(iv))}')
# agenda list: address with maps link
rep(' ${c.entrevista.link?`<div style="margin-top:4px"><a href="${esc(c.entrevista.link)}" target="_blank" rel="noopener">Entrar a la videollamada</a></div>`:""}',
    ' ${c.entrevista.link?`<div style="margin-top:4px"><a href="${esc(c.entrevista.link)}" target="_blank" rel="noopener">Entrar a la videollamada</a></div>`:""}${c.entrevista.dir?`<div style="margin-top:4px">📍 ${esc(c.entrevista.dir)} · <a href="${esc(mapsUrl(c.entrevista.dir))}" target="_blank" rel="noopener">Ver en Google Maps</a></div>`:""}${c.entrevista.notas?`<div class="muted" style="margin-top:2px;font-size:14px">Notas: ${esc(c.entrevista.notas)}</div>`:""}')
open(p,'w').write(s)
