import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# botón (solo en el informe nuevo = 1ra aparición)
a='<span class="iact"><button type="button" class="ghost" data-csave="${sel}">Guardar para futuras búsquedas</button>'
i=s.index(a);s=s[:i]+'<span class="iact"><button type="button" class="rlbtn" data-rlead="1" aria-expanded="false">📝 Resumen para el líder</button><button type="button" class="ghost" data-csave="${sel}">Guardar para futuras búsquedas</button>'+s[i+len(a):]
# tarjeta bajo "En resumen"
rep('return `<div class="resum"><b>En resumen:</b> ${b.join(" ")}</div>`})()}','return `<div class="resum"><b>En resumen:</b> ${b.join(" ")}</div>`})()}\n ${rlCard(r,strong,weak)}')
rep('function reportHTML(r){','''function rlText(r,strong,weak){const f=fiOf(r),pu=($("puesto")?.value||"").trim()||"el puesto",nm=r.name;
 const l1=f.g==="no1"||f.g==="no2"?nm+" no avanza a la entrevista técnica para "+pu+".":nm+" avanza a la entrevista técnica para "+pu+".";
 const L=[];
 if(f.g==="ok")L.push("Cumple todo lo excluyente.");else if(f.g==="conf")L.push("Cumple lo excluyente; "+f.exCf.length+" punto"+(f.exCf.length===1?"":"s")+" para confirmar ("+confTxt(f)+").");else L.push("Le falta: "+faltaTxt(f)+".");
 if(strong.length)L.push("Fuerte en "+strong.slice(0,3).join(", ")+(weak.length?"; "+weak.slice(0,2).join(", ")+" a confirmar.":"."));else if(weak.length)L.push("A confirmar: "+weak.slice(0,3).join(", ")+".");
 if(r.years)L.push(yr(r.years)+" de experiencia.");
 return "Para el líder: "+l1+"\\n"+L.map(x=>"• "+x).join("\\n")}
function rlCard(r,strong,weak){const t=rlText(r,strong,weak);return `<div class="rlcard" id="rlcard" hidden><h4>📝 Resumen para el líder</h4><p class="rltxt" id="rltxt">${esc(t).replace(/\\n/g,"<br>")}</p><div class="row" style="gap:8px"><button type="button" class="ghost" data-rlcopy="1">📋 Copiar</button><button type="button" class="ghost" data-rlmail="1">✉ Mandar por mail</button><span class="muted" id="rlmsg" style="font-size:13px"></span></div></div>`}
function reportHTML(r){''')
rep('document.addEventListener("click",e=>{const b=e.target.closest?.("[data-cdel],[data-csave]");','''document.addEventListener("click",e=>{const q=e.target.closest?.("[data-rlead],[data-rlcopy],[data-rlmail]");if(q){const card=$("rlcard");if(!card)return;
 if(q.dataset.rlead){card.hidden=!card.hidden;q.setAttribute("aria-expanded",String(!card.hidden));if(!card.hidden)card.scrollIntoView({block:"nearest",behavior:"smooth"});return}
 const t=card.querySelector(".rltxt").innerText.replace(/\\u00a0/g," ");
 if(q.dataset.rlcopy){const ok=()=>{$("rlmsg").textContent="✓ Copiado";setTimeout(()=>{const m=$("rlmsg");if(m)m.textContent=""},2200)};try{navigator.clipboard.writeText(t).then(ok,()=>{const ta=document.createElement("textarea");ta.value=t;document.body.appendChild(ta);ta.select();document.execCommand("copy");ta.remove();ok()})}catch{ok()}return}
 if(q.dataset.rlmail){location.href="mailto:?subject="+encodeURIComponent("Resumen de candidato/a")+"&body="+encodeURIComponent(t);return}}
 const b=e.target.closest?.("[data-cdel],[data-csave]");''')
css='''.rlbtn{background:#2f9e5b;color:#fff;border:0;border-radius:99px;padding:8px 16px;font-weight:700;cursor:pointer}.rlbtn:hover{background:#26874c}
.rlcard{background:#fff;border:1.5px solid #BFDCCA;border-left:5px solid #2f9e5b;border-radius:16px;padding:12px 16px;margin:0 0 14px;box-shadow:0 2px 10px rgba(47,158,91,.1)}.rlcard[hidden]{display:none}.rlcard h4{margin:0 0 6px;font-size:15px;color:#1f6b3a}.rltxt{margin:0 0 10px;font-size:14.5px;line-height:1.55;color:#1d1d1f}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 19:05',s)
open(p,'w').write(s)
