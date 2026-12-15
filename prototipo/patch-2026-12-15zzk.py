import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('''data-vlist="1">ver la lista</button></span></li>`:"")''','''data-vlist="1" aria-expanded="${window.__tmVL?"true":"false"}">${window.__tmVL?"cerrar la lista":"ver la lista"}</button></span></li>`:"")
 +(cands.length&&window.__tmVL?_ord.map((i,k)=>`<li class="vlrow"><span class="cpos">${k+1}</span><span class="nm">${esc(BLIND?alias(i):cands[i].name)}</span>${encB(_fi[i])}</li>`).join(""):"")''')
rep('''if(vl){$("compare").scrollIntoView({behavior:"smooth",block:"start"});return}''','''if(vl){window.__tmVL=!window.__tmVL;renderList();return}''')
rep('#clist:empty{display:none}','#clist:empty{display:none}#clist li.vlrow{padding:7px 2px;font-size:14px}#clist li.vlrow .nm{flex:1}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 03:40',s)
open(p,'w').write(s)
