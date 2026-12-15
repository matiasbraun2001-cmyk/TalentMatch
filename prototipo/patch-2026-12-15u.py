# 15/12 (u): sale todo lo de prueba técnica, evaluación/entrevista técnica del líder e IA (pedido de Matias). Filtro "Prueba técnica" se cambia por "Nota".
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
CSS='#ai,#fbai,#marco{display:none!important}\n'
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=s.replace("</style>",CSS+"</style>",1)
    s=rep(s,'function testHTML(i){\n','function testHTML(i){return "";\n')
    s=rep(s,'function etecHTML(i){const c=cands[i];','function etecHTML(i){return "";const c=cands[i];')
    s=rep(s,'function renderAI(){','function renderAI(){{const _e=$("ai");if(_e){_e.hidden=true;_e.innerHTML=""}return}')
    s=rep(s,'Prueba técnica: ${c.test?"Sí":"No"} · Entrevista: ${c.entrevista','Entrevista: ${c.entrevista')
    s=rep(s,'<div><b>${cands.filter(c=>c.test).length}</b><span>con prueba técnica</span></div>','')
    s=rep(s,'<th>Total</th><th>Prueba</th>${aiOk()?"<th>IA</th>":""}','<th>Total</th>')
    s=rep(s,'<td class="ar" data-l="Prueba">${cands[i].test?"Sí":"No"}</td>${aiOk()?`<td data-l="IA"><b>${esc(aiFor(i)?.puntaje??"–")}</b></td>`:""}<td data-l="Estado">','<td data-l="Estado">')
    # líder
    s=rep(s,'<div><b>${cands.filter(c=>c.test).length}</b><span>con prueba adjunta</span></div><div><b>${cands.filter(c=>c.evalTec).length}</b><span>evaluados por vos</span></div><div><b>${cands.filter(c=>c.entrevista?.tipo==="tec").length}</b><span>entrevistas técnicas</span></div>','')
    s=rep(s,'<th>Nota técnica</th><th>Prueba</th><th>Entrevista técnica</th><th>Tu evaluación</th>','<th>Nota técnica</th>')
    s=rep(s,'<td class="ar" data-l="Prueba">${cands[i].test?"Sí":"No"}</td><td data-l="Entrevista técnica">${cands[i].entrevista?.tipo==="tec"?esc(fmtIv(cands[i].entrevista)):"–"}</td><td data-l="Tu evaluación">${etecTag(cands[i])}</td>','')
    # filtro Prueba -> Nota
    s=rep(s,'${fltDD("pru","Prueba técnica",PRUO)}','${fltDD("nota","Nota",NOTAO)}')
    s=rep(s,'const PRUO=["Con prueba técnica","Sin prueba técnica"],','const NOTAO=["De 9 a 10","De 8 a 9","De 7 a 8"],')
    s=rep(s,'["pru","Prueba"]','["nota","Nota"]')
    s=rep(s,' if(FLT.pru.length&&!FLT.pru.includes(c.test?"Con prueba técnica":"Sin prueba técnica"))return false;\n',' if(FLT.nota.length){const t=analyze(c,search,W).total/10;const o=t>=9?"De 9 a 10":t>=8?"De 8 a 9":"De 7 a 8";if(!FLT.nota.includes(o))return false}\n')
    s=s.replace('pru:[],anio:[]','nota:[],anio:[]')
    open(f,"w",encoding="utf-8").write(s)
