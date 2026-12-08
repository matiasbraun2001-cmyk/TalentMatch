// Arma la versión web del prototipo NUVORA para Vercel: el MISMO prototipo (prototipo/talentmatch.html),
// más dos scripts que lo conectan al servidor (prototipo/servidor/antes.js y despues.js).
// Salida: app/dist-prototipo/ (index.html, lib/, servidor/, subir-cv.html)
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const app = join(dirname(fileURLToPath(import.meta.url)), "..");
const raiz = join(app, "..");
const out = join(app, "dist-prototipo");
rmSync(out, { recursive: true, force: true });
mkdirSync(join(out, "servidor"), { recursive: true });

let html = readFileSync(join(raiz, "prototipo", "talentmatch.html"), "utf8");
// antes.js va antes de todo; despues.js va DENTRO del bloque principal del prototipo ({ ... }),
// porque ahí viven sus funciones y variables (fuera del bloque no se pueden tocar).
const antes = '<script src="servidor/antes.js"></script>\n<script src="lib/supabase.js"></script>';
const i = html.indexOf("<script");
const ini = html.indexOf("<script>\n{\nconst $=");
const fin = ini < 0 ? -1 : html.indexOf("\n}\n</script>", ini);
if (i < 0 || ini < 0 || fin < 0) throw new Error("No encontré dónde insertar los scripts en el prototipo");
const despues = readFileSync(join(raiz, "prototipo", "servidor", "despues.js"), "utf8");
html = html.slice(0, fin) + "\n/* ===== Conexión con el servidor (prototipo/servidor/despues.js) ===== */\n" + despues + html.slice(fin);
html = html.slice(0, i) + antes + "\n" + html.slice(i);
writeFileSync(join(out, "index.html"), html);

cpSync(join(raiz, "prototipo", "lib"), join(out, "lib"), { recursive: true });
cpSync(join(app, "node_modules", "@supabase", "supabase-js", "dist", "umd", "supabase.js"), join(out, "lib", "supabase.js"));
cpSync(join(raiz, "prototipo", "servidor"), join(out, "servidor"), { recursive: true });
cpSync(join(raiz, "backend", "publico", "subir-cv.html"), join(out, "subir-cv.html"));
console.log("Prototipo listo en", out);
