/* Motor de TalentMatch, separado del prototipo (template.html, <script id="engine">) el 2026-12-08.
   Mismo código, ahora en módulos y con tipos (etapa 3). */

import { norm } from "./texto";

export const MON: Record<string, number>={ene:0,feb:1,mar:2,abr:3,may:4,jun:5,jul:6,ago:7,sep:8,set:8,oct:9,nov:10,dic:11};
export function expCal(text: string,target: number,area: string): { score: number; rot: boolean; tipo: string } | null{
 const n=norm(text);const lines=n.split(/\n/);let on=false,sec=[];
 const H=/^\s*(educacion|formacion|estudios|cursos|certificaciones|habilidades|conocimientos|proyectos|idiomas|aptitudes|sobre mi|perfil|referencias)\b/;
 for(const l of lines){if(/^\s*experiencia\b/.test(l)&&l.trim().length<40){on=true;continue}if(on&&H.test(l)&&l.trim().length<45)on=false;if(on)sec.push(l)}
 const t=sec.join("\n");if(!t)return null;const now=new Date(),cur=now.getFullYear()*12+now.getMonth();
 const R=/(?:\b(ene|feb|mar|abr|may|jun|jul|ago|sep|set|oct|nov|dic)[a-z]*\.?\s+)?((?:19|20)\d{2})\s*(?:-|a|al|hasta)\s*(?:(ene|feb|mar|abr|may|jun|jul|ago|sep|set|oct|nov|dic)[a-z]*\.?\s+)?((?:19|20)\d{2}|actualidad|presente|hoy|actual)(\s*\((\d+)\s*mes)?/g;
 const sis=area==="sis";const by: Record<string, number>={dev:0,vec:0,inf:0};let cortos=0,jobs=0;
 for(const m of t.matchAll(R)){const a=+m[2]*12+(m[1]?MON[m[1]]:0);const b=/\d/.test(m[4])?+m[4]*12+(m[3]?MON[m[3]]:0):cur;let mo=m[6]?+m[6]:Math.max(0,b-a);if(!mo&&b===a)mo=6;
  const head=t.slice(Math.max(0,m.index-200),m.index).split("\n").slice(-2).join(" ");jobs++;if(mo<12)cortos++;
  const k=/freelance|independiente|voluntari|ad honorem|contribuidor|codigo abierto|open source|mentor|pasant|practica|becari/.test(head)?"inf":sis&&/soporte|mesa de ayuda|help ?desk|tecnic[oa] de|tester|\bqa\b|calidad/.test(head)?"vec":"dev";by[k]+=mo/12}
 if(!jobs)return null;const tg=Math.max(1,target||2);const CAP: Record<string, number>={dev:1,vec:.6,inf:.5};
 let sc=Math.max(...Object.keys(by).map(k=>Math.min(CAP[k],by[k]/tg)));const rot=cortos>=3;if(rot)sc=Math.min(sc,.4);
 return{score:sc,rot,tipo:Object.keys(by).sort((x,y)=>by[y]-by[x])[0]}}
export function years(text: string): number{
 const n=norm(text);const lines=n.split(/\n/);let on=false,sec=[];
 const H=/^\s*(educacion|formacion|estudios|cursos|certificaciones|habilidades|conocimientos|proyectos|idiomas|aptitudes|sobre mi|perfil|referencias)\b/;
 for(const l of lines){if(/^\s*experiencia\b/.test(l)&&l.trim().length<40){on=true;continue}if(on&&H.test(l)&&l.trim().length<45)on=false;if(on)sec.push(l)}
 const now=new Date(),cur=now.getFullYear()*12+now.getMonth();let months=0;
 const R=/(?:\b(ene|feb|mar|abr|may|jun|jul|ago|sep|set|oct|nov|dic)[a-z]*\.?\s+)?((?:19|20)\d{2})\s*(?:-|a|al|hasta)\s*(?:(ene|feb|mar|abr|may|jun|jul|ago|sep|set|oct|nov|dic)[a-z]*\.?\s+)?((?:19|20)\d{2}|actualidad|presente|hoy|actual)/g;
 for(const m of sec.join("\n").matchAll(R)){const a=+m[2]*12+(m[1]?MON[m[1]]:0);const b=/\d/.test(m[4])?+m[4]*12+(m[3]?MON[m[3]]:0):cur;if(b>a)months+=b-a}
 let y=months/12;const said=[...n.matchAll(/(\d+)\s*anos(?: y medio)? (?:de experiencia|en )/g)].map(x=>+x[1]);
 if(!sec.length&&said.length)y=Math.max(...said);
 return Math.min(15,Math.round(y*10)/10);
}
