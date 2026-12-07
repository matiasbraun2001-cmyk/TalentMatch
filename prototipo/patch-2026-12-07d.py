import sys,re
p='/tmp/tm/template.html'; h=open(p).read()
a=h.index(' const inp={};\n if(!keys.length){Object.assign(inp,{summary:title')
b=h.index(' const r=await m.callTool(GCAL,"create_event",inp,{cache:false});')
new=r''' const p2=n=>String(n).padStart(2,"0");const loc=d=>`${d.getFullYear()}-${p2(d.getMonth()+1)}-${p2(d.getDate())}T${p2(d.getHours())}:${p2(d.getMinutes())}:00`;
 const meet=c.entrevista.mod==="Videollamada"&&!c.entrevista.link;
 let inp={};
 if(!keys.length||keys.includes("startTime")){
  /* Esquema del conector Google Calendar (create_event): summary, startTime/endTime locales, attendees, notificationLevel */
  inp={summary:title,startTime:loc(a),endTime:loc(b),timeZone:tz,description:desc,attendees:[{email:c.entrevista.mail,displayName:c.name}],notificationLevel:"ALL",
   useDefaultReminders:false,overrideReminders:[{method:"email",minutes:1440},{method:"popup",minutes:30}]};
  if(c.entrevista.link||c.entrevista.mod!=="Videollamada")inp.location=c.entrevista.link||c.entrevista.mod;
  if(meet)inp.addGoogleMeetUrl=true;
  if(keys.length)for(const k of Object.keys(inp))if(!keys.includes(k))delete inp[k];
 }
 else{
  const kT=pick(/^(summary|title|name|subject)$/i)||pick(/summary|title/i),kS=pick(/^start/i),kE=pick(/^end/i),kD=pick(/^(description|details|body|notes?)$/i),kL=pick(/^location$/i),kA=keys.includes("attendees")?"attendees":pick(/attendee|guest|invitee|participant/i),kZ=pick(/time_?zone/i),kN=pick(/send_?updates|send_?notifications|notify|notification_?level/i);
  if(kT)inp[kT]=title;if(kS)inp[kS]=when(kS,a);if(kE)inp[kE]=when(kE,b);if(kD)inp[kD]=desc;if(kL)inp[kL]=c.entrevista.link||c.entrevista.mod;if(kZ&&!(P[kS]?.type==="object"))inp[kZ]=tz;
  if(kA){const it=P[kA]?.items;inp[kA]=it&&(it.type==="object"||it.properties||it.$ref)?[{email:c.entrevista.mail}]:P[kA]?.type==="string"?c.entrevista.mail:[c.entrevista.mail]}
  if(kN){const t=P[kN];inp[kN]=t?.type==="boolean"?true:(t?.enum?.includes("ALL")?"ALL":"all")}
  const req=sch?.required||[];const miss=req.filter(k=>!(k in inp));if(miss.length)throw{message:"faltan datos que pide Google Calendar ("+miss.join(", ")+")"}}
'''
h=h[:a]+new+h[b:]
old=''' const link=pickS(pl,/^(html_?link|htmlLink|url|link|event_?url)$/i);const id=pickS(pl,/^(id|event_?id|eventId)$/i);
 return{id,link:/^https:\\/\\//.test(link)?link:"",at:Date.now()}}'''
assert h.count(old)==1, "old ret"
h=h.replace(old,''' const link=pickS(pl,/^(html_?link|htmlLink|url|link|event_?url)$/i);const id=pickS(pl,/^(id|event_?id|eventId)$/i);const mlink=pickS(pl,/^(hangout_?link|hangoutLink|google_?meet_?url|meet_?url|googleMeetUrl)$/i);
 return{id,link:/^https:\\/\\//.test(link)?link:"",meet:/^https:\\/\\/meet\\.google\\.com\\//.test(mlink)?mlink:"",at:Date.now()}}''')
old2='''  try{const g=await gcalCreate(c);c.entrevista.gcal=g;if(user?.email)legalLog(user.email,"invitacion-calendar");}'''
assert h.count(old2)==1
h=h.replace(old2,'''  try{const g=await gcalCreate(c);c.entrevista.gcal=g;if(g.meet&&!c.entrevista.link)c.entrevista.link=g.meet;if(user?.email)legalLog(user.email,"invitacion-calendar");}''')
old3='''say(`¡Listo! Creé el evento en tu Google Calendar e invité a ${c.name} (${mail}). Google le avisa por mail.`'''
assert h.count(old3)==1
h=h.replace(old3,'''say(`¡Listo! Creé el evento en tu Google Calendar e invité a ${c.name}. Google le manda la invitación por mail a ${mail}${c.entrevista.gcal?.meet?", con el link de Google Meet":""}, y vas a recibir un recordatorio por mail el día antes.`''')
old4='Crear el evento en mi Google Calendar e invitar al candidato (le llega un aviso por mail de Google).'
assert h.count(old4)==1
h=h.replace(old4,'Crear el evento en mi Google Calendar y avisarle al candidato por mail (Google le manda la invitación; si es videollamada sin link, se agrega uno de Google Meet).')
open(p,'w').write(h);print("ok6")
