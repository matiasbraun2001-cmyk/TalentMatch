import { jsPDF } from "jspdf";
import { CATS, nota10, type AreaId, type Resultado } from "./motor";
import type { Marco } from "./marco";

/* Informe individual en PDF. El nombre que llega ya viene con modo ciego aplicado. */
const PT = (s: string) => String(s ?? "").replace(/[“”«»]/g, '"').replace(/[‘’]/g, "'").replace(/[–—]/g, "-").replace(/…/g, "...").replace(/[^\x09\x0A\x0D\x20-\x7E\xA0-\xFF]/g, "");

export function informePDF(r: Resultado, nombre: string, puesto: string, areas: readonly AreaId[], verTotal: boolean): Blob {
  const d = new jsPDF({ unit: "mm", format: "a4" });
  const M = 16, W = 210 - 2 * M;
  let y = 14;
  d.setFillColor(47, 93, 70); d.rect(0, 0, 210, 22, "F");
  d.setTextColor(255, 255, 255); d.setFont("helvetica", "bold"); d.setFontSize(15); d.text("TalentMatch", M, 14);
  d.setTextColor(36, 31, 46); y = 34;
  d.setFontSize(18); d.text(PT(nombre), M, y); y += 7;
  d.setFont("helvetica", "normal"); d.setFontSize(10); d.setTextColor(94, 87, 79); d.text(PT(puesto), M, y); y += 10;
  d.setTextColor(36, 31, 46);
  if (verTotal) { d.setFont("helvetica", "bold"); d.setFontSize(28); d.text(String(r.total), M, y + 6); d.setFontSize(11); d.setFont("helvetica", "normal"); d.text(PT(`/100  ·  ${(r.total / 10).toLocaleString("es-AR", { maximumFractionDigits: 1 })}/10`), M + 18, y + 6); y += 16; }
  const cats = CATS as { id: AreaId; short: string }[];
  for (const id of areas) {
    const a = r.areas[id], c = cats.find((x) => x.id === id)!;
    d.setFontSize(10); d.setFont("helvetica", "normal"); d.text(PT(c.short), M, y);
    const x = M + 38, w = W - 38 - 20;
    d.setFillColor(238, 231, 217); d.roundedRect(x, y - 3.2, w, 4, 2, 2, "F");
    if (a.score > 0) { d.setFillColor(47, 93, 70); d.roundedRect(x, y - 3.2, Math.max(4, w * Math.min(1, a.score)), 4, 2, 2, "F"); }
    d.setFont("helvetica", "bold"); d.text(PT(`${nota10(a.score).toLocaleString("es-AR")}/10`), M + W, y, { align: "right" }); y += 5;
    const det = [a.matched.length ? "Tiene: " + a.matched.join(", ") : "", a.missing.length ? "Falta: " + a.missing.join(", ") : ""].filter(Boolean).join(" · ");
    if (det) { d.setFont("helvetica", "normal"); d.setFontSize(8.5); d.setTextColor(94, 87, 79); const L = d.splitTextToSize(PT(det), W); d.text(L, M, y); y += L.length * 4 + 3; d.setTextColor(36, 31, 46); }
    y += 2;
  }
  d.setFontSize(8); d.setTextColor(94, 87, 79);
  d.text(d.splitTextToSize(PT(`Generado por TalentMatch el ${new Date().toLocaleDateString("es-AR")}. El puntaje mide lo que dice el CV frente a la búsqueda; es una recomendación y no reemplaza la entrevista ni la decisión de una persona.`), W), M, 285);
  return d.output("blob");
}

export function descargar(blob: Blob, nombre: string) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = nombre;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

/** Marco comparativo entre candidatos en PDF. Lleva quién revisó el ranking y cuándo. */
export function marcoPDF(m: Marco, puesto: string, revisor: string): Blob {
  const d = new jsPDF({ unit: "mm", format: "a4" });
  const M = 16, W = 210 - 2 * M;
  let y = 0;
  const head = () => { d.setFillColor(47, 93, 70); d.rect(0, 0, 210, 22, "F"); d.setTextColor(255, 255, 255); d.setFont("helvetica", "bold"); d.setFontSize(15); d.text("TalentMatch", M, 14); d.setTextColor(36, 31, 46); y = 32; };
  const need = (h: number) => { if (y + h > 280) { d.addPage(); head(); } };
  const h1 = (t: string) => { need(12); d.setFont("helvetica", "bold"); d.setFontSize(16); d.text(PT(t), M, y); y += 8; };
  const h2 = (t: string) => { need(10); y += 2; d.setFont("helvetica", "bold"); d.setFontSize(12); d.setTextColor(47, 93, 70); d.text(PT(t), M, y); d.setTextColor(36, 31, 46); y += 6; };
  const p = (t: string, o: { muted?: boolean; bold?: boolean; indent?: number } = {}) => {
    d.setFont("helvetica", o.bold ? "bold" : "normal"); d.setFontSize(9.5); if (o.muted) d.setTextColor(94, 87, 79);
    for (const l of d.splitTextToSize(PT(t), W - (o.indent ?? 0))) { need(5); d.text(l, M + (o.indent ?? 0), y); y += 4.6; }
    d.setTextColor(36, 31, 46); y += 1;
  };
  head();
  h1("Marco comparativo entre candidatos");
  p(`${puesto} · Ranking revisado por ${revisor} el ${new Date().toLocaleString("es-AR", { dateStyle: "medium", timeStyle: "short" })}.`, { muted: true });
  h2("Ranking");
  m.filas.forEach((f, k) => p(`${k + 1}. ${f.nombre}: ${f.total}/100 · ${f.categoria} · Técnicos ${f.notas.tec} · Blandas ${f.notas.soft} · Competencias ${f.notas.apt} · Formación ${f.notas.edu} · Experiencia ${f.notas.exp} (de 10)`));
  h2("Comparación de a pares");
  for (const x of m.pares) {
    p(`${x.arriba} sobre ${x.abajo} por ${x.diferencia} puntos.`, { bold: true });
    if (x.ganaArriba.length) p(`Gana ${x.arriba} en: ${x.ganaArriba.join("; ")}.`, { indent: 4 });
    if (x.ganaAbajo.length) p(`${x.abajo} es mejor en: ${x.ganaAbajo.join("; ")}.`, { indent: 4 });
    if (x.puedeInvertirse) p(x.puedeInvertirse, { indent: 4 });
  }
  h2("Qué aporta cada uno al equipo");
  for (const x of m.perfiles) {
    p(x.nombre, { bold: true });
    p(`Aporte: ${x.aporte.join("; ")}.`, { indent: 4 });
    p(`Riesgo: ${x.riesgo.length ? x.riesgo.join("; ") : "Nada importante."}`, { indent: 4 });
    p(`Cómo acompañarlo: ${x.acompanar}`, { indent: 4 });
  }
  const n = d.getNumberOfPages();
  for (let i = 1; i <= n; i++) { d.setPage(i); d.setFontSize(7.5); d.setTextColor(94, 87, 79); d.text(d.splitTextToSize(PT("Recomendación hecha con el puntaje y la evidencia de cada CV, revisada por una persona. No reemplaza la entrevista ni la decisión de quien contrata. Contiene datos personales: compartir solo con quien decide."), W), M, 287); }
  return d.output("blob");
}
