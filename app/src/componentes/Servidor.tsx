import { useState } from "react";
import type { VistaTecnica } from "../servidor";

/** Estado de la conexión y link para que el candidato suba su CV (RR. HH. y acceso completo). */
export function PanelServidor({ empresa, puedeLink, onCrearLink, onActualizar, estado }: {
  empresa: string; puedeLink: boolean; estado: string;
  onCrearLink: () => Promise<string>; onActualizar: () => void;
}) {
  const [link, setLink] = useState("");
  const [error, setError] = useState("");
  const crear = async () => {
    setError("");
    try { setLink(await onCrearLink()); } catch (e) { setError((e as Error).message); }
  };
  return (
    <section className="tarjeta" aria-labelledby="srv-t">
      <h2 id="srv-t">Datos en el servidor</h2>
      <p className="suave">Empresa: <b>{empresa}</b>. Los CV y la búsqueda se guardan en el servidor de NUVORA; solo los ve quien tiene permiso.</p>
      {estado && <p role="status" className="suave">{estado}</p>}
      <div className="fila">
        <button type="button" className="pildora" onClick={onActualizar}>Actualizar candidatos</button>
        {puedeLink && <button type="button" className="pildora" onClick={crear}>Crear link para que el candidato suba su CV</button>}
      </div>
      {link && (
        <p>
          Link (se muestra una sola vez, vence en 30 días):{" "}
          <input aria-label="Link de subida" readOnly value={link} onFocus={(e) => e.target.select()} style={{ width: "100%" }} />
          <button type="button" className="enlace" onClick={() => navigator.clipboard?.writeText(link)}>Copiar</button>
        </p>
      )}
      {error && <p role="alert" className="error">{error}</p>}
    </section>
  );
}

/** Vista del líder técnico con datos del servidor: sin contacto ni CV, solo técnicos y competencias. */
export function VistaLider({ lista }: { lista: VistaTecnica[] }) {
  return (
    <section className="tarjeta" aria-labelledby="lider-t">
      <h2 id="lider-t">Candidatos: técnicos y competencias</h2>
      {!lista.length && <p className="suave">Todavía no hay candidatos analizados en esta búsqueda.</p>}
      {lista.map((c, i) => (
        <article key={c.id}>
          <h3>Candidato {String.fromCharCode(65 + (i % 26))}</h3>
          <p><b>Técnicos:</b> {c.tecnicas.filter((t) => t.estado !== "falta").map((t) => t.nombre).join(", ") || "sin datos"}</p>
          {c.tecnicas.some((t) => t.estado === "falta") && <p className="suave">Le falta: {c.tecnicas.filter((t) => t.estado === "falta").map((t) => t.nombre).join(", ")}</p>}
          <p><b>Competencias:</b> {c.competencias.map((t) => t.nombre).join(", ") || "sin datos"}</p>
        </article>
      ))}
    </section>
  );
}
