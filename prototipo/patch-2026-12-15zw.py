import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
i=s.index("    say(sim?`${na} y ${nb}");j=s.index("HINTT=setTimeout(fire,3500)")
old=s[i:j]
a=old.index('["Ayudame",()=>')+len('["Ayudame",()=>')
b=old.index('}],["Ahora no"')+1
body=old[a:b]   # {...}
new=('  const guide=()=>'+body+';const hide=()=>{$("cbub").hidden=true};\n'
 '  if(!ls.get("tm-cmpvisto"))say("Es la primera vez que comparás candidatos. ¿Lo hago yo o te muestro cómo se hace?","help",[["Hacelo vos",go],["Mostrame cómo",guide],["Ahora no",hide]]);\n'
 '  else say(sim?`${na} y ${nb} están muy parecidos. ¿Querés compararlos?`:`Ya hay candidatos que encajan, como ${na} y ${nb}. ¿Querés compararlos?`,"help",[["Sí, comparar",go],["Ayudame",guide],["Ahora no",hide]])};')
s=s[:i]+new+s[j:]
a='if(list.length<2||list.length>3){info("Elegí entre dos y tres candidatos.");return}\n const fis='
assert s.count(a)==1
s=s.replace(a,'if(list.length<2||list.length>3){info("Elegí entre dos y tres candidatos.");return}\n ls.set("tm-cmpvisto",1);const fis=')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 06:40",s)
open(p,"w",encoding="utf8").write(s)
