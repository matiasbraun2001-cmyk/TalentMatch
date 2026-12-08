import { CATS, nota10, type AreaId, type Resultado } from "../motor";
import { areasVisibles, type Rol } from "../roles";

/** Informe de un candidato: nota por área, lo que tiene y lo que falta. La torta y el PDF se pasan en la etapa 3. */
export function Informe({ r, nombre, rol }: { r: Resultado; nombre: string; rol: Rol }) {
  const cats = CATS as { id: AreaId; short: string }[];
  return (
    <section className="tarjeta" aria-labelledby="inf-t">
      <h2 id="inf-t">{nombre}</h2>
      {rol !== "lider" && <p className="total"><b>{r.total}</b>/100 · {(r.total / 10).toLocaleString("es-AR", { maximumFractionDigits: 1 })}/10</p>}
      <p className="suave">Nota de 1 a 10: 10 es todo lo que pide la búsqueda, con evidencia en trabajos o proyectos; 1 es sin evidencia. Las blandas llegan hasta 4 hasta que se prueban en la entrevista.</p>
      {areasVisibles(rol).map((id) => {
        const a = r.areas[id];
        const c = cats.find((x) => x.id === id)!;
        return (
          <div key={id} className="area">
            <div className="fila">
              <span>{c.short}</span>
              <meter min={0} max={1} value={a.score} aria-label={`${c.short}: ${nota10(a.score)} de 10`} />
              <output>{nota10(a.score).toLocaleString("es-AR")}/10</output>
            </div>
            <div className="chips">
              {a.matched.map((m) => <span key={m} className="chip">{m}</span>)}
              {a.missing.map((m) => <span key={m} className="chip falta">{m}</span>)}
            </div>
          </div>
        );
      })}
    </section>
  );
}
