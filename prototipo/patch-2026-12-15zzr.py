import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
css='''/* zzr: menu lateral refinado */
@media(min-width:901px){
#nvside{background:linear-gradient(180deg,var(--card) 55%,#F1F8F4);border-right:1.5px solid rgba(47,138,99,.22);scrollbar-width:thin;scrollbar-color:rgba(47,138,99,.4) transparent}
#nvside::-webkit-scrollbar{width:8px}#nvside::-webkit-scrollbar-thumb{background:rgba(47,138,99,.4);border-radius:99px}
#nvside .nvq{display:inline-flex;align-items:center;gap:8px;align-self:flex-start;margin:0 10px 12px;padding:6px 12px;background:#EAF5F1;border:1.5px solid rgba(47,138,99,.28);border-radius:999px;color:#1F5C4A;font-weight:600;font-size:12.5px}
#nvside .nvq:empty{display:none}
#nvside .nvq::before{content:"";width:8px;height:8px;border-radius:50%;background:#2F8A63;flex:none;animation:dzpulse 2.6s ease-out infinite}
.nvstep{position:relative;border-radius:16px;font-weight:500;transition:background .25s,transform .25s,box-shadow .25s,color .25s}
.nvstep:hover{background:#EAF5F1;transform:translateX(4px);color:#1F5C4A}
.nvstep.on{background:linear-gradient(110deg,#E3F3EA,#F1F8F4);color:#0F4C45;font-weight:700;box-shadow:inset 0 0 0 1.5px rgba(47,138,99,.35),0 8px 18px -14px rgba(15,76,69,.7)}
.nvstep.on::before{content:"";position:absolute;left:-14px;top:50%;width:5px;height:24px;transform:translateY(-50%);border-radius:0 6px 6px 0;background:linear-gradient(180deg,#2F8A63,#0F4C45)}
.nvstep.on::after{content:"";position:absolute;right:14px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:#2F8A63;animation:dzpulse 2.6s ease-out infinite}
.chbtn{border:1.5px solid rgba(47,138,99,.45)!important;background:linear-gradient(110deg,#fff 40%,#EAF5F1 60%,#fff 80%) 0 0/200% 100%!important;animation:dzshine 8s linear infinite;color:#1F5C4A!important;font-weight:700;box-shadow:0 6px 16px -12px rgba(15,76,69,.6);transition:transform .2s,box-shadow .2s,border-color .2s}
.chbtn:hover{transform:translateY(-2px);border-color:#2F8A63!important;box-shadow:0 12px 22px -12px rgba(15,76,69,.7)}
#nvside .nvfoot button{border:1.5px solid rgba(47,138,99,.35)!important;background:#F6FAF7!important;color:#1F5C4A!important;border-radius:999px!important;font-weight:600;transition:transform .2s,box-shadow .2s,background .2s,border-color .2s}
#nvside .nvfoot button:hover{background:#E3F3EA!important;border-color:#2F8A63!important;transform:translateY(-1px);box-shadow:0 8px 16px -12px rgba(15,76,69,.6)}
#nvside .who .rol,#nvside .who b{border-radius:999px}
}
@media(prefers-reduced-motion:reduce){.chbtn,#nvside .nvq::before,.nvstep.on::after{animation:none!important}.nvstep:hover{transform:none}}
'''
rep('@media(prefers-reduced-motion:reduce){.pill{animation:none}',css+'@media(prefers-reduced-motion:reduce){.pill{animation:none}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 05:05',s)
open(p,'w').write(s)
