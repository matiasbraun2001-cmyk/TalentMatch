import { META_SEG_POR_CV, resumenMetricas, type Carga } from "../metricas";
import type { Proceso } from "../proceso";

const f = (n: number, d = 1) => n.toLocaleString("es-AR", { maximumFractionDigits: d });
/** Métricas de la búsqueda: tiempo por CV contra la meta de 15 s, y cómo avanza el proceso. */
export function Metricas({ cargas, procesos, rankingMs }: { cargas: Carga[]; procesos: Proceso[]; rankingMs: number }) {
  const m = resumenMetricas(cargas, procesos, rankingMs);
  return (
    <section className="tarjeta" aria-labelledby="met-t">
      <h2 id="met-t">Métricas de la búsqueda</h2>
      <div className="kpis">
        <div><b>{m.segPorCv ? `${f(m.segPorCv)} s` : "—"}</b><span>por CV (meta {META_SEG_POR_CV} s){m.segPorCv ? (m.cumpleMeta ? " ✓" : " · arriba de la meta") : ""}</span></div>
        <div><b>{f(m.rankingMs, 0)} ms</b><span>para armar el ranking</span></div>
        <div><b>{m.ahorroMin ? `${f(m.ahorroMin)} min` : "—"}</b><span>ahorrados contra hacerlo a mano</span></div>
        <div><b>{m.candidatos}</b><span>candidatos</span></div>
        <div><b>{m.agendadas}</b><span>entrevistas agendadas{m.aceptadas ? ` · ${m.aceptadas} aceptadas` : ""}</span></div>
        <div><b>{m.conEvalTec}</b><span>técnicas evaluadas · {m.aprobadosLider} con visto bueno</span></div>
        <div><b>{m.devoluciones}</b><span>devoluciones preparadas</span></div>
      </div>
    </section>
  );
}
