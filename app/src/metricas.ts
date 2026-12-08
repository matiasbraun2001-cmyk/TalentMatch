/* Métricas de la búsqueda: cuánto tarda la app y cuánto avanzó el proceso. Meta de Matias: 15 s por CV (hoy, a mano, 1 min 30 s). */
import type { Proceso } from "./proceso";
export const META_SEG_POR_CV = 15;
export const MANUAL_SEG_POR_CV = 90;
export interface Carga { cvs: number; ms: number }
export function resumenMetricas(cargas: Carga[], procesos: Proceso[], rankingMs: number) {
  const cvs = cargas.reduce((a, c) => a + c.cvs, 0), ms = cargas.reduce((a, c) => a + c.ms, 0);
  const segPorCv = cvs ? ms / 1000 / cvs : 0;
  return {
    candidatos: procesos.length,
    segPorCv, cumpleMeta: cvs > 0 && segPorCv <= META_SEG_POR_CV,
    ahorroMin: cvs ? Math.max(0, (MANUAL_SEG_POR_CV - segPorCv) * cvs / 60) : 0,
    rankingMs,
    agendadas: procesos.filter((p) => p.entrevista).length,
    aceptadas: procesos.filter((p) => p.entrevista?.google?.respuesta === "accepted").length,
    conEvalTec: procesos.filter((p) => p.evalTec).length,
    aprobadosLider: procesos.filter((p) => p.vb?.estado === "aprobado").length,
    devoluciones: procesos.filter((p) => p.devolucion).length,
  };
}
