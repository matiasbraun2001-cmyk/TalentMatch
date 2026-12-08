/* Tipos públicos del motor. Los módulos internos todavía no están tipados (// @ts-nocheck): es la etapa 3. */
export type AreaId = "tec" | "soft" | "apt" | "edu" | "exp";
export type Pesos = Record<AreaId, number>;
export interface CV { name: string; text: string; softEval?: Record<string, number> }
export interface ResultadoArea { score: number; matched: string[]; missing: string[]; extra: string[] }
export interface Resultado {
  name: string;
  total: number;
  base?: number;
  bonus: number;
  areas: Record<AreaId, ResultadoArea>;
  parts: { id: string; v: number }[];
  years: number;
  cursos: string[];
}
export interface Busqueda { area: string; target: number; req: Record<string, unknown[]>; raw: string }
/** Un término del detector: [nombre, sinónimo1, sinónimo2, …] con sus expresiones ya armadas. `r` = rubros donde aplica. */
export type Termino = string[] & { rx?: RegExp[]; rxS?: RegExp[]; r?: string[] };
