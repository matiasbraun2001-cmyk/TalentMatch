# 15/12 (r): el informe queda igual que la imagen de Matias (barra arriba, tarjeta con nota y nombre, resumen del CV a la izquierda con Ver CV y Descargar, análisis por criterio a la derecha). Sin el texto completo del CV.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.solohead .iact button{border:1px solid var(--line);background:var(--card);border-radius:10px;min-height:32px;padding:4px 12px;font-size:13px;color:var(--ink)}.solohead .iact button[data-cdel]{color:#a93226;border-color:#d9a79f}
.solohead>button[data-all]{border:1px solid var(--line);background:var(--card);border-radius:10px;min-height:32px;padding:4px 12px;font-size:13px}
.cvcard .cvh button{min-height:30px;padding:4px 14px;font-size:12.5px;border-radius:99px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.cvcard .cvh button[data-cvver]{background:var(--ink);color:var(--card);border-color:var(--ink)}
.cvsum{border:1px solid var(--line);border-radius:14px;padding:14px 16px;background:var(--card)}.cvsum b.n{display:block;font-size:15px}.cvsum .hl{color:var(--mute);font-size:13px;margin-bottom:10px}
.cvsum h5{margin:10px 0 2px;font-size:11.5px;letter-spacing:.06em;color:var(--mute);font-weight:700}.cvsum p{margin:0;font-size:13.5px}
.ancard .arow{display:flex;justify-content:space-between;padding:5px 0;font-size:14px;color:var(--mute)}.ancard .arow b{color:var(--ink);font-family:inherit}
.ancard .atot{border-top:1px solid var(--line);margin-top:8px;padding-top:10px}.ancard .atot span,.ancard .atot b{font-weight:700;color:var(--ink)}
.ancard .anote{background:var(--soft);border-radius:10px;padding:10px 12px;font-size:13px;margin-top:10px}
'''
NEW='''function reportHTML(r){
 const c=cands[sel];if(!c)return"";
 const A=r.areas,tags=candTags(c);
 const T=BLIND?mLabel(mScrub(sel)):String(c.text||"");
 const ln=T.split(/\\n+/).map(x=>x.trim()).filter(Boolean);const hl=ln[1]&&ln[1].length<=110&&!/@|\\d{6,}/.test(ln[1])?ln[1]:"";
 const by=id=>CATS.find(x=>x.id===id);
 const edu=A.edu?A.edu.matched:[],tec=A.tec?A.tec.matched:[];
 const idi=tags.filter(x=>/^Inglés|^Portugués|^Italiano|^Francés|^Alemán/.test(x));
 const strong=CATS.filter(x=>A[x.id].score>=.6).map(x=>x.short.toLowerCase()),weak=CATS.filter(x=>A[x.id].score<.5).map(x=>x.short.toLowerCase());
 const sub=[...tags,...(estOf(c)!=="Nuevo"?["Estado: "+ELBL[estOf(c)]]:[]),c.entrevista?"entrevista "+fmtIv(c.entrevista):"sin entrevista"].join(" · ");
 return `<div class="solohead"><button type="button" data-all="1">← Volver al tablero</button><span class="sp"></span><span class="iact"><button type="button" class="ghost" data-csave="${sel}">Guardar para futuras búsquedas</button><button type="button" class="ghost" data-cdel="${sel}">Borrar</button></span></div>
 <div class="rhead">${nvRingSvg(r.total)}<div><h2>${esc(r.name)}</h2><small>${esc(sub)}</small></div>${encB(r.total)}</div>
 <div class="rep"><div class="cvcard"><div class="cvh"><h3>CV</h3><span class="row" style="gap:6px"><button type="button" data-cvver="${sel}">Ver CV</button><button type="button" data-cvdl="${sel}">Descargar</button></span></div>
 <div class="cvsum"><b class="n">${esc(r.name)}</b><div class="hl">${esc(hl||($("puesto").value||"Puesto sin nombre"))}${tags[0]?" · "+esc(tags[0]):""}</div>
 <h5>EXPERIENCIA</h5><p>${r.years?esc(yr(r.years))+" detectados":"No se detectó experiencia."}${A.exp&&A.exp.matched.length?" · "+A.exp.matched.map(esc).join(", "):""}</p>
 <h5>FORMACIÓN</h5><p>${edu.length?edu.map(esc).join(", "):"No se detectó formación."}</p>
 <h5>HABILIDADES</h5><p>${[...tec.map(esc),...idi.map(x=>"Idiomas: "+esc(x.toLowerCase()))].join(" · ")||"No se detectaron habilidades."}</p></div></div>
 <div class="ancard"><h3 style="margin:10px 0 6px;font-size:15px">Análisis por criterio</h3>${CATS.map(x=>`<div class="arow"><span>${x.short}</span><b>${n10(A[x.id].score)}</b></div>`).join("")}<div class="arow atot"><span>Total</span><b>${notaTot(r.total)}</b></div>
 <p class="muted" style="margin:8px 0 0;font-size:12.5px">Prueba técnica: ${c.test?"Sí":"No"} · Entrevista: ${c.entrevista?esc(fmtIv(c.entrevista)):"sin fecha"}</p>
 <div class="anote">Notas de análisis: fortalezas en ${esc(strong.join(", ")||"ninguna área destacada")}; a confirmar en entrevista: ${esc(weak.join(", ")||"nada puntual")}.</div></div></div>`}
function reportHTMLold(r){'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    s=rep(s,"function reportHTML(r){",NEW)
    open(f,"w",encoding="utf-8").write(s)
