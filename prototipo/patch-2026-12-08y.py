# Decisiones de Matias (2026-12-08): D4 sin regla de "prestigiosa" (no suma ni resta), D5 modo ciego prendido por defecto
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep('res.prest=PREST_RX.test(txt);if(res.prest){const e=res.parts.find(x=>x.id==="edu");e.v=Math.max(0,e.v-1)}',
    'res.prest=PREST_RX.test(txt);/* D4: el prestigio de la institución no suma ni resta (decisión de Matias, recomendación de Laura) */')
i=s.index('r.prest?`<p class="fair">−1 punto en Formación');j=s.index('`:""}',i)+len('`:""}')
s=s[:i]+'r.prest?`<p class="fair">El CV menciona el prestigio de la escuela o universidad. No suma ni resta: en TalentMatch vale lo que la persona sabe.</p>`:""}'+s[j:]
rep('let BLIND=!!ls.get("tm-blind");','let BLIND=ls.get("tm-blind")!==false;/* D5: prendido por defecto */')
rep('ls.set("tm-blind",BLIND||null)','ls.set("tm-blind",BLIND)')
open(p,"w",encoding="utf-8").write(s);print("ok")
s=open(p,encoding="utf-8").read()
rep("window.__tmTest={","window.__tmTest={score:t=>{const r=analyze({name:\"Prueba\",text:t},search,W);return{total:r.total,areas:Object.fromEntries(Object.entries(r.areas).map(([k,v])=>[k,+v.score.toFixed(4)]))}},")
open(p,"w",encoding="utf-8").write(s);print("ok gancho sesgo")
