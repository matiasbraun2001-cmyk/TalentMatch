import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
css=".scrl{display:none;position:fixed;right:104px;bottom:34px;z-index:60;gap:8px;grid-auto-flow:column}body.nvb .scrl{display:grid}.scrl button{width:46px;height:46px;border-radius:50%;border:1.5px solid var(--line);background:var(--card);color:#0F4C45;box-shadow:0 4px 14px rgba(0,0,0,.14);display:grid;place-items:center;cursor:pointer;padding:0}.scrl button:hover{border-color:#1F9D63;background:color-mix(in srgb,#1F9D63 8%,var(--card))}.scrl button[hidden]{display:none}.scrl svg{width:22px;height:22px}@media(max-width:700px){.scrl{right:84px;bottom:22px}.scrl button{width:42px;height:42px}}"
assert s.count("</style>")>=1
s=s.replace("</style>",css+"</style>",1)
html='<div class="scrl" id="scrl"><button type="button" id="scrup" aria-label="Subir" title="Subir" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 15l6-6 6 6"/></svg></button><button type="button" id="scrdn" aria-label="Bajar" title="Bajar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg></button></div>'
js='''<script>(function(){const up=document.getElementById("scrup"),dn=document.getElementById("scrdn");if(!up||!dn)return;
const se=()=>document.scrollingElement||document.documentElement;
const upd=()=>{const e=se(),y=e.scrollTop,max=e.scrollHeight-e.clientHeight;up.hidden=y<160;dn.hidden=max-y<160};
up.onclick=()=>window.scrollBy({top:-Math.round(window.innerHeight*.8),behavior:"smooth"});
dn.onclick=()=>window.scrollBy({top:Math.round(window.innerHeight*.8),behavior:"smooth"});
addEventListener("scroll",upd,{passive:true});addEventListener("resize",upd);setInterval(upd,800);upd()})()</script>'''
assert s.count("</body>")==1
s=s.replace("</body>",html+js+"</body>")
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 06:05",s)
open(p,"w",encoding="utf8").write(s)
