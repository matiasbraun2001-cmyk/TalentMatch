import { jsPDF } from "jspdf";
import { CATS, nota10, type AreaId, type Resultado } from "./motor";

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
