# Matias 2026-12-08: sacar por ahora "Blandas en la entrevista", "Adaptar el perfil con IA" y la evaluación con IA.
# Se apagan con banderas (se pueden volver a prender); el cálculo del puntaje no cambia.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
rep("var SHOW_Q=false;","var SHOW_SOFT=false,SHOW_PERFAI=false,SHOW_AIEVAL=false; /* ocultos por ahora (Matias, 2026-12-08) */\nvar SHOW_Q=false;")
rep("${perfBox(r)}${softBox(r)}","${perfBox(r)}${SHOW_SOFT?softBox(r):\"\"}")
rep('${sampleFn?`<div class="row" style="gap:8px;margin-top:10px"><button type="button" data-perfai=','${SHOW_PERFAI&&sampleFn?`<div class="row" style="gap:8px;margin-top:10px"><button type="button" data-perfai=')
rep("""function renderAI(){
 const el=$("ai");if(!el||!cands.length)return;""","""function renderAI(){
 const el=$("ai");if(el&&!SHOW_AIEVAL){el.hidden=true;el.innerHTML="";return}if(!el||!cands.length)return;""")
rep("""function aiReport(i){
""","""function aiReport(i){
 if(!SHOW_AIEVAL)return "";
""")
rep("${focus&&!aiOk()&&sampleFn&&cands[sel].test?","${SHOW_AIEVAL&&focus&&!aiOk()&&sampleFn&&cands[sel].test?")
rep("""<p class="muted" style="margin:6px 0 0">Para evaluar a ${esc(c.name)} con IA, adjuntá la prueba técnica que hizo.</p>""","""<p class="muted" style="margin:6px 0 0">${SHOW_AIEVAL?`Para evaluar a ${esc(c.name)} con IA, adjuntá la prueba técnica que hizo.`:`Adjuntá la prueba técnica que hizo ${esc(c.name)}.`}</p>""")
rep(""" ["#ai","Evaluación con IA",""",""" ...(SHOW_AIEVAL?[]:[["",""]]).slice(1),["#ai","Evaluación con IA",""")
rep("""let ti=-1;""","""if(!SHOW_AIEVAL)TOUR.splice(TOUR.findIndex(t=>t[0]==="#ai"),1);
let ti=-1;""")
rep("""[["Cargar un CV",HELP.cv],["Evaluar con IA",HELP.ai],""","""[["Cargar un CV",HELP.cv],...(SHOW_AIEVAL?[["Evaluar con IA",HELP.ai]]:[]),""")
open(p,"w",encoding="utf-8").write(s);print("ok")
