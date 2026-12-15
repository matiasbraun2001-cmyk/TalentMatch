import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
rep('"Jornada y tipo de contrato":["por horas o por proyecto","nocturno","efectivo","turnos rotativos","temporal o eventual","pasantía"]','"Jornada y tipo de contrato":["por horas o por proyecto","nocturno","efectivo","turnos rotativos","temporal o eventual","pasantía","horario fijo","horario flexible","fines de semana y feriados"],"Nivel de experiencia":["supervisor o coordinador","jefe o gerente","director","team leader"]')
rep('const ETQGDROP=["Habilidades técnicas","Otros datos"];','const ETQGDROP=["Habilidades técnicas","Otros datos","Disponibilidad"];')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 09:25',s)
open(p,"w",encoding="utf8").write(s)
