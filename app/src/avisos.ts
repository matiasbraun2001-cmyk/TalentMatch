/* Avisos por búsqueda (campanita): candidatos, descartables (coincidencia baja, los confirma RR. HH.), entrevistas agendadas y técnicas hechas. */
import type { Proceso } from "./proceso";
export interface ResumenBusqueda { puesto: string; candidatos: number; bajos: number; agendadas: number; tecnicas: number; aceptadas: number; at: number }
const CLAVE = "tm-app-avisos";
type Guardado = Record<string, { actual: ResumenBusqueda; visto?: ResumenBusqueda }>;
const leer = (): Guardado => { try { return JSON.parse(localStorage.getItem(CLAVE) || "{}"); } catch { return {}; } };
export function resumir(puesto: string, totales: number[], procesos: Proceso[]): ResumenBusqueda {
  return {
    puesto: puesto.trim() || "Búsqueda sin nombre", candidatos: totales.length, bajos: totales.filter((t, i) => t < 55 && !procesos[i]?.descartado).length,
    agendadas: procesos.filter((p) => p.entrevista).length, tecnicas: procesos.filter((p) => p.evalTec).length,
    aceptadas: procesos.filter((p) => p.entrevista?.google?.respuesta === "accepted").length, at: Date.now(),
  };
}
export function registrar(r: ResumenBusqueda) {
  const g = leer(); const prev = g[r.puesto];
  const igual = prev && (["candidatos", "bajos", "agendadas", "tecnicas", "aceptadas"] as const).every((k) => prev.actual[k] === r[k]);
  if (igual) return;
  g[r.puesto] = { actual: r, visto: prev?.visto }; localStorage.setItem(CLAVE, JSON.stringify(g));
}
export interface Aviso { puesto: string; lineas: { texto: string; nuevo: boolean }[]; nuevos: number; r: ResumenBusqueda }
export function avisos(): Aviso[] {
  return Object.values(leer()).sort((a, b) => b.actual.at - a.actual.at).map(({ actual: a, visto: v }) => {
    const l = (k: keyof ResumenBusqueda, texto: string) => ({ texto, nuevo: !!v ? (a[k] as number) > (v[k] as number) : (a[k] as number) > 0 });
    const lineas = [
      l("candidatos", `${a.candidatos} ${a.candidatos === 1 ? "candidato" : "candidatos"}`),
      ...(a.bajos ? [l("bajos", `${a.bajos} con coincidencia baja para revisar y descartar`)] : []),
      l("agendadas", `${a.agendadas} ${a.agendadas === 1 ? "entrevista agendada" : "entrevistas agendadas"}${a.aceptadas ? ` (${a.aceptadas} ${a.aceptadas === 1 ? "aceptó" : "aceptaron"})` : ""}`),
      l("tecnicas", `${a.tecnicas} ${a.tecnicas === 1 ? "entrevista técnica hecha" : "entrevistas técnicas hechas"}`),
    ];
    return { puesto: a.puesto, lineas, nuevos: lineas.filter((x) => x.nuevo).length, r: a };
  });
}
export function marcarVistos() { const g = leer(); for (const k of Object.keys(g)) g[k].visto = g[k].actual; localStorage.setItem(CLAVE, JSON.stringify(g)); }
