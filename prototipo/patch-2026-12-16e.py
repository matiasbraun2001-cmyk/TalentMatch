# 16/12 (e): se sacan los colores de empresa de ejemplo (Banco azul y Banco rojo) y el botón Empresa; queda solo la marca NUVORA
import sys,re
p=sys.argv[1];s=open(p).read()
a=s.index(' {id:"azul",name:"Banco azul (ejemplo)"');b=s.index('font:"Georgia",logo:""}];',a)
s=s[:a].rstrip(',\n')+'];'+s[b+len('font:"Georgia",logo:""}];'):]
# s[:a] ended with the NUVORA entry line + "," ; fix closing
i=s.rindex('</style>',0,s.index('<script'))
s=s[:i]+'/* 16/12 (e): solo la marca NUVORA */\n#orgbtn{display:none!important}\n'+s[i:]
open(p,'w').write(s)
