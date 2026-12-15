import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
css='''/* zzp: mismo estilo animado que "Subí los CV" en panel de búsqueda, barra superior, base de datos y desplegables */
@keyframes zsoft{0%,100%{box-shadow:0 0 0 0 rgba(47,138,99,0)}50%{box-shadow:0 0 0 5px rgba(47,138,99,.10)}}
.pill{border:1.5px solid rgba(47,138,99,.35);background:linear-gradient(110deg,var(--card) 35%,#EAF5F1 55%,var(--card) 75%) 0 0/200% 100%;animation:dzshine 9s linear infinite;transition:border-color .25s,box-shadow .25s}
.pill:hover{border-color:#2F8A63;box-shadow:0 8px 22px -14px rgba(15,76,69,.55)}
.pill #opensearch{background:linear-gradient(135deg,#1F7A6E,#0F4C45)!important;color:#fff!important;border-radius:999px;font-weight:700;box-shadow:0 6px 14px -8px rgba(15,76,69,.7);transition:transform .2s,box-shadow .2s}
.pill #opensearch:hover{transform:translateY(-1px) scale(1.03);box-shadow:0 10px 18px -8px rgba(15,76,69,.8)}
#blindbtn{border:1.5px solid rgba(47,138,99,.4)!important;background:#F4FAF7!important;color:#1F5C4A!important;border-radius:999px!important;font-weight:700;transition:transform .2s,box-shadow .2s}
#blindbtn:hover{transform:translateY(-1px);box-shadow:0 8px 18px -12px rgba(15,76,69,.6)}
#blindbtn[aria-pressed=true]{background:linear-gradient(135deg,#1F7A6E,#0F4C45)!important;color:#fff!important}
aside.panel .card,#pool.card{border:1.5px solid rgba(47,138,99,.22);border-radius:22px;background:linear-gradient(160deg,var(--card) 60%,#F1F8F4)}
aside.panel .card h3,#pool h2,#pool h3{display:flex;align-items:center;gap:10px}
aside.panel .card h3::before,#pool h2::before,#pool h3::before{content:"";width:10px;height:10px;border-radius:50%;background:#2F8A63;box-shadow:0 0 0 4px rgba(47,138,99,.18);animation:dzpulse 2.6s ease-out infinite;flex:none}
aside.panel input[type=text],aside.panel input[type=url],aside.panel input[type=date],aside.panel textarea,aside.panel select,#pool input,#pool select{border:1.5px solid rgba(47,138,99,.3)!important;border-radius:16px!important;background:#F6FAF7!important;transition:border-color .25s,box-shadow .25s,background .25s}
aside.panel input:focus,aside.panel textarea:focus,aside.panel select:focus,#pool input:focus{outline:0;border-color:#2F8A63!important;background:#fff!important;box-shadow:0 0 0 4px rgba(47,138,99,.15)}
aside.panel label{color:#1F5C4A;font-weight:700}
aside.panel .rqg{border:1.5px solid rgba(47,138,99,.2);border-radius:18px;padding:8px 12px;background:#FBFDFB;margin-top:10px}
aside.panel .rqg h4{color:#1F5C4A}
aside.panel .rq{border-radius:14px;transition:background .2s}aside.panel .rq:hover{background:#EAF5F1}
aside.panel .rqnote{background:#EAF5F1!important;border:1.5px solid rgba(47,138,99,.3);border-radius:16px;color:#1F5C4A}
aside.panel .rqtg{border-radius:999px;font-weight:700;transition:transform .2s,box-shadow .2s}aside.panel .rqtg:hover{transform:translateY(-1px)}
aside.panel .rqtg.on{background:#E3F3EA;border-color:#2F8A63;color:#1F5C4A}
aside.panel #rqok,aside.panel #jobgo{background:linear-gradient(135deg,#1F7A6E,#0F4C45)!important;color:#fff!important;border-radius:999px!important;box-shadow:0 6px 16px -8px rgba(15,76,69,.7)}
aside.panel .xbtn,#closesearch{border-radius:999px;border:1.5px solid rgba(47,138,99,.4);background:#F4FAF7;color:#1F5C4A;font-weight:700}
select{font-family:Sora,"Atkinson Hyperlegible",sans-serif;font-weight:600;font-size:14px;color:#1F5C4A;border:1.5px solid rgba(47,138,99,.45);border-radius:999px;background-color:#F4FAF7;-webkit-appearance:none;appearance:none;padding:8px 36px 8px 16px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%231F5C4A' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 14px center;background-size:11px;cursor:pointer;transition:border-color .2s,box-shadow .2s}
select:hover{border-color:#2F8A63;box-shadow:0 6px 16px -10px rgba(15,76,69,.6)}select:focus{outline:0;border-color:#2F8A63;box-shadow:0 0 0 4px rgba(47,138,99,.18)}
select option{font-family:Sora,"Atkinson Hyperlegible",sans-serif;color:#1F5C4A;background:#fff}select option:checked{background:#CFE8DA;color:#0F4C45}
.fsort{font-weight:700;color:#1F5C4A}
@media(prefers-reduced-motion:reduce){.pill{animation:none}aside.panel .card h3::before,#pool h2::before,#pool h3::before{animation:none}}
'''
rep('@media(prefers-reduced-motion:reduce){#drop.drop,#drop .dzi,#drop .dzi svg,#drop .dzi::before,#drop .dzi::after{animation:none!important}}',css+'@media(prefers-reduced-motion:reduce){#drop.drop,#drop .dzi,#drop .dzi svg,#drop .dzi::before,#drop .dzi::after{animation:none!important}}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 04:40',s)
open(p,'w').write(s)
