import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# "No encajan" va justo debajo de "Los N que mas encajan", uno abajo del otro
rep('const d=document.getElementById("top5d");if(d)d.addEventListener("toggle",()=>{window.__tmT5=d.open})}}','const d=document.getElementById("top5d");if(d)d.addEventListener("toggle",()=>{window.__tmT5=d.open});nvPlaceNo()}}')
rep('{let g=$("clistno");if(!g){g=document.createElement("details");g.id="clistno";$("compare").after(g);','{let g=$("clistno");if(!g){g=document.createElement("details");g.id="clistno";$("compare").after(g);setTimeout(nvPlaceNo,0);')
rep('let CHS=false;','function nvPlaceNo(){const t=document.getElementById("top5d"),g=document.getElementById("clistno");if(t&&g&&t.nextElementSibling!==g){t.after(g);g.style.margin="10px 0 14px"}}\nlet CHS=false;')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 08:25',s)
open(p,'w').write(s)
