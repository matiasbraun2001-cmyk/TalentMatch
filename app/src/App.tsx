import { useEffect, useMemo, useState } from "react";
import ejemplo from "./motor/__tests__/fixtures/prototipo-2026-12-08.json";
import { analyze, areaById, armarBusqueda, setPool, type CV, type Pesos, type Resultado } from "./motor";
import { BusquedaEditor, type DatosBusqueda } from "./componentes/BusquedaEditor";
import { CargaCV } from "./componentes/CargaCV";
import { Informe } from "./componentes/Informe";
import { Marco } from "./componentes/Marco";
import { Proceso } from "./componentes/Proceso";
import { Metricas } from "./componentes/Metricas";
import { BaseDatos } from "./componentes/BaseDatos";
import { Empresa } from "./componentes/Empresa";
import { Avisos, Franja } from "./componentes/Avisos";
import { armarMarco } from "./marco";
import { Ingreso, type Sesion } from "./componentes/Ingreso";
import { Tablero, alias } from "./componentes/Tablero";
import { ROLES, puede } from "./roles";
import { procesoVacio, type Proceso as TProceso } from "./proceso";
import type { Carga } from "./metricas";
import { aplicarMarca, marcaActiva, type Marca } from "./marca";
import { Logo } from "./componentes/Logo";
import { registrar, resumir } from "./avisos";

const MAX = 50;

export function App() {
  const [sesion, setSesion] = useState<Sesion | null>(null);
  const [cands, setCands] = useState<CV[]>(ejemplo.cands);
  const [deEjemplo, setDeEjemplo] = useState(true);
  const [ciego, setCiego] = useState(true); // D5: modo ciego prendido por defecto
  const [sel, setSel] = useState<number | null>(null);
  const [procesos, setProcesos] = useState<Record<string, TProceso>>({});
  const [enBase, setEnBase] = useState<Record<string, boolean>>({});
  const [cargas, setCargas] = useState<Carga[]>([]);
  const [marca, setMarca] = useState<Marca>(() => marcaActiva());
  const [verEmpresa, setVerEmpresa] = useState(false);
  const [version, setVersion] = useState(0);
  useEffect(() => { aplicarMarca(marca); }, [marca]);

  const [datos, setDatos] = useState<DatosBusqueda>(() => ({ puesto: ejemplo.puesto, aviso: ejemplo.req, area: ejemplo.area, pesos: { ...(areaById(ejemplo.area) as { w: Pesos }).w }, areaManual: false }));
  const busqueda = useMemo(() => armarBusqueda(datos.puesto, datos.aviso, datos.area), [datos.puesto, datos.aviso, datos.area]);
  const pesos = datos.pesos;
  const [resultados, rankingMs]: [Resultado[], number] = useMemo(() => {
    const t0 = performance.now();
    setPool(() => cands);
    const rs = cands.map((c) => analyze(c, busqueda, pesos) as Resultado);
    return [rs, performance.now() - t0];
  }, [cands, busqueda, pesos]);
  const procDe = (i: number) => procesos[cands[i]?.name] ?? procesoVacio();
  const lista = cands.map((_, i) => procDe(i));

  useEffect(() => {
    if (!sesion) return;
    registrar(resumir(datos.puesto, resultados.map((r) => r.total), lista));
    setVersion((v) => v + 1);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [sesion, datos.puesto, resultados, procesos]);

  if (!sesion) return <Ingreso onEntrar={setSesion} />;
  const rol = sesion.rol;
  const requisitos = ((busqueda.req.tec ?? []) as { label: string }[]).map((q) => q.label).slice(0, 12);

  return (
    <>
      <header className="barra">
        {marca.logo && marca.logoAutorizado ? <><img src={marca.logo} alt="" /><b>{marca.nombre}</b></> : marca.id === "tm" ? <b aria-label="NUVORA"><Logo /></b> : <b>{marca.nombre}</b>}
        <span className="pildora suave">{ROLES[rol].nombre}</span>
        <Avisos version={version} />
        {puede(rol, "marcaEmpresa") && <button type="button" className="pildora" onClick={() => setVerEmpresa(true)}>Empresa</button>}
        <button type="button" className="pildora" aria-pressed={ciego} onClick={() => setCiego(!ciego)}>
          {ciego ? "Modo ciego: activado" : "Modo ciego"}
        </button>
        <button type="button" className="enlace" onClick={() => setSesion(null)}>Cerrar sesión</button>
      </header>
      {verEmpresa && <Empresa onCerrar={() => setVerEmpresa(false)} onAplicar={setMarca} />}
      <main>
        <h1>{marca.bienvenida}</h1>
        <Franja version={version} />
        {deEjemplo && <p className="suave">Abre con 5 CV ficticios de ejemplo.</p>}
        <BusquedaEditor datos={datos} onCambio={setDatos} editaPesos={puede(rol, "pesosYCriterios")} puedeEditar={puede(rol, "investigarAviso")} />
        {puede(rol, "cargarCv") && (
          <CargaCV max={MAX} actuales={deEjemplo ? 0 : cands.length} onAgregar={(nuevos, ms) => {
            setCands((prev) => (deEjemplo ? nuevos : [...prev, ...nuevos]));
            if (ms != null) setCargas((c) => [...c, { cvs: nuevos.length, ms }]);
            setDeEjemplo(false);
            setSel(null);
          }} />
        )}
        <Tablero resultados={resultados} rol={rol} ciego={ciego} onVer={setSel} procesos={lista}
          onDescartar={(i, si) => setProcesos((x) => ({ ...x, [cands[i].name]: { ...procDe(i), descartado: si ? { por: sesion.mail, at: Date.now() } : undefined } }))} />
        <p className="suave">La app sugiere a quién descartar (coincidencia baja), pero el descarte lo confirma una persona con el botón. Ninguna decisión es automática (Ley 25.326, art. 20).</p>
        {sel !== null && resultados[sel] && (
          <>
            <Informe r={resultados[sel]} nombre={ciego ? alias(sel) : resultados[sel].name} rol={rol} puesto={datos.puesto} />
            <Proceso key={cands[sel].name} r={resultados[sel]} nombre={ciego ? alias(sel) : resultados[sel].name} nombreReal={cands[sel].name} cv={cands[sel].text}
              puesto={datos.puesto} rol={rol} usuario={sesion.mail} requisitos={requisitos} p={procDe(sel)}
              onCambio={(p) => setProcesos((x) => ({ ...x, [cands[sel].name]: p }))}
              enBase={!!enBase[cands[sel].name]} onGuardadoBase={() => setEnBase((x) => ({ ...x, [cands[sel].name]: true }))} />
          </>
        )}
        {rol !== "lider" && (
          <Marco marco={armarMarco(resultados, resultados.map((r, i) => (ciego ? alias(i) : r.name)), pesos)} puesto={datos.puesto} puedeDescargar={puede(rol, "descargarPdf")} usuario={sesion.mail} />
        )}
        {rol !== "lider" && <Metricas cargas={cargas} procesos={lista} rankingMs={rankingMs} />}
        {puede(rol, "baseDeDatos") && (
          <BaseDatos cands={cands} puesto={datos.puesto} usuario={sesion.mail}
            onTraer={(cv) => { setCands((prev) => (deEjemplo ? [cv] : prev.some((c) => c.name === cv.name) ? prev : [...prev, cv].slice(0, MAX))); setDeEjemplo(false); }}
            onCerrar={() => { setCands([]); setProcesos({}); setSel(null); setDeEjemplo(false); }} />
        )}
      </main>
    </>
  );
}
