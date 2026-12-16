# 16/12 (j): se pueden ver las vistas previas (calendario y devolución) las veces que se quiera
import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep('<td data-l="Estado"><select data-estado="${i}" aria-label="Estado de ${esc(rs[i].name)}">${estOpts(cands[i])}</select></td>',
    '<td data-l="Estado"><select data-estado="${i}" aria-label="Estado de ${esc(rs[i].name)}">${estOpts(cands[i])}</select>${dpLinks(i)}</td>')
rep('<button type="button" data-devol="${sel}">Escribir devolución</button></div></div>`}',
    '<button type="button" data-devol="${sel}">Escribir devolución</button>${iv?`<button type="button" class="ghost" data-calprev="${sel}">Ver en Google Calendar</button>`:""}</div></div>`}')
rep('\nfunction demoPrev(kind,i,tone){','''
function dpLinks(i){const c=cands[i];if(!c)return"";const a=[];if(c.entrevista?.fecha)a.push(`<button type="button" class="linkbtn dplink" data-calprev="${i}">Ver en Google Calendar</button>`);if(c.estado==="Sigue"||c.estado==="No sigue")a.push(`<button type="button" class="linkbtn dplink" data-dvprev="${i}">Ver devolución</button>`);return a.length?`<div class="dplinks">${a.join("")}</div>`:""}
document.addEventListener("click",e=>{const a=e.target.closest?.("[data-calprev]");if(a){demoPrev("cal",+a.dataset.calprev);return}const d=e.target.closest?.("[data-dvprev]");if(d){const i=+d.dataset.dvprev;demoPrev("dev",i,cands[i]?.estado==="No sigue"?"no":"sigue")}});
function demoPrev(kind,i,tone){''')
i=s.rindex('</style>',0,s.index('<script'));s=s[:i]+'.dplinks{display:grid;gap:2px;margin-top:4px;justify-items:start}.dplink{font-size:12.5px;min-height:0;padding:2px 0}\n'+s[i:]
open(p,'w').write(s)
