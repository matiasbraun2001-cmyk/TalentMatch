// @vitest-environment node
import { readFileSync } from "node:fs";
import fx from "../motor/__tests__/fixtures/prototipo-2026-12-08.json";
import { analyze, areaById, armarBusqueda, setPool, type Pesos } from "../motor";
import { leerArchivo } from "../lector";
import { informePDF } from "../pdf";

/* En Node, pdf.js necesita la ruta real del worker (en el navegador la da Vite). */
vi.mock("pdfjs-dist/legacy/build/pdf.worker.min.mjs?url", () => ({ default: new URL("../../node_modules/pdfjs-dist/legacy/build/pdf.worker.min.mjs", import.meta.url).href }));

const archivo = (nombre: string, tipo: string, datos: Uint8Array) => ({ name: nombre, type: tipo, size: datos.length, arrayBuffer: async () => datos.buffer, text: async () => new TextDecoder().decode(datos) }) as unknown as File;

describe("etapa 3", () => {
  it("lee un CV en PDF y puntúa igual que el prototipo", async () => {
    const pdf = new Uint8Array(readFileSync(new URL("./fixtures/CV_B_Tomas_Quiroga.pdf", import.meta.url)));
    const t = await leerArchivo(archivo("CV_B_Tomas_Quiroga.pdf", "application/pdf", pdf));
    expect(t).toMatch(/Tom[aá]s Quiroga/);
    const b = armarBusqueda(fx.puesto, fx.req, fx.area);
    setPool(() => []);
    const r = analyze({ name: "T", text: t }, b, { ...(areaById(fx.area) as { w: Pesos }).w });
    expect(r.total).toBe(79); // sin bonus de cursos, igual que la prueba de sesgo del prototipo
  });
  it("rechaza archivos que no son PDF ni TXT, o que dicen ser PDF y no lo son", async () => {
    await expect(leerArchivo(archivo("cv.docx", "application/msword", new Uint8Array([1, 2])))).rejects.toThrow(/solo PDF o TXT/);
    await expect(leerArchivo(archivo("cv.pdf", "application/pdf", new TextEncoder().encode("hola mundo")))).rejects.toThrow(/no parece un PDF/);
  });
  it("arma el PDF del informe", () => {
    const b = armarBusqueda(fx.puesto, fx.req, fx.area);
    setPool(() => fx.cands);
    const r = analyze(fx.cands[1], b, { ...(areaById(fx.area) as { w: Pesos }).w });
    const blob = informePDF(r, "Candidato B", fx.puesto, ["tec", "soft", "apt", "edu", "exp"], true);
    expect(blob.size).toBeGreaterThan(2000);
  });
});
