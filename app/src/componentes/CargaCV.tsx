import { useState } from "react";
import { candName, type CV } from "../motor";
import { leerArchivo } from "../lector";

/** CV recién cargado: con el archivo original, para guardarlo en el servidor cuando hay backend. */
export type CVCargado = CV & { archivo?: File };

/** Carga de CV: texto pegado o archivos PDF o TXT (hasta 5 MB cada uno). */
export function CargaCV({ onAgregar, max, actuales }: { onAgregar: (cvs: CVCargado[], ms?: number) => void; max: number; actuales: number }) {
  const [texto, setTexto] = useState("");
  const [consiente, setConsiente] = useState(false);
  const [aviso, setAviso] = useState("");

  const agregar = (cvs: CVCargado[], ms?: number) => {
    if (!consiente) return setAviso("Confirmá que tenés el consentimiento del candidato.");
    const lugar = Math.max(0, max - actuales);
    if (!lugar) return setAviso(`Ya hay ${max} candidatos, que es el máximo.`);
    setAviso("");
    onAgregar(cvs.slice(0, lugar), ms);
  };

  const archivos = async (fl: FileList | null) => {
    if (!fl?.length) return;
    const t0 = performance.now();
    const cvs: CVCargado[] = [], errores: string[] = [];
    for (const f of [...fl]) {
      try { const t = await leerArchivo(f); cvs.push({ name: candName(t, f.name.replace(/\.\w+$/, "")), text: t, archivo: f }); }
      catch (e) { errores.push((e as Error).message); }
    }
    if (cvs.length) agregar(cvs, performance.now() - t0);
    if (errores.length) setAviso(errores.join(" "));
  };

  return (
    <section className="tarjeta" aria-labelledby="carga-t">
      <h2 id="carga-t">Adjuntá los CV</h2>
      <label className="check">
        <input type="checkbox" checked={consiente} onChange={(e) => setConsiente(e.target.checked)} /> Tengo el consentimiento de los candidatos
      </label>
      <input type="file" accept=".pdf,.txt,.md,application/pdf,text/plain" multiple aria-label="Elegir archivos" onChange={(e) => archivos(e.target.files)} />
      <label htmlFor="pegar">Pegá el texto de un CV</label>
      <textarea id="pegar" rows={5} value={texto} onChange={(e) => setTexto(e.target.value)} />
      <button type="button" className="pildora" onClick={() => { if (texto.trim().length > 30) { agregar([{ name: candName(texto, "Candidato"), text: texto }]); setTexto(""); } else setAviso("El texto es muy corto para ser un CV."); }}>
        Agregar
      </button>
      {aviso && <p role="status" className="aviso">{aviso}</p>}
    </section>
  );
}
