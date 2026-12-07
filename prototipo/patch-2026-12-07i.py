import sys
p=sys.argv[1];s=open(p).read()
for a,b in [("Link de la videollamada (opcional)","Link de la videollamada"),("Notas para la persona (opcional, le llegan en el mail)","Notas para la persona (le llegan en el mail)"),
 ('<p style="margin:6px 0 0">Es opcional. Sirve','<p style="margin:6px 0 0">Sirve'),("Etiqueta (opcional)","Etiqueta"),('placeholder="Puesto o nombre (opcional)"','placeholder="Puesto o nombre"'),("Texto del aviso (opcional)","Texto del aviso")]:
    assert s.count(a)==1,a;s=s.replace(a,b)
open(p,'w').write(s)
