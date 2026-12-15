import sys,re
f=sys.argv[1];s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
OK='say("¡Listo, entrevista agendada! ¿Querés ver las entrevistas agendadas?","happy",[["Ver entrevistas agendadas",()=>{$("cbub").hidden=true;setTimeout(()=>nOpen(true),0)}],["Ahora no",()=>$("cbub").hidden=true]])'
# camino con Google Calendar (éxito)
i=s.index('say(`¡Listo! Creé el evento en tu Google Calendar e invité a ');j=s.index(';return}',i)
s=s[:i]+OK+s[j:]
# camino sin Google
i=s.index('say(`¡Agendado! ${c.name}, ${fmtIv(c.entrevista)}. ¿Lo sumamos a tu calendario?`');j=s.index('])};',i)+2
s=s[:i]+OK+s[j:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 01:55',s)
open(f,"w",encoding="utf-8").write(s)
