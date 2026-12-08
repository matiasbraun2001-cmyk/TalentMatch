/* Motor de TalentMatch, separado del prototipo (template.html, <script id="engine">) el 2026-12-08.
   Mismo código, ahora en módulos y con tipos (etapa 3). */

import type { Termino } from "./tipos";

export const norm=(s: string)=>s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase().replace(/[–—]/g,"-");
export const rx=(s: string)=>{const pre=s.endsWith("*");const b=(pre?s.slice(0,-1):s).replace(/[.*+?^${}()|[\]\\\/]/g,"\\$&");return new RegExp("(?:^|[^a-z0-9#+.])"+b+(pre?"[a-z]*":"(?![a-z0-9#+])"),"m")};
export let PS_AREA="gen";
/** Rubro con el que se leen los sinónimos (lo fija la pantalla al cambiar de búsqueda). */
export function setPsArea(a: string){PS_AREA=a}
export const hitT=(t: Termino,l: string)=>((t.r&&PS_AREA!=="gen"&&!t.r.includes(PS_AREA)?t.rxS:t.rx) ?? []).some((r: RegExp)=>r.test(l));
export const has=(t: Termino,txt: string)=>(t.rx ?? []).some((r: RegExp)=>r.test(txt));
