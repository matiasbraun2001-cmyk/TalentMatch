import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep("renderMetrics(rs);renderSug();if(ROLE()===\"lider\")","renderMetrics(rs);renderSug();cmpHint(fi,order);if(ROLE()===\"lider\")")
rep("function markTies(fis,order,cmp,nameOf){",'''const HINTED=new Set();let HINTT=0;
function cmpHint(fi,order){clearTimeout(HINTT);if(!(ROLE()==="rrhh"||ROLE()==="full")||!user)return;
 let a=-1,b=-1;for(let k=1;k<order.length;k++){const x=order[k-1],y=order[k];if((fi[y].g==="ok"||fi[y].g==="conf")&&fi[y].g===fi[x].g&&(fi[y].emp||fi[y].nxOk===fi[x].nxOk)){a=x;b=y;break}}
 if(a<0)return;const ca=cands[a],cb=cands[b],na=BLIND?alias(a):ca.name,nb=BLIND?alias(b):cb.name;const key=srcKey()+"|"+ca.name+"|"+cb.name;if(HINTED.has(key))return;
 const fire=()=>{if(window.__hola){HINTT=setTimeout(fire,2000);return}if(HINTED.has(key)||document.body.classList.contains("solo")||!cands.includes(ca)||!cands.includes(cb))return;HINTED.add(key);
  const go=()=>{CMPSEL.length=0;CMPSEL.push(ca,cb);render();cmpOpen()};
    say(`${na} y ${nb} están muy parecidos. ¿Querés compararlos?`,"help",[["Sí, comparar",go],["Ayudame",()=>say("Comparar pone a dos o tres candidatos lado a lado, requisito por requisito, con la frase del CV que lo justifica. Yo te elijo a estos dos y los abro, o los tildás vos.","help",[["Elegirlos y comparar",go],["Entendido",()=>{$("cbub").hidden=true}]])],["Ahora no",()=>{$("cbub").hidden=true}]])};HINTT=setTimeout(fire,3500)}
function markTies(fis,order,cmp,nameOf){''')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 04:15",s)
open(p,"w",encoding="utf8").write(s)
