import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep('<button class="ghost" type="button" id="jobmore">Pegar texto</button></form>',
    '<button class="ghost" type="button" id="jobmore">Pegar texto</button><button class="ghost" type="button" id="pubbtn">Mis publicaciones</button></form>')
rep('<div class="modal" id="closem" hidden>',
 '''<div class="modal" id="pubm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="pubtitle" style="width:min(760px,100%)"><div class="mhead"><h2 id="pubtitle">Mis publicaciones</h2><button class="xbtn" type="button" data-close="pubm">✕ Cerrar</button></div>
 <p class="muted" style="margin:0 0 12px">Cada aviso que investigás queda guardado acá. Tocá "Usar" para volver a esa búsqueda sin investigarlo de nuevo. Si pegás el link de la página de postulantes de tu cuenta del portal, entrás directo con "Ver postulantes".</p>
 <div id="publist" style="display:grid;gap:10px"></div></div></div>
<div class="modal" id="closem" hidden>''')
rep(' set("Listo: el informe está arriba de la comparación y la búsqueda se actualizó.");',
    ' try{pubSave(u,r)}catch{}\n set("Listo: el informe está arriba de la comparación y la búsqueda se actualizó.");')
rep('/* ===== Cierre de la búsqueda: borrar CV o pasarlos a la base ===== */',
 '''/* ===== Mis publicaciones: avisos guardados ===== */
const PKEY=()=>"tm-pubs:"+(user?.email||"");
function pubsGet(){const a=ls.get(PKEY());return Array.isArray(a)?a:[]}
function pubsSet(a){ls.set(PKEY(),a.slice(0,40))}
function pubSave(u,r){const a=pubsGet();const key=u||("txt:"+(r.puesto||"")+"|"+(r.empresa||""));const old=a.find(x=>x.key===key);
 const item={key,id:old?.id||"pub-"+Date.now().toString(36),url:/^https:\\/\\//i.test(u)?u:"",puesto:String(r.puesto||$("puesto").value||"Aviso"),empresa:String(r.empresa||""),portal:u?host(u):"texto pegado",savedAt:Date.now(),postulantes:old?.postulantes||"",
  job:r,req:$("req").value.slice(0,30000),jobtext:$("jobtext").value.slice(0,20000)};
 pubsSet([item,...a.filter(x=>x.key!==key)]);}
function pubDraw(){const a=pubsGet();const el=$("publist");
 if(!a.length){el.innerHTML=`<p class="muted">Todavía no guardaste publicaciones. Pegá el link de un aviso arriba y tocá "Investigar": queda guardado solo.</p>`;return}
 el.innerHTML=a.map(x=>`<div class="card" style="padding:14px 16px;margin:0"><div class="row" style="justify-content:space-between;gap:8px;flex-wrap:wrap"><div><b>${esc(x.puesto)}</b>${x.empresa?` <span class="muted">· ${esc(x.empresa)}</span>`:""}<div class="muted" style="font-size:13.5px">${esc(x.portal)} · guardado el ${esc(new Date(x.savedAt).toLocaleDateString("es-AR"))}</div></div>
  <div class="row" style="gap:6px;flex-wrap:wrap"><button type="button" class="cta" data-pubuse="${esc(x.id)}">Usar</button>${x.url?`<a class="calb" href="${esc(x.url)}" target="_blank" rel="noopener">Ver aviso</a>`:""}${x.postulantes?`<a class="calb" href="${esc(x.postulantes)}" target="_blank" rel="noopener">Ver postulantes</a>`:""}<button type="button" class="linkbtn" data-pubdel="${esc(x.id)}">Quitar</button></div></div>
  <div class="row" style="gap:6px;margin-top:8px"><input type="url" inputmode="url" data-publink="${esc(x.id)}" value="${esc(x.postulantes)}" placeholder="Link a los postulantes en tu cuenta del portal" style="flex:1;min-width:12em;border:0;background:var(--soft);border-radius:999px;padding:10px 14px;font:15px &quot;Nunito Sans&quot;,sans-serif;color:var(--ink)"><button type="button" class="ghost" data-pubsave="${esc(x.id)}">Guardar link</button></div></div>`).join("")}
$("pubbtn").onclick=()=>{pubDraw();openModal("pubm")};
$("publist").addEventListener("click",e=>{const u=e.target.closest("[data-pubuse]"),d=e.target.closest("[data-pubdel]"),sv=e.target.closest("[data-pubsave]");
 if(u){const x=pubsGet().find(y=>y.id===u.dataset.pubuse);if(!x)return;job=x.job||null;$("puesto").value=x.puesto;$("req").value=x.req||"";$("jobtext").value=x.jobtext||"";$("joburl").value=x.url||"";$("jobq").value=x.url||"";
  pubsSet([{...x,savedAt:Date.now()},...pubsGet().filter(y=>y.id!==x.id)]);$("pubm").hidden=true;$("req").dispatchEvent(new Event("input"));render();say(`Listo, volví a la búsqueda “${x.puesto}” con el informe del aviso guardado.`,"happy");return}
 if(d){pubsSet(pubsGet().filter(y=>y.id!==d.dataset.pubdel));pubDraw();return}
 if(sv){const inp=$("publist").querySelector(`[data-publink="${CSS.escape(sv.dataset.pubsave)}"]`);const v=(inp?.value||"").trim();if(v&&!/^https:\\/\\//i.test(v))return oops("El link tiene que empezar con https://");
  pubsSet(pubsGet().map(y=>y.id===sv.dataset.pubsave?{...y,postulantes:v}:y));pubDraw();info(v?"Guardado: ahora entrás directo a los postulantes.":"Saqué el link de postulantes.")}});
/* ===== Cierre de la búsqueda: borrar CV o pasarlos a la base ===== */''')
open(p,'w').write(s)
