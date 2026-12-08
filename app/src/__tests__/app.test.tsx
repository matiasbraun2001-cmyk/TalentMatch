import { fireEvent, render, screen, within } from "@testing-library/react";
import { App } from "../App";
import { puede, rolDe } from "../roles";

describe("roles", () => {
  it("mails de prueba y acceso completo", () => {
    expect(rolDe("lider@talentmatch.demo")).toBe("lider");
    expect(rolDe("cualquiera@empresa.com")).toBe("full");
  });
  it("solo el líder evalúa la entrevista técnica", () => {
    expect(["rrhh", "admin", "full"].some((r) => puede(r as never, "evaluarEntrevistaTecnica"))).toBe(false);
    expect(puede("lider", "evaluarEntrevistaTecnica")).toBe(true);
  });
  it("el administrador solo mira", () => {
    for (const a of ["cargarCv", "borrarCv", "agendar", "baseDeDatos", "descargarPdf", "guardarHistorial", "investigarAviso"] as const) expect(puede("admin", a)).toBe(false);
  });
});

const entrar = (mail: string) => {
  render(<App />);
  fireEvent.change(screen.getByLabelText("Mail"), { target: { value: mail } });
  fireEvent.click(screen.getByRole("checkbox"));
  fireEvent.click(screen.getByRole("button", { name: "Entrar" }));
};

describe("pantallas", () => {
  it("modo ciego por defecto: no aparecen los nombres", () => {
    entrar("yo@empresa.com");
    expect(screen.queryByText("Tomás Quiroga")).toBeNull();
    expect(screen.getByText("Candidato B")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: /Modo ciego/ }));
    expect(screen.getByText("Tomás Quiroga")).toBeTruthy();
  });
  it("tablero en escala 1 a 10 con el mismo total que el prototipo", () => {
    entrar("yo@empresa.com");
    expect(screen.getByText("84")).toBeTruthy();
    expect(screen.getAllByText("10/10").length).toBeGreaterThan(0);
  });
  it("el líder no ve blandas ni el total, y no puede cargar CV", () => {
    entrar("lider@talentmatch.demo");
    expect(screen.queryByRole("columnheader", { name: "Blandas" })).toBeNull();
    expect(screen.queryByRole("columnheader", { name: "Total" })).toBeNull();
    expect(screen.queryByText("Adjuntá los CV")).toBeNull();
  });
});

describe("etapa 3: pantallas", () => {
  it("el informe muestra la torta con flechas y el botón de PDF", () => {
    entrar("yo@empresa.com");
    fireEvent.click(screen.getByText("Candidato B"));
    expect(screen.getByRole("img", { name: /Composición del puntaje: Técnicos/ })).toBeTruthy();
    expect(screen.getByRole("button", { name: "Descargar PDF" })).toBeTruthy();
  });
  it("cambiar los pesos cambia el total; RR. HH. no puede cambiarlos", () => {
    entrar("yo@empresa.com");
    fireEvent.click(screen.getByRole("button", { name: "Editar búsqueda y criterios" }));
    const fila = () => screen.getByRole("button", { name: "Candidato B" }).closest("tr")!;
    expect(within(fila()).getByText("84")).toBeTruthy();
    fireEvent.change(screen.getByLabelText("Técnicos"), { target: { value: "50" } });
    expect(within(fila()).queryByText("84")).toBeNull();
  });
  it("RR. HH. ve los pesos bloqueados", () => {
    entrar("rrhh@talentmatch.demo");
    fireEvent.click(screen.getByRole("button", { name: "Editar búsqueda y criterios" }));
    expect((screen.getByLabelText("Técnicos") as HTMLInputElement).matches(":disabled")).toBe(true);
  });
});
