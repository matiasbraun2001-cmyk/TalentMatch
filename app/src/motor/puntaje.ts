/* Motor de TalentMatch, separado del prototipo (template.html, <script id="engine">) el 2026-12-08.
   Mismo código, ahora en módulos y con tipos. */
import { CATS, PREST_RX, SOFT_CAP, SOFT_EVAL } from "./datos";
import { expCal, years } from "./experiencia";
import { has, norm } from "./texto";
import type { AreaId, Busqueda, CV, EstadoItem, EstadoReq, Pesos, Req, Resultado, ResultadoArea } from "./tipos";

/** Candidatos de la búsqueda actual: los usa el bonus de cursos (solo para quien se destaca). */
let poolFn: () => CV[] = () => [];
export function setPool(fn: () => CV[]){poolFn=fn}
const getPool=()=>poolFn()||[];

/* Dónde aparece cada requisito en el CV: con experiencia o proyecto (acreditada), solo mencionada (declarada) o en parte (parcial). */
export function evidenceText(text: string): string{const n=norm(text);const lines=n.split(/\n/);let on=false;const out: string[]=[];
 const H=/^\s*(educacion|formacion|estudios|cursos|certificaciones|habilidades|conocimientos|idiomas|aptitudes|sobre mi|perfil|referencias|datos personales|contacto)\b/;
 for(const l of lines){if(/^\s*(experiencia|proyectos|logros|trayectoria|antecedentes laborales)\b/.test(l)&&l.trim().length<45){on=true;continue}if(on&&H.test(l)&&l.trim().length<45)on=false;if(on)out.push(l)}
 return out.join("\n")}
export function reqState(r: Req,txt: string,ev: string): EstadoReq|null{
 if(r.custom){const toks=r.toks??[];const tot=toks.length;const hit=toks.filter(x=>x.test(txt)).length;const hitE=toks.filter(x=>x.test(ev)).length;
  const full=tot<=2?hit===tot:hit/tot>=.6;if(full)return (tot<=2?hitE===tot:hitE/tot>=.6)?"acreditada":"declarada";return hit>=1&&tot>=2?"parcial":null}
 if(!r.ts.some(t=>has(t,txt)))return null;return r.ts.some(t=>has(t,ev))?"acreditada":"declarada"}
export const ST_V: Record<EstadoReq, number>={acreditada:1,declarada:.85,parcial:.5};
/* P3 (2026-12-08): dice dominar todo sin mostrarlo, o usa tecnologías muy viejas que la búsqueda no pide. */
export const OVERCLAIM_RX=/(experto|experta|especialista|dominio|domino) (en )?(todas las tecnologias|todos los lenguajes|cualquier tecnologia|todo el stack|todas las herramientas)|todas las tecnologias del mercado|se de todo|sabe de todo/;
export const OLDTECH: [string, RegExp][]=[["PHP 5",/\bphp ?[345]\b/],["jQuery",/\bjquery\b/],["Subida por FTP",/\bftp\b/],["Visual Basic 6",/\b(vb ?6|visual basic 6)\b/],["Flash",/\b(adobe |macromedia )?flash\b/],["Internet Explorer",/\binternet explorer\b/]];
export const OVER_F=.6,OLD_PEN=.05;
/* Escala 1 a 10 (calibración 2026-12-08): 10 x la proporción del área, mínimo 1, de a medio punto. */
export const nota10=(s: number)=>Math.max(1,Math.round(Math.max(0,Math.min(1,s))*20)/2);
export const n10=(s: number)=>nota10(s).toLocaleString("es-AR")+"/10";
export const notaTot=(t: number)=>(Math.max(10,Math.min(100,t))/10).toLocaleString("es-AR",{maximumFractionDigits:1});
export function analyzeBase(cv: CV,search: Busqueda,W: Pesos): Resultado{
 const txt=norm(cv.text);const res={name:cv.name,areas:{}} as Resultado;const areas: Partial<Record<AreaId, ResultadoArea>>={};res.areas=areas as Record<AreaId, ResultadoArea>;let evT="";const wsum=Object.values(W).reduce((a,b)=>a+b,0)||1;
 for(const c of CATS){
  if(c.id==="exp"){const y=years(cv.text);const ec=expCal(cv.text,search.target,search.area||"gen");const s=ec?ec.score:Math.min(1,y/search.target);res.years=y;res.expRot=!!ec?.rot;res.expTipo=ec?.tipo||"";areas.exp={score:s,matched:[],missing:ec?.rot?["Varios trabajos de menos de un año"]:[],extra:[],states:[]};continue}
  const req=search.req[c.id]??[];const matched: string[]=[],missing: string[]=[],states: EstadoItem[]=[];let got=0,tot=0;const ev=evT||(evT=evidenceText(cv.text));
  for(const r of req){tot+=r.w;const st=reqState(r,txt,ev);
   if(st){got+=r.w*ST_V[st];matched.push(r.label)}else missing.push(r.label);
   states.push({label:r.label,st:st?(c.id==="soft"&&st!=="parcial"?"a validar":st):"falta",ex:r.w>=1,kind:r.kind||"",cat:c.id})}
  const area=search.area||"gen";
  const extra=(c.id==="tec"||c.id==="edu"?c.terms.filter(t=>t.r?t.r.includes(area):c.id==="edu"):(req.length?[]:c.terms)).filter(t=>!req.some(r=>r.ts.includes(t))&&has(t,txt)).map(t=>t[0]);
  let s: number=tot?Math.min(1,got/tot+.05*extra.length):Math.min(1,(extra.length)/3);
  if(c.id==="soft"){const ev: Record<string, number>=cv.softEval||{};const vals=SOFT_EVAL.map(([k])=>+ev[k]||0).filter(v=>v>0);
   if(vals.length){res.softCV=s;s=vals.reduce((a,b)=>a+b,0)/vals.length/5;res.softConf=vals.length}else{res.softCV=s;s=Math.min(s,SOFT_CAP);res.softConf=0}}
  if(c.id==="tec"){res.over=OVERCLAIM_RX.test(txt);const sn=norm(search.raw||"");res.oldTech=(search.area||"gen")==="sis"?OLDTECH.filter(([,rx])=>rx.test(txt)&&!rx.test(sn)).map(([l])=>l):[];
   if(res.over){s*=OVER_F;missing.push("Dice dominar todo sin mostrarlo (a validar)")}
   if(res.oldTech.length){s=Math.max(0,s-OLD_PEN);missing.push("Tecnologías viejas: "+res.oldTech.join(", "))}}
  areas[c.id]={score:s,matched,missing,extra,states};
 }
 res.parts=CATS.map(c=>({id:c.id,v:W[c.id]/wsum*100*res.areas[c.id].score}));
 res.prest=PREST_RX.test(txt);/* D4: el prestigio de la institución no suma ni resta (decisión de Matias, recomendación de Laura) */
 res.total=Math.round(res.parts.reduce((a,p)=>a+p.v,0));
 res.cursos=coursesOf(cv.text);
 const allT=Object.values(search.req).flat().flatMap(r=>r.ts);res.cursosRel=res.cursos.filter(l=>{const n=norm(l);return allT.some(t=>has(t,n))});
 return res;
}
/* Cursos y capacitaciones adicionales: no entran en la comparación base (que es igual para todos);
   suman como diferencial, hasta +5, solo para quienes se destacan (a 10 puntos o menos del mejor). */
export const COURSE_RX=/\b(curso|cursos|certificaci[oó]n|certificad[oa]|certified|bootcamp|capacitaci[oó]n|diplomatura|workshop|taller)\b/i;
export const DEGREE_RX=/\b(licenciatura|ingenier[ií]a|tecnicatura|carrera|universidad|secundari[oa]|bachiller)\b/i;
export function coursesOf(text: string): string[]{const out: string[]=[];for(const l of String(text).split(/\n/)){const s=l.replace(/^[\s•·\-*]+/,"").trim();if(s.length<6||s.length>160)continue;if(COURSE_RX.test(s)&&!DEGREE_RX.test(s)&&!/^(cursos|certificaciones|capacitaciones)\s*:?\s*$/i.test(s))out.push(s.slice(0,90))}return [...new Set(out)].slice(0,10)}
export const BONUS_MAX=5,STANDOUT=10;
export let baseMemo=new WeakMap<Busqueda, Map<string, Resultado>>();
export function baseOf(cv: CV,search: Busqueda,W: Pesos): Resultado{let m=baseMemo.get(search);if(!m){m=new Map();baseMemo.set(search,m)}const k=JSON.stringify(W)+"|"+(search.area||"")+"|"+cv.name+"|"+cv.text.length+"|"+cv.text.slice(0,80)+"|"+JSON.stringify(cv.softEval||{});let r=m.get(k);if(!r){r=analyzeBase(cv,search,W);if(m.size>400)m.clear();m.set(k,r)}return r}
export function analyze(cv: CV,search: Busqueda,W: Pesos): Resultado{
 const r=baseOf(cv,search,W);const pool=getPool();
 const inPool=pool.some(c=>c===cv||(c.name===cv.name&&c.text===cv.text));
 if(!inPool||pool.length<2)return{...r,bonus:0,destaca:false};
 const best=Math.max(...pool.map(c=>baseOf(c,search,W).total));const destaca=r.total>=best-STANDOUT;
 const rel=(r.cursosRel||[]).length,otros=r.cursos.length-rel;const bonus=destaca?Math.min(BONUS_MAX,Math.round(rel+otros*.25)):0;
 return{...r,parts:bonus?[...r.parts,{id:"bonus",v:bonus}]:r.parts,total:Math.min(100,r.total+bonus),base:r.total,bonus,destaca};
}
export function candName(text: string,fallback: string): string{
 for(const l of text.split(/\n/).slice(0,8)){const s=l.trim();if(s.length>3&&s.length<40&&!/[\d@·|:]/.test(s)&&/^(\p{Lu}[\p{L}'-]+\s?){2,4}$/u.test(s))return s}
 return fallback;
}

