import { useState } from "react";
import { aplicarMarca, guardarMarca, marcaActiva, marcasGuardadas, revisarMarca, type Marca } from "../marca";

/** Marca por empresa: elegir o crear un tema con colores, bienvenida y logo autorizado. Controla el contraste AA. */
export function Empresa({ onCerrar, onAplicar }: { onCerrar: () => void; onAplicar: (m: Marca) => void }) {
  const [m, setM] = useState<Marca>(marcaActiva());
  const problemas = revisarMarca(m);
  const set = (k: keyof Marca, v: string | boolean) => setM({ ...m, [k]: v });
  const logo = (f?: File) => {
    if (!f) return;
    if (!/^image\/(png|jpeg|svg\+xml|webp)$/.test(f.type) || f.size > 300_000) return;
    const r = new FileReader(); r.onload = () => set("logo", String(r.result)); r.readAsDataURL(f);
  };
  return (
    <div className="modal" role="dialog" aria-modal="true" aria-labelledby="emp-t"><div>
      <h2 id="emp-t">Marca de la empresa</h2>
      <label>Tema<select value={m.id} onChange={(e) => setM(marcasGuardadas().find((x) => x.id === e.target.value) ?? m)}>
        {marcasGuardadas().map((x) => <option key={x.id} value={x.id}>{x.nombre}</option>)}
      </select></label>
      <button type="button" className="enlace" onClick={() => setM({ ...m, id: "org-" + Date.now().toString(36), nombre: "", base: false, logo: "", logoAutorizado: false })}>Crear una empresa nueva</button>
      <label>Nombre<input value={m.nombre} onChange={(e) => set("nombre", e.target.value)} /></label>
      <label>Frase de bienvenida<input value={m.bienvenida} onChange={(e) => set("bienvenida", e.target.value)} /></label>
      <div className="grilla">
        {([["accion", "Botones"], ["tinta", "Marca"], ["acento", "Acento"], ["fondo", "Fondo"]] as const).map(([k, t]) => (
          <label key={k}>{t}<input value={m[k]} onChange={(e) => set(k, e.target.value)} /></label>
        ))}
      </div>
      <label>Logo (PNG, JPG, SVG o WEBP, hasta 300 KB)<input type="file" accept="image/png,image/jpeg,image/svg+xml,image/webp" onChange={(e) => logo(e.target.files?.[0])} /></label>
      {m.logo && <label className="check"><input type="checkbox" checked={m.logoAutorizado} onChange={(e) => set("logoAutorizado", e.target.checked)} /> Tengo autorización del titular para usar este logo</label>}
      {problemas.length > 0 && <ul className="aviso" role="alert">{problemas.map((p) => <li key={p}>{p}</li>)}</ul>}
      <div className="fila">
        <button type="button" className="cta" disabled={problemas.length > 0} onClick={() => { guardarMarca(m); aplicarMarca(m); onAplicar(m); onCerrar(); }}>Aplicar</button>
        <button type="button" className="enlace" onClick={onCerrar}>Cancelar</button>
      </div>
    </div></div>
  );
}
