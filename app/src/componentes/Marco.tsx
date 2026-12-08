import { useState } from "react";
import { CATS, type AreaId } from "../motor";
import type { Marco as TMarco } from "../marco";
import { descargar, marcoPDF } from "../pdf";

const AREAS: AreaId[] = ["tec", "soft", "apt", "edu", "exp"];
const fmt = (n: number) => n.toLocaleString("es-AR", { maximumFractionDigits: 1 });

/** Marco comparativo entre candidatos. Antes de descargarlo, una persona revisa y confirma el ranking (requisito legal). */
export function Marco({ marco, puesto, puedeDescargar, usuario }: { marco: TMarco; puesto: string; puedeDescargar: boolean; usuario: string }) {
  const [abierto, setAbierto] = useState(false);
  const [revisado, setRevisado] = useState(false);
  const cats = CATS as { id: AreaId; short: string }[];
  if (marco.filas.length < 2) return null;
  return (
    <section className="tarjeta" aria-labelledby="marco-t">
      <div className="fila">
        <h2 id="marco-t" style={{ margin: 0, flex: 1 }}>Marco comparativo entre candidatos</h2>
        <button type="button" className="pildora" aria-expanded={abierto} onClick={() => setAbierto(!abierto)}>{abierto ? "Cerrar" : "Ver"}</button>
      </div>
      {abierto && (
        <>
          <p className="suave">Es una recomendación hecha con el puntaje y la evidencia de cada CV. La decisión la toma una persona.</p>
          <h3>Ranking</h3>
          <ol>{marco.filas.map((f) => <li key={f.i}><b>{f.nombre}</b>: {f.total} ({fmt(f.total / 10)}/10) · {f.categoria} · {AREAS.map((a) => `${cats.find((c) => c.id === a)!.short} ${fmt(f.notas[a])}`).join(" · ")}</li>)}</ol>
          <h3>Comparación de a pares</h3>
          {marco.pares.map((p, k) => (
            <div key={k} className="par">
              <p><b>{p.arriba}</b> sobre <b>{p.abajo}</b> por {p.diferencia} puntos.</p>
              <ul>
                {p.ganaArriba.length > 0 && <li>Gana {p.arriba} en: {p.ganaArriba.join("; ")}.</li>}
                {p.ganaAbajo.length > 0 && <li>{p.abajo} es mejor en: {p.ganaAbajo.join("; ")}.</li>}
                {!p.ganaArriba.length && !p.ganaAbajo.length && <li>Las notas por área son parecidas; la diferencia está en los pesos y los cursos.</li>}
                {p.puedeInvertirse && <li>{p.puedeInvertirse}</li>}
              </ul>
            </div>
          ))}
          <h3>Qué aporta cada uno al equipo</h3>
          {marco.perfiles.map((p) => (
            <div key={p.nombre} className="par">
              <p><b>{p.nombre}</b></p>
              <ul>
                <li>Aporte: {p.aporte.join("; ")}.</li>
                <li>Riesgo: {p.riesgo.length ? p.riesgo.join("; ") : "Nada importante."}</li>
                <li>Cómo acompañarlo: {p.acompanar}</li>
              </ul>
            </div>
          ))}
          {puedeDescargar && (
            <div className="fila">
              <label className="check"><input type="checkbox" checked={revisado} onChange={(e) => setRevisado(e.target.checked)} /> Revisé el ranking y estoy de acuerdo</label>
              <button type="button" className="cta" disabled={!revisado} onClick={() => descargar(marcoPDF(marco, puesto, usuario), "TalentMatch - marco comparativo.pdf")}>Descargar PDF</button>
            </div>
          )}
        </>
      )}
    </section>
  );
}
