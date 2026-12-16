# 15/12 (p): informe como la imagen de Matias (volver / guardar / borrar arriba, tarjeta con nombre y nota, CV a la izquierda y análisis por criterio a la derecha);
# estados: Entrevista agendada, Entrevista hecha, Avanza, No avanza (sin "Nuevo"); etiquetas sin Ubicación, con Modalidad, Experiencia e Idiomas primero y scroll.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='''.rhead{display:flex;align-items:center;gap:14px;padding:14px 18px;border:1px solid var(--line);border-radius:18px;margin:10px 0 14px;background:var(--card)}
.rhead .nvring{width:62px;height:62px}.rhead h2{margin:0;font-size:22px}.rhead small{display:block;color:var(--mute);font-size:13.5px;margin-top:2px}.rhead .enc{margin-left:auto}
.solohead .sp{flex:1}
@media(min-width:760px){.rep{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}}
.cvcard{border:1px solid var(--line);border-radius:18px;padding:14px 16px;background:var(--card);align-self:start}.cvcard .cvh{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:10px}.cvcard h3{margin:0}
.cvtxt{white-space:pre-wrap;font-size:13.5px;line-height:1.5;max-height:620px;overflow:auto;background:var(--soft);border-radius:12px;padding:12px 14px}
.ancard{border:1px solid var(--line);border-radius:18px;padding:6px 16px 12px;background:var(--card);margin-bottom:14px}.ancard .pareas h3{margin-top:10px}
.prow.total{border-top:2px solid var(--line)}.prow.total span{font-weight:700}
'''
RING='''const nvRingSvg=t=>{const r=25,C=2*Math.PI*r,v=Math.max(10,Math.min(100,t))/100;return `<svg class="nvring" viewBox="0 0 62 62" aria-hidden="true"><circle cx="31" cy="31" r="${r}" fill="none" stroke="var(--soft)" stroke-width="7"/><circle cx="31" cy="31" r="${r}" fill="none" stroke="var(--nv-arco)" stroke-width="7" stroke-linecap="round" stroke-dasharray="${(C*v).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 31 31)"/><text x="31" y="37" text-anchor="middle">${notaTot(t)}</text></svg>`};
'''
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    # --- estados
    s=rep(s,'const estOf=c=>','const ELBL={"Nuevo":"Sin estado","Entrevista agendada":"Entrevista agendada","Entrevista hecha":"Entrevista hecha","Sigue":"Avanza","No sigue":"No avanza"};\nconst estOpts=c=>(estOf(c)==="Nuevo"?\'<option value="" selected disabled>Elegir estado</option>\':"")+ESTADOS.filter(e=>e!=="Nuevo").map(e=>`<option value="${e}"${estOf(c)===e?" selected":""}>${ELBL[e]}</option>`).join("");\nconst estOf=c=>')
    s=rep(s,'${ESTADOS.map(e=>`<option${estOf(c)===e?" selected":""}>${e}</option>`).join("")}','${estOpts(c)}')
    s=rep(s,'${ESTADOS.map(e=>`<option${estOf(cands[i])===e?" selected":""}>${e}</option>`).join("")}','${estOpts(cands[i])}')
    s=rep(s,'fltDD("est","Estado",ESTADOS)','fltDD("est","Estado",ESTADOS.filter(e=>e!=="Nuevo").map(e=>ELBL[e]))')
    s=rep(s,'FLT.est.includes(estOf(c))','FLT.est.includes(ELBL[estOf(c)])')
    # --- etiquetas
    s=rep(s,'const etqOk=t=>t.length<=28&&!/[()]/.test(t);','const etqShort=t=>String(t).split(" (")[0];const etqOk=t=>etqShort(t).length>=2&&etqShort(t).length<=28;')
    s=rep(s,'const etqHas=(c,t)=>norm(String(c.text||"")).includes(norm(t));','const etqHas=(c,t)=>norm(String(c.text||"")).includes(norm(etqShort(t)));')
    s=rep(s,'const v=g.name+": "+t;return `<label><input type="checkbox" data-fopt="etq" value="${esc(v)}"${FLT.etq.includes(v)?" checked":""}> ${esc(t)}','const v=g.name+": "+etqShort(t);return `<label><input type="checkbox" data-fopt="etq" value="${esc(v)}"${FLT.etq.includes(v)?" checked":""}> ${esc(etqShort(t))}')
    s=rep(s,'let ETQ=(()=>{const s=ls.get("tm-etiquetas");return Array.isArray(s)&&s.length?s:JSON.parse(JSON.stringify(ETQ0))})()','const etqFix=a=>{a=a.filter(g=>g.name!=="Ubicación");const o=["Modalidad","Nivel de experiencia","Idiomas"];return a.sort((x,y)=>{const i=o.indexOf(x.name),j=o.indexOf(y.name);return (i<0?9:i)-(j<0?9:j)})};\nlet ETQ=(()=>{const s=ls.get("tm-etiquetas");return etqFix(Array.isArray(s)&&s.length?s:JSON.parse(JSON.stringify(ETQ0)))})()')
    s=rep(s,'ETQ=JSON.parse(JSON.stringify(ETQ0));etqArm=null','ETQ=etqFix(JSON.parse(JSON.stringify(ETQ0)));etqArm=null')
    # --- informe como la imagen
    s=rep(s,"const nvRing=t=>",RING+"const nvRing=t=>")
    a=s.index('return (focus?`<div class="solohead">');b=s.index('\n <div>${glance(r,pc,lv,lc)}',a)
    new='''return `<div class="solohead">${focus?'<button type="button" data-all="1">← Volver al tablero</button>':""}<span class="sp"></span><span class="iact"><button type="button" class="ghost" data-csave="${sel}">Guardar para futuras búsquedas</button><button type="button" class="ghost" data-cdel="${sel}">Borrar</button></span></div>
 <div class="rhead">${nvRingSvg(r.total)}<div><h2>${esc(r.name)}</h2><small>${esc([...candTags(cands[sel]),...(estOf(cands[sel])!=="Nuevo"?["Estado: "+ELBL[estOf(cands[sel])]]:[]),cands[sel].entrevista?"entrevista "+fmtIv(cands[sel].entrevista):"sin entrevista"].join(" · "))}</small></div>${encB(r.total)}</div>
 <div class="rep"><div class="cvcard"><div class="cvh"><h3>CV</h3><span class="row" style="gap:6px"><button type="button" data-cvver="${sel}">Ver CV</button><button type="button" data-cvdl="${sel}">Descargar CV</button></span></div><div class="cvtxt">${BLIND?"El CV está oculto en modo ciego.":esc(cands[sel].text||"")}</div></div>
 <div><div class="ancard"><div class="pareas"><h3>Análisis por criterio</h3>${CATS.map(c=>{const a=r.areas[c.id];const ok=a.matched.slice(0,3).map(esc).join(", "),no=a.missing.slice(0,3).map(esc).join(", ");return `<div class="prow"><span>${c.short}</span><b>${n10(a.score)}</b><div class="pbar"><i style="width:${pct(a.score)}"></i></div>${ok||no?`<small>${ok?"Tiene: "+ok:""}${ok&&no?" · ":""}${no?"Le falta: "+no:""}</small>`:""}</div>`}).join("")}${r.bonus?`<div class="prow"><span>Diferencial: cursos</span><b>+${r.bonus}</b></div>`:""}<div class="prow total"><span>Total</span><b>${notaTot(r.total)}</b></div></div><p class="muted" style="margin:8px 0 0;font-size:13px">Prueba técnica: ${cands[sel].test?"Sí":"No"} · Entrevista: ${cands[sel].entrevista?esc(fmtIv(cands[sel].entrevista)):"sin fecha"}</p>${r.prest?`<p class="fair">El CV menciona el prestigio de la escuela o universidad. No suma ni resta: en NUVORA vale lo que la persona sabe.</p>`:""}</div>${glance(r,pc,lv,lc)}'''
    # la parte derecha original sigue después de glance(...)
    old_tail='\n <div>${glance(r,pc,lv,lc)}'
    s=s[:a]+new+s[b+len(old_tail):]
    open(f,"w",encoding="utf-8").write(s)
