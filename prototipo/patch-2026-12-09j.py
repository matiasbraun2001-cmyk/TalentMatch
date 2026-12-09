# 9/12 (j): menú de pasos: al tocar un paso baja a esa parte y el color lo sigue; al bajar con la rueda/dedo el color acompaña
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    a=s.index(' const map=[["drop","cv"],["compare","comp"],["agenda","ent"]];const io=')
    b=s.index('for(const [id] of map){const el=$(id);if(el)io.observe(el)}\n',a)+len('for(const [id] of map){const el=$(id);if(el)io.observe(el)}\n')
    s=s[:a]+r''' const entEl=()=>!$("agenda").hidden?$("agenda"):($("compare").querySelector(":scope>h3")||$("compare"));
 const mark=k=>side.querySelectorAll(".nvstep").forEach(b=>{const was=b.classList.contains("on"),now=b.dataset.nvs===k;b.classList.toggle("on",now);const nv=b.parentElement;if(now&&!was&&nv&&nv.scrollWidth>nv.clientWidth+2)nv.scrollTo({left:b.offsetLeft-nv.clientWidth/2+b.offsetWidth/2,behavior:"smooth"})});let lock=0;
 const spy=()=>{if(Date.now()<lock)return;const vis=el=>el&&el.offsetParent!==null&&!el.hidden;const secs=[["cv",$("drop")],["comp",$("compare")],["ent",entEl()]].filter(x=>vis(x[1]));if(!secs.length)return;
  const lim=innerHeight*0.4;let k=secs[0][0];for(const [n,el] of secs)if(el.getBoundingClientRect().top<=lim)k=n;
  if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)k=secs[secs.length-1][0];mark(k)};
 addEventListener("scroll",()=>requestAnimationFrame(spy),{passive:true});addEventListener("resize",spy);setTimeout(spy,0);
 act.ent=()=>go(entEl());
 side.querySelectorAll("[data-nvs]").forEach(b=>b.addEventListener("click",()=>{mark(b.dataset.nvs);lock=Date.now()+1200;if(b.dataset.nvs==="busq"||b.dataset.nvs==="fin")setTimeout(()=>{lock=0},1200);else setTimeout(()=>{lock=0},1300)}));
'''+s[b:]
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)
# (j2) sumar desde la base no borra los CV de ejemplo
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    a='if(busy()>=MAX)return warn(`NUVORA compara hasta ${MAX} candidatos a la vez.`);dropExamples();\n  pipeline(x.name,"base de datos'
    s=rep(s,a,a.replace("dropExamples();",""))
    open(f,"w",encoding="utf-8").write(s)
