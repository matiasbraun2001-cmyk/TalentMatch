# 15/12 (g): cada cuánto se repite el recordatorio de invitaciones pendientes: 15 min, 30 min, 4 h u 8 h (pedido de Matias).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<label for="cfgfreq">Cada cuánto revisar las invitaciones pendientes</label><select id="cfgfreq"><option value="15">Cada 15 minutos</option><option value="60">Cada hora</option><option value="240">Cada 4 horas</option></select>',
      '<label for="cfgfreq">Cada cuánto recordar las invitaciones pendientes</label><select id="cfgfreq"><option value="15">Cada 15 minutos</option><option value="30">Cada media hora</option><option value="240">Cada 4 horas</option><option value="480">Cada 8 horas</option></select><p class="muted" style="margin:0">Mientras la persona no responda, te vuelve a llegar un aviso con esta frecuencia. Cuando responde o se cancela, dejan de llegar.</p>')
    # valor guardado fuera de las opciones -> media hora
    s=rep(s,'$("cfgfreq").value=String(+ls.get("tm-notif-freq")||60);','{const F=+ls.get("tm-notif-freq");$("cfgfreq").value=String([15,30,240,480].includes(F)?F:30)}')
    s=rep(s,'const fr=+ls.get("tm-notif-freq")||60,now=Date.now();','const F0=+ls.get("tm-notif-freq"),fr=[15,30,240,480].includes(F0)?F0:30,now=Date.now();')
    # recordatorio repetido mientras siga pendiente
    s=rep(s,'if(inv.estado==="pendiente"&&now-last>plazo)invSet(c,"sinresp");',
      'if(inv.estado==="pendiente"&&now-last>plazo)invSet(c,"sinresp");\n  else if(inv.estado==="pendiente"&&now-(inv.lastRem||last)>=fr*60000){inv.rem=(inv.rem||0)+1;inv.lastRem=now;nPush(["rrhh"],{nid:c.nid,nm:c.name,pz:$("puesto").value||"Puesto sin nombre",cuando:fmtIv(iv),k:"rp:"+c.nid+":"+inv.hist.length+":"+inv.rem,t:"pendiente",tx:`Recordatorio: la invitación enviada a ${c.name} todavía no recibió respuesta.`})}')
    open(f,"w",encoding="utf-8").write(s)
