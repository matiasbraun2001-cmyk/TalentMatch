import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('input[type=checkbox],input[type=radio],input[type=range],progress{accent-color:#1F9D63!important}','''input[type=checkbox],input[type=radio],input[type=range],progress{accent-color:#1F9D63!important}
.cvcard .cvh button[data-cvver]{background:linear-gradient(135deg,#1F7A6E,#0F4C45)!important;color:#fff!important;border-color:transparent!important;font-weight:700;box-shadow:0 6px 14px -8px rgba(15,76,69,.7)}
.cvcard .cvh button[data-cvdl]{border:1.5px solid rgba(47,138,99,.4);color:#1F5C4A;background:#F6FAF7}
.nvstep.on::after{display:none!important}
#nvside .nvfoot .row{display:grid!important;grid-template-columns:1fr 1fr;gap:8px}
#nvside .nvfoot .row>button{min-width:0;white-space:nowrap;padding:8px 10px;font-size:14px;overflow:hidden;text-overflow:ellipsis;flex:none}
#nvside .nvfoot .row>button:last-child:nth-child(odd),#nvside #cfgbtn{grid-column:1/-1}''')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 07:10',s)
open(p,'w').write(s)
