# Base de datos también en Google Drive (Matias 2026-12-08: "que se guarde por ahora en un drive, en una carpeta").
# Cada CV que se guarda en la base se copia como .txt a la carpeta "TalentMatch - Base de datos" (dentro de TalentMatch).
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
JS=r'''
/* ===== Base de datos en Google Drive ===== */
const GDRIVE="Google Drive",DRIVE_DEF="1Wni_GLWsq2aPC7MTj2-CrpaiGJ02R7ei";
async function driveSave(doc){const m=await window.claude?.use?.("mcp").catch(()=>null);if(!m)return false;
 const k="tm-drivebase:"+(user?.email||"");const borrar=new Date(doc.savedAt);borrar.setMonth(borrar.getMonth()+12);
 const body=`TalentMatch · Base de datos de candidatos\nCandidato: ${doc.name}\nBúsqueda: ${doc.puesto||"-"}\nGuardado: ${new Date(doc.savedAt).toLocaleString("es-AR")} por ${doc.consent?.by||"-"}\nConsentimiento del candidato: sí\nBorrar el: ${borrar.toLocaleDateString("es-AR")} (12 meses)\n\n===== CV =====\n${doc.text}`;
 const subir=parentId=>m.callTool(GDRIVE,"create_file",{title:`${doc.name} - ${new Date(doc.savedAt).toISOString().slice(0,10)}.txt`,textContent:body,contentMimeType:"text/plain",disableConversionToGoogleType:true,parentId},{cache:false});
 try{await subir(ls.get(k)||DRIVE_DEF);return true}catch(e){
  try{const r=await m.callTool(GDRIVE,"create_file",{title:"TalentMatch - Base de datos",contentMimeType:"application/vnd.google-apps.folder"},{cache:false});const id=(r?.payload??r)?.id;if(!id)return false;ls.set(k,id);await subir(id);return true}catch{return false}}}
'''
rep('async function poolSave(c,auto){',JS+'async function poolSave(c,auto){')
rep('await st.put(id,doc);c.poolId=id;legalLog(user?.email||"","guarda-cv-base:"+c.name);poolItems.push({id,...doc});render();if(!auto)say(`¡Guardado! ${c.name} ya está en la base de datos para futuras búsquedas.`,"happy")}',
    'await st.put(id,doc);c.poolId=id;legalLog(user?.email||"","guarda-cv-base:"+c.name);poolItems.push({id,...doc});render();const enDrive=await driveSave(doc);if(!auto)say(`¡Guardado! ${c.name} ya está en la base de datos para futuras búsquedas${enDrive?" y en tu carpeta de Drive “TalentMatch - Base de datos”":""}.`,"happy");else if(!enDrive&&!driveWarned){driveWarned=true;info("Los CV quedan en la base de TalentMatch. Para copiarlos también a tu Drive, conectá Google Drive.")}}')
rep('async function poolSave(c,auto){','let driveWarned=false;\nasync function poolSave(c,auto){')
open(p,"w",encoding="utf-8").write(s);print("ok")
