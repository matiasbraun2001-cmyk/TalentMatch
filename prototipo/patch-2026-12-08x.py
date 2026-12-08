# Grupo 1 del nuevo diagnóstico: T8 modo ciego en PDF y Chispa, L6 invitación de Calendar sin datos internos, P3 CV que exagera o usa tecnologías viejas
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# --- P3 (motor de puntaje, script 1) ---
rep("const ST_V={acreditada:1,declarada:.85,parcial:.5};",
"""const ST_V={acreditada:1,declarada:.85,parcial:.5};
/* P3 (2026-12-08): dice dominar todo sin mostrarlo, o usa tecnologías muy viejas que la búsqueda no pide. */
const OVERCLAIM_RX=/(experto|experta|especialista|dominio|domino) (en )?(todas las tecnologias|todos los lenguajes|cualquier tecnologia|todo el stack|todas las herramientas)|todas las tecnologias del mercado|se de todo|sabe de todo/;
const OLDTECH=[["PHP 5",/\\bphp ?[345]\\b/],["jQuery",/\\bjquery\\b/],["Subida por FTP",/\\bftp\\b/],["Visual Basic 6",/\\b(vb ?6|visual basic 6)\\b/],["Flash",/\\b(adobe |macromedia )?flash\\b/],["Internet Explorer",/\\binternet explorer\\b/]];
const OVER_F=.6,OLD_PEN=.05;""")
rep("""  res.areas[c.id]={score:s,matched,missing,extra,states};
 }""","""  if(c.id==="tec"){res.over=OVERCLAIM_RX.test(txt);const sn=norm(search.raw||"");res.oldTech=(search.area||"gen")==="sis"?OLDTECH.filter(([,rx])=>rx.test(txt)&&!rx.test(sn)).map(([l])=>l):[];
   if(res.over){s*=OVER_F;missing.push("Dice dominar todo sin mostrarlo (a validar)")}
   if(res.oldTech.length){s=Math.max(0,s-OLD_PEN);missing.push("Tecnologías viejas: "+res.oldTech.join(", "))}}
  res.areas[c.id]={score:s,matched,missing,extra,states};
 }""")
open(p,"w",encoding="utf-8").write(s);print("ok P3")
s=open(p,encoding="utf-8").read()
rep(" return{req,target};"," return{req,target,raw:text};")
# --- T8: modo ciego en PDF y en Chispa ---
rep("function blindPass(){","""/* T8: con modo ciego, los nombres también se tapan en los PDF y en los mensajes de Chispa */
function blindText(t){t=String(t??"");if(!BLIND||!cands.length)return t;const map=cands.map((c,i)=>[c.name,alias(i)]).filter(x=>x[0]&&x[0].length>2).sort((a,b)=>b[0].length-a[0].length);if(!map.length)return t;
 const rx=new RegExp(map.map(x=>x[0].replace(/[.*+?^${}()|[\\]\\\\]/g,"\\\\$&")).join("|"),"g");const to=Object.fromEntries(map);return t.replace(rx,m=>to[m])}
function blindPass(){""")
rep(' $("ctext").textContent=text;',' $("ctext").textContent=blindText(text);')
rep("const PT=s=>String(s??\"\")","const PT=s=>blindText(String(s??\"\"))")
rep("P.h1(c.name);P.p(`${$(\"puesto\").value||\"Puesto\"} · puesto ${lastOrder.indexOf(i)+1} de ${cands.length} · ${c.src}`",
    "P.h1(c.name);P.p(`${$(\"puesto\").value||\"Puesto\"} · puesto ${lastOrder.indexOf(i)+1} de ${cands.length} · ${BLIND?\"archivo oculto (modo ciego)\":c.src}`")
rep("name=`TalentMatch - ${slug(cands[sel].name)}.pdf`","name=`TalentMatch - ${slug(BLIND?alias(sel):cands[sel].name)}.pdf`")
# --- L6: la invitación de Calendar nunca lleva puntaje, estado ni comentarios internos ---
rep("function ivExtra(iv){return `${iv.dir?\"\\nDirección: \"+iv.dir+\"\\nCómo llegar (Google Maps): \"+mapsUrl(iv.dir):\"\"}${iv.notas?\"\\n\\nNotas: \"+iv.notas:\"\"}`}",
"""/* L6 (2026-12-08): lo que va en la invitación es solo para la persona: nunca puntaje, ranking, estado ni comentarios del líder o de RR. HH. */
const CAL_BAD=/\\b(puntaje|puntos?|ranking|nota|score|\\d{1,3}(,\\d)? ?\\/ ?(10|100)|\\d{1,3} ?%|aprobad[oa]|rechazad[oa]|descartad[oa]|seleccionad[oa]|finalista|no sigue|visto bueno|evaluaci[oó]n t[eé]cnica|coincidencia (alta|media|baja)|modo ciego)\\b/i;
function calSafe(text,c){const own=[c?.vb?.com,c?.vb?.note,c?.evalTec?.com].filter(x=>x&&String(x).trim().length>3).map(x=>String(x).trim().toLowerCase());let cut=0;
 const out=String(text||"").split(/\\n/).filter(l=>{const bad=CAL_BAD.test(l)||own.some(o=>l.toLowerCase().includes(o));if(bad)cut++;return !bad}).join("\\n").trim();return{text:out,cut}}
function ivExtra(iv,c){const n=iv.notas?calSafe(iv.notas,c||cands.find(x=>x.entrevista===iv)).text:"";return `${iv.dir?"\\nDirección: "+iv.dir+"\\nCómo llegar (Google Maps): "+mapsUrl(iv.dir):""}${n?"\\n\\nNotas: "+n:""}`}""")
rep(" const desc=`${c.entrevista.mod}"," const calCut=calSafe(c.entrevista.notas||\"\",c).cut;if(calCut)setTimeout(()=>info(`Saqué ${calCut===1?\"una línea\":calCut+\" líneas\"} de las notas de la invitación porque tenían puntaje, estado o comentarios internos. El candidato solo ve el puesto, la fecha, la modalidad y las notas para él.`),400);\n const desc=`${c.entrevista.mod}")
open(p,"w",encoding="utf-8").write(s);print("ok T8 L6")
s=open(p,encoding="utf-8").read()
rep("window.__tmCands=()=>cands;","window.__tmCands=()=>cands;\nwindow.__tmTest={blind:t=>blindText(t),pdf:t=>PT(t),cal:(t,c)=>calSafe(t,c),extra:(iv,c)=>ivExtra(iv,c)};")
open(p,"w",encoding="utf-8").write(s);print("ok ganchos")
