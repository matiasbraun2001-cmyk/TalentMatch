import { fireEvent, render, screen, within, cleanup } from "@testing-library/react";
import fx from "../motor/__tests__/fixtures/prototipo-2026-12-08.json";
import { analyze, areaById, armarBusqueda, setPool, type Pesos, type Resultado } from "../motor";
import { calSafe, devolucion, eventoGoogle, guardarEvalTec, ics, procesoVacio, validarEntrevista, type Entrevista } from "../proceso";
import { _reiniciar, crearEntrevista, fichaDe, guardarEnBase, listarBase, respuestaDe, usarAcceso } from "../google";
import { MARCAS_BASE, revisarMarca } from "../marca";
import { avisos, marcarVistos, registrar, resumir } from "../avisos";
import { resumenMetricas } from "../metricas";
import { App } from "../App";

const pesos = { ...(areaById(fx.area) as { w: Pesos }).w };
const rs = (() => { const b = armarBusqueda(fx.puesto, fx.req, fx.area); setPool(() => fx.cands); return fx.cands.map((c) => analyze(c, b, pesos) as Resultado); })();
const iv: Entrevista = { fecha: "2026-12-10", hora: "10:00", dur: 45, mod: "Videollamada", tipo: "tec", quien: "Ana", link: "", dir: "", notas: "Traé tu notebook\nPuntaje 84/100, va primero\nFlojo en SQL", mail: "cand@ejemplo.com" };

describe("proceso del candidato", () => {
  it("la evaluación del líder fija el visto bueno (y Con dudas no)", () => {
    const p = guardarEvalTec(procesoVacio(), { por: "lider@x", items: { React: 4 }, nivel: 4, res: "aprueba", com: "Bien" }, 1);
    expect(p.vb).toMatchObject({ estado: "aprobado", lider: "lider@x" });
    expect(guardarEvalTec(procesoVacio(), { por: "l", items: {}, nivel: 0, res: "dudas", com: "" }).vb).toBeUndefined();
    expect(guardarEvalTec(procesoVacio(), { por: "l", items: {}, nivel: 0, res: "no", com: "" }).vb?.estado).toBe("rechazado");
  });
  it("la invitación no lleva puntaje ni comentarios internos, y crea Meet si no hay link", () => {
    const p = { ...procesoVacio(), evalTec: { por: "l", at: 1, items: {}, nivel: 2, res: "dudas" as const, com: "Flojo en SQL" } };
    expect(calSafe(iv.notas, p)).toEqual({ texto: "Traé tu notebook", cortadas: 2 });
    const ev = eventoGoogle(iv, "Tomás", "Dev", p, "America/Argentina/Buenos_Aires");
    expect(ev.description).toContain("Traé tu notebook");
    expect(ev.description).not.toMatch(/84|SQL/);
    expect(ev.attendees[0].email).toBe("cand@ejemplo.com");
    expect(ev).toHaveProperty("conferenceData");
    expect(ev.start).toEqual({ dateTime: "2026-12-10T10:00:00", timeZone: "America/Argentina/Buenos_Aires" });
    expect(ics(iv, "Tomás", "Dev", p)).toContain("ATTENDEE;RSVP=TRUE:mailto:cand@ejemplo.com");
  });
  it("valida el formulario de la agenda", () => {
    expect(validarEntrevista({ ...iv, mail: "x" })).toMatch(/mail/);
    expect(validarEntrevista({ ...iv, mod: "Presencial", dir: "" })).toMatch(/dirección/);
    expect(validarEntrevista(iv)).toBe("");
  });
  it("arma la devolución según quedó / no quedó", () => {
    const t = devolucion(rs[1], "Tomás Quiroga", "Dev", "no", "rrhh");
    expect(t).toMatch(/^Hola, Tomás:/);
    expect(t).toContain("decidimos avanzar con otro perfil");
    expect(devolucion(rs[1], "Tomás Quiroga", "Dev", "si", "rrhh")).toContain("¡Felicitaciones!");
  });
});

describe("Google Calendar y Drive", () => {
  const llamadas: { url: string; init?: RequestInit }[] = [];
  beforeEach(() => {
    llamadas.length = 0; _reiniciar(); usarAcceso(async () => "tok");
    vi.stubGlobal("fetch", async (url: string, init?: RequestInit) => {
      llamadas.push({ url, init });
      const json = (o: unknown) => new Response(JSON.stringify(o), { status: 200 });
      if (url.includes("calendar") && init?.method === "POST") return json({ id: "e1", htmlLink: "https://www.google.com/calendar/event?eid=x", hangoutLink: "https://meet.google.com/abc", attendees: [{ email: "cand@ejemplo.com", responseStatus: "needsAction" }] });
      if (url.includes("calendar")) return json({ id: "e1", attendees: [{ email: "cand@ejemplo.com", responseStatus: "accepted" }] });
      if (url.includes("/upload/")) return json({ id: "f1", name: "Tomás.json" });
      if (url.includes("in%20parents") || url.includes("in parents")) return json({ files: [{ id: "f1", name: "Tomás.json", appProperties: { borrarEl: "2027-12-08" } }] });
      if (url.includes("drive/v3/files?q=")) return json({ files: [] });
      if (url.endsWith("drive/v3/files") && init?.method === "POST") return json({ id: "carpeta1" });
      return new Response("{}", { status: 404 });
    });
  });
  afterEach(() => { vi.unstubAllGlobals(); usarAcceso(null); });
  it("crea el evento invitando al candidato y lee si aceptó", async () => {
    const g = await crearEntrevista(iv, "Tomás", "Dev");
    expect(llamadas[0].url).toContain("sendUpdates=all");
    expect((llamadas[0].init?.headers as Record<string, string>).Authorization).toBe("Bearer tok");
    expect(g).toMatchObject({ id: "e1", invitado: true, meet: "https://meet.google.com/abc" });
    expect(await respuestaDe("e1", "cand@ejemplo.com")).toBe("accepted");
  });
  it("guarda el CV en la carpeta de Drive (la crea si no existe) y la lista", async () => {
    await guardarEnBase(fichaDe("Tomás", "CV de Tomás", "Dev", "rrhh@x", new Date("2026-12-08T12:00:00Z")));
    expect(llamadas.map((l) => l.init?.method ?? "GET")).toEqual(["GET", "POST", "POST"]);
    const cuerpo = String(llamadas[2].init?.body);
    expect(cuerpo).toContain('"parents":["carpeta1"]');
    expect(cuerpo).toContain('"borrarEl":"2027-12-08"');
    expect((await listarBase())[0].id).toBe("f1");
  });
});

describe("marca, avisos y métricas", () => {
  it("la marca exige contraste AA y autorización del logo", () => {
    expect(revisarMarca(MARCAS_BASE[0])).toEqual([]);
    expect(revisarMarca({ ...MARCAS_BASE[0], accion: "#F2D0A0" }).join(" ")).toMatch(/contraste/);
    expect(revisarMarca({ ...MARCAS_BASE[0], logo: "data:image/png;base64,x" }).join(" ")).toMatch(/autorización/);
  });
  it("avisa por búsqueda lo nuevo y lo deja de marcar al verlo", () => {
    localStorage.clear();
    registrar(resumir("Dev", [80, 40, 30], [procesoVacio(), { ...procesoVacio(), entrevista: iv }]));
    let a = avisos()[0];
    expect(a.r).toMatchObject({ candidatos: 3, bajos: 2, agendadas: 1, tecnicas: 0 });
    expect(a.nuevos).toBe(3);
    marcarVistos(); expect(avisos()[0].nuevos).toBe(0);
    registrar(resumir("Dev", [80, 40, 30, 90], [procesoVacio()]));
    a = avisos()[0]; expect(a.lineas.find((l) => l.nuevo)?.texto).toBe("4 candidatos");
  });
  it("calcula segundos por CV contra la meta de 15", () => {
    const m = resumenMetricas([{ cvs: 4, ms: 8000 }], [procesoVacio()], 12);
    expect(m.segPorCv).toBe(2); expect(m.cumpleMeta).toBe(true); expect(m.ahorroMin).toBeCloseTo(5.87, 1);
  });
});

describe("etapa 4 en pantalla", () => {
  const entrar = (mail: string) => {
    render(<App />);
    fireEvent.change(screen.getByLabelText("Mail"), { target: { value: mail } });
    fireEvent.click(screen.getByRole("checkbox"));
    fireEvent.click(screen.getByRole("button", { name: "Entrar" }));
  };
  beforeEach(() => localStorage.clear());
  afterEach(cleanup);
  it("RR. HH. agenda (sin Google avisa y ofrece .ics) y la franja lo cuenta", () => {
    entrar("rrhh@talentmatch.demo");
    fireEvent.click(screen.getByRole("button", { name: "Candidato B" }));
    fireEvent.click(screen.getByRole("button", { name: "Agendar entrevista" }));
    fireEvent.change(screen.getByLabelText("Mail del candidato"), { target: { value: "cand@ejemplo.com" } });
    fireEvent.click(screen.getByRole("button", { name: "Agendar" }));
    expect(screen.getByText(/ID de cliente de Google/)).toBeTruthy();
    expect(screen.getByRole("button", { name: "Bajar invitación .ics" })).toBeTruthy();
    const franja = screen.getByLabelText("Resumen por búsqueda");
    expect(within(franja).getByText(/Agendadas/).textContent).toBe("Agendadas: 1");
    expect(within(franja).getByText(/Candidatos/).textContent).toBe("Candidatos: 5");
    expect(screen.getByRole("button", { name: /Avisos: \d+ nuevos/ })).toBeTruthy();
  });
  it("el líder evalúa la técnica y da el visto bueno; el administrador solo mira", () => {
    entrar("lider@talentmatch.demo");
    fireEvent.click(screen.getByRole("button", { name: "Candidato B" }));
    expect(screen.queryByRole("button", { name: "Agendar entrevista" })).toBeNull();
    fireEvent.change(screen.getByLabelText("Resultado"), { target: { value: "aprueba" } });
    fireEvent.click(screen.getByRole("button", { name: "Guardar evaluación y visto bueno" }));
    expect(screen.getByText(/Guardé la evaluación técnica/)).toBeTruthy();
    cleanup();
    entrar("admin@talentmatch.demo");
    fireEvent.click(screen.getByRole("button", { name: "Candidato B" }));
    expect(screen.queryByRole("button", { name: "Agendar entrevista" })).toBeNull();
    expect(screen.queryByRole("button", { name: "No quedó" })).toBeNull();
    expect(screen.queryByText("Base de datos (Google Drive)")).toBeNull();
    expect(screen.getByRole("button", { name: "Empresa" })).toBeTruthy();
  });
  it("RR. HH. prepara la devolución con el mail para Gmail", () => {
    entrar("rrhh@talentmatch.demo");
    fireEvent.click(screen.getByRole("button", { name: "Candidato B" }));
    fireEvent.click(screen.getByRole("button", { name: "No quedó" }));
    expect((screen.getByLabelText("Asunto") as HTMLInputElement).value).toMatch(/^Gracias por participar/);
    const abrir = vi.fn(); vi.stubGlobal("open", abrir);
    fireEvent.click(screen.getByRole("button", { name: "Enviar por Gmail" }));
    expect(screen.getByText(/mail válido/)).toBeTruthy();
    fireEvent.change(screen.getAllByLabelText("Mail del candidato").at(-1)!, { target: { value: "c@ej.com" } });
    fireEvent.click(screen.getByRole("button", { name: "Enviar por Gmail" }));
    expect(abrir.mock.calls[0][0]).toContain("mail.google.com");
    vi.unstubAllGlobals();
  });
});

describe("descarte confirmado por una persona", () => {
  afterEach(cleanup);
  it("sugiere coincidencia baja y descarta solo con el botón (y se puede deshacer)", () => {
    localStorage.clear();
    render(<App />);
    fireEvent.change(screen.getByLabelText("Mail"), { target: { value: "rrhh@talentmatch.demo" } });
    fireEvent.click(screen.getByRole("checkbox"));
    fireEvent.click(screen.getByRole("button", { name: "Entrar" }));
    const franja = screen.getByLabelText("Resumen por búsqueda");
    const antes = Number(within(franja).getByText(/Para revisar/).querySelector("b")!.textContent);
    const btns = screen.getAllByRole("button", { name: /^Descartar a / });
    expect(btns.length).toBe(antes);
    fireEvent.click(btns[0]);
    expect(screen.getAllByText(/^Descartado/).length).toBe(1);
    fireEvent.click(screen.getByRole("button", { name: "Deshacer" }));
    expect(screen.queryAllByText(/^Descartado/).length).toBe(0);
    cleanup();
    render(<App />);
    fireEvent.change(screen.getByLabelText("Mail"), { target: { value: "admin@talentmatch.demo" } });
    fireEvent.click(screen.getByRole("checkbox"));
    fireEvent.click(screen.getByRole("button", { name: "Entrar" }));
    expect(screen.queryAllByRole("button", { name: /^Descartar a / }).length).toBe(0);
  });
});
