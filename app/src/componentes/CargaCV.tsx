import { useState } from "react";
import { candName, type CV } from "../motor";

/** Carga de CV: texto pegado o archivos TXT. La lectura de PDF (pdf.js) se suma en la etapa 3. */
export function CargaCV({ onAgregar, max, actuales }: { onAgregar: (cvs: CV[]) => void; max: number; actuales: number }) {
  const [texto, setTexto] = useState("");
  const [consiente, setConsiente] = useState(false);
  const [aviso, setAviso] = useState("");

  const agregar = (cvs: CV[]) => {
    if (!consiente) return setAviso("Confirmá que tenés el consentimiento del candidato.");
    const lugar = Math.max(0, max - actuales);
    if (!lugar) return setAviso(`Ya hay ${max} candidatos, que es el máximo.`);
    setAviso("");
    onAgregar(cvs.slice(0, lugar));
  };

  const archivos = async (fl: FileList | null) => {
    if (!fl) return;
    const txt = [...fl].filter((f) => /\.(txt|md)$/i.test(f.name) || f.type === "text/plain");
    if (txt.length < fl.length) setAviso("Por ahora esta versión lee solo TXT. Los PDF se leen en el prototipo.");
    const cvs = await Promise.all(txt.map(async (f) => { const t = await f.text(); return { name: candName(t, f.name.replace(/\.\w+$/, "")), text: t }; }));
    if (cvs.length) agregar(cvs);
  };

  return (
    <section className="tarjeta" aria-labelledby="carga-t">
      <h2 id="carga-t">Adjuntá los CV</h2>
      <label className="check">
        <input type="checkbox" checked={consiente} onChange={(e) => setConsiente(e.target.checked)} /> Tengo el consentimiento de los candidatos
      </label>
      <input type="file" accept=".txt,.md,text/plain" multiple aria-label="Elegir archivos" onChange={(e) => archivos(e.target.files)} />
      <label htmlFor="pegar">Pegá el texto de un CV</label>
      <textarea id="pegar" rows={5} value={texto} onChange={(e) => setTexto(e.target.value)} />
      <button type="button" className="pildora" onClick={() => { if (texto.trim().length > 30) { agregar([{ name: candName(texto, "Candidato"), text: texto }]); setTexto(""); } else setAviso("El texto es muy corto para ser un CV."); }}>
        Agregar
      </button>
      {aviso && <p role="status" className="aviso">{aviso}</p>}
    </section>
  );
}
