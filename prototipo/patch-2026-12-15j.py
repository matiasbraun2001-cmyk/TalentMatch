# 15/12 (j): propuesta 3.3 (Borrar / Guardar para futuras búsquedas / Borrar todos, todos con confirmación) y tablero como en las pantallas de Matias:
# sin colores en las notas, círculo con la nota, etiquetas bajo el nombre, "Cumple" en técnicos, solo "Ver informe" por fila.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''#compare .board .heat{background:none!important;padding:0;min-width:0}
#compare .board tr.st-3 td:first-child{box-shadow:none}
.enc,.enc.ok,.enc.par,.enc.no{background:var(--soft);border-color:transparent;color:var(--ink)}
.top5 .nvring{width:44px;height:44px;flex:none}.top5 .nvring text{font-size:17px}.top5 li{align-items:center}
#compare .board td[data-l=Candidato] small{display:block;color:var(--mute);font-size:12.5px;margin-top:2px}
#compare .board .cumple{display:inline-block;background:var(--ink);color:var(--card);border-radius:8px;padding:2px 10px;font-size:13px;font-weight:600}
.iact{display:inline-flex;gap:8px;flex-wrap:wrap}
body[data-role=admin] .iact,body[data-role=lider] .iact{display:none!important}
#cfmov{position:fixed;inset:0;z-index:120;background:rgba(0,0,0,.42);display:flex;align-items:center;justify-content:center;padding:16px}
#cfmov .cfm{background:var(--card);color:var(--ink);border-radius:20px;padding:22px 24px;max-width:440px;width:100%;box-shadow:0 18px 50px rgba(0,0,0,.35)}
#cfmov h3{margin:0 0 6px;font-size:19px}#cfmov p{margin:0 0 16px;color:var(--mute);font-size:14.5px}
#cfmov .row{justify-content:flex-end;gap:8px}#cfmov .bad{background:#a93226;color:#fff;border:0}
'''
JS='''
const nvRing=t=>{const r=25,C=2*Math.PI*r,v=Math.max(10,Math.min(100,t))/100;return `<svg class="nvring" viewBox="0 0 62 62" aria-hidden="true"><circle cx="31" cy="31" r="${r}" fill="none" stroke="var(--soft)" stroke-width="7"/><circle cx="31" cy="31" r="${r}" fill="none" stroke="var(--nv-arco)" stroke-width="7" stroke-linecap="round" stroke-dasharray="${(C*v).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 31 31)"/><text x="31" y="37" text-anchor="middle">${notaTot(t)}</text></svg>`};
function candTags(c){const t=[];const tx=norm(String(c.text||""));
 const g=n=>ETQ.find(x=>norm(x.name).startsWith(norm(n)));
 const m=g("Modalidad");if(m){const f=(m.tags||[]).find(x=>etqOk(x)&&etqHas(c,x));if(f)t.push(f)}
 const en=/ingl[eé]s[^\\n.;,]{0,25}?\\b([abc][12])\\b/i.exec(String(c.text||""));if(en)t.push("Inglés "+en[1].toUpperCase());
 const ne=g("Nivel de experiencia");if(ne){const fs=(ne.tags||[]).map(x=>x.split(" (")[0]).filter(x=>x.length>2&&etqHas(c,x)).sort((a,b)=>b.length-a.length);if(fs[0])t.push(fs[0])}
 return t}
function cfmBox(title,text,ok,fn,danger=true){const o=document.createElement("div");o.id="cfmov";o.innerHTML=`<div class="cfm" role="dialog" aria-modal="true" aria-label="${esc(title)}"><h3>${esc(title)}</h3><p>${esc(text)}</p><div class="row"><button type="button" class="ghost" data-cfn="0">Cancelar</button><button type="button" class="${danger?"bad":"cta"}" data-cfn="1">${esc(ok)}</button></div></div>`;
 const done=y=>{o.remove();document.removeEventListener("keydown",kd,true);if(y)fn()};const kd=e=>{if(e.key==="Escape"){e.stopPropagation();done(false)}};
 o.addEventListener("click",e=>{const b=e.target.closest("[data-cfn]");if(b)done(b.dataset.cfn==="1");else if(e.target===o)done(false)});
 document.addEventListener("keydown",kd,true);document.body.appendChild(o);o.querySelector("[data-cfn='1']").focus()}
async function cvOut(i,save){const c=cands[i];if(!c)return;const nm=BLIND?alias(i):c.name;
 if(save&&!c.poolId){await poolSave(c,true);if(!c.poolId)return}
 const k=cands.indexOf(c);if(k>=0)cands.splice(k,1);picked=false;focus=false;if(sel>=cands.length)sel=Math.max(0,cands.length-1);
 legalLog(user?.email||"",(save?"cv-guardado:":"cv-borrado:")+c.name);render();
 info(save?`Listo: guardé a ${nm} en la base de datos para futuras búsquedas y lo saqué de esta.`:`Listo, borré el CV de ${nm}.`)}
document.addEventListener("click",e=>{const b=e.target.closest?.("[data-cdel],[data-csave]");if(!b)return;
 if(ROLE()!=="rrhh"&&ROLE()!=="full")return;
 const save=b.dataset.csave!=null,i=+(b.dataset.csave??b.dataset.cdel),c=cands[i];if(!c)return;const nm=BLIND?alias(i):c.name;
 if(save)cfmBox(`¿Guardar a ${nm} para futuras búsquedas?`,"Se guarda en la base de datos, con el consentimiento de la persona, y sale de esta búsqueda.","Guardar",()=>cvOut(i,true),false);
 else cfmBox(`¿Borrar a ${nm}?`,"El CV desaparece de esta búsqueda. Si lo querés usar después, guardalo antes.","Borrar",()=>cvOut(i,false))});
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    s=rep(s,"const encK=t=>",JS+"const encK=t=>")
    # etiquetas del grupo "no encaja": badge junto al nombre, botones con confirmación
    s=rep(s,'''${ok&&k===0?'<span class="ctag">Mejor encaje</span>':""}<small>${ok?"":encL(r.total)+" · "}''','''${ok&&k===0?'<span class="ctag">Mejor encaje</span>':""}${ok?"":encB(r.total)}<small>''')
    s=rep(s,'data-nofitsave="${i}">Guardar para futuras búsquedas</button><button class="ghost" type="button" data-nofitdel="${i}">Borrar</button>','data-csave="${i}">Guardar para futuras búsquedas</button><button class="ghost" type="button" data-cdel="${i}">Borrar</button>')
    # Borrar todos
    s=rep(s,'id="clear" type="button">Quitar todos</button>','id="clear" type="button">Borrar todos</button>')
    s=rep(s,'$("clear").onclick=()=>{cands=[];queue=[];$("msg").textContent="";render()};','$("clear").onclick=()=>{const go=()=>{cands=[];queue=[];$("msg").textContent="";render()};if(!cands.length){go();return}cfmBox(`¿Borrar los ${cands.length} CV de esta búsqueda?`,"Se borran todos los CV de esta búsqueda. Los que quieras conservar, guardalos antes para futuras búsquedas.",`Borrar ${cands.length} CV`,go)};')
    # Top 5: borrar con confirmación, círculo con la nota
    s=rep(s,'<button class="ghost" type="button" data-del="${i}" aria-label="Quitar ${esc(c.name)}">Quitar</button>','<button class="ghost" type="button" data-cdel="${i}" aria-label="Borrar ${esc(c.name)}">Borrar</button>')
    s=rep(s,'<li><span class="t5n">${notaTot(x.score)}</span>','<li>${nvRing(x.score)}')
    # Tablero: etiquetas bajo el nombre, Técnicos "Cumple", sin colores, solo Ver informe
    s=rep(s,'${esc(rs[i].name)}</button>${encB(rs[i].total)}</td>','${esc(rs[i].name)}</button>${encB(rs[i].total)}${candTags(cands[i]).length?`<small>${candTags(cands[i]).map(esc).join(" · ")}</small>`:""}</td>')
    s=rep(s,'<td class="ar" data-l="${c.short}"><span class="heat" style="--k:${col(k)};--v:${Math.round(rs[i].areas[c.id].score*100)}%">${n10(rs[i].areas[c.id].score)}</span></td>','<td class="ar" data-l="${c.short}">${c.id==="tec"&&rs[i].areas.tec.matched.length&&!rs[i].areas.tec.missing.length?`<span class="cumple">Cumple</span>`:`<span class="heat" style="--k:${col(k)};--v:${Math.round(rs[i].areas[c.id].score*100)}%">${n10(rs[i].areas[c.id].score)}</span>`}</td>')
    s=rep(s,'</button> <button class="ghost" type="button" data-del="${i}" aria-label="Quitar ${esc(rs[i].name)}">Quitar</button></td></tr>','</button></td></tr>')
    s=rep(s,'<h3 style="margin-top:22px">Tablero para decidir</h3>','<h3 style="margin-top:22px">Candidatos de esta búsqueda</h3>')
    # Informe: Guardar para futuras búsquedas y Borrar arriba (solo RR. HH.)
    s=rep(s,'<button type="button" data-cvver="${sel}">Ver CV</button><button type="button" data-cvdl="${sel}">Descargar CV</button></div>','<button type="button" data-cvver="${sel}">Ver CV</button><button type="button" data-cvdl="${sel}">Descargar CV</button><span class="iact"><button type="button" class="ghost" data-csave="${sel}">Guardar para futuras búsquedas</button><button type="button" class="ghost" data-cdel="${sel}">Borrar</button></span></div>',2)
    # roles que no pueden borrar ni guardar
    s=rep(s,"[data-poolsave],[data-del],[data-pdf],#savehist,#endsearch","[data-poolsave],[data-del],[data-cdel],[data-csave],[data-pdf],#savehist,#endsearch")
    s=rep(s,"[data-poolsave],[data-del],[data-pdf],#sample","[data-poolsave],[data-del],[data-cdel],[data-csave],[data-pdf],#sample")
    open(f,"w",encoding="utf-8").write(s)
