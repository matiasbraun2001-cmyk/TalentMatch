# 15/12 (w): al entrar Chispa dice solo "¡Hola!" (sin "Cargué…", "Listo", etc.) hasta que la persona toque algo.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'function say(text,mood="happy",acts=[]){','window.__hola=false;document.addEventListener("pointerdown",()=>{window.__hola=false},true);\nfunction say(text,mood="happy",acts=[]){if(window.__hola&&text!=="¡Hola!")return;')
    s=rep(s,'setTimeout(()=>{try{say("¡Hola!","happy")}catch{}},300);','window.__hola=true;setTimeout(()=>{try{say("¡Hola!","happy")}catch{}},300);')
    open(f,"w",encoding="utf-8").write(s)
