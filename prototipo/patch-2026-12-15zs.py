import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
# nuevos grupos
rep('{"name": "Nivel de experiencia", "tags": ["Sin experiencia o primer empleo"',
 '{"name": "Formación", "tags": ["Secundario completo", "Terciario", "Universitario en curso", "Universitario completo", "Posgrado o maestría"]}, {"name": "Habilidades técnicas", "tags": ["JavaScript", "TypeScript", "React", "Node.js", "SQL", "Git", "Python", "Java", "Docker", "Cloud (AWS o Azure)"]}, {"name": "Otros datos", "tags": ["Licencia de conducir", "Vehículo propio", "Portfolio o GitHub"]}, {"name": "Nivel de experiencia", "tags": ["Sin experiencia o primer empleo"')
rep('"certificacion internacional":/toefl',
 '"disponibilidad inmediata":/disponibilidad inmediata|inmediata disponibilidad|disponible de inmediato/i,"contratacion urgente":/contrataci[oó]n urgente|ingreso inmediato/i,"con preaviso":/preaviso/i,"en busqueda activa":/b[uú]squeda activa|buscando activamente/i,"secundario completo":/secundario completo|bachiller|t[eé]cnico en/i,"terciario":/terciari[oa]|tecnicatura/i,"universitario en curso":/(estudiante|cursando|en curso)[^\\n]{0,40}(universi|licenciatura|ingenier)|(licenciatura|ingenier[ií]a)[^\\n]{0,30}en curso/i,"universitario completo":/licenciad[oa]|ingenier[oa] en|graduad[oa]|t[ií]tulo universitario|universidad[^\\n]{0,40}(2[0-9]{3})/i,"posgrado o maestria":/posgrado|maestr[ií]a|mba|especializaci[oó]n universitaria/i,"git":/\\bgit\\b/i,"java":/\\bjava\\b/i,"cloud":/\\bcloud\\b|\\baws\\b|azure|\\bgcp\\b|\\bnube\\b/i,"sql":/\\bsql\\b|postgres|mysql/i,"licencia de conducir":/licencia de conducir|registro de conducir|carnet de conducir/i,"vehiculo propio":/veh[ií]culo propio|auto propio|movilidad propia/i,"portfolio o github":/portfolio|github\\.com|gitlab\\.com/i,"certificacion internacional":/toefl')
# etiquetas por candidato
rep('["Ubicaci","Disponibilidad","Idiomas"].forEach(gn=>{const gg=g(gn);if(gg)(gg.tags||[]).filter(x=>etqOk(x)&&!/^Inglés|^Básico|^Intermedio|^Avanzado|^Biling/.test(x)&&etqHas(c,x)).slice(0,2)',
 '["Ubicaci","Disponibilidad","Idiomas","Formaci","Otros","Habilidades"].forEach(gn=>{const gg=g(gn);if(gg)(gg.tags||[]).filter(x=>etqOk(x)&&!/^Inglés|^Básico|^Intermedio|^Avanzado|^Biling/.test(x)&&etqHas(c,x)).slice(0,gn==="Habilidades"?3:2)')
rep('const o=["Modalidad","Nivel de experiencia","Idiomas","Jornada y tipo de contrato","Disponibilidad"];','const o=["Modalidad","Nivel de experiencia","Idiomas","Jornada y tipo de contrato","Disponibilidad","Formación","Habilidades técnicas","Otros datos"];')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 05:35",s)
open(p,"w",encoding="utf8").write(s)
