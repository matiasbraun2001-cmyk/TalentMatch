# Matias 2026-12-08: el administrador solo MIRA. Ve todo, pero no evalúa la entrevista técnica, no ve la base de datos,
# no descarga, no guarda historial, no agenda, no adjunta ni borra CV, no investiga avisos. (Pesos, criterios y marca: siguen en admin.)
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
ADM_HIDE="#mailbtn,#histbtn,#savehist,#jobbtn,#pubbtn,#jobcard,#drop,#dbadd,#pool,#clist [data-del],#clist .dbb,#clist .dbok,.hero>.row:has(#sample),.clipm,.tbtn,[data-agendar],[data-vb],[data-devol],[data-poolsave],[data-pdf],[data-etsave],#agenda button,#agenda .row:has(button)"
rep("body[data-role=rrhh] :is(#orgbtn,","body[data-role=admin] :is("+ADM_HIDE+"){display:none!important}\nbody[data-role=admin] .hero .lead{display:none}\nbody[data-role=rrhh] :is(#orgbtn,")
rep("""<p class="lead ronly ronly-lider" style="display:none">""","""<p class="lead ronly ronly-admin" style="display:none">Vista del administrador: ves todo lo de cada búsqueda y cada candidato, pero no cargás ni borrás CV, no agendás ni evaluás. Eso lo hacen RR. HH. y el líder técnico.</p>
    <p class="lead ronly ronly-lider" style="display:none">""")
rep(".ronly{display:none}body[data-role=lider] .ronly-lider{display:block}",".ronly{display:none}body[data-role=lider] .ronly-lider,body[data-role=admin] .ronly-admin{display:block!important}")
rep(""" rrhh:'#orgbtn,""",""" admin:'#mailbtn,#histbtn,#savehist,#jobbtn button,#jobgo,#pubbtn,[data-agendar],[data-vb],[data-devol],[data-poolsave],[data-del],[data-pdf],#sample,#clear,#padd,#endsearch,[data-hopen],#drop,#dbadd,.clipm summary,.clipi,[data-tdel],[data-twedit],[data-twok],[data-etsave],[data-gresp],#agenda button',
 rrhh:'#orgbtn,""")
rep("""const DENY_CHANGE={lider:""","""const DENY_CHANGE={admin:'#files,#poolfiles,[data-estado],#jobfile,[data-tpdf],[data-tvid],[data-tnote]',lider:""")
rep("""function roleNo(){say(ROLE()==="lider"?""","""function roleNo(){say(ROLE()==="admin"?"Como administrador ves todo, pero no hacés cambios en los candidatos. Eso lo hacen RR. HH. y el líder técnico.":ROLE()==="lider"?""")
rep("""window.addEventListener(ev,e=>{if(user&&ROLE()==="lider"){""","""window.addEventListener(ev,e=>{if(user&&ROLE()!=="rrhh"){""")
rep("""const can=ROLE()!=="rrhh";""","""const can=ROLE()==="lider";""")
rep("""if(ROLE()==="lider")liderPaint(rs,order);autosave();""","""if(ROLE()==="lider")liderPaint(rs,order);if(ROLE()==="admin")document.querySelectorAll("[data-estado]").forEach(x=>x.disabled=true);autosave();""")
rep(""" if(user.role!=="admin"){setTimeout(""",""" if(user.role==="admin")setTimeout(()=>{if($("cbub").hidden&&$("tour").hidden)say(`Hola ${ROLES.admin.who}. Entraste como administrador: ves todo, pero los cambios en los candidatos los hacen RR. HH. y el líder técnico.`,"happy")},1500);
 if(user.role!=="admin"){setTimeout(""")
rep(""" if(user.role==="lider"){}""",""" if(user.role!=="rrhh"){}""")
rep(""" else if(!ls.get("tm-tour"))setTimeout(()=>showTour(0),700);""",""" else if(!ls.get("tm-tour")&&user.role!=="admin")setTimeout(()=>showTour(0),700);""")
rep("""`Adjuntá la prueba técnica que hizo ${esc(c.name)}.`""","""(ROLE()==="lider"?`Adjuntá la prueba técnica que hizo ${esc(c.name)}.`:`Todavía no hay prueba técnica de ${esc(c.name)}. La adjunta el líder técnico.`)""")
open(p,"w",encoding="utf-8").write(s);print("ok")
