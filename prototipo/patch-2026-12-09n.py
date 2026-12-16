# 9/12 (n): sin la pilita de base de datos en las tarjetas; solo se sugiere/destaca a quien llega a 7
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'.dbask{display:grid;','#clist .dbb,#clist .dbok,.dbask{display:none!important}\n.dbask{display:grid;')
    s=rep(s,'_pos[i]===0&&cands.length>1','_pos[i]===0&&cands.length>1&&_rs[i].total>=70',2)
    s=rep(s,'$("compare").innerHTML=`<h2>${esc(top.name)} encaja mejor con esta búsqueda</h2>',
            '$("compare").innerHTML=`<h2>${top.total>=70?`${esc(top.name)} encaja mejor con esta búsqueda`:"Todavía nadie llega a 7 con esta búsqueda"}</h2>')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)
