# Pedido de Matias (9/12): mail más simple (conectar y elegir los CV, sin etiqueta
# ni casilla por búsqueda) y botón de modo ciego visible para cambiarlo.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
# Mail: sin etiqueta
rep('<label for="mlabel" style="margin-top:12px">Etiqueta</label><input id="mlabel" placeholder="por ejemplo: Postulaciones" autocomplete="off">','<input id="mlabel" type="hidden">')
rep('"tm-maillabel",$("mlabel").value.trim()||null','"tm-maillabel",null')
rep('NUVORA va a leer solo los correos de tu casilla que tengan un CV adjunto o la etiqueta que elijas, para sumarlos a tus búsquedas. No leemos ni guardamos otros correos, y no los usamos para nada más. Podés desconectar tu mail cuando quieras.',
    'Conectás tu mail, NUVORA te muestra los correos que traen un CV y vos elegís cuáles sumar a esta búsqueda. No leemos ni guardamos otros correos. Podés desconectar tu mail cuando quieras.')
rep('data-mailcon="Gmail">Conectar mi mail (Gmail)','data-mailcon="Gmail">Conectar Gmail')
rep('data-mailcon="Microsoft 365">Conectar mi mail (Outlook)','data-mailcon="Microsoft 365">Conectar Outlook')
# Panel: sin casilla por búsqueda ni filtro de etiqueta; elegir los CV
rep('function mailOnly(){return ls.get("tm-mailonly")!==false&&!!mailAlias()}','function mailOnly(){return false}')
rep('</style>','#mdbox,#mdscope{display:none!important}\n</style>',1)
rep('<h2 id="mdtitle">CV desde tu mail</h2>','<h2 id="mdtitle">Elegí los CV de tu mail</h2>')
rep('placeholder="Puesto o nombre" aria-label="Qué buscar en el mail"','placeholder="Buscar por puesto o nombre" aria-label="Qué buscar en el mail"')
rep('data-madd="${i}" style="min-height:38px">Agregar como candidato</button>','data-madd="${i}" style="min-height:38px">Sumar a esta búsqueda</button>')
# Modo ciego: el botón se ve y se puede cambiar (el líder sigue sin verlo)
rep('#modebtn,#helpbtn,#pubbtn,#blindbtn{display:none!important}','#modebtn,#helpbtn,#pubbtn{display:none!important}')
open(p,"w",encoding="utf-8").write(s);print("ok",p)
