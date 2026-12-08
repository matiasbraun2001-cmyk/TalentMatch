import { useState } from "react";
import { DEMO, ROLES, rolDe, type Rol } from "../roles";
import { Logo } from "./Logo";
import type { Servidor } from "../servidor";

export interface Sesion { mail: string; rol: Rol; empresa?: string }

/** Ingreso. Con servidor: login real (Supabase, bloqueo tras 5 intentos). Sin servidor: prototipo, cualquier contraseña entra. */
export function Ingreso({ onEntrar, servidor }: { onEntrar: (s: Sesion) => void; servidor?: Servidor | null }) {
  const [mail, setMail] = useState("");
  const [pass, setPass] = useState("");
  const [acepta, setAcepta] = useState(false);
  const [error, setError] = useState("");
  const [esperando, setEsperando] = useState(false);

  const entrar = async (m = mail) => {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(m.trim())) return setError("Escribí un mail válido.");
    if (!acepta) return setError("Para entrar tenés que aceptar los términos y la política de privacidad.");
    setError("");
    if (!servidor) return onEntrar({ mail: m.trim(), rol: rolDe(m) });
    if (!pass) return setError("Escribí tu contraseña.");
    setEsperando(true);
    try {
      const s = await servidor.entrar(m.trim(), pass);
      setPass("");
      onEntrar({ mail: s.mail, rol: s.rol, empresa: s.empresa });
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setEsperando(false);
    }
  };

  return (
    <main className="ingreso">
      <h1 aria-label="NUVORA"><Logo alto={40} /></h1>
      <p className="suave">¿Quién encaja mejor en tu equipo?</p>
      <label htmlFor="mail">Mail</label>
      <input id="mail" type="email" value={mail} onChange={(e) => setMail(e.target.value)} autoComplete="email" />
      <label htmlFor="pass">Contraseña</label>
      <input id="pass" type="password" value={pass} onChange={(e) => setPass(e.target.value)} autoComplete="current-password" />
      <label className="check">
        <input type="checkbox" checked={acepta} onChange={(e) => setAcepta(e.target.checked)} /> Acepto los términos y la política de privacidad
      </label>
      {error && <p role="alert" className="error">{error}</p>}
      <button type="button" className="cta" disabled={esperando} onClick={() => entrar()}>{esperando ? "Entrando…" : "Entrar"}</button>
      {!servidor && (
        <>
          <p className="suave">Usuarios de prueba:</p>
          <div className="fila">
            {(Object.keys(DEMO) as (keyof typeof DEMO)[]).map((r) => (
              <button key={r} type="button" className="pildora" onClick={() => { setMail(DEMO[r]); }}>
                {ROLES[r].nombre}
              </button>
            ))}
          </div>
        </>
      )}
    </main>
  );
}
