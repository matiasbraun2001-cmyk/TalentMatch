import sys
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a))
    s=s.replace(a,b)
a='''Deshacer ajuste</button>`:""}`:""}</small></td>${cols.map('''
b='''Deshacer ajuste</button>`:""}`:""}</small><span class="racts"><button type="button" class="ghost" data-sel="${i}" data-go="1">Ver informe</button><button type="button" class="ghost" data-cvver="${i}">Ver CV</button><button type="button" class="ghost" data-cdel="${i}" aria-label="Borrar ${esc(rs[i].name)}">Borrar</button></span></td>${cols.map('''
rep(a,b)
s=s.replace("</style>",".racts{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.racts button{padding:4px 10px;font-size:13px}</style>",1)
import re
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 03:20",s)
open(p,"w",encoding="utf8").write(s)
