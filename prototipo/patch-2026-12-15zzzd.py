import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:50],s.count(a));s=s.replace(a,b)
# helpers de nivel
rep('const n10=s=>nota10(s).toLocaleString("es-AR")+"/10";','''const n10=s=>nota10(s).toLocaleString("es-AR")+"/10";
const lvlOf=s=>s>=.7?["Alto","hi",4]:s>=.4?["Medio","mid",2+(s>=.55?1:0)]:["Bajo","lo",1];
const lvlHTML=s=>{const [w,k,b]=lvlOf(s);return `<span class="lbar" aria-hidden="true">${[1,2,3,4].map(i=>`<i${i<=b?' class="on"':""}></i>`).join("")}</span><span class="lv ${k}">${w}</span>`};
const initials=n=>String(n||"?").trim().split(/\\s+/).map(w=>w[0]).slice(0,2).join("").toUpperCase();''')
# encabezado: iniciales en vez de aro con numero
rep(' <div class="rhead">${nvRingSvg(r.total)}<div><h2>${esc(r.name)}</h2><small>${esc(sub)}</small></div>${encB(fiOf(r))}</div>',' <div class="rhead"><span class="avt">${esc(initials(r.name))}</span><div><h2>${esc(r.name)}</h2><small>${esc(sub)}</small></div>${encB(fiOf(r))}</div>\n ${(()=>{const f=fiOf(r),b=[];if(f.g==="ok")b.push("Cumple todos los requisitos excluyentes.");else if(f.g==="conf")b.push("Cumple lo excluyente, con "+f.exCf.length+" por confirmar en la entrevista ("+esc(confTxt(f))+").");else b.push("Le falta: "+esc(faltaTxt(f))+".");if(strong.length)b.push("Fuerte en "+strong.slice(0,3).join(", ")+".");if(weak.length)b.push("Para charlar: "+weak.slice(0,3).join(", ")+".");return `<div class="resum"><b>En resumen:</b> ${b.join(" ")}</div>`})()}')
# areas con nivel, sin total
rep('${CATS.map(x=>`<div class="arow"><span>${x.short}</span><b>${n10(A[x.id].score)}</b></div>`).join("")}<div class="arow atot"><span>Total</span><b>${notaTot(r.total)}</b></div>','${CATS.map(x=>`<div class="arow"><span>${x.short}</span><b class="lvl">${lvlHTML(A[x.id].score)}</b></div>`).join("")}')
rep('<h3 style="margin:10px 0 6px;font-size:15px">Análisis por criterio</h3>','<h3 style="margin:10px 0 6px;font-size:15px">Nivel por área</h3>')
# tabla del lider
rep('<span class="heat" style="--k:${col(0)};--v:${Math.round(rs[i].areas.tec.score*100)}%">${n10(rs[i].areas.tec.score)}</span>','<span class="lvl">${lvlHTML(rs[i].areas.tec.score)}</span>')
rep('<span class="heat" style="--k:${col(2)};--v:${Math.round(rs[i].areas.apt.score*100)}%">${n10(rs[i].areas.apt.score)}</span>','<span class="lvl">${lvlHTML(rs[i].areas.apt.score)}</span>')
rep('<th>Nota técnica</th>','<th>Nivel técnico</th>')
rep('<td data-l="Nota técnica"><b>${notaTot(sc(i))}</b></td>','<td data-l="Nivel técnico"><span class="lvl">${lvlHTML(sc(i)/100)}</span></td>')
rep('<span class="tag" style="--k:var(--c0)">Nota técnica ${notaTot(sc(sel))}/10</span>','<span class="tag" style="--k:var(--c0)">Nivel técnico ${lvlOf(sc(sel)/100)[0]}</span>')
css='''/* zzzd: informe sin puntaje, textos mas oscuros, cuadros claros */
.avt{width:58px;height:58px;border-radius:50%;background:#E3F3EA;color:#1F5C4A;display:grid;place-items:center;font:700 20px Sora,sans-serif;flex:none}
.resum{background:#EEF6F1;border:1.5px solid #BFDCCA;border-radius:16px;padding:12px 16px;font-size:14.5px;line-height:1.5;margin:0 0 14px;color:#1d1d1f}
.lvl{display:inline-flex;align-items:center;gap:10px}
.lbar{display:inline-flex;gap:4px}.lbar i{width:24px;height:9px;border-radius:9px;background:#E4DCC7}.lbar i.on{background:linear-gradient(90deg,#2F8A63,#5FB48A)}
.lv{font-size:12.5px;font-weight:700;border-radius:99px;padding:3px 12px}.lv.hi{background:#E3F3EA;color:#1F5C4A}.lv.mid{background:#F6E7BF;color:#7A5A0F}.lv.lo{background:#F8DEDB;color:#A1352C}
.ancard .arow{color:#1d1d1f;align-items:center;padding:8px 0;border-top:1px solid #EEE7D6;font-size:14.5px}.ancard .arow:first-of-type{border-top:0}
.muted,.rhead small{color:#4a4a44!important}
.top5{background:#F6EFDC!important;border:1.5px solid #E0D2B0!important}
.kpis div{background:#F6EFDC;border:1.5px solid #E0D2B0}.kpis span{color:#4a4a44!important;font-size:14px!important}
'''
rep('.nvstep.on::after{display:none!important}',css+'.nvstep.on::after{display:none!important}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:50',s)
open(p,'w').write(s)
