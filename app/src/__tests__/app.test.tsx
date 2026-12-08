import { fireEvent, render, screen } from "@testing-library/react";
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
