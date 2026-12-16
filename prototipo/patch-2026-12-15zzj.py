import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
css='''@keyframes dzshine{0%{background-position:0 0}100%{background-position:200% 0}}@keyframes dzpulse{0%{box-shadow:0 0 0 0 rgba(15,76,69,.28)}70%{box-shadow:0 0 0 14px rgba(15,76,69,0)}100%{box-shadow:0 0 0 0 rgba(15,76,69,0)}}@keyframes dzup{0%,100%{transform:translateY(2px)}50%{transform:translateY(-3px)}}
#drop.drop{border:2px dashed rgba(15,76,69,.38)!important;border-radius:22px!important;background:linear-gradient(110deg,var(--card) 30%,#EAF5F1 50%,var(--card) 70%) 0 0/200% 100%!important;animation:dzshine 7s linear infinite;transition:border-color .25s,box-shadow .25s,transform .25s}
#drop.drop:hover,#drop.drop.on{border-style:solid!important;border-color:#0F4C45!important;box-shadow:0 10px 26px -14px rgba(15,76,69,.55);transform:translateY(-2px)}
#drop .dzi{display:grid;place-items:center;width:54px;height:54px;border-radius:50%;background:#E2F1EC;animation:dzpulse 2.6s ease-out infinite}
#drop .dzi svg{width:26px;height:26px;color:#0F4C45;animation:dzup 2.2s ease-in-out infinite}
#drop .fake{background:linear-gradient(135deg,#1F7A6E,#0F4C45)!important;color:#fff!important;border-radius:999px!important;padding:9px 20px!important;font-weight:600;font-size:14px;box-shadow:0 6px 16px -8px rgba(15,76,69,.7);transition:transform .2s,box-shadow .2s}
#drop:hover .fake{transform:translateY(-2px) scale(1.03);box-shadow:0 10px 20px -8px rgba(15,76,69,.75)}
@media(prefers-reduced-motion:reduce){#drop.drop,#drop .dzi,#drop .dzi svg{animation:none!important}}'''
i=s.rindex("</style>",0,s.index("<body")) if "<body" in s else s.index("</style>")
s=s[:i]+css+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 10:10',s)
open(p,"w",encoding="utf8").write(s)
