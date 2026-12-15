import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('chispaDo?.("t-spin");say(`Modo ${MODEN[MODE].toLowerCase()}.`,"happy")};','};')
rep('applyOrg({...d});if(user?.email)','applyOrg({...d});if(user?.email)') if False else None
rep('render();say(BLIND?"Modo ciego activado: los nombres quedan ocultos (Candidato A, B, C…) y también el texto del CV y el nombre del archivo. Evaluás solo por lo que saben.":"Modo ciego desactivado: vuelven los nombres.","happy")','render()') if s.count('render();say(BLIND?"Modo ciego activado')==1 and 'Modo ciego desactivado: vuelven los nombres.","happy")' in s else None
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 03:45',s)
open(p,'w').write(s)
