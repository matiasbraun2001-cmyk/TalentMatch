import sys
p='/tmp/tm/template.html'; h=open(p).read()
def rep(a,b,n=1):
    global h
    c=h.count(a)
    if c!=n: sys.exit(f"count {c} for: {a[:80]}")
    h=h.replace(a,b)

# 1) Librerías empaquetadas con la página (sin CDN) y pdf.js actualizado
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js"></script>\n<script>if(window.pdfjsLib)pdfjsLib.GlobalWorkerOptions.workerSrc="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";\n</script>',
 '<script src="lib/jspdf-4.2.1.umd.min.js"></script>\n<script type="module">import * as P from "./lib/pdf-6.5.438.min.js";P.GlobalWorkerOptions.workerSrc=new URL("./lib/pdf-6.5.438.worker.min.js",document.baseURI).href;window.pdfjsLib=P;</script>')
rep('const pdf=await pdfjsLib.getDocument({data:new Uint8Array(await f.arrayBuffer())}).promise;',
 'for(let i=0;i<60&&!window.pdfjsLib;i++)await wait(100);if(!window.pdfjsLib)throw new Error("El lector de PDF no cargó. Recargá la página.");\n const pdf=await pdfjsLib.getDocument({data:new Uint8Array(await f.arrayBuffer()),isEvalSupported:false,enableXfa:false}).promise;')

# 2) Sin CV en el almacenamiento del navegador: fuera de Claude, solo en memoria
rep('''else{const K="tm-hist:"+(user?.email||"anon");const all=()=>ls.get(K)||{};hist={where:"Se guarda en este navegador. Si abrís TalentMatch dentro de Claude, se guarda en tu cuenta.",''',
 '''else{const mem={};const all=()=>mem;hist={where:"Por seguridad, fuera de Claude los CV no se guardan en el navegador: el historial dura mientras la página esté abierta.",''')
rep('if(ch)ls.set(K,a);return Object.entries(a)','return Object.entries(a)')
rep('async put(id,o){const a=all();a[id]=o;ls.set(K,a)},async del(id){const a=all();delete a[id];ls.set(K,a)}}}',
 'async put(id,o){mem[id]=o},async del(id){delete mem[id]}}}')
rep('const ls={get(k)','try{Object.keys(localStorage).filter(k=>k.startsWith("tm-hist:")).forEach(k=>localStorage.removeItem(k))}catch{}\nconst ls={get(k)')

# 3) Modo claro / oscuro + temas por empresa (CSS)
rep(':root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}',
 ':root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}\n:root[data-mode=light]{color-scheme:light}:root[data-mode=dark]{color-scheme:dark}\nh1,h2{font-family:var(--hfont,Fraunces),Georgia,serif}\n.logo img{width:34px;height:34px;border-radius:10px;object-fit:contain;background:#fff}\n#modebtn svg{width:20px;height:20px}#modebtn{display:inline-flex;align-items:center;gap:6px}\n.swrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.swrow label{margin:0 0 4px}.swrow input[type=color]{width:100%;height:44px;border:1px solid var(--line);border-radius:12px;background:var(--card);padding:4px}\n#orgsel,#orgfont{width:100%;min-height:44px;border-radius:14px;border:1px solid var(--line);background:var(--soft);color:var(--ink);font:16px "Nunito Sans",sans-serif;padding:0 12px}\n.orgprev{display:flex;align-items:center;gap:10px;padding:12px 14px;border-radius:16px;background:var(--soft);margin-top:12px}\n.orgprev .b{background:var(--o-cta);color:#fff;border-radius:999px;padding:8px 16px;font-weight:700}\n.cmsg{font-size:14px;margin:8px 0 0}.cmsg.bad{color:var(--bad)}.cmsg.ok{color:var(--ok)}')

# 4) Botones en la barra
rep('<button type="button" id="mailbtn" title="Buscar CV en tu mail">Mail</button>',
 '<button type="button" id="orgbtn" title="Empresa: nombre, logo, colores y textos">Empresa</button><button type="button" id="modebtn" title="Modo claro u oscuro" aria-label="Modo de color: automático"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg><span id="modetxt">Auto</span></button><button type="button" id="mailbtn" title="Buscar CV en tu mail">Mail</button>')
rep('<header class="bar">\n  <div class="logo"><svg','<header class="bar">\n  <div class="logo" id="barlogo"><svg')

# 5) Modales: empresa y revisión humana
modals='''<div class="modal" id="orgm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="orgtitle" style="width:min(720px,100%)"><div class="mhead"><h2 id="orgtitle">Empresa y marca</h2><button class="xbtn" type="button" data-close="orgm">✕ Cerrar</button></div>
 <p class="muted" style="margin:0">Cada empresa tiene su propia configuración. Cambiar una no toca a las demás. Los ejemplos son genéricos: el nombre y el logo de una empresa real se cargan solo con su autorización.</p>
 <label for="orgsel">Empresa activa</label><select id="orgsel"></select>
 <label for="orgname">Nombre de la organización</label><input type="text" id="orgname" maxlength="60">
 <label for="orgwelcome">Texto institucional (título de bienvenida)</label><input type="text" id="orgwelcome" maxlength="90">
 <div class="swrow" style="margin-top:14px"><div><label for="orgcta">Botones y acciones</label><input type="color" id="orgcta"></div><div><label for="orgink">Color de marca</label><input type="color" id="orgink"></div><div><label for="orgacc">Acento</label><input type="color" id="orgacc"></div><div><label for="orgbg">Fondo</label><input type="color" id="orgbg"></div></div>
 <label for="orgfont">Tipografía de títulos</label><select id="orgfont"><option value="Fraunces">Fraunces (TalentMatch)</option><option value="Nunito Sans">Nunito Sans</option><option value="Georgia">Georgia</option><option value="system-ui">Sistema (como el dispositivo)</option></select>
 <label for="orglogo">Logotipo (PNG, JPG o SVG, hasta 200 KB)</label><input type="file" id="orglogo" accept="image/png,image/jpeg,image/svg+xml">
 <label style="display:flex;gap:8px;align-items:flex-start;font-weight:400"><input type="checkbox" id="orgauth" style="margin-top:4px"> Tengo autorización del titular para usar este logo y esta marca.</label>
 <div class="orgprev" id="orgprev" aria-label="Vista previa"><span id="orgprevlogo"></span><b id="orgprevname"></b><span class="sp" style="flex:1"></span><span class="b">Investigar</span></div>
 <p class="cmsg" id="orgcheck" role="status"></p>
 <div class="row" style="gap:8px;margin-top:14px;flex-wrap:wrap"><button class="cta" type="button" id="orgsave">Guardar y aplicar</button><button type="button" id="orgnew">Nueva empresa</button><button type="button" id="orglogodel">Quitar logo</button><button type="button" id="orgdel">Borrar esta empresa</button></div>
</div></div>
<div class="modal" id="revm" hidden><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="revtitle"><div class="mhead"><h2 id="revtitle">Revisión humana del ranking</h2><button class="xbtn" type="button" data-close="revm">✕ Cerrar</button></div>
 <p style="margin:0">TalentMatch recomienda; la decisión la toma una persona. Antes de exportar la comparación, confirmá que revisaste el orden y los puntajes.</p>
 <p class="muted" id="revpesos" style="margin:10px 0 0"></p>
 <label for="revpor">Revisado por</label><input type="text" id="revpor" maxlength="80">
 <p class="cmsg bad" id="reverr" role="alert"></p>
 <div class="row" style="gap:8px;margin-top:10px"><button class="cta" type="button" id="revyes">Confirmo que lo revisé</button><button type="button" data-close="revm">Volver a revisar</button></div>
</div></div>
'''
rep('<div class="modal" id="datos" hidden>',modals+'<div class="modal" id="datos" hidden>')
rep('["legal","cvok","reader","mailask","maild","datos","fb","agm","poolok"]','["legal","cvok","reader","mailask","maild","datos","fb","agm","poolok","orgm","revm"]')

# 6) Revisión humana antes del PDF comparativo + pesos usados
rep('''async function savePDF(kind){
 if(!cands.length)return oops("Todavía no hay candidatos para exportar.");''',
'''async function savePDF(kind){
 if(!cands.length)return oops("Todavía no hay candidatos para exportar.");
 if(kind!=="one"&&!(await askReview()))return;''')
rep('''P.h1(`Comparación: ${$("puesto").value||"búsqueda"}`);''',
 '''P.h1(`Comparación: ${$("puesto").value||"búsqueda"}`);P.p(`Ranking revisado por ${rankRev.por} el ${new Date(rankRev.at).toLocaleString("es-AR",{dateStyle:"medium",timeStyle:"short"})}. Pesos usados: ${pesosTxt()}.${ORG.id!=="tm"?" Empresa: "+ORG.name+".":""}`,{muted:true,gap:2});''')

# 7) Lógica (al final del script principal)
js=r'''
/* ===== Modo claro / oscuro (RF-13) y temas por empresa (RF-12) ===== */
const MODES=["auto","light","dark"],MODEN={auto:"Auto",light:"Claro",dark:"Oscuro"};
function applyMode(m){if(m==="auto")delete document.documentElement.dataset.mode;else document.documentElement.dataset.mode=m;$("modetxt").textContent=MODEN[m];$("modebtn").setAttribute("aria-label","Modo de color: "+MODEN[m].toLowerCase()+". Tocá para cambiar")}
let MODE=ls.get("tm-mode");if(!MODES.includes(MODE))MODE="auto";applyMode(MODE);
$("modebtn").onclick=()=>{MODE=MODES.at((MODES.indexOf(MODE)+1)%3);ls.set("tm-mode",MODE);applyMode(MODE);say(MODE==="auto"?"Modo automático: sigo la configuración de tu dispositivo.":`Modo ${MODEN[MODE].toLowerCase()} activado. Lo recuerdo para la próxima.`,"happy")};
const ORG_BASE=[
 {id:"tm",name:"TalentMatch",welcome:"¿Quién encaja mejor en tu equipo?",cta:"#B5573A",ink:"#1F2A44",acc:"#6CC1A2",bg:"#F7F2EA",font:"Fraunces",logo:""},
 {id:"azul",name:"Banco azul (ejemplo)",welcome:"Selección de talento",cta:"#0F4C9C",ink:"#072146",acc:"#2DCCCD",bg:"#F4F7FB",font:"Nunito Sans",logo:""},
 {id:"rojo",name:"Banco rojo (ejemplo)",welcome:"Encontrá a la persona indicada",cta:"#C8102E",ink:"#3A0B12",acc:"#F2A900",bg:"#FBF6F5",font:"Georgia",logo:""}];
const hex2=h=>{const n=parseInt(h.slice(1),16);return[n>>16&255,n>>8&255,n&255]};
const lum=h=>{const c=hex2(h).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*c[0]+.7152*c[1]+.0722*c[2]};
const contrast=(a,b)=>{const x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const shade=(h,f)=>"#"+hex2(h).map(v=>Math.round(v*f).toString(16).padStart(2,"0")).join("");
const okHex=v=>/^#[0-9a-f]{6}$/i.test(v||"");
function orgList(){const s=ls.get("tm-orgs")||{};const base=ORG_BASE.map(o=>({...o,...(s[o.id]||{}),id:o.id,base:true}));return base.concat(Object.values(s).filter(o=>o&&!ORG_BASE.some(b=>b.id===o.id)))}
function orgCheck(o){const p=[];const r1=contrast(o.cta,"#ffffff"),r2=contrast(o.ink,o.bg),r3=contrast(o.ink,"#ffffff");
 if(r1<4.5)p.push(`El texto blanco sobre los botones tiene contraste ${r1.toFixed(1)}:1 (mínimo 4,5:1). Oscurecé el color de botones.`);
 if(r2<4.5)p.push(`El color de marca sobre el fondo tiene contraste ${r2.toFixed(1)}:1 (mínimo 4,5:1).`);
 if(r3<4.5)p.push(`El color de marca sobre blanco tiene contraste ${r3.toFixed(1)}:1 (mínimo 4,5:1).`);
 if(lum(o.bg)<.6)p.push("El fondo tiene que ser claro: el modo oscuro usa su propio fondo para mantener la lectura.");
 return p}
let ORG=ORG_BASE[0];
function applyOrg(o){ORG=o;const r=document.documentElement.style;
 const set=(k,v)=>r.setProperty(k,v);
 set("--cta",o.cta);set("--ctah",shade(o.cta,.85));set("--c0",o.cta);set("--c1",o.acc);
 set("--logo",`light-dark(${o.ink},#e9dfcf)`);set("--pri",`light-dark(${o.ink},#c9d2e6)`);set("--bg",`light-dark(${o.bg},#16191f)`);
 set("--hfont",o.font==="system-ui"?"system-ui":`"${o.font}"`);
 const L=$("barlogo");const svg=L.querySelector("svg");L.querySelector("img")?.remove();
 if(o.logo&&o.logoAuth){const im=document.createElement("img");im.src=o.logo;im.alt="";L.insertBefore(im,L.firstChild);svg.style.display="none"}else svg.style.display="";
 L.lastChild.textContent=o.name;
 const h=document.querySelector(".hero h1");if(h)h.textContent=o.welcome||ORG_BASE[0].welcome}
let orgDraft=null;
function orgFill(o){orgDraft={...o};$("orgname").value=o.name;$("orgwelcome").value=o.welcome||"";$("orgcta").value=o.cta;$("orgink").value=o.ink;$("orgacc").value=o.acc;$("orgbg").value=o.bg;$("orgfont").value=o.font;$("orgauth").checked=!!o.logoAuth;$("orglogo").value="";$("orgdel").hidden=!!o.base;orgPreview()}
function orgRead(){const d=orgDraft;d.name=$("orgname").value.trim()||"Empresa sin nombre";d.welcome=$("orgwelcome").value.trim();d.cta=$("orgcta").value;d.ink=$("orgink").value;d.acc=$("orgacc").value;d.bg=$("orgbg").value;d.font=$("orgfont").value;d.logoAuth=$("orgauth").checked;return d}
function orgPreview(){const d=orgRead();const pv=$("orgprev");pv.style.setProperty("--o-cta",d.cta);pv.style.background=d.bg;pv.style.color=d.ink;$("orgprevname").textContent=d.name;$("orgprevname").style.fontFamily=d.font==="system-ui"?"system-ui":`"${d.font}",Georgia,serif`;
 const lg=$("orgprevlogo");lg.innerHTML="";if(d.logo){const im=document.createElement("img");im.src=d.logo;im.alt="";im.style.cssText="width:34px;height:34px;object-fit:contain;border-radius:8px;background:#fff";lg.appendChild(im)}
 const p=orgCheck(d);if(d.logo&&!d.logoAuth)p.push("Para mostrar el logo, confirmá que tenés autorización del titular.");
 const c=$("orgcheck");c.className="cmsg "+(p.length?"bad":"ok");c.textContent=p.length?p.join(" "):"Contraste correcto (AA) y lista para aplicar."}
function openOrg(){const L=orgList();$("orgsel").innerHTML=L.map(o=>`<option value="${esc(o.id)}">${esc(o.name)}</option>`).join("");$("orgsel").value=ORG.id;orgFill(L.find(o=>o.id===ORG.id)||L[0]);openModal("orgm")}
$("orgbtn").onclick=openOrg;
$("orgsel").onchange=()=>{const o=orgList().find(x=>x.id===$("orgsel").value);if(o)orgFill(o)};
["orgname","orgwelcome","orgcta","orgink","orgacc","orgbg","orgfont","orgauth"].forEach(id=>$(id).addEventListener("input",orgPreview));
$("orglogo").onchange=()=>{const f=$("orglogo").files[0];if(!f)return;if(f.size>200*1024){$("orgcheck").className="cmsg bad";$("orgcheck").textContent="El logo pesa más de 200 KB. Probá con uno más liviano.";$("orglogo").value="";return}
 if(!/^image\/(png|jpeg|svg\+xml)$/.test(f.type)){$("orgcheck").className="cmsg bad";$("orgcheck").textContent="Formato no admitido: usá PNG, JPG o SVG.";return}
 const r=new FileReader();r.onload=()=>{orgDraft.logo=String(r.result);orgPreview()};r.readAsDataURL(f)};
$("orglogodel").onclick=()=>{orgDraft.logo="";orgDraft.logoAuth=false;$("orgauth").checked=false;orgPreview()};
$("orgnew").onclick=()=>{const o={...ORG_BASE[0],id:"e"+Date.now().toString(36),name:"Nueva empresa",welcome:"",logo:"",logoAuth:false,base:false};orgFill(o);$("orgsel").insertAdjacentHTML("beforeend",`<option value="${o.id}">Nueva empresa</option>`);$("orgsel").value=o.id;$("orgname").focus()};
$("orgsave").onclick=()=>{const d=orgRead();const p=orgCheck(d);if(p.length){$("orgcheck").className="cmsg bad";$("orgcheck").textContent="No se guardó. "+p.join(" ");return}
 if(d.logo&&!d.logoAuth){$("orgcheck").className="cmsg bad";$("orgcheck").textContent="No se guardó: falta confirmar la autorización para usar el logo.";return}
 if(![d.cta,d.ink,d.acc,d.bg].every(okHex))return;
 const s=ls.get("tm-orgs")||{};const {base,...keep}=d;s[d.id]=keep;try{localStorage.setItem("tm-orgs",JSON.stringify(s))}catch{$("orgcheck").className="cmsg bad";$("orgcheck").textContent="No entró en el almacenamiento: probá con un logo más liviano.";return}
 ls.set("tm-org",d.id);applyOrg({...d});if(user?.email)legalLog(user.email,"tema-empresa:"+d.id+(d.logo?":logo-autorizado":""));$("orgm").hidden=true;say(`Listo: TalentMatch ahora se ve con la marca de ${d.name}.`,"happy")};
$("orgdel").onclick=()=>{const d=orgDraft;if(d.base)return;const s=ls.get("tm-orgs")||{};delete s[d.id];ls.set("tm-orgs",s);if(ORG.id===d.id){ls.set("tm-org","tm");applyOrg(orgList()[0])}openOrg()};
{const id=ls.get("tm-org");const o=orgList().find(x=>x.id===id);if(o&&!orgCheck(o).length)applyOrg(o)}

/* ===== Revisión humana antes de exportar la comparación (RF-08, RF-10) ===== */
let rankRev=null,revResolve=null;
const pesosTxt=()=>CATS.map(c=>`${c.short} ${W[c.id]}`).join(" · ");
const revSig=()=>JSON.stringify([cands.map(c=>c.name),W,$("req").value.length,$("crit").value.length]);
function askReview(){if(rankRev&&rankRev.sig===revSig())return Promise.resolve(true);
 return new Promise(ok=>{revResolve=ok;$("revpesos").textContent=`${cands.length} candidatos. Pesos: ${pesosTxt()}.`;$("revpor").value=user?.email||"";$("reverr").textContent="";openModal("revm")})}
$("revyes").onclick=()=>{const por=$("revpor").value.trim();if(por.length<3){$("reverr").textContent="Escribí quién revisó el ranking.";$("revpor").focus();return}
 rankRev={por,at:Date.now(),sig:revSig()};if(user?.email)legalLog(user.email,"ranking-revisado:"+cands.length);$("revm").hidden=true;const r=revResolve;revResolve=null;r&&r(true)};
document.addEventListener("click",e=>{if(revResolve&&e.target.closest('[data-close="revm"]')){const r=revResolve;revResolve=null;r(false)}},true);
'''
# insertar antes del cierre del último <script> principal: buscamos la definición de openModal y lo ponemos al final del archivo de script que la contiene
idx=h.index('function openModal(id)')
end=h.index('</script>',idx)
end=h.rindex('\n}',idx,end)+1
h=h[:end]+js+h[end:]
open(p,'w').write(h)
print("ok",len(h))
h=open(p).read()
if 'claude:search' not in h:
    h=h.replace('<title>TalentMatch prototipo</title>','<title>TalentMatch prototipo</title>\n<meta name="claude:search" content="Prototipo de TalentMatch, una herramienta de selección de personal que lee CV en PDF, los compara con una búsqueda y muestra un ranking con gráfico de torta, fortalezas y puntos a mejorar. Se adapta a la marca de cada empresa y tiene modo claro y oscuro. Similar a un sistema de seguimiento de candidatos (ATS).">',1)
    open(p,'w').write(h)
print("meta ok")
