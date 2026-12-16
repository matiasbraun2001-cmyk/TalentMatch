# 15/12 (c): se saca la tarjeta "Agenda de entrevistas" (pedido de Matias). El estado de la invitación pasa a la columna Entrevista del tablero.
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'if(!its.length){el.hidden=true;return}el.hidden=false;if(!window.__tmRspChecked&&its.some(x=>x.c.entrevista.gcal?.id)){window.__tmRspChecked=true;setTimeout(gcalCheckAll,1500)}',
      'el.hidden=true;el.innerHTML="";if(!its.length)return;if(!window.__tmRspChecked&&its.some(x=>x.c.entrevista.gcal?.id)){window.__tmRspChecked=true;setTimeout(gcalCheckAll,1500)}return;')
    s=rep(s,'<button type="button" class="linkbtn" data-agendar="${i}">${cands[i].entrevista?esc(fmtIv(cands[i].entrevista)):"Agendar"}</button>','<button type="button" class="linkbtn" data-agendar="${i}">${cands[i].entrevista?esc(fmtIv(cands[i].entrevista)):"Agendar"}</button>${cands[i].entrevista?invChip(cands[i]):""}')
    open(f,"w",encoding="utf-8").write(s)
