import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep(' if(a<0)return;const ca=cands[a]',' let sim=a>=0;if(a<0){const mm=order.filter(i=>fi[i].g==="ok"||fi[i].g==="conf");if(mm.length>=2){a=mm[0];b=mm[1]}}\n if(a<0)return;const ca=cands[a]')
rep('say(`${na} y ${nb} están muy parecidos. ¿Querés compararlos?`','say(sim?`${na} y ${nb} están muy parecidos. ¿Querés compararlos?`:`Ya hay candidatos que encajan, como ${na} y ${nb}. ¿Querés compararlos?`')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 05:50",s)
open(p,"w",encoding="utf8").write(s)
