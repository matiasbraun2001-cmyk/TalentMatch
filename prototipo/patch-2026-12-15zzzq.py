import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# Comparar: tarjetas lado a lado con nivel por area (Alto/Medio/Bajo), lo que falta confirmar y "En resumen"; el detalle por requisito queda plegado
rep(' const o=document.createElement("div");o.id="cfmov";\n o.innerHTML=`<div class="cfm" role="dialog" aria-modal="true" aria-label="Comparar candidatos" style="max-width:min(980px,96vw);max-height:88vh;overflow:auto"><h3>Comparar candidatos</h3><p>Requisito por requisito, con la frase del CV que lo justifica.</p><div class="scroll"><table class="cmpt">',
'''const rsC=list.map(c=>analyze(c,search,W));const bestI=fis.findIndex(f=>f.g==="ok");const ini2=n=>String(n||"?").trim().split(/\\s+/).map(w=>w[0]).slice(0,2).join("").toUpperCase();
 const cardsC=list.map((c,j)=>{const f=fis[j],A=rsC[j].areas,ini=ini2(names[j]);const fx=f.g==="ok"?"Nada: cumple todo lo excluyente.":(f.exCf.length?confTxt(f):(f.exNo.length?"Le falta: "+faltaTxt(f):"Nada por confirmar."));
  return `<div class="cmpcard"><div class="cmphd"><span class="cmpav">${esc(ini)}</span><div><b>${esc(ini)}</b><div>${f.g==="ok"&&j===bestI&&list.length>1?'<span class="enc ok best">★ Mejor encaje</span>':encB(f)}</div></div></div>${CATS.map(x=>`<div class="cmprow"><span>${x.short}</span><span class="lvl">${lvlHTML(A[x.id].score)}</span></div>`).join("")}<div class="cmpfx"><b>Falta confirmar:</b> ${esc(fx)}</div></div>`}).join("");
 const dsc=(f)=>f.g==="ok"?"cumple todo lo excluyente":f.exCf.length?`tiene ${f.exCf.length} punto${f.exCf.length>1?"s":""} para confirmar`:`no cumple ${f.exNo.length||1} requisito${(f.exNo.length||1)>1?"s":""} excluyente${(f.exNo.length||1)>1?"s":""}`;
 const resC=list.map((c,j)=>`${ini2(names[j])} ${dsc(fis[j])}`).join(" y ")+". La decisión la tomás vos.";
 const o=document.createElement("div");o.id="cfmov";
 o.innerHTML=`<div class="cfm" role="dialog" aria-modal="true" aria-label="Comparar candidatos" style="max-width:min(980px,96vw);max-height:88vh;overflow:auto"><h3>Comparar candidatos</h3><p>Lado a lado, sin puntaje.</p><div class="cmpgrid" style="--n:${list.length}">${cardsC}</div><div class="resum" style="margin-top:14px"><b>En resumen:</b> ${esc(resC)}</div><details class="cmpdet"><summary>Ver requisito por requisito</summary><div class="scroll"><table class="cmpt">''')
rep('</tbody></table></div><div class="row" style="margin-top:12px"><button type="button" class="cta" data-cfn="0">Cerrar</button></div></div>`;','</tbody></table></div></details><div class="row" style="margin-top:12px"><button type="button" class="cta" data-cfn="0">Cerrar</button></div></div>`;')
css='''/* zzzq: comparar lado a lado */
.cmpgrid{display:grid;grid-template-columns:repeat(var(--n,2),1fr);gap:14px;margin-top:10px}
.cmpcard{background:#fff;border:1.5px solid #E6DAC0;border-radius:20px;padding:16px 18px}
.cmphd{display:flex;align-items:center;gap:12px;margin-bottom:6px}.cmphd b{font:700 18px Sora,sans-serif;color:#0F4D47}
.cmpav{width:46px;height:46px;border-radius:50%;background:#E3F3EA;color:#1F5C4A;display:grid;place-items:center;font:700 17px Sora,sans-serif;flex:none}
.cmprow{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:9px 0;border-top:1px solid #EEE7D6}
.cmpfx{border-top:1px solid #EEE7D6;padding-top:10px;font-size:13.5px;color:#4a4a44}
.cmpdet{margin-top:14px}.cmpdet summary{cursor:pointer;font-weight:700;color:#0F4D47}
@media(max-width:720px){.cmpgrid{grid-template-columns:1fr}}
'''
rep('.agf{display:grid;',css+'.agf{display:grid;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 11:40',s)
open(p,'w').write(s)
