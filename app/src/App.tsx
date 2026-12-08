import { useMemo, useState } from "react";
import ejemplo from "./motor/__tests__/fixtures/prototipo-2026-12-08.json";
import { analyze, areaById, armarBusqueda, setPool, type CV, type Pesos, type Resultado } from "./motor";
import { BusquedaEditor, type DatosBusqueda } from "./componentes/BusquedaEditor";
import { CargaCV } from "./componentes/CargaCV";
import { Informe } from "./componentes/Informe";
import { Marco } from "./componentes/Marco";
import { armarMarco } from "./marco";
import { Ingreso, type Sesion } from "./componentes/Ingreso";
import { Tablero, alias } from "./componentes/Tablero";
import { ROLES, puede } from "./roles";

const MAX = 50;

export function App() {
  const [sesion, setSesion] = useState<Sesion | null>(null);
  const [cands, setCands] = useState<CV[]>(ejemplo.cands);
  const [deEjemplo, setDeEjemplo] = useState(true);
  const [ciego, setCiego] = useState(true); // D5: modo ciego prendido por defecto
  const [sel, setSel] = useState<number | null>(null);

  const [datos, setDatos] = useState<DatosBusqueda>(() => ({ puesto: ejemplo.puesto, aviso: ejemplo.req, area: ejemplo.area, pesos: { ...(areaById(ejemplo.area) as { w: Pesos }).w }, areaManual: false }));
  const busqueda = useMemo(() => armarBusqueda(datos.puesto, datos.aviso, datos.area), [datos.puesto, datos.aviso, datos.area]);
  const pesos = datos.pesos;
  const resultados: Resultado[] = useMemo(() => {
    setPool(() => cands);
    return cands.map((c) => analyze(c, busqueda, pesos) as Resultado);
  }, [cands, busqueda, pesos]);

  if (!sesion) return <Ingreso onEntrar={setSesion} />;
  const rol = sesion.rol;

  return (
    <>
      <header className="barra">
        <b>TalentMatch</b>
        <span className="pildora suave">{ROLES[rol].nombre}</span>
        <button type="button" className="pildora" aria-pressed={ciego} onClick={() => setCiego(!ciego)}>
          {ciego ? "Modo ciego: activado" : "Modo ciego"}
        </button>
        <button type="button" className="enlace" onClick={() => setSesion(null)}>Cerrar sesión</button>
      </header>
      <main>
        <h1>¿Quién encaja mejor en tu equipo?</h1>
        {deEjemplo && <p className="suave">Abre con 5 CV ficticios de ejemplo.</p>}
        <BusquedaEditor datos={datos} onCambio={setDatos} editaPesos={puede(rol, "pesosYCriterios")} puedeEditar={puede(rol, "investigarAviso")} />
        {puede(rol, "cargarCv") && (
          <CargaCV max={MAX} actuales={deEjemplo ? 0 : cands.length} onAgregar={(nuevos) => {
            setCands((prev) => (deEjemplo ? nuevos : [...prev, ...nuevos]));
            setDeEjemplo(false);
            setSel(null);
          }} />
        )}
        <Tablero resultados={resultados} rol={rol} ciego={ciego} onVer={setSel} />
        {rol !== "lider" && (
          <Marco marco={armarMarco(resultados, resultados.map((r, i) => (ciego ? alias(i) : r.name)), pesos)} puesto={datos.puesto} puedeDescargar={puede(rol, "descargarPdf")} usuario={sesion.mail} />
        )}
        {sel !== null && resultados[sel] && <Informe r={resultados[sel]} nombre={ciego ? alias(sel) : resultados[sel].name} rol={rol} puesto={datos.puesto} />}
      </main>
    </>
  );
}
