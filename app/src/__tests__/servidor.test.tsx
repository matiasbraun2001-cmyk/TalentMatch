// Etapa 5: la app conectada al servidor (con un servidor simulado; la prueba contra Supabase real está en servidor.integracion.test.ts)
import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { App } from "../App";
import ejemplo from "../motor/__tests__/fixtures/prototipo-2026-12-08.json";
import type { Servidor } from "../servidor";

function falso(rol: "rrhh" | "lider" | "full" = "rrhh") {
  const llamadas: Record<string, unknown[][]> = {};
  const anotar = (n: string, ...a: unknown[]) => { (llamadas[n] ??= []).push(a); };
  const srv = {
    entrar: vi.fn(async (mail: string, pass: string) => {
      anotar("entrar", mail, pass);
      if (pass !== "buena") throw new Error("El mail o la contraseña no coinciden.");
      return { mail, rol, orgId: "org1", empresa: "Empresa Demo (ficticia)", userId: "u1" };
    }),
    salir: vi.fn(async () => undefined),
    busquedaActual: vi.fn(async () => ({ id: "bus1", puesto: "Puesto del servidor", requisitos: ejemplo.req, area: ejemplo.area, pesos: null })),
    guardarBusqueda: vi.fn(async (...a: unknown[]) => anotar("guardarBusqueda", ...a)),
    candidatos: vi.fn(async () => [{ id: "c1", nombre: ejemplo.cands[1].name, texto: ejemplo.cands[1].text, archivo: null, fuente: "link" }]),
    subirCV: vi.fn(async (_b: string, nombre: string) => `id-${nombre}`),
    borrarCandidato: vi.fn(),
    guardarCompetencias: vi.fn(async (...a: unknown[]) => anotar("guardarCompetencias", ...a)),
    vistaTecnica: vi.fn(async () => [{ id: "c1", nombre: "x", tecnicas: [{ nombre: "React", estado: "declarada", puntaje: null }, { nombre: "Docker", estado: "falta", puntaje: null }], competencias: [] }]),
    crearLink: vi.fn(async () => "https://empresa.com/subir-cv.html#t=abc&e=Empresa"),
  };
  return { srv: srv as unknown as Servidor, mock: srv, llamadas };
}

const ingresar = async (pass = "buena") => {
  fireEvent.change(screen.getByLabelText("Mail"), { target: { value: "rrhh@empresa.com" } });
  fireEvent.change(screen.getByLabelText("Contraseña"), { target: { value: pass } });
  fireEvent.click(screen.getByRole("checkbox"));
  await act(async () => { fireEvent.click(screen.getByRole("button", { name: "Entrar" })); });
};

describe("etapa 5: app conectada al servidor", () => {
  it("con servidor no aparecen los usuarios de prueba y la contraseña mala no entra", async () => {
    const { srv } = falso();
    render(<App servidor={srv} />);
    expect(screen.queryByText("Usuarios de prueba:")).toBeNull();
    await ingresar("mala");
    expect(screen.getByRole("alert").textContent).toMatch(/no coinciden/);
  });

  it("al entrar trae la búsqueda y los candidatos del servidor (no los de ejemplo)", async () => {
    const { srv, mock } = falso();
    render(<App servidor={srv} />);
    await ingresar();
    await waitFor(() => expect(mock.candidatos).toHaveBeenCalledWith("bus1"));
    expect(screen.queryByText("Abre con 5 CV ficticios de ejemplo.")).toBeNull();
    expect(screen.getByText("Candidato A")).toBeTruthy();
    expect(screen.queryByText("Candidato B")).toBeNull();
    expect(screen.getByText(/Empresa Demo \(ficticia\)/)).toBeTruthy();
    // guarda lo detectado para el líder, sin el texto del CV
    await waitFor(() => expect(mock.guardarCompetencias).toHaveBeenCalled());
    const [id, comp] = mock.guardarCompetencias.mock.calls[0] as unknown as [string, { area: string; estado: string }[]];
    expect(id).toBe("c1");
    expect(comp.some((c) => c.area === "tec" && c.estado === "declarada")).toBe(true);
  });

  it("un CV pegado se guarda en el servidor", async () => {
    const { srv, mock } = falso();
    render(<App servidor={srv} />);
    await ingresar();
    await waitFor(() => expect(mock.candidatos).toHaveBeenCalled());
    fireEvent.click(screen.getByLabelText(/consentimiento de los candidatos/));
    fireEvent.change(screen.getByLabelText("Pegá el texto de un CV"), { target: { value: ejemplo.cands[0].text } });
    await act(async () => { fireEvent.click(screen.getByRole("button", { name: "Agregar" })); });
    await waitFor(() => expect(mock.subirCV).toHaveBeenCalledWith("bus1", expect.any(String), ejemplo.cands[0].text, undefined));
    expect(await screen.findByText("CV guardado en el servidor.")).toBeTruthy();
  });

  it("RR. HH. crea el link de subida", async () => {
    const { srv } = falso();
    render(<App servidor={srv} />);
    await ingresar();
    await act(async () => { fireEvent.click(screen.getByRole("button", { name: /Crear link/ })); });
    expect((screen.getByLabelText("Link de subida") as HTMLInputElement).value).toContain("#t=abc");
  });

  it("el líder ve solo técnicos y competencias del servidor, sin tablero ni carga de CV", async () => {
    const { srv, mock } = falso("lider");
    render(<App servidor={srv} />);
    await ingresar();
    await waitFor(() => expect(mock.vistaTecnica).toHaveBeenCalledWith("bus1"));
    expect(mock.candidatos).not.toHaveBeenCalled();
    expect(await screen.findByText(/React/)).toBeTruthy();
    expect(screen.getByText(/Le falta: Docker/)).toBeTruthy();
    expect(screen.queryByText("Adjuntá los CV")).toBeNull();
    expect(screen.queryByRole("button", { name: /Crear link/ })).toBeNull();
    expect(screen.queryByRole("table")).toBeNull();
  });

  it("cerrar sesión limpia los datos y cierra la sesión del servidor", async () => {
    const { srv, mock } = falso();
    render(<App servidor={srv} />);
    await ingresar();
    await waitFor(() => expect(mock.candidatos).toHaveBeenCalled());
    await act(async () => { fireEvent.click(screen.getByRole("button", { name: "Cerrar sesión" })); });
    expect(mock.salir).toHaveBeenCalled();
    expect(screen.getByLabelText("Mail")).toBeTruthy();
  });
});
