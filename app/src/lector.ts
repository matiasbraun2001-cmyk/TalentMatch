/* Lectura de CV: TXT o PDF. pdf.js 5 va empaquetado (sin CDN). Esta versión ya no tiene el código de fuentes con eval
   que abría la CVE-2024-4367 (no existe la opción isEvalSupported ni "new Function" en el paquete). */
import workerUrl from "pdfjs-dist/legacy/build/pdf.worker.min.mjs?url";

const MAX_BYTES = 5 * 1024 * 1024;

export async function leerArchivo(f: File): Promise<string> {
  if (f.size > MAX_BYTES) throw new Error(`${f.name} pesa más de 5 MB.`);
  if (/\.(txt|md)$/i.test(f.name) || f.type === "text/plain") return f.text();
  if (!/\.pdf$/i.test(f.name) && f.type !== "application/pdf") throw new Error(`${f.name}: solo PDF o TXT.`);
  const buf = new Uint8Array(await f.arrayBuffer());
  if (String.fromCharCode(...buf.slice(0, 5)) !== "%PDF-") throw new Error(`${f.name} no parece un PDF.`);
  const pdfjs = await import("pdfjs-dist/legacy/build/pdf.mjs");
  pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;
  const pdf = await pdfjs.getDocument({ data: buf, enableXfa: false }).promise;
  let t = "";
  for (let p = 1; p <= pdf.numPages; p++) {
    const tc = await (await pdf.getPage(p)).getTextContent();
    t += tc.items.map((i) => ("str" in i ? i.str + (i.hasEOL ? "\n" : " ") : "")).join("") + "\n";
  }
  if (t.trim().length < 30) throw new Error(`${f.name} no tiene texto (¿es una foto escaneada?). Pegá el texto del CV.`);
  return t;
}
