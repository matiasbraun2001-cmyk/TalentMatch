import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep('const hide=()=>{$("cbub").hidden=true};','const hide=()=>{$("cbub").hidden=true};const go2=()=>{say(`Dale, lo hago yo: tildé a ${na} y ${nb} y te abro la comparación.`,"happy");setTimeout(go,900)};const help2=()=>say("¿Lo hago yo o te muestro cómo se hace?","help",[["Hacelo vos",go2],["Mostrame cómo",guide],["Ahora no",hide]]);')
rep('[["Hacelo vos",go],["Mostrame cómo",guide],["Ahora no",hide]]);\n  else','[["Hacelo vos",go2],["Mostrame cómo",guide],["Ahora no",hide]]);\n  else')
rep('["Sí, comparar",go],["Ayudame",guide],["Ahora no",hide]]','["Sí, comparar",go],["Ayudame",help2],["Ahora no",hide]]')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 06:55",s)
open(p,"w",encoding="utf8").write(s)
