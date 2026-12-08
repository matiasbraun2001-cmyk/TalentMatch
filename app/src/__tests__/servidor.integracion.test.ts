// @vitest-environment node
// Prueba contra el Supabase REAL, solo con datos ficticios. La corre backend/pruebas/punta-a-punta.sh,
// que crea la empresa y los usuarios de prueba, pasa sus datos por variables y después borra todo.
// Sin esas variables (por ejemplo en `npm test` local) no hay servidor contra el cual probar y se informa como omitida.
import { readFileSync } from "node:fs";
import { crearServidor } from "../servidor";

const E = process.env;
const hay = !!(E.NUVORA_URL && E.NUVORA_CLAVE && E.NUVORA_MAIL_RRHH && E.NUVORA_MAIL_LIDER && E.NUVORA_PASS);
const cfg = { url: E.NUVORA_URL ?? "", clave: E.NUVORA_CLAVE ?? "", paginaSubida: "https://ejemplo.test/subir-cv.html" };
const PDF = new URL("./fixtures/CV_B_Tomas_Quiroga.pdf", import.meta.url);

describe.skipIf(!hay)("servidor real (datos ficticios)", () => {
  let rrhh: ReturnType<typeof crearServidor>;
  let lider: ReturnType<typeof crearServidor>;
  beforeAll(() => {
    rrhh = crearServidor(cfg, async () => "Texto leído del PDF subido por el link (ficticio). React, SQL.");
    lider = crearServidor(cfg);
  });
  let bus = "";
  let candRrhh = "";

  it("login real con el rol de la empresa", async () => {
    await expect(rrhh.entrar(E.NUVORA_MAIL_RRHH!, "contraseña-mala")).rejects.toThrow(/no coinciden/);
    const s = await rrhh.entrar(E.NUVORA_MAIL_RRHH!, E.NUVORA_PASS!);
    expect(s.rol).toBe("rrhh");
    expect(s.empresa).toMatch(/E2E/);
  });

  it("crea la búsqueda la primera vez y después la reutiliza", async () => {
    const b = await rrhh.busquedaActual({ puesto: "Desarrollador/a Junior (ficticio)", requisitos: "React, SQL", area: "sis" });
    expect(b?.id).toBeTruthy();
    bus = b!.id;
    expect((await rrhh.busquedaActual({ puesto: "otra", requisitos: "", area: "sis" }))?.id).toBe(bus);
    await rrhh.guardarBusqueda(bus, { puesto: "Desarrollador/a Junior (ficticio) v2", requisitos: "React, SQL, Docker", area: "sis" });
    expect((await rrhh.busquedaActual({ puesto: "", requisitos: "", area: "sis" }))?.puesto).toMatch(/v2/);
  });

  it("RR. HH. no puede cambiar los pesos (los cambia admin o acceso completo)", async () => {
    await expect(rrhh.guardarBusqueda(bus, { puesto: "x", requisitos: "", area: "sis", pesos: { tec: 90, soft: 10, apt: 0, edu: 0, exp: 0 } })).rejects.toThrow();
  });

  it("RR. HH. sube un CV en PDF: archivo al depósito privado, texto a la tabla", async () => {
    const f = new File([readFileSync(PDF)], "cv.pdf", { type: "application/pdf" });
    candRrhh = await rrhh.subirCV(bus, "Tomás Quiroga (ficticio)", "Tomás Quiroga. React, Node, SQL, Git.", f);
    const lista = await rrhh.candidatos(bus);
    const c = lista.find((x) => x.id === candRrhh)!;
    expect(c.texto).toMatch(/React/);
    expect(c.archivo).toMatch(/\.pdf$/);
    await rrhh.guardarCompetencias(candRrhh, [
      { area: "tec", nombre: "React", estado: "declarada" },
      { area: "tec", nombre: "Docker", estado: "falta" },
      { area: "soft", nombre: "Trabajo en equipo", estado: "declarada" },
      { area: "apt", nombre: "Resolución de problemas", estado: "declarada" },
    ]);
  });

  it("CV que llega por el link: se lee el PDF y se guarda el texto", async () => {
    const link = await rrhh.crearLink(bus);
    const token = new URLSearchParams(link.split("#")[1]).get("t")!;
    expect(token).toMatch(/^[0-9a-f]{48}$/);
    const fd = new FormData();
    fd.set("token", token); fd.set("nombre", "Valentina Sosa (ficticia)"); fd.set("mail", "valentina.ficticia@nuvora.test");
    fd.set("acepta_busqueda", "si");
    fd.set("archivo", new File([readFileSync(PDF)], "cv.pdf", { type: "application/pdf" }));
    const r = await fetch(`${cfg.url}/functions/v1/subir-cv`, { method: "POST", body: fd });
    expect(r.status).toBe(200);
    const lista = await rrhh.candidatos(bus);
    const v = lista.find((x) => x.nombre === "Valentina Sosa (ficticia)")!;
    expect(v.fuente).toBe("link");
    expect(v.texto).toMatch(/leído del PDF/);
  });

  it("el líder ve técnicos y competencias, pero no la tabla, ni el CV, ni puede cargar", async () => {
    const s = await lider.entrar(E.NUVORA_MAIL_LIDER!, E.NUVORA_PASS!);
    expect(s.rol).toBe("lider");
    const v = await lider.vistaTecnica(bus);
    const t = v.find((x) => x.id === candRrhh)!;
    expect(t.tecnicas.map((x) => x.nombre).sort()).toEqual(["Docker", "React"]);
    expect(t.competencias.map((x) => x.nombre)).toEqual(["Resolución de problemas"]);
    expect(await lider.candidatos(bus)).toEqual([]);
    await expect(lider.subirCV(bus, "No debería", "texto")).rejects.toThrow();
    await expect(lider.crearLink(bus)).rejects.toThrow();
  });

  it("RR. HH. borra un candidato", async () => {
    await rrhh.borrarCandidato(candRrhh);
    expect((await rrhh.candidatos(bus)).some((x) => x.id === candRrhh)).toBe(false);
  });
});
