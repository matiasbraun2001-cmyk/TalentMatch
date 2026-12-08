/* Marca por empresa: colores, nombre, bienvenida y logo (solo con autorización del titular). Contraste AA obligatorio. */
export interface Marca { id: string; nombre: string; bienvenida: string; accion: string; tinta: string; acento: string; fondo: string; logo: string; logoAutorizado: boolean; base?: boolean }
export const MARCAS_BASE: Marca[] = [
  { id: "tm", nombre: "NUVORA", bienvenida: "¿Quién encaja mejor en tu equipo?", accion: "#0F4D47", tinta: "#1F1F24", acento: "#00B4A6", fondo: "#F4EEE3", logo: "", logoAutorizado: false, base: true },
  { id: "azul", nombre: "Banco azul (ejemplo)", bienvenida: "Selección de talento", accion: "#0F4C9C", tinta: "#072146", acento: "#2DCCCD", fondo: "#F4F7FB", logo: "", logoAutorizado: false, base: true },
  { id: "rojo", nombre: "Banco rojo (ejemplo)", bienvenida: "Encontrá a la persona indicada", accion: "#C8102E", tinta: "#3A0B12", acento: "#F2A900", fondo: "#FBF6F5", logo: "", logoAutorizado: false, base: true },
];
const rgb = (h: string) => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const lum = (h: string) => { const c = rgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
export const contraste = (a: string, b: string) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const oscurecer = (h: string, f: number) => "#" + rgb(h).map((v) => Math.round(v * f).toString(16).padStart(2, "0")).join("");
export const hexOk = (v: string) => /^#[0-9a-f]{6}$/i.test(v || "");

/** Problemas de la marca. Si hay alguno, no se puede aplicar. */
export function revisarMarca(m: Marca): string[] {
  const p: string[] = [];
  if (m.nombre.trim().length < 2) p.push("Poné el nombre de la empresa.");
  for (const [k, v] of [["botones", m.accion], ["marca", m.tinta], ["acento", m.acento], ["fondo", m.fondo]] as const) if (!hexOk(v)) p.push(`El color de ${k} tiene que ser como #0F4D47.`);
  if (p.length) return p;
  const r1 = contraste(m.accion, "#ffffff"), r2 = contraste(m.tinta, m.fondo), r3 = contraste(m.tinta, "#ffffff");
  const f = (n: number) => n.toFixed(1).replace(".", ",");
  if (r1 < 4.5) p.push(`El texto blanco sobre los botones tiene contraste ${f(r1)}:1 (mínimo 4,5:1). Oscurecé el color de botones.`);
  if (r2 < 4.5) p.push(`El color de marca sobre el fondo tiene contraste ${f(r2)}:1 (mínimo 4,5:1).`);
  if (r3 < 4.5) p.push(`El color de marca sobre blanco tiene contraste ${f(r3)}:1 (mínimo 4,5:1).`);
  if (lum(m.fondo) < 0.6) p.push("El fondo tiene que ser claro.");
  if (m.logo && !m.logoAutorizado) p.push("Para usar el logo, marcá que tenés autorización del titular de la marca.");
  return p;
}
export function aplicarMarca(m: Marca, raiz: HTMLElement = document.documentElement) {
  const s = raiz.style;
  if (m.id === "tm") { for (const k of ["--accion", "--accion-h", "--accion-texto", "--marca", "--acento", "--fondo"]) s.removeProperty(k); return; }
  s.setProperty("--accion", m.accion); s.setProperty("--accion-h", oscurecer(m.accion, 0.85)); s.setProperty("--accion-texto", "#fff"); s.setProperty("--acento", m.acento);
  // En modo oscuro se mantienen la tinta y el fondo oscuros para que se pueda leer.
  s.setProperty("--marca", `light-dark(${m.tinta}, #F7F4EE)`); s.setProperty("--fondo", `light-dark(${m.fondo}, #0E1226)`);
}
const CLAVE = "tm-app-marcas", ACTIVA = "tm-app-marca";
export function marcasGuardadas(): Marca[] {
  let s: Record<string, Marca> = {};
  try { s = JSON.parse(localStorage.getItem(CLAVE) || "{}"); } catch { /* vacío */ }
  return [...MARCAS_BASE.map((b) => ({ ...b, ...(s[b.id] || {}), id: b.id, base: true })), ...Object.values(s).filter((m) => m && !MARCAS_BASE.some((b) => b.id === m.id))];
}
export function guardarMarca(m: Marca) {
  let s: Record<string, Marca> = {};
  try { s = JSON.parse(localStorage.getItem(CLAVE) || "{}"); } catch { /* vacío */ }
  const { base: _b, ...resto } = m; void _b; s[m.id] = resto as Marca;
  localStorage.setItem(CLAVE, JSON.stringify(s)); localStorage.setItem(ACTIVA, m.id);
}
export const marcaActiva = () => marcasGuardadas().find((m) => m.id === localStorage.getItem(ACTIVA)) ?? MARCAS_BASE[0];
