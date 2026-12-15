import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# Estado: Agendar entrevista, Avanza, No avanza (sin "Entrevista hecha")
rep('const ESTADOS=["Nuevo","Entrevista agendada","Entrevista hecha","Sigue","No sigue"];','const ESTADOS=["Nuevo","Entrevista agendada","Sigue","No sigue"];')
rep('const ELBL={"Nuevo":"Sin estado","Entrevista agendada":"Entrevista agendada","Entrevista hecha":"Entrevista hecha",','const ELBL={"Nuevo":"Sin estado","Entrevista agendada":"Entrevista agendada",')
rep('.map(e=>`<option value="${e}"${estOf(c)===e?" selected":""}>${ELBL[e]}</option>`)','.map(e=>`<option value="${e}"${estOf(c)===e?" selected":""}>${e==="Entrevista agendada"&&!c?.entrevista?"Agendar entrevista":ELBL[e]}</option>`)')
rep('const estOf=c=>ESTADOS.includes(c?.estado)?c.estado:','const estOf=c=>c?.estado==="Entrevista hecha"?"Entrevista agendada":ESTADOS.includes(c?.estado)?c.estado:')
rep('["Entrevista hecha",cands.filter(c=>estOf(c)==="Entrevista hecha").length],','')
# elegir "Agendar entrevista" abre la agenda
rep('if(!cands[i])return;cands[i].estado=t.value;render();','if(!cands[i])return;if(t.value==="Entrevista agendada"&&!cands[i].entrevista){render();openAg(i);return}cands[i].estado=t.value;render();')
# al guardar la entrevista el estado pasa a Entrevista agendada (salvo que ya avance o no avance)
rep('invAfterSave(c,prevInv,prevF);','invAfterSave(c,prevInv,prevF);if(c.estado!=="Sigue"&&c.estado!=="No sigue")c.estado="Entrevista agendada";')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 08:45',s)
open(p,'w').write(s)
