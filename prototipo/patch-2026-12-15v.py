# 15/12 (v): análisis visible sin tocar; Chispa fija (sin arrastrar); al entrar dice ¡Hola!
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<details class="anote"><summary>','<details class="anote" open><summary>')
    s=rep(s,'b.addEventListener("pointerdown",e=>{if(e.button>0)return;','b.addEventListener("pointerdown",e=>{return;if(e.button>0)return;')
    s=rep(s,'const saved=ls.get("tm-chispa-pos");','ls.set("tm-chispa-pos",null);const saved=null;')
    s=rep(s,'$("gate").hidden=true;$("splash").hidden=true;$("chispa").hidden=false;poolLoaded=false;','$("gate").hidden=true;$("splash").hidden=true;$("chispa").hidden=false;setTimeout(()=>{try{say("¡Hola!","happy")}catch{}},300);poolLoaded=false;')
    open(f,"w",encoding="utf-8").write(s)
