import { useState } from "react";
import type { CV } from "../motor";
import { CARPETA_BASE, SIN_GOOGLE, borrarDeBase, fichaDe, googleConfigurado, guardarEnBase, leerFicha, listarBase, type ArchivoBase } from "../google";

/** Base de datos en una carpeta de Drive, y cierre de la búsqueda (guardar en la base o borrar los CV). */
export function BaseDatos({ cands, puesto, usuario, onTraer, onCerrar }: { cands: CV[]; puesto: string; usuario: string; onTraer: (cv: CV) => void; onCerrar: () => void }) {
  const [lista, setLista] = useState<ArchivoBase[] | null>(null);
  const [msg, setMsg] = useState("");
  const [cerrando, setCerrando] = useState(false);
  const [ocupado, setOcupado] = useState(false);
  const hoy = new Date().toISOString().slice(0, 10);
  const correr = async (f: () => Promise<void>) => {
    if (!googleConfigurado()) return setMsg(SIN_GOOGLE.replace(" Mientras tanto podés bajar la invitación .ics.", ""));
    setOcupado(true);
    try { await f(); } catch (e) { setMsg((e as Error).message); } finally { setOcupado(false); }
  };
  const ver = () => correr(async () => { const l = await listarBase(); setLista(l); setMsg(l.length ? "" : `La carpeta “${CARPETA_BASE}” está vacía.`); });
  const traer = (a: ArchivoBase) => correr(async () => { const f = await leerFicha(a.id); onTraer({ name: f.nombre, text: f.cv }); setMsg(`Sumé a ${f.nombre} a esta búsqueda.`); });
  const purgar = () => correr(async () => {
    const vencidos = (lista ?? []).filter((a) => (a.appProperties?.borrarEl ?? "9999") < hoy);
    for (const a of vencidos) await borrarDeBase(a.id);
    setLista((lista ?? []).filter((a) => !vencidos.includes(a))); setMsg(`Borré ${vencidos.length} ${vencidos.length === 1 ? "CV vencido" : "CV vencidos"}.`);
  });
  const cerrar = (guardar: boolean) => correr(async () => {
    if (guardar) for (const c of cands) await guardarEnBase(fichaDe(c.name, c.text, puesto, usuario));
    setCerrando(false); onCerrar(); setMsg(guardar ? `Búsqueda cerrada. Guardé ${cands.length} CV en tu Drive.` : "Búsqueda cerrada. Borré los CV de esta búsqueda.");
  });
  const vencidos = (lista ?? []).filter((a) => (a.appProperties?.borrarEl ?? "9999") < hoy).length;
  return (
    <section className="tarjeta" aria-labelledby="base-t">
      <h2 id="base-t">Base de datos (Google Drive)</h2>
      <p className="suave">Los CV se guardan en la carpeta “{CARPETA_BASE}” de tu Drive, con el consentimiento del candidato. Se borran a los 12 meses.</p>
      <div className="fila">
        <button type="button" className="pildora" disabled={ocupado} onClick={ver}>Ver la base</button>
        {vencidos > 0 && <button type="button" className="pildora" disabled={ocupado} onClick={purgar}>Borrar {vencidos} vencidos</button>}
        <button type="button" className="pildora" disabled={ocupado} onClick={() => setCerrando(true)}>Cerrar búsqueda</button>
      </div>
      {lista && lista.length > 0 && (
        <ul>{lista.map((a) => (
          <li key={a.id}>{a.appProperties?.nombre ?? a.name} <span className="suave">· se borra el {a.appProperties?.borrarEl ?? "—"}</span> <button type="button" className="enlace" disabled={ocupado} onClick={() => traer(a)}>Sumar a la búsqueda</button></li>
        ))}</ul>
      )}
      {cerrando && (
        <div className="modal" role="dialog" aria-modal="true" aria-labelledby="cierre-t"><div>
          <h2 id="cierre-t">¿Cerrar “{puesto || "la búsqueda"}”?</h2>
          <p>¿Querés guardar los {cands.length} CV en la base de datos de tu Drive o borrarlos?</p>
          <div className="fila">
            <button type="button" className="cta" disabled={ocupado} onClick={() => cerrar(true)}>Guardar en la base</button>
            <button type="button" className="pildora" disabled={ocupado} onClick={() => { setCerrando(false); onCerrar(); setMsg("Búsqueda cerrada. Borré los CV de esta búsqueda."); }}>Borrar los CV</button>
            <button type="button" className="enlace" onClick={() => setCerrando(false)}>Volver</button>
          </div>
        </div></div>
      )}
      {msg && <p role="status" className="aviso">{msg}</p>}
    </section>
  );
}
