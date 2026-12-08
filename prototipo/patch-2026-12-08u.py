# Matias 2026-12-08: "quiero entrar yo solo, sin ser administrador". Con cualquier mail que no sea de prueba se entra con
# acceso completo (como antes de los roles). La evaluación técnica sigue siendo solo del líder técnico.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
rep('admin:{name:"Administrador",who:"Matias"}};','admin:{name:"Administrador",who:"Matias"},full:{name:"Acceso completo",who:""}};')
rep('const roleOf=em=>em===DEMO.rrhh?"rrhh":em===DEMO.lider?"lider":"admin";','const roleOf=em=>em===DEMO.rrhh?"rrhh":em===DEMO.lider?"lider":em===DEMO.admin?"admin":"full";')
rep("""rrhh:'#orgbtn,""","""full:'[data-etsave]',
 rrhh:'#orgbtn,""")
rep('const adm=r==="admin";','const adm=r==="admin"||r==="full";')
rep("body:not([data-role=admin]) .ronly-noadm{display:block}","body:is([data-role=rrhh],[data-role=lider]) .ronly-noadm{display:block}")
rep("body:not([data-role=admin]) :is(#wcard,#critcard)","body:is([data-role=rrhh],[data-role=lider]) :is(#wcard,#critcard)")
rep('window.addEventListener(ev,e=>{if(user&&ROLE()!=="rrhh"){','window.addEventListener(ev,e=>{if(user&&(ROLE()==="lider"||ROLE()==="admin")){')
rep(' if(user.role!=="admin"){setTimeout(',' if(user.role==="lider"||user.role==="rrhh"){setTimeout(')
rep(' if(user.role!=="rrhh"){}',' if(user.role==="lider"||user.role==="admin"){}')
rep("""Usuarios de prueba, uno por rol. Elegí uno, escribí cualquier contraseña y aceptá los términos.</p>""","""Usuarios de prueba, uno por rol. Elegí uno, escribí cualquier contraseña y aceptá los términos. Con tu propio mail entrás con acceso completo.</p>""")
open(p,"w",encoding="utf-8").write(s);print("ok")
