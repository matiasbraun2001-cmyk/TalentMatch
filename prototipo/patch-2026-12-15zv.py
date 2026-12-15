import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
i=s.index('["Ayudame",()=>say(')
j=s.index('["Ahora no"',i)
new='["Ayudame",()=>{CMPSEL.length=0;CMPSEL.push(ca,cb);render();setTimeout(()=>{const g=$("cmpgo");if(g){g.scrollIntoView({behavior:"smooth",block:"center"});g.classList.add("hlp");document.querySelectorAll("[data-cmp]:checked").forEach(x=>x.classList.add("hlp"));setTimeout(()=>document.querySelectorAll(".hlp").forEach(x=>x.classList.remove("hlp")),7000)}say(`Listo, ya tildé a ${na} y ${nb}. Ahora tocá el botón verde Comparar y te los muestro lado a lado. ¿Querés que lo abra yo?`,"help",[["Abrir la comparación",()=>cmpOpen()],["Elegir otros",()=>say("Destildá y tildá otros casilleros (entre 2 y 3) y después tocá Comparar.","help",[["Entendido",()=>{$("cbub").hidden=true}]])],["Entendido",()=>{$("cbub").hidden=true}]])},350)}],'
s=s[:i]+new+s[j:]
s=s.replace("</style>",".hlp{animation:hlp 1.1s ease-in-out 6;outline:3px solid #1F9D63;outline-offset:3px}@keyframes hlp{50%{outline-color:transparent;box-shadow:0 0 0 8px rgba(31,157,99,.25)}}</style>",1)
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 06:20",s)
open(p,"w",encoding="utf8").write(s)
