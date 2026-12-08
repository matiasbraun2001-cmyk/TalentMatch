import { fireEvent, render, screen } from "@testing-library/react";
import fx from "../motor/__tests__/fixtures/prototipo-2026-12-08.json";
import { analyze, areaById, armarBusqueda, setPool, type Pesos, type Resultado } from "../motor";
import { armarMarco } from "../marco";
import { marcoPDF } from "../pdf";
import { App } from "../App";

const pesos = { ...(areaById(fx.area) as { w: Pesos }).w };
const rs = (() => { const b = armarBusqueda(fx.puesto, fx.req, fx.area); setPool(() => fx.cands); return fx.cands.map((c) => analyze(c, b, pesos) as Resultado); })();

describe("marco comparativo", () => {
  const m = armarMarco(rs, fx.cands.map((c) => c.name), pesos);
  it("ordena igual que la evaluación manual y arma un par por cada puesto", () => {
    expect(m.filas.map((f) => f.nombre.split(" ")[0])).toEqual(["Tomás", "Martina", "Lucía", "Valentina", "Rodrigo"]);
    expect(m.pares).toHaveLength(4);
    expect(m.filas[0].categoria).toBe("Coincidencia alta");
    expect(m.filas[4].categoria).toBe("Coincidencia baja");
  });
  it("muestra en qué es mejor el de abajo (no lo oculta)", () => {
    const lucValen = m.pares.find((p) => p.arriba.startsWith("Lucía"))!;
    expect(lucValen.ganaAbajo.length + lucValen.ganaArriba.length).toBeGreaterThan(0);
    expect(m.pares.some((p) => p.ganaAbajo.length > 0)).toBe(true);
  });
  it("cada candidato tiene aporte, riesgo y cómo acompañarlo", () => {
    for (const p of m.perfiles) { expect(p.aporte.length).toBeGreaterThan(0); expect(p.acompanar).toBeTruthy(); }
    expect(m.perfiles.find((p) => p.nombre.startsWith("Rodrigo"))!.acompanar).toMatch(/Brecha técnica/);
  });
  it("genera el PDF", () => { expect(marcoPDF(m, fx.puesto, "rrhh@talentmatch.demo").size).toBeGreaterThan(3000); });
});

describe("marco en pantalla", () => {
  const entrar = (mail: string) => {
    render(<App />);
    fireEvent.change(screen.getByLabelText("Mail"), { target: { value: mail } });
    fireEvent.click(screen.getByRole("checkbox"));
    fireEvent.click(screen.getByRole("button", { name: "Entrar" }));
  };
  it("pide revisar el ranking antes de descargar y respeta el modo ciego", () => {
    entrar("yo@empresa.com");
    fireEvent.click(screen.getByRole("button", { name: "Ver" }));
    const btn = screen.getAllByRole("button", { name: "Descargar PDF" }).at(-1) as HTMLButtonElement;
    expect(btn.disabled).toBe(true);
    fireEvent.click(screen.getByLabelText("Revisé el ranking y estoy de acuerdo"));
    expect(btn.disabled).toBe(false);
    expect(screen.queryByText(/Tomás Quiroga/)).toBeNull();
  });
  it("el líder no ve el marco", () => {
    entrar("lider@talentmatch.demo");
    expect(screen.queryByText("Marco comparativo entre candidatos")).toBeNull();
  });
  it("el administrador lo ve pero no lo descarga", () => {
    entrar("admin@talentmatch.demo");
    fireEvent.click(screen.getByRole("button", { name: "Ver" }));
    expect(screen.queryByLabelText("Revisé el ranking y estoy de acuerdo")).toBeNull();
  });
});
