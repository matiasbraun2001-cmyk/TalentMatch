# Bloque 5 (Matias "sumalo", 2026-12-08): modo ciego, métricas de la búsqueda y sugeridos de la base.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)

rep("</style>\n</head>","""
#blindbtn[aria-pressed=true]{background:var(--ink);color:var(--card)}
body.blind .sugpool,body.blind #clist li>.muted,body.blind #report details:has(pre),body.blind .pmeta-src{display:none!important}
body[data-role=lider] #metrics{display:none!important}body[data-role=lider] #blindbtn,body[data-role=lider] .sugpool,body[data-role=admin] .sugpool{display:none!important}
.mrow{display:grid;grid-template-columns:minmax(9em,auto) 1fr auto;gap:10px;align-items:center;margin:6px 0}.mrow .meter{margin:0}
.sugpool{margin-top:14px;padding:12px 14px;border-radius:16px;background:var(--soft)}.sugpool li{display:flex;gap:10px;align-items:center;justify-content:space-between;padding:6px 0;border-top:1px solid var(--line)}.sugpool li:first-child{border-top:0}.sugpool ul{list-style:none;margin:8px 0 0;padding:0}
</style>
</head>""")

# botón modo ciego junto a "Editar búsqueda y criterios"
rep("""<button type="button" id="opensearch">Editar búsqueda y criterios</button></div>""","""<button type="button" id="opensearch">Editar búsqueda y criterios</button></div><button type="button" id="blindbtn" aria-pressed="false" title="Oculta los nombres mientras evaluás, para que no influyan">Modo ciego</button>""")

# tarjeta de métricas
rep("""    <div class="card finding" id="compare"></div>""","""    <div class="card finding" id="compare"></div>
    <div class="card" id="metrics" hidden></div>""")

# medir lectura de CV (por tanda)
rep("""async function pipeline(name,src,getText,ex=false,extra=null){
""","""let MET={loads:[]},metBatch=null;
async function pipeline(name,src,getText,ex=false,extra=null){
 if(!metBatch)metBatch={t0:performance.now(),n:0};metBatch.n++;const mb=metBatch;
""")
rep("""cands.push(c);render();c.fresh=false;loadedOne(c)}}""","""cands.push(c);if(!queue.some(x=>x.stage!=="err")&&metBatch===mb){MET.loads.unshift({n:mb.n,ms:Math.round(performance.now()-mb.t0),at:Date.now()});MET.loads=MET.loads.slice(0,10);metBatch=null}render();c.fresh=false;loadedOne(c)}}""")
rep("""catch(e){q.stage="err";q.err=e.message||"No se pudo leer el archivo.";renderList();""","""catch(e){q.stage="err";q.err=e.message||"No se pudo leer el archivo.";if(!queue.some(x=>x.stage!=="err"))metBatch=null;renderList();""")

# medir ranking + render de métricas, sugeridos y modo ciego
rep("""\n const rs=cands.map(c=>analyze(c,search,W));const order=""","""\n const tR0=performance.now();const rs=cands.map(c=>analyze(c,search,W));const order=""")
rep("""if(ROLE()==="lider")liderPaint(rs,order);""","""MET.rankMs=performance.now()-tR0;renderMetrics(rs);renderSug();if(ROLE()==="lider")liderPaint(rs,order);blindPass();""")
rep("""if(!cands.length){renderJob();renderPool();""","""if(!cands.length){$("metrics").hidden=true;renderJob();renderPool();""")

rep("""const MOUTH={n:""","""/* ===== Bloque 5: modo ciego, métricas y sugeridos ===== */
let BLIND=!!ls.get("tm-blind");
const alias=i=>"Candidato "+(i<26?String.fromCharCode(65+i):"A"+(i-25));
function blindPass(){document.body.classList.toggle("blind",BLIND);$("blindbtn").setAttribute("aria-pressed",String(BLIND));$("blindbtn").textContent=BLIND?"Modo ciego: activado":"Modo ciego";if(!BLIND)return;
 const map=cands.map((c,i)=>[c.name,alias(i)]).filter(x=>x[0]&&x[0].length>2).sort((a,b)=>b[0].length-a[0].length);if(!map.length)return;
 const rx=new RegExp(map.map(x=>x[0].replace(/[.*+?^${}()|[\\]\\\\]/g,"\\\\$&")).join("|"),"g");const to=Object.fromEntries(map);
 for(const id of ["clist","compare","report","agenda","metrics"]){const root=$(id);if(!root)continue;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode()))if(rx.test(n.nodeValue)){rx.lastIndex=0;n.nodeValue=n.nodeValue.replace(rx,m=>to[m])}rx.lastIndex=0;
  root.querySelectorAll("[aria-label]").forEach(e=>{const v=e.getAttribute("aria-label");if(rx.test(v)){rx.lastIndex=0;e.setAttribute("aria-label",v.replace(rx,m=>to[m]))}rx.lastIndex=0})}}
$("blindbtn").onclick=()=>{BLIND=!BLIND;ls.set("tm-blind",BLIND||null);render();say(BLIND?"Modo ciego activado: los nombres quedan ocultos (Candidato A, B, C…) y también el texto del CV y el nombre del archivo. Evaluás solo por lo que saben.":"Modo ciego desactivado: vuelven los nombres.","happy")};
const fuenteOf=c=>c.ex?"Ejemplo":/^mail/i.test(c.src||"")?"Mail":/^texto pegado/i.test(c.src||"")?"Texto pegado":/^base de datos/i.test(c.src||"")||c.poolId?"Base de datos":"Archivo";
const fmtS=ms=>ms<1000?(ms/1000).toLocaleString("es-AR",{maximumFractionDigits:2})+" s":ms<90000?Math.round(ms/1000)+" s":Math.round(ms/60000)+" min";
function renderMetrics(rs){const el=$("metrics");el.hidden=false;const n=cands.length;const L=MET.loads[0];
 const per=L?L.ms/Math.max(1,L.n):null;const manual=n*90000;const goal=n*15000;
 const fu={};cands.forEach(c=>{const f=fuenteOf(c);fu[f]=(fu[f]||0)+1});
 const fun=[["Candidatos",n],["Con entrevista agendada",cands.filter(c=>c.entrevista).length],["Entrevista hecha",cands.filter(c=>estOf(c)==="Entrevista hecha").length],["Con evaluación técnica",cands.filter(c=>c.evalTec).length],["Aprobados por el líder",cands.filter(c=>c.vb?.estado==="aprobado").length]];
 const bar=(l,v,max,k)=>`<div class="mrow"><span>${l}</span><div class="meter"><i style="width:${max?Math.round(v/max*100):0}%;--k:${k}"></i></div><b>${v}</b></div>`;
 el.innerHTML=`<details class="more"${metOpen?" open":""}><summary><b>Métricas de la búsqueda</b> <span class="muted">· ${per!=null?`${fmtS(per)} por CV`:"sin medición todavía"} · terna en ${fmtS(MET.rankMs||0)}</span></summary>
 <div class="pgrid" style="margin-top:10px"><div class="psec"><h4>Tiempo</h4>
 <p style="margin:4px 0">${L?`La última tanda: ${L.n} ${L.n==1?"CV":"CV"} en ${fmtS(L.ms)}, <b>${fmtS(per)} por CV</b> ${per<=15000?`<span class="tag" style="--k:var(--ok)">cumple la meta de 15 s</span>`:`<span class="tag" style="--k:var(--warn)">meta: 15 s</span>`}.`:"Todavía no se midió una carga en esta sesión."}</p>
 <p style="margin:4px 0">Ranking y terna: <b>${fmtS(MET.rankMs||0)}</b> ${ (MET.rankMs||0)<=10000?`<span class="tag" style="--k:var(--ok)">cumple la meta de 10 s</span>`:`<span class="tag" style="--k:var(--warn)">meta: 10 s</span>`}.</p>
 <p class="muted" style="margin:4px 0">A mano serían unos ${fmtS(manual)} para ${n} CV (1 min 30 s cada uno). La meta con TalentMatch es ${fmtS(goal)}.</p></div>
 <div class="psec"><h4>CV por fuente</h4>${Object.entries(fu).sort((a,b)=>b[1]-a[1]).map(([f,v])=>bar(f,v,n,"var(--c0)")).join("")}</div></div>
 <div class="psec" style="margin-top:8px"><h4>Embudo</h4>${fun.map(([l,v],k)=>bar(l,v,n,col(k%5))).join("")}</div></details>`;
 el.querySelector("details").ontoggle=e=>{metOpen=e.target.open}}
let metOpen=false;
function renderSug(){const el=$("compare");if(!el||!poolLoaded||!poolItems.length||!user)return;
 const sug=poolScored().filter(x=>x.score>=50&&!cands.some(c=>c.poolId===x.id)).slice(0,3);if(!sug.length)return;
 el.insertAdjacentHTML("beforeend",`<div class="sugpool"><b>Sugeridos de la base de datos</b> <span class="muted">· encajan con esta búsqueda</span><ul>${sug.map(x=>`<li><span><b>${esc(x.name)}</b> <span class="muted">${x.score}/100${x.puesto?" · guardado para "+esc(x.puesto):""}</span></span><button type="button" data-pooladd="${esc(x.id)}">Sumar a esta búsqueda</button></li>`).join("")}</ul></div>`)}
const MOUTH={n:""")

# guardar métricas en la búsqueda
rep("""evalTec:c.evalTec||null,test:""","""evalTec:c.evalTec||null,test:""")
rep("""ai:aiOk()?ai:null,""","""ai:aiOk()?ai:null,met:MET,""")
rep("""queue=[];focus=false;picked=false;sel=null;ai=null;
 search=computeSearch();""","""queue=[];focus=false;picked=false;sel=null;ai=null;MET=o.met?{loads:o.met.loads||[]}:{loads:[]};
 search=computeSearch();""")
rep("""poolLoaded=true}catch{poolItems=[];poolLoaded=true}renderPool()}""","""poolLoaded=true}catch{poolItems=[];poolLoaded=true}renderPool();if(cands.length)render()}""")
rep("""(ROLE()==="lider"?`Adjuntá la prueba técnica""","""(ROLE()==="lider"||ROLE()==="full"?`Adjuntá la prueba técnica""")
open(p,"w",encoding="utf-8").write(s);print("ok")
