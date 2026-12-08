// Prueba en un navegador real del prototipo publicado (app/dist-prototipo) contra el Supabase real, con datos ficticios.
// La corre punta-a-punta.sh con los usuarios de prueba que crea (y después borra).
import { createServer } from "node:http";
import { readFileSync, existsSync, statSync } from "node:fs";
import { join, extname } from "node:path";
import { chromium } from "playwright";

const E = process.env, DIR = E.NV_DIST, PUERTO = 4173;
const tipos = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml" };
const srv = createServer((q, r) => {
  let f = join(DIR, decodeURIComponent(q.url.split(/[?#]/)[0]));
  if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
  if (!existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { "Content-Type": tipos[extname(f)] || "application/octet-stream" }); r.end(readFileSync(f));
}).listen(PUERTO);

let ok = 0, mal = 0;
const chequear = (n, c) => { if (c) { ok++; console.log("✔ " + n); } else { mal++; console.log("✘ " + n); } };
const nav = await chromium.launch();
const errores = [];
async function entrar(mail, pass) {
  const ctx = await nav.newContext(); const p = await ctx.newPage();
  p.on("pageerror", (e) => errores.push(e.message));
  await p.goto(`http://localhost:${PUERTO}/`);
  await p.fill("#lmail", mail); await p.fill("#lpass", pass); await p.check("#lterms"); await p.click("#lgo");
  return p;
}
try {
  let p = await entrar(E.NV_MAIL_RRHH, "contraseña-mala");
  await p.waitForFunction(() => /no coinciden/.test(document.querySelector("#lerr")?.textContent || "") || !document.querySelector("#alertbox")?.hidden, null, { timeout: 15000 }).catch(() => {});
  chequear("Contraseña mala: no entra", await p.evaluate(() => !document.body.dataset.role));
  chequear("No aparecen los usuarios de prueba", await p.evaluate(() => getComputedStyle(document.querySelector("#login .demo")).display === "none"));
  await p.context().close();

  p = await entrar(E.NV_MAIL_RRHH, E.NV_PASS);
  await p.waitForFunction(() => document.body.dataset.role === "rrhh", null, { timeout: 20000 });
  chequear("RR. HH. entra con el rol que da el servidor", true);
  await p.waitForFunction(() => window.NV && NV.cands.length >= 5 && !NV.cola, null, { timeout: 30000 });
  chequear("Se ve el prototipo con los CV de ejemplo", await p.evaluate(() => NV.cands.length >= 5));
  await p.waitForFunction(() => NV.cands.some((c) => c.src === "link de subida") && !NV.cola, null, { timeout: 30000 }).catch(() => {});
  chequear("Entran los CV que llegaron por el link", await p.evaluate(() => NV.cands.some((c) => c.src === "link de subida")));
  await p.waitForTimeout(4000); // autoguardado (2 s)
  const guardado = await p.evaluate(async () => (await NV.leer("actual")) || null);
  chequear("La búsqueda quedó guardada en el servidor (con el texto para RR. HH.)", guardado && guardado.cands.length === (await p.evaluate(() => NV.cands.length)) && guardado.cands.every((c) => c.text && c.res));
  const totalRrhh = await p.evaluate(() => NV.total(0));
  await p.context().close();

  p = await entrar(E.NV_MAIL_LIDER, E.NV_PASS);
  await p.waitForFunction(() => document.body.dataset.role === "lider", null, { timeout: 20000 });
  await p.waitForFunction(() => window.NV && NV.cands.length >= 5, null, { timeout: 20000 });
  chequear("El líder ve la misma búsqueda", true);
  chequear("El líder NO recibe el texto de los CV", await p.evaluate(() => NV.cands.every((c) => !c.text)));
  chequear("El líder ve el mismo puntaje que RR. HH.", (await p.evaluate(() => NV.total(0))) === totalRrhh);
  chequear("El líder no ve el botón de link para candidatos", await p.evaluate(() => document.querySelector("#nvlink").hidden));
  await p.context().close();
  chequear("Sin errores de JavaScript en la página", errores.length === 0);
  if (errores.length) console.log(errores.slice(0, 5).join("\n"));
} catch (e) {
  mal++; console.log("✘ Error en la prueba del navegador: " + e.message);
} finally {
  await nav.close(); srv.close();
}
console.log(`Navegador: ${ok} bien, ${mal} mal`);
process.exit(mal ? 1 : 0);
