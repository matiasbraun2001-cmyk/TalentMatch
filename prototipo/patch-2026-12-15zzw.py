import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
i=s.index('id="nvbell"');j=s.index('</svg>',i)+6
s=s[:j]+'<span class="nvrays" aria-hidden="true"><i style="--a:-80deg"></i><i style="--a:-50deg"></i><i style="--a:-20deg"></i><i style="--a:20deg"></i><i style="--a:50deg"></i><i style="--a:80deg"></i></span>'+s[j:]
rep('#nvpanel .nvdel{color:#B3261E!important;font-weight:700}','''#nvbell{overflow:visible}
.nvrays{position:absolute;inset:0;pointer-events:none}
.nvrays i{position:absolute;left:50%;top:50%;width:3px;height:9px;margin:-4.5px 0 0 -1.5px;border-radius:3px;background:linear-gradient(180deg,#F2C84B,#D9A526);opacity:0;transform:rotate(var(--a)) translateY(-26px)}
@keyframes nvray{0%{opacity:0;transform:rotate(var(--a)) translateY(-22px) scaleY(.3)}25%{opacity:1}100%{opacity:0;transform:rotate(var(--a)) translateY(-40px) scaleY(1)}}
@keyframes nvripple{0%{box-shadow:0 0 0 0 rgba(217,165,38,.55)}100%{box-shadow:0 0 0 18px rgba(217,165,38,0)}}
@keyframes nvshake{0%,100%{transform:rotate(0)}12%{transform:rotate(22deg)}28%{transform:rotate(-20deg)}44%{transform:rotate(15deg)}60%{transform:rotate(-10deg)}76%{transform:rotate(5deg)}}
#nvbell.ring svg{animation:nvshake 1.2s ease-in-out 3!important;transform-origin:50% 8px}
#nvbell.ring{animation:nvripple 1.2s ease-out 3!important}
#nvbell.ring .nvrays i{animation:nvray 1.2s ease-out 3}
#nvpanel .nvdel{color:#B3261E!important;font-weight:700}''')
rep('@media(prefers-reduced-motion:reduce){#nvbell.nuevas{animation:none}}','@media(prefers-reduced-motion:reduce){#nvbell.nuevas,#nvbell.ring,#nvbell.ring svg,#nvbell.ring .nvrays i{animation:none!important}}')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 06:10',s)
open(p,'w').write(s)
