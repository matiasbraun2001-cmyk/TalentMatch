/* Motor de TalentMatch, separado del prototipo (template.html, <script id="engine">) el 2026-12-08.
   Mismo código, ahora en módulos y con tipos. */
import { CATS } from "./datos";
import { has, hitT, norm } from "./texto";
import type { Busqueda, Req, Termino } from "./tipos";

type Seccion = "ex" | "des" | "resp" | "req" | "con" | "edu" | "skip" | "";
interface ItemAviso { text: string; sec: Seccion; line?: string }
export interface AvisoLeido { puesto: string; items: ItemAviso[]; resp: string[] }

export function parseSearch(text: string): Busqueda{
 const lines=norm(text).split(/\n/);const req: Record<string, Req[]>={};
 for(const c of CATS){req[c.id]=[];if(c.id==="exp")continue;
  for(const t of c.terms){let w=0;for(const l of lines)if(hitT(t,l))w=Math.max(w,/deseable|se valora|valorad[oa] pero|suma(?:n)? pero/.test(l)?.5:1);if(w)req[c.id].push({label:t[0],w,ts:[t]})}
  for(const g of norm(text).replace(/\n/g," ").matchAll(/\(([^)]*\bo\b[^)]*)\)/g)){const inG=req[c.id].filter(r=>has(r.ts[0],g[1]));if(inG.length>1){req[c.id]=req[c.id].filter(r=>!inG.includes(r));req[c.id].push({label:inG.map(r=>r.label).join(" o "),w:Math.max(...inG.map(r=>r.w)),ts:inG.map(r=>r.ts[0])})}}}
 const m=[...norm(text).matchAll(/(\d+)\s*(?:a\s*(\d+)\s*)?anos/g)];
 const target=m.length?Math.max(1,...m.map(x=>+(x[2]||x[1])).filter(n=>n<=15)):2;
 return{req,target,raw:text,area:""};
}
/* ---- Lectura del aviso por secciones: excluyentes, deseables, conocimientos, responsabilidades ---- */
export const OFF_STOP=new Set("de del la las los el en y o u con para por un una uno al a se que su sus como manejo conocimiento conocimientos dominio experiencia experiencias anos ano minimo minima excluyente excluyentes deseable deseables valorable requisito requisitos nivel avanzado avanzada intermedio intermedia basico basica buen buena buenos buenas manejar saber capacidad habilidad habilidades tener contar poseer indispensable preferentemente similar similares afines afin tareas puesto etc otros otras areas area excelente solidos solida solido comprobable comprobada demostrable lo las tu sus mas muy bien".split(" "));
export const OFF_H: [RegExp, Seccion][]=[[/excluyente|indispensable|imprescindible|obligatori/,"ex"],[/deseable|se valora|valoramos|valorable|plus|sumara|suma /,"des"],[/^(responsabilidades|tareas|funciones|principales tareas|que vas a hacer|tu dia a dia|mision del puesto|rol)\b/,"resp"],[/^(requisitos|requerimientos|requisito|lo que buscamos|que buscamos|buscamos|perfil buscado|perfil requerido|perfil|competencias|habilidades|aptitudes)\b/,"req"],[/^(conocimientos|conocimientos tecnicos|herramientas|tecnologias|stack|sistemas)\b/,"con"],[/^(formacion|estudios|educacion|titulo)\b/,"edu"],[/^(experiencia)\b/,"req"],[/^(ofrecemos|beneficios|condiciones|que ofrecemos|modalidad|lugar de trabajo|horario|sobre nosotros|quienes somos|la empresa|acerca de|postulate|como postularte)\b/,"skip"]];
export function offTokens(t: string): string[]{return [...new Set((norm(t).match(/[a-z0-9#+.]+/g)||[]).map(w=>w.replace(/[.]+$/,"")).filter(w=>w.length>=3&&!OFF_STOP.has(w)&&!/^\d+$/.test(w)))].slice(0,6)}
export function tokRx(w: string): RegExp{const st=w.length>5?w.slice(0,w.length-2):w;return new RegExp("(?:^|[^a-z0-9])"+st.replace(/[.*+?^${}()|[\]\\\/]/g,"\\$&")+"[a-z0-9]*","m")}
export const EDU_RX=/\b(titulo|licenciad|licenciatura|carrera|universitari|terciari|tecnicatura|graduad|estudiante|matricula|posgrado|maestria|doctorado|secundario completo|profesorado|residencia)/;
export function parseOffer(text: string): AvisoLeido{
 const out: AvisoLeido={puesto:"",items:[],resp:[]};let sec: Seccion="";const lines=String(text||"").split(/\n/);
 for(const raw of lines){const l=raw.replace(/^[\s•·\-*–—>\d.)]+/,"").trim();if(!l)continue;const n=norm(l);
  const pm=n.match(/^(puesto|cargo|posicion|vacante|busqueda)\s*:\s*(.+)$/);if(pm&&!out.puesto){out.puesto=l.slice(l.indexOf(":")+1).trim().slice(0,80);continue}
  const caps=l.length<70&&/[A-ZÁÉÍÓÚÑ]{3}/.test(l)&&l===l.toUpperCase();
  let isH: readonly [RegExp|null, Seccion]|undefined|false=(l.length<60&&(/:$/.test(l)||caps||!/[.,;]/.test(l)))&&OFF_H.find(([r])=>r.test(n.replace(/^\W+/,"")));
  if(!isH&&caps)isH=[null,"skip"];
  if(isH){sec=isH[1];const rest=l.includes(":")?l.slice(l.indexOf(":")+1).trim():"";if(!rest)continue;
   for(const part of rest.split(/,|;| y (?=[a-záéíóúñ])/))if(part.trim().length>1)out.items.push({text:part.trim(),sec});continue}
  if(!sec||sec==="skip")continue;if(sec==="resp"){out.resp.push(l);continue}
  const parts=l.split(/,|;| y (?=[a-záéíóúñ])/).map(x=>x.trim()).filter(Boolean);
  if(parts.length>1&&parts.every(x=>x.split(/\s+/).length<=4)&&(sec==="con"||/^(conocimientos?|manejo|dominio)\b/.test(n))){for(const x of parts)out.items.push({text:x.replace(/^(conocimientos? (de|en)|manejo de|dominio de)\s+/i,""),sec,line:n})}
  else out.items.push({text:l,sec,line:n})}
 if(!out.puesto){const f=lines.map(x=>x.trim()).find(x=>x.length>3&&x.length<70&&!/:$/.test(x));if(f&&!OFF_H.some(([r])=>r.test(norm(f))))out.puesto=f}
 return out}
export function offerScope(text: string): string{let sec: Seccion="";const out: string[]=[];for(const raw of String(text||"").split(/\n/)){const l=raw.replace(/^[\s•·\-*–—>\d.)]+/,"").trim();const n=norm(l);
  const caps=l.length<70&&/[A-ZÁÉÍÓÚÑ]{3}/.test(l)&&l===l.toUpperCase();let h: readonly [RegExp|null, Seccion]|undefined|false|""=l&&(l.length<60&&(/:$/.test(l)||caps||!/[.,;]/.test(l)))&&OFF_H.find(([r])=>r.test(n.replace(/^\W+/,"")));if(!h&&caps)h=[null,"skip"];
  if(h){sec=h[1];if(sec!=="skip")out.push(raw);continue}if(sec==="skip")continue;out.push(sec==="des"&&!/deseable/i.test(raw)?raw+" (deseable)":raw)}return out.join("\n")}
export function offerReqs(text: string,s: Busqueda): Busqueda{const o=parseOffer(text);const known=CATS.flatMap(c=>c.terms);
 for(const it of o.items){const n=norm(it.text);if(n.length<3||n.length>160)continue;
  const ln=it.line||n;const ex=/excluyente|indispensable|imprescindible|obligatori/.test(ln)?true:/deseable|se valora|valorable|plus/.test(ln)?false:it.sec==="des"?false:true;
  if(known.some(t=>has(t,n))){continue}
  const toks=offTokens(it.text);if(!toks.length)continue;
  const lab=it.text.replace(/\(?(excluyente|deseable|indispensable|valorable)\)?/ig,"").replace(/\s+/g," ").trim().replace(/[.:;]+$/,"");if(!lab)continue;
  const cat=EDU_RX.test(n)||it.sec==="edu"?"edu":CATS[1].terms.some(t=>has(t,n))||/\b(capacidad de|habilidad para|actitud|vocacion|predisposicion|trato|orientacion a|atencion al (cliente|publico))/.test(n)?"soft":CATS[2].terms.some(t=>has(t,n))?"apt":"tec";
  const label=(lab[0].toUpperCase()+lab.slice(1)).slice(0,60);if(s.req[cat].some(r=>norm(r.label)===norm(label)))continue;
  const t=[label] as Termino;t.rx=[];s.req[cat].push({label,w:ex?1:.5,ts:[t],toks:toks.map(tokRx),ex,custom:1,kind:it.sec==="con"?"herr":""})}
 s.resp=o.resp;s.offerPuesto=o.puesto;return s}
