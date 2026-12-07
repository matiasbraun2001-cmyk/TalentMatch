import sys
p='/tmp/tm/template.html'; h=open(p).read()
def rep(a,b):
    global h
    c=h.count(a)
    if c!=1: sys.exit(f"count {c} for: {a[:90]}")
    h=h.replace(a,b)
# describeTool may fail before consent; build input after the call grants it
rep('''async function gcalCreate(c){const m=await window.claude?.use?.("mcp").catch(()=>null);if(!m)throw{message:"nomcp"};
 let sch=null;try{sch=(await m.describeTool(GCAL,"create_event"))?.inputSchema||null}catch(e){if(e?.code)throw e}''',
'''async function gcalCreate(c){const m=await window.claude?.use?.("mcp").catch(()=>null);if(!m)throw{message:"nomcp"};
 let sch=null;try{sch=(await m.describeTool(GCAL,"create_event"))?.inputSchema||null}catch(e){gcalLast="describe:"+(e?.code||e?.message||"?")}
 try{return await gcalCall(m,c,sch)}catch(e){
  if(sch||!(e?.code==="tool_error"||e?.code==="invalid_input"||e?.code==="invalid_arguments"))throw e;
  sch=(await m.describeTool(GCAL,"create_event").catch(()=>null))?.inputSchema||null;if(!sch)throw e;return await gcalCall(m,c,sch)}}
let gcalLast="";
async function gcalCall(m,c,sch){''')
rep(''' if(c==="not_in_manifest"||c==="approval_required"||c==="consent_required")return "No se dio el permiso para crear eventos desde TalentMatch. Tocá Guardar de nuevo y elegí “Permitir”.";''',
''' if(c==="not_in_manifest")return "Esta versión de la página no tiene permiso para Google Calendar. Recargá TalentMatch (cerrala y abrila de nuevo) y probá otra vez.";
 if(c==="approval_required"||c==="consent_required")return "Claude necesita tu permiso para crear eventos. Tocá Guardar de nuevo: tiene que aparecer un aviso con el botón “Permitir”. Si no aparece, recargá la página. (código: "+c+")";''')
rep(''' return "No pude crear el evento"+(e?.message?": "+String(e.message).slice(0,140):"")+". Podés usar “Agregar a Google Calendar” en la agenda."}''',
''' return "No pude crear el evento"+(e?.message?": "+String(e.message).slice(0,140):"")+(c?" (código: "+c+")":"")+". Podés usar “Agregar a Google Calendar” en la agenda."}''')
open(p,'w').write(h);print("ok5")
