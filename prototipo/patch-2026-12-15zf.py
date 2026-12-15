import sys,re
f=sys.argv[1];s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# salir del informe antes de ir a otro paso del menú
rep('const act={busq:()=>$("opensearch").click(),cv:()=>go($("drop")),comp:()=>go($("compare")),ent:()=>go($("agenda").hidden?$("compare"):$("agenda")),',
    'const leave=()=>{if(document.body.classList.contains("solo")){focus=false;render();return true}return false};const later=fn=>()=>{if(leave())setTimeout(fn,80);else fn()};const act={busq:later(()=>$("opensearch").click()),cv:later(()=>go($("drop"))),comp:later(()=>go($("compare"))),ent:later(()=>go($("agenda").hidden?$("compare"):$("agenda"))),')
rep('act.ent=()=>go(entEl());','act.ent=later(()=>go(entEl()));')
rep('fin:()=>$("endsearch").click()};','fin:later(()=>$("endsearch").click())};')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 02:15',s)
open(f,"w",encoding="utf-8").write(s)
