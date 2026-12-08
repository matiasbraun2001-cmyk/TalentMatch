import fx from "./fixtures/prototipo-2026-12-08.json";
import { analyze, areaById, armarBusqueda, nota10, setPool, type AreaId } from "../index";

/* El motor en TypeScript tiene que dar exactamente lo mismo que el prototipo publicado (v1796702285-2ede). */
describe("paridad con el prototipo", () => {
  const busqueda = armarBusqueda(fx.puesto, fx.req, fx.area);
  const W = { ...areaById(fx.area).w };
  setPool(() => fx.cands);
  for (const esperado of fx.rank) {
    it(`${esperado.name}: total ${esperado.total}`, () => {
      const cv = fx.cands.find((c) => c.name === esperado.name)!;
      const r = analyze(cv, busqueda, W);
      expect(r.total).toBe(esperado.total);
      for (const [k, v] of Object.entries(esperado.areas)) expect(+r.areas[k as AreaId].score.toFixed(3)).toBeCloseTo(v as number, 3);
    });
  }
  it("escala 1 a 10", () => {
    expect(nota10(0)).toBe(1);
    expect(nota10(0.84)).toBe(8.5);
    expect(nota10(1)).toBe(10);
  });
});
