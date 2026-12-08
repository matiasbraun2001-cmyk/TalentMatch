/* Tipos públicos del motor. Todos los módulos están tipados desde el 2026-12-08. */
export type AreaId = "tec" | "soft" | "apt" | "edu" | "exp";
export type Pesos = Record<AreaId, number>;
export interface CV { name: string; text: string; softEval?: Record<string, number> }
export type EstadoReq = "acreditada" | "declarada" | "parcial";
export interface EstadoItem { label: string; st: EstadoReq | "a validar" | "falta"; ex: boolean; kind: string; cat: string }
export interface ResultadoArea { score: number; matched: string[]; missing: string[]; extra: string[]; states?: EstadoItem[] }
/** Un requisito de la búsqueda. `custom` = salió del aviso y no está en el detector; se busca por `toks`. */
export interface Req { label: string; w: number; ts: Termino[]; toks?: RegExp[]; ex?: boolean; custom?: number; kind?: string }
export interface Resultado {
  name: string;
  total: number;
  base?: number;
  bonus: number;
  areas: Record<AreaId, ResultadoArea>;
  parts: { id: string; v: number }[];
  years: number;
  cursos: string[];
  cursosRel?: string[];
  destaca?: boolean;
  expRot?: boolean;
  expTipo?: string;
  softCV?: number;
  softConf?: number;
  over?: boolean;
  oldTech?: string[];
  prest?: boolean;
}
export interface Busqueda { area: string; target: number; req: Record<string, Req[]>; raw: string; resp?: string[]; offerPuesto?: string }
/** Un término del detector: [nombre, sinónimo1, sinónimo2, …] con sus expresiones ya armadas. `r` = rubros donde aplica. */
export type Termino = string[] & { rx?: RegExp[]; rxS?: RegExp[]; r?: string[] };
