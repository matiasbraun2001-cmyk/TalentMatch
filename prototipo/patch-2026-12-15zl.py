import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
css='.board input[type=checkbox],.crow input[type=checkbox]{appearance:none;-webkit-appearance:none;width:20px;height:20px;margin:0;border:1.5px solid #b9b2a3;border-radius:6px;background:var(--card);display:inline-grid;place-content:center;cursor:pointer;vertical-align:middle;transition:background .12s,border-color .12s}.board input[type=checkbox]:hover{border-color:#1F9D63}.board input[type=checkbox]:checked,.crow input[type=checkbox]:checked{background:#1F9D63;border-color:#1F9D63}.board input[type=checkbox]:checked::after,.crow input[type=checkbox]:checked::after{content:"";width:5px;height:10px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}.board input[type=checkbox]:focus-visible{outline:2px solid #1F9D63;outline-offset:2px}'
assert "</style>" in s
s=s.replace("</style>",css+"</style>",1)
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 03:45",s)
open(p,"w",encoding="utf8").write(s)
