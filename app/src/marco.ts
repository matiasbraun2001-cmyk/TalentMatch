/* Marco comparativo entre candidatos (pedido de Matias, 2026-12-08), con la estructura de los criterios de Paula:
   ranking con categoría, comparación de a pares, y por candidato aporte, riesgo y cómo acompañarlo.
   Sin IA: todo sale del puntaje y de la evidencia del CV. La parte con IA se suma cuando vuelva. */
import { CATS, nota10, type AreaId, type Pesos, type Resultado } from "./motor";

const AREAS: AreaId[] = ["tec", "soft", "apt", "edu", "exp"];
const nombreArea = (id: AreaId) => (CATS as { id: AreaId; short: string }[]).find((c) => c.id === id)!.short;

export const categoria = (total: number) => (total >= 78 ? "Coincidencia alta" : total >= 55 ? "Coincidencia media" : "Coincidencia baja");

export interface FilaMarco { i: number; nombre: string; total: number; categoria: string; notas: Record<AreaId, number> }
export interface Par { arriba: string; abajo: string; diferencia: number; ganaArriba: string[]; ganaAbajo: string[]; puedeInvertirse: string | null }
export interface Perfil { nombre: string; aporte: string[]; riesgo: string[]; acompanar: string }
export interface Marco { filas: FilaMarco[]; pares: Par[]; perfiles: Perfil[] }

export function armarMarco(rs: Resultado[], nombres: string[], pesos: Pesos): Marco {
  const orden = rs.map((_, i) => i).sort((a, b) => rs[b].total - rs[a].total);
  const porPeso = [...AREAS].sort((a, b) => pesos[b] - pesos[a]);
  const filas = orden.map((i) => ({
    i, nombre: nombres[i], total: rs[i].total, categoria: categoria(rs[i].total),
    notas: Object.fromEntries(AREAS.map((a) => [a, nota10(rs[i].areas[a].score)])) as Record<AreaId, number>,
  }));
  const pares: Par[] = [];
  for (let k = 0; k + 1 < filas.length; k++) {
    const A = filas[k], B = filas[k + 1], ra = rs[A.i], rb = rs[B.i];
    const dif = (a: AreaId) => A.notas[a] - B.notas[a];
    const ganaArriba = porPeso.filter((a) => dif(a) >= 1).map((a) => {
      const ev = ra.areas[a].matched.filter((m) => !rb.areas[a].matched.includes(m)).slice(0, 3);
      return `${nombreArea(a)} (${fmt(A.notas[a])} contra ${fmt(B.notas[a])})${ev.length ? ": " + ev.join(", ") : ""}`;
    });
    const ganaAbajo = porPeso.filter((a) => dif(a) <= -1).map((a) => {
      const ev = rb.areas[a].matched.filter((m) => !ra.areas[a].matched.includes(m)).slice(0, 3);
      return `${nombreArea(a)} (${fmt(B.notas[a])} contra ${fmt(A.notas[a])})${ev.length ? ": " + ev.join(", ") : ""}`;
    });
    const diferencia = A.total - B.total;
    const fuerteAbajo = porPeso.find((a) => dif(a) <= -2);
    const puedeInvertirse = diferencia <= 10 && fuerteAbajo
      ? `La diferencia es chica (${diferencia} puntos). Si el equipo necesita reforzar ${nombreArea(fuerteAbajo).toLowerCase()}, ${B.nombre} podría quedar primero.`
      : null;
    pares.push({ arriba: A.nombre, abajo: B.nombre, diferencia, ganaArriba, ganaAbajo, puedeInvertirse });
  }
  const perfiles = filas.map((f) => {
    const r = rs[f.i];
    const fuertes = AREAS.filter((a) => f.notas[a] >= 8).sort((a, b) => f.notas[b] - f.notas[a]);
    const debiles = porPeso.filter((a) => f.notas[a] <= 5);
    const aporte = fuertes.map((a) => `${nombreArea(a)}${r.areas[a].matched.length ? ": " + r.areas[a].matched.slice(0, 3).join(", ") : ""}`);
    const riesgo = debiles.map((a) => `${nombreArea(a)} (${fmt(f.notas[a])}/10)${r.areas[a].missing.length ? ": falta " + r.areas[a].missing.slice(0, 3).join(", ") : ""}`);
    const blandasSinProbar = f.notas.soft <= 4;
    const acompanar = debiles.includes("tec")
      ? "Brecha técnica grande: plan de formación y un mentor, o un rol vecino al puesto."
      : debiles.length
        ? `Acompañar en ${debiles.map((a) => nombreArea(a).toLowerCase()).join(" y ")} con pair programming o un mentor las primeras semanas.`
        : "Puede sumarse con poco acompañamiento.";
    return { nombre: f.nombre, aporte: aporte.length ? aporte : ["Sin áreas fuertes claras en el CV"], riesgo: [...riesgo, ...(blandasSinProbar ? ["Las blandas todavía no se probaron en la entrevista."] : [])], acompanar };
  });
  return { filas, pares, perfiles };
}

const fmt = (n: number) => n.toLocaleString("es-AR", { maximumFractionDigits: 1 });
