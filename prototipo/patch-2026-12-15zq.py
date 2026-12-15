import sys,re
p=sys.argv[1];s=open(p,encoding="utf8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep('<option value="conf"${SRCS.tie==="conf"?" selected":""}>Menos datos a confirmar</option><option value="llegada"${SRCS.tie==="llegada"?" selected":""}>Orden de llegada</option>',
 '<option value="nx"${SRCS.tie==="nx"?" selected":""}>Menos no excluyentes que faltan</option><option value="exc"${SRCS.tie==="exc"||SRCS.tie==="conf"?" selected":""}>Menos excluyentes a confirmar</option>')
rep('const idx=fis.map((f,i)=>i),tie=SRCS.tie;','const idx=fis.map((f,i)=>i),tie=SRCS.tie==="llegada"?"exp":SRCS.tie,nxM=f=>f.rows.filter(r=>!r.ex&&r.st==="no"&&r.cat!=="soft").length;')
rep(':tie==="conf"?fis[a].conf-fis[b].conf:0);',':tie==="nx"?nxM(fis[a])-nxM(fis[b]):(tie==="exc"||tie==="conf")?fis[a].exCf.length-fis[b].exCf.length:0);')
s=re.sub(r"Versión 15/12 · \d\d:\d\d","Versión 15/12 · 05:05",s)
open(p,"w",encoding="utf8").write(s)
