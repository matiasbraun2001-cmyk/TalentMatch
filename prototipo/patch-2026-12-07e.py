import sys
p=sys.argv[1];s=open(p).read()
a='return{id,link:/^https:\\/\\//.test(link)?link:"",meet:/^https:\\/\\/meet\\.google\\.com\\//.test(mlink)?mlink:"",at:Date.now()}}'
assert s.count(a)==1
s=s.replace(a,'const att=Array.isArray(pl?.attendees)?pl.attendees:null;const lm=String(c.entrevista.mail||"").toLowerCase();const invited=att?att.some(x=>String(x?.email||"").toLowerCase()===lm&&!x?.self&&!x?.organizer):true;\n return{id,link:/^https:\\/\\//.test(link)?link:"",meet:/^https:\\/\\/meet\\.google\\.com\\//.test(mlink)?mlink:"",invited,at:Date.now()}}')
b='say(`¡Listo! Creé el evento en tu Google Calendar e invité a ${c.name}.'
assert s.count(b)==1
s=s.replace(b,'if(c.entrevista.gcal&&c.entrevista.gcal.invited===false){say(`Creé el evento en tu Google Calendar, pero Google no sumó a ${mail} como invitado, así que no le llega ningún mail. Pasa cuando ponés tu propio mail (el de la cuenta de Google conectada): Google nunca le manda la invitación al organizador. Probá con el mail del candidato o con otra cuenta tuya.`,"sad",[["Ver agenda",()=>{$("cbub").hidden=true;$("agenda").scrollIntoView({block:"start"})}]]);return}\n  '+b)
c='avisarle al candidato por mail (Google le manda la invitación; si es videollamada sin link, se agrega uno de Google Meet).'
assert s.count(c)==1
s=s.replace(c,'avisarle al candidato por mail (Google le manda la invitación; si es videollamada sin link, se agrega uno de Google Meet). Usá el mail del candidato: a tu propio mail Google no le manda invitación.')
open(p,'w').write(s)
