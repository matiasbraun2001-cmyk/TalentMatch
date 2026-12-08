import { useState } from "react";
import { avisos, marcarVistos } from "../avisos";

/** Campanita con el número de novedades; al tocarla muestra los avisos de cada búsqueda. */
export function Avisos({ version }: { version: number }) {
  const [abierto, setAbierto] = useState(false);
  void version; // se vuelve a leer cuando cambia algo
  const lista = avisos();
  const nuevos = lista.reduce((a, x) => a + x.nuevos, 0);
  return (
    <>
      <button type="button" className="pildora campana" aria-expanded={abierto} aria-label={`Avisos${nuevos ? `: ${nuevos} nuevos` : ""}`}
        onClick={() => { if (abierto) marcarVistos(); setAbierto(!abierto); }}>
        🔔{nuevos > 0 && <span className="num">{nuevos}</span>}
      </button>
      {abierto && (
        <div className="panel-avisos" role="dialog" aria-label="Avisos por búsqueda">
          {!lista.length && <p className="suave">Todavía no hay avisos.</p>}
          {lista.map((a) => (
            <div key={a.puesto}>
              <b>{a.puesto}</b>
              <ul>{a.lineas.map((l) => <li key={l.texto} className={l.nuevo ? "nuevo" : ""}>{l.texto}{l.nuevo ? " · nuevo" : ""}</li>)}</ul>
            </div>
          ))}
          <button type="button" className="enlace" onClick={() => { marcarVistos(); setAbierto(false); }}>Marcar como vistos</button>
        </div>
      )}
    </>
  );
}

/** Franja debajo del título: un resumen por búsqueda con candidatos, entrevistas agendadas y técnicas hechas. */
export function Franja({ version }: { version: number }) {
  void version;
  const lista = avisos();
  if (!lista.length) return null;
  return (
    <div className="franja" aria-label="Resumen por búsqueda">
      {lista.map(({ puesto, r }) => (
        <div key={puesto} className="franja-item">
          <b>{puesto}</b>
          <span>Candidatos: <b>{r.candidatos}</b></span>
          <span>Agendadas: <b>{r.agendadas}</b></span>
          <span>Técnicas hechas: <b>{r.tecnicas}</b></span>
          {r.bajos > 0 && <span className="aviso">Para revisar y descartar: <b>{r.bajos}</b></span>}
        </div>
      ))}
    </div>
  );
}
