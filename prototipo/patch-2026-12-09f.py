# Pedido de Matias (9/12): sacar las etiquetas de estado ("a validar", "declarada",
# "acreditada", "deseable") de las pantallas. El cálculo del puntaje no cambia.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep('${esc(x.label)} <small>· ${ST_N[x.st]}${x.ex===false?" · deseable":""}</small></span>`}','${esc(x.label)}</span>`}')
rep(' <b>Acreditada</b>: aparece en su experiencia o proyectos. <b>Declarada</b>: solo la menciona. <b>Parcial</b>: tiene una parte. <b>A validar</b>: se confirma en la entrevista.</p>','</p>')
rep('Perfil técnico armado con lo que pide la búsqueda y lo que dice el CV. <b>Acreditada</b>: aparece en su experiencia o proyectos. <b>Declarada</b>: solo la menciona. <b>Parcial</b>: tiene una parte. <b>Falta</b>: no aparece.</p>','Perfil técnico armado con lo que pide la búsqueda y lo que dice el CV.</p>')
rep('${esc(x.label)}${x.w<1?" (deseable)":""}</span>','${esc(x.label)}</span>')
rep('${esc(r?.nombre??"")}${r?.obligatorio===false?" (deseable)":""}</span>','${esc(r?.nombre??"")}</span>')
rep('<p class="muted">Lo que aparece en líneas con “deseable” o “se valora” cuenta la mitad. Términos detectados:</p>','<p class="muted">Requisitos detectados:</p>')
open(p,"w",encoding="utf-8").write(s);print("ok",p)
