import type { JSX } from "react";
import { CATS } from "../motor";

/* Torta con flechas, igual que el prototipo (patch-2026-12-08s): cada porción con su nombre y valor, más "Le falta". */
const COLORES = ["#0F4D47", "#00B4A6", "#7C9CFF", "#D4AF7C", "#C9AE84", "#1B2347"]; // marca NUVORA (mismos colores que el prototipo) // técnicos, blandas, competencias, formación, experiencia, cursos
const nf = (v: number) => v.toLocaleString("es-AR", { maximumFractionDigits: 1 });

interface Parte { id: string; v: number }
interface Etiqueta { m: number; t: string; v: number; right: boolean; y: number }

export function Torta({ partes, total }: { partes: Parte[]; total: number }) {
  const R = 80, cx = 240, cy = 140, W0 = 480, H0 = 280;
  const cats = CATS as { id: string; short: string }[];
  const segs = [
    ...partes.map((p, i) => ({ v: p.v, c: COLORES[i] ?? COLORES[5], t: cats.find((c) => c.id === p.id)?.short ?? "Cursos" })),
    { v: Math.max(0, 100 - total), c: "var(--linea)", t: "Le falta" },
  ];
  let a = -Math.PI / 2;
  const formas: JSX.Element[] = [];
  const labs: Etiqueta[] = [];
  segs.forEach((s, k) => {
    if (s.v <= 0.05) return;
    const b = a + (s.v / 100) * 2 * Math.PI;
    if (s.v >= 99.95) formas.push(<circle key={k} cx={cx} cy={cy} r={R} fill={s.c} />);
    else {
      const L = b - a > Math.PI ? 1 : 0;
      formas.push(<path key={k} d={`M${cx},${cy} L${cx + R * Math.cos(a)},${cy + R * Math.sin(a)} A${R},${R} 0 ${L} 1 ${cx + R * Math.cos(b)},${cy + R * Math.sin(b)} Z`} fill={s.c} stroke="var(--tarjeta)" strokeWidth={2} />);
    }
    const m = (a + b) / 2;
    labs.push({ m, t: s.t, v: s.v, right: Math.cos(m) >= 0, y: cy + (R + 16) * Math.sin(m) });
    a = b;
  });
  for (const lado of [true, false]) {
    const g = labs.filter((l) => l.right === lado).sort((x, y) => x.y - y.y);
    for (let k = 0; k < g.length; k++) g[k].y = Math.max(g[k].y, k ? g[k - 1].y + 22 : 14);
    if (g.length && g[g.length - 1].y > H0 - 12) {
      g[g.length - 1].y = H0 - 12;
      for (let k = g.length - 2; k >= 0; k--) g[k].y = Math.min(g[k].y, g[k + 1].y - 22);
    }
  }
  return (
    <svg className="torta" viewBox={`0 0 ${W0} ${H0}`} role="img" aria-label={"Composición del puntaje: " + labs.map((l) => `${l.t} ${nf(l.v)}`).join(", ")}>
      <defs>
        <marker id="tortaFlecha" viewBox="0 0 8 8" refX="1" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M8,0 L0,4 L8,8 z" fill="var(--suave)" />
        </marker>
      </defs>
      {formas}
      {labs.map((l, k) => {
        const x0 = cx + R * Math.cos(l.m), y0 = cy + R * Math.sin(l.m), x1 = cx + (R + 10) * Math.cos(l.m), y1 = cy + (R + 10) * Math.sin(l.m);
        const ex = l.right ? cx + R + 16 : cx - R - 16, tx = l.right ? ex + 6 : ex - 6;
        return (
          <g key={k}>
            <path d={`M${x0.toFixed(1)},${y0.toFixed(1)} L${x1.toFixed(1)},${y1.toFixed(1)} L${ex},${l.y.toFixed(1)}`} fill="none" stroke="var(--suave)" strokeWidth={1.3} markerStart="url(#tortaFlecha)" />
            <text x={tx} y={(l.y + 4.5).toFixed(1)} textAnchor={l.right ? "start" : "end"} fontSize={16} fill="var(--tinta)">
              <tspan fontWeight={700}>{l.t}</tspan> <tspan fill="var(--suave)">{nf(l.v)}</tspan>
            </text>
          </g>
        );
      })}
    </svg>
  );
}
