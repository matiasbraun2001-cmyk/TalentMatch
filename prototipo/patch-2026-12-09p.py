# 9/12 (p): ver y descargar el CV en PDF desde el informe de cada candidato
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    # guardar el PDF original en memoria al cargarlo
    s=rep(s,'pipeline(f.name.replace(/\\.(pdf|txt)$/i,""),f.name,async()=>{await wait(i*350);return readFile(f)})',
            'pipeline(f.name.replace(/\\.(pdf|txt)$/i,""),f.name,async()=>{await wait(i*350);return readFile(f)},false,/\\.pdf$/i.test(f.name)||/pdf/.test(f.type)?{file:f}:null)')
    # botones en el informe
    s=rep(s,'<button class="cta" type="button" data-pdf="one">Descargar PDF</button></div>`:`<div class="solohead"><span class="muted" style="flex:1">Puesto ${rank} de ${cands.length}</span><button type="button" data-pdf="one">Descargar PDF</button></div>`',
            '<button type="button" data-cvver="${sel}">Ver CV</button><button type="button" data-cvdl="${sel}">Descargar CV</button><button class="cta" type="button" data-pdf="one">Descargar informe</button></div>`:`<div class="solohead"><span class="muted" style="flex:1">Puesto ${rank} de ${cands.length}</span><button type="button" data-cvver="${sel}">Ver CV</button><button type="button" data-cvdl="${sel}">Descargar CV</button><button type="button" data-pdf="one">Descargar informe</button></div>`')
    s=rep(s,'async function savePDF(kind){',r'''function cvPdf(i){const c=cands[i];if(!c)return null;const nm=BLIND?alias(i):c.name;
 if(!BLIND&&c.file instanceof Blob)return{blob:c.file,name:`CV - ${nm}.pdf`,orig:true};
 const J=window.jspdf?.jsPDF;if(!J)throw new Error("El generador de PDF no cargó. Recargá la página e intentá de nuevo.");
 const d=new J({unit:"mm",format:"a4"}),M=18,Wd=210,Hd=297;let y=20;
 d.setFont("helvetica","bold");d.setFontSize(16);d.text(PT(nm),M,y);y+=7;d.setFont("helvetica","normal");d.setFontSize(9);d.setTextColor(110,110,110);
 for(const l of d.splitTextToSize(PT(`CV leído por NUVORA · ${c.src||""}${BLIND?" · modo ciego: sin nombre":""}. NUVORA oculta datos que no sirven para evaluar (DNI, edad, estado civil, domicilio).`),Wd-2*M)){d.text(l,M,y);y+=4.5}
 y+=4;d.setTextColor(30,30,30);d.setFontSize(10.5);
 for(const par of String(c.text||"").split(/\n/)){const ls=par.trim()?d.splitTextToSize(PT(par),Wd-2*M):[""];for(const l of ls){if(y>Hd-16){d.addPage();y=18}d.text(l,M,y);y+=5}}
 return{blob:d.output("blob"),name:`CV - ${nm}.pdf`,orig:false}}
function cvDownload(x){const a=document.createElement("a");a.href=URL.createObjectURL(x.blob);a.download=x.name.replace(/[\\/:*?"<>|]/g,"");document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000)}
document.addEventListener("click",e=>{const v=e.target.closest("[data-cvver],[data-cvdl]");if(!v)return;if(ROLE()==="lider")return;let x;try{x=cvPdf(+(v.dataset.cvver??v.dataset.cvdl))}catch(err){return oops(err.message)}if(!x)return;
 if(v.dataset.cvdl!=null){cvDownload(x);legalLog(user?.email||"","descarga-cv:"+x.name);return}
 const u=URL.createObjectURL(x.blob);$("rtitle").textContent=x.name.replace(/\.pdf$/,"");$("rsrc").textContent=x.orig?"El PDF original que cargaste.":"Armado con el texto que leyó NUVORA"+(BLIND?", sin el nombre (modo ciego).":".");
 $("rbody").innerHTML=`<iframe src="${u}" title="CV en PDF" style="width:100%;height:min(70vh,820px);border:0;border-radius:12px;background:#fff"></iframe>`;$("rnote").textContent=BLIND?"Con el modo ciego prendido, el CV sale sin el nombre. Apagalo si necesitás el PDF original.":"Si se lo pasás a otra persona, recordá que tiene datos personales del candidato.";
 $("ract").innerHTML="";const b=document.createElement("button");b.type="button";b.className="cta";b.textContent="Descargar CV";b.onclick=()=>{cvDownload(x);legalLog(user?.email||"","descarga-cv:"+x.name)};$("ract").append(b);openModal("reader")});
async function savePDF(kind){''')
    s=rep(s,'.dbask{display:grid;','body[data-role=lider] :is([data-cvver],[data-cvdl]){display:none!important}\n.dbask{display:grid;')
    open(f,"w",encoding="utf-8").write(s)
    print("ok",f)

# (p2) nombre de archivo sin acentos
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,'a.download=x.name.replace(/[\\\\/:*?"<>|]/g,"");','a.download=x.name.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").replace(/[\\\\/:*?"<>|]/g,"");');open(f,"w",encoding="utf-8").write(s)

# (p3) sin la palabra PDF en lo que ve la persona
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,'"El PDF original que cargaste."','"El CV original que cargaste."');s=rep(s,'Apagalo si necesitás el PDF original.','Apagalo si necesitás el CV original.');open(f,"w",encoding="utf-8").write(s)

# (p4) "Ver CV" dibuja las páginas con pdf.js (anda también dentro de Claude)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,'$("rbody").innerHTML=`<iframe src="${u}" title="CV en PDF" style="width:100%;height:min(70vh,820px);border:0;border-radius:12px;background:#fff"></iframe>`;','$("rbody").innerHTML=`<div class="cvpages" style="max-height:min(70vh,820px);overflow:auto;display:grid;gap:10px;background:var(--soft);padding:10px;border-radius:12px"><p class="muted">Abriendo el CV…</p></div>`;(async()=>{const box=$("rbody").querySelector(".cvpages");try{const L=window.pdfjsLib;if(!L)throw 0;const pdf=await L.getDocument({data:new Uint8Array(await x.blob.arrayBuffer())}).promise;box.innerHTML="";const w=Math.min(720,box.clientWidth-20);for(let n=1;n<=Math.min(pdf.numPages,10);n++){const pg=await pdf.getPage(n);const v0=pg.getViewport({scale:1}),sc=w/v0.width*(devicePixelRatio||1),vp=pg.getViewport({scale:sc});const cv=document.createElement("canvas");cv.width=vp.width;cv.height=vp.height;cv.style.cssText="width:100%;background:#fff;border-radius:8px;box-shadow:var(--sh)";box.append(cv);await pg.render({canvasContext:cv.getContext("2d"),viewport:vp}).promise}}catch{box.innerHTML=`<iframe src="${u}" title="CV" style="width:100%;height:min(66vh,800px);border:0;background:#fff"></iframe>`}})();');open(f,"w",encoding="utf-8").write(s)

# (p5) en modo ciego el CV armado oculta también mail, teléfono y links
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,'for(const l of d.splitTextToSize(PT(`CV leído por NUVORA · ${c.src||""}${BLIND?" · modo ciego: sin nombre":""}.','for(const l of d.splitTextToSize(PT(`CV leído por NUVORA${BLIND?" · modo ciego: sin nombre ni datos de contacto":" · "+(c.src||"")}.');s=rep(s,'for(const par of String(c.text||"").split(/\\n/)){const ls=par.trim()?d.splitTextToSize(PT(par),Wd-2*M):[""];','const hide=t=>BLIND?t.replace(/[\\w.+-]+@[\\w-]+\\.[\\w.]+/g,"[dato oculto]").replace(/\\b(?:https?:\\/\\/)?(?:www\\.)?(?:github|linkedin|gitlab)\\.[a-z]+\\/\\S*/gi,"[dato oculto]").replace(/\\+?\\d[\\d\\s().-]{7,}\\d/g,"[dato oculto]"):t;\n for(const par of String(c.text||"").split(/\\n/)){const ls=par.trim()?d.splitTextToSize(PT(hide(par)),Wd-2*M):[""];');open(f,"w",encoding="utf-8").write(s)

# (p6) descargar el CV con el permiso de descargas de Claude cuando está
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read();s=rep(s,'function cvDownload(x){const a=document.createElement("a");','async function cvDownload(x){const fn=x.name.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"");const dlc=await window.claude?.use?.("downloads").catch(()=>null);if(dlc){try{await dlc.save({filename:fn,data:x.blob})}catch(e){if(e?.code!=="declined")oops("No se pudo descargar el CV. Probá de nuevo.")}return}const a=document.createElement("a");');open(f,"w",encoding="utf-8").write(s)
