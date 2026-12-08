import { CATS, nota10, type AreaId, type Resultado } from "../motor";
import { areasVisibles, puede, type Rol } from "../roles";
import type { Proceso } from "../proceso";
import { categoria } from "../marco";

export const alias = (i: number) => "Candidato " + (i < 26 ? String.fromCharCode(65 + i) : "A" + (i - 25));
const fmt = (n: number) => n.toLocaleString("es-AR", { maximumFractionDigits: 1 });

/** Tablero comparativo: nota de 1 a 10 por área y total. Con modo ciego no aparecen los nombres. */
export function Tablero({ resultados, rol, ciego, onVer, procesos = [], onDescartar }: { resultados: Resultado[]; rol: Rol; ciego: boolean; onVer: (i: number) => void; procesos?: Proceso[]; onDescartar?: (i: number, si: boolean) => void }) {
  const descarta = !!onDescartar && puede(rol, "cambiarEstado");
  const orden = resultados.map((_, i) => i).sort((a, b) => resultados[b].total - resultados[a].total);
  const areas = areasVisibles(rol);
  const nombreArea = (id: AreaId) => (CATS as { id: string; short: string }[]).find((c) => c.id === id)?.short ?? id;
  if (!resultados.length) return <p className="suave">Todavía no hay CV cargados.</p>;
  return (
    <div className="scroll">
      <table className="tablero">
        <caption>Comparación de candidatos (nota de 1 a 10 por área)</caption>
        <thead>
          <tr>
            <th scope="col">Candidato</th>
            {areas.map((a) => <th key={a} scope="col">{nombreArea(a)}</th>)}
            {rol !== "lider" && <th scope="col">Total</th>}
            {rol !== "lider" && <th scope="col">Sugerencia</th>}
          </tr>
        </thead>
        <tbody>
          {orden.map((i) => {
            const r = resultados[i];
            return (
              <tr key={i} className={procesos[i]?.descartado ? "descartado" : ""}>
                <th scope="row">
                  <button type="button" className="enlace" onClick={() => onVer(i)}>{ciego ? alias(i) : r.name}</button>
                </th>
                {areas.map((a) => <td key={a}>{fmt(nota10(r.areas[a].score))}/10</td>)}
                {rol !== "lider" && <td><b>{r.total}</b> <span className="suave">({fmt(r.total / 10)}/10)</span></td>}
                {rol !== "lider" && (
                  <td>
                    {procesos[i]?.descartado ? (
                      <>Descartado {descarta && <button type="button" className="enlace" onClick={() => onDescartar!(i, false)}>Deshacer</button>}</>
                    ) : categoria(r.total) === "Coincidencia baja" ? (
                      <><span className="aviso">Coincidencia baja</span> {descarta && <button type="button" className="pildora" aria-label={`Descartar a ${ciego ? alias(i) : r.name}`} onClick={() => onDescartar!(i, true)}>Descartar</button>}</>
                    ) : <span className="suave">{categoria(r.total)}</span>}
                  </td>
                )}
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
