import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
rep('<span>Buscando <b id="pillname"></b>','<span><b id="pillname"></b>')
rep('#pool h2::before,#pool h3::before{content:"";','#pool h2::before,#pool h3::before{content:none;')if False else None
rep('aside.panel .card h3::before,#pool h2::before,#pool h3::before{content:"";','aside.panel .card h3::before{content:"";')
rep('aside.panel .card h3,#pool h2,#pool h3{display:flex;align-items:center;gap:10px}','aside.panel .card h3{display:flex;align-items:center;gap:10px}')
rep('aside.panel .card,#pool.card{border:1.5px solid rgba(47,138,99,.22);','#pool.card{border:2px dashed rgba(47,138,99,.45)!important;border-radius:22px;background:linear-gradient(110deg,var(--card) 35%,#EAF5F1 55%,var(--card) 75%) 0 0/200% 100%;animation:dzshine 9s linear infinite;transition:border-color .25s,box-shadow .25s,transform .25s}\n#pool.card:hover{border-style:solid!important;border-color:#2F8A63!important;box-shadow:0 10px 26px -14px rgba(15,76,69,.55);transform:translateY(-2px)}\naside.panel .card{border:1.5px solid rgba(47,138,99,.22);')
rep('.pill{border:1.5px solid rgba(47,138,99,.35);','.pill{padding-left:28px!important;border:1.5px solid rgba(47,138,99,.35);')
rep('@media(prefers-reduced-motion:reduce){.pill{animation:none}aside.panel .card h3::before,#pool h2::before,#pool h3::before{animation:none}}','@media(prefers-reduced-motion:reduce){.pill,#pool.card{animation:none}aside.panel .card h3::before{animation:none}}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 05:40',s)
open(p,'w').write(s)
