import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# 1) interruptor en Configuración > Preferencias
rep('<h3>Modo de color</h3>','<h3>Chispa</h3><label class="cfgsw"><input type="checkbox" id="cfgchs"><span><b>Modo silencio de Chispa</b><span class="muted">Chispa no aparece nunca, ni para saludar. Si la necesitás, la encontrás en el botón "Chispa · Asistente" del menú.</span></span></label><h3>Modo de color</h3>')
# 2) say(): en silencio solo habla si la persona la abrió
rep('function say(text,mood="happy",acts=[]){if(window.__hola&&text!=="¡Hola!")return;','let CHS=false;try{CHS=JSON.parse(localStorage.getItem("tm-chispa-off")||"false")===true}catch{}\nfunction say(text,mood="happy",acts=[]){if(CHS&&$("chispa").hidden&&!window.__chCall)return;if(window.__hola&&text!=="¡Hola!")return;')
# al entrar no aparece
rep('$("chispa").hidden=false;window.__hola=true;','$("chispa").hidden=CHS;window.__hola=!CHS;')
# 3) al tocar el botón del menú aparece; al cerrar el mensaje se esconde de nuevo
rep('$("chbtn").onclick=()=>{if($("chispa").classList.contains("open")){$("cbub").hidden=true}else $("cbody").click()}','$("chbtn").onclick=()=>{if($("chispa").classList.contains("open")){$("cbub").hidden=true}else{window.__chCall=true;try{$("cbody").click()}finally{window.__chCall=false}}}')
rep('new MutationObserver(()=>{$("chispa").classList.toggle("open",!$("cbub").hidden)})','new MutationObserver(()=>{$("chispa").classList.toggle("open",!$("cbub").hidden);if(CHS&&$("cbub").hidden)$("chispa").hidden=true})')
# 4) interruptor
rep('$("cfgsndtest").onclick=()=>nvBeep(true);','$("cfgsndtest").onclick=()=>nvBeep(true);\n$("cfgchs").checked=CHS;$("cfgchs").onchange=e=>{CHS=e.target.checked;ls.set("tm-chispa-off",CHS);if(CHS){$("cbub").hidden=true;$("chispa").hidden=true}else if(user){$("chispa").hidden=false}};')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 08:10',s)
open(p,'w').write(s)
