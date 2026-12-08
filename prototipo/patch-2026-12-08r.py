# Matias 2026-12-08: el Estado solo dice "Por realizar" o "Entrevista hecha".
# Estados viejos se leen así: Por revisar/Entrevista -> Por realizar; Finalista/Seleccionado/No sigue -> Entrevista hecha.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
rep('const ESTADOS=["Por revisar","Entrevista","Finalista","Seleccionado","No sigue"];',
 'const ESTADOS=["Por realizar","Entrevista hecha"];\nconst estOf=c=>["Entrevista hecha","Finalista","Seleccionado","No sigue"].includes(c?.estado)?"Entrevista hecha":"Por realizar";')
rep('(c?.estado||"Por revisar")===e','estOf(c)===e')
rep('ESTADOS.indexOf(cands[i].estado||"Por revisar")','ESTADOS.indexOf(estOf(cands[i]))')
rep('(cands[i].estado||"Por revisar")===e','estOf(cands[i])===e')
rep('c.estado||"Por revisar"}.','estOf(c)}.')
rep(""" if(t.value==="No sigue")say(`Anotado. ¿Le escribimos una devolución amable a ${cands[i].name}?`,"help",[["Escribir devolución",()=>{$("cbub").hidden=true;openFb(i,"no")}]]);
 if(t.value==="Entrevista"&&!cands[i].entrevista)openAg(i);
 if(t.value==="Seleccionado"&&cands[i].vb?.estado!=="aprobado")say(`Falta el visto bueno del líder para ${cands[i].name}. La decisión es de RR. HH. junto con el líder.`,"help",[["Pedirlo",()=>{$("cbub").hidden=true;openVb(i)}]])}});""",""" }});""")
rep("""¿La/lo marcamos como Seleccionado?`,"happy",[["Marcar",()=>{$("cbub").hidden=true;c.estado="Seleccionado";render()}]])}""","""`,"happy")}""")
rep('if(!c.estado||c.estado==="Por revisar")c.estado="Entrevista";','',2)
rep('if(c.estado==="Entrevista")c.estado="Por revisar"','')
open(p,"w",encoding="utf-8").write(s);print("ok")
