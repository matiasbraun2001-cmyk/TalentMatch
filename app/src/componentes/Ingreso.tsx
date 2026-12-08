import { useState } from "react";
import { DEMO, ROLES, rolDe, type Rol } from "../roles";
import { Logo } from "./Logo";

export interface Sesion { mail: string; rol: Rol }

/** Ingreso del prototipo: cualquier contraseña entra y no se guarda. El login real es el del backend. */
export function Ingreso({ onEntrar }: { onEntrar: (s: Sesion) => void }) {
  const [mail, setMail] = useState("");
  const [pass, setPass] = useState("");
  const [acepta, setAcepta] = useState(false);
  const [error, setError] = useState("");

  const entrar = (m = mail) => {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(m.trim())) return setError("Escribí un mail válido.");
    if (!acepta) return setError("Para entrar tenés que aceptar los términos y la política de privacidad.");
    setError("");
    onEntrar({ mail: m.trim(), rol: rolDe(m) });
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
      <button type="button" className="cta" onClick={() => entrar()}>Entrar</button>
      <p className="suave">Usuarios de prueba:</p>
      <div className="fila">
        {(Object.keys(DEMO) as (keyof typeof DEMO)[]).map((r) => (
          <button key={r} type="button" className="pildora" onClick={() => { setMail(DEMO[r]); }}>
            {ROLES[r].nombre}
          </button>
        ))}
      </div>
    </main>
  );
}
