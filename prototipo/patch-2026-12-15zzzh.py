import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# sin campo Tipo: siempre es con RR. HH.
rep('<div><label for="agtipo">Tipo</label><select id="agtipo"><option value="rrhh">Con RR. HH.</option><option value="tec">Técnica</option></select></div>','<input type="hidden" id="agtipo" value="rrhh">')
# modalidad: solo Videollamada y Presencial
rep('<select id="agmod"><option>Videollamada</option><option>Presencial</option><option>Telefónica</option></select>','<select id="agmod"><option>Videollamada</option><option>Presencial</option></select>')
rep('$("agmod").value=iv?.mod||"Videollamada";$("agtipo").value=iv?.tipo||"rrhh";','$("agmod").value=["Videollamada","Presencial"].includes(iv?.mod)?iv.mod:"Videollamada";$("agtipo").value="rrhh";')
rep('c.entrevista={tipo:$("agtipo").value,','c.entrevista={tipo:"rrhh",')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:00',s)
open(p,'w').write(s)
