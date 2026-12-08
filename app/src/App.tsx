import { useEffect, useMemo, useRef, useState } from "react";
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
import type { CVCargado } from "./componentes/CargaCV";
import { PanelServidor, VistaLider } from "./componentes/Servidor";
import type { Competencia, Servidor, VistaTecnica } from "./servidor";

const MAX = 50;

/** Lo que el motor detectó, en el formato de la tabla `competencias` (sin el texto del CV). */
function competenciasDe(r: Resultado): Competencia[] {
  const out: Competencia[] = [];
  for (const area of ["tec", "soft", "apt", "edu", "exp"] as const) {
    const a = r.areas[area];
    if (!a) continue;
    for (const n of a.matched) out.push({ area, nombre: n.slice(0, 120), estado: "declarada" });
    if (area === "tec") for (const n of a.missing) out.push({ area, nombre: n.slice(0, 120), estado: "falta" });
  }
  return out;
}

export function App({ servidor = null }: { servidor?: Servidor | null } = {}) {
  const [sesion, setSesion] = useState<Sesion | null>(null);
  // Con servidor: id de la búsqueda, id de cada candidato (por nombre) y vista del líder
  const [busId, setBusId] = useState<string | null>(null);
  const [ids, setIds] = useState<Record<string, string>>({});
  const [vistaLider, setVistaLider] = useState<VistaTecnica[] | null>(null);
  const [estadoSrv, setEstadoSrv] = useState("");
  const firmas = useRef<Record<string, string>>({});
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

  // ---------- Servidor ----------
  const cargarDelServidor = async (rolActual = sesion?.rol) => {
    if (!servidor || !rolActual) return;
    try {
      setEstadoSrv("Leyendo del servidor…");
      const b = await servidor.busquedaActual({ puesto: ejemplo.puesto, requisitos: ejemplo.req, area: ejemplo.area });
      if (!b) { setEstadoSrv("Todavía no hay una búsqueda abierta en tu empresa."); setCands([]); setDeEjemplo(false); return; }
      setBusId(b.id);
      const area = areaById(b.area) ? b.area : ejemplo.area;
      setDatos({ puesto: b.puesto, aviso: b.requisitos ?? "", area, pesos: (b.pesos as Pesos | null) ?? { ...(areaById(area) as { w: Pesos }).w }, areaManual: false });
      if (rolActual === "lider") {
        setVistaLider(await servidor.vistaTecnica(b.id));
      } else {
        const lista = await servidor.candidatos(b.id);
        setCands(lista.map((c) => ({ name: c.nombre, text: c.texto })));
        setIds(Object.fromEntries(lista.map((c) => [c.nombre, c.id])));
      }
      setDeEjemplo(false);
      setEstadoSrv("");
    } catch (e) { setEstadoSrv((e as Error).message); }
  };

  // Guarda la búsqueda (puesto, aviso, tipo de puesto y, si corresponde, pesos) un segundo después del último cambio
  useEffect(() => {
    if (!servidor || !busId || !sesion || !puede(sesion.rol, "investigarAviso") && !puede(sesion.rol, "pesosYCriterios")) return;
    const t = setTimeout(() => {
      servidor.guardarBusqueda(busId, { puesto: datos.puesto, requisitos: datos.aviso, area: datos.area, ...(puede(sesion.rol, "pesosYCriterios") ? { pesos: datos.pesos } : {}) })
        .catch((e) => setEstadoSrv((e as Error).message));
    }, 1000);
    return () => clearTimeout(t);
  }, [servidor, busId, sesion, datos]);

  // Guarda lo que detectó el motor para que el líder lo vea (solo si cambió)
  useEffect(() => {
    if (!servidor || !sesion || (sesion.rol !== "rrhh" && sesion.rol !== "full")) return;
    resultados.forEach((r, i) => {
      const id = ids[cands[i]?.name];
      if (!id) return;
      const comp = competenciasDe(r);
      const firma = JSON.stringify(comp);
      if (firmas.current[id] === firma) return;
      firmas.current[id] = firma;
      servidor.guardarCompetencias(id, comp).catch((e) => setEstadoSrv((e as Error).message));
    });
  }, [servidor, sesion, resultados, ids, cands]);

  const agregarCVs = async (nuevos: CVCargado[]) => {
    if (!servidor || !busId) return;
    const nuevosIds: Record<string, string> = {};
    try {
      for (const c of nuevos) nuevosIds[c.name] = await servidor.subirCV(busId, c.name, c.text, c.archivo);
      setIds((x) => ({ ...x, ...nuevosIds }));
      setEstadoSrv(`${nuevos.length === 1 ? "CV guardado" : `${nuevos.length} CV guardados`} en el servidor.`);
    } catch (e) { setEstadoSrv((e as Error).message); }
  };

  const entrar = (s: Sesion) => { setSesion(s); if (servidor) void cargarDelServidor(s.rol); };
  const salir = () => {
    setSesion(null);
    if (servidor) { void servidor.salir(); setCands([]); setIds({}); setBusId(null); setVistaLider(null); setProcesos({}); setSel(null); firmas.current = {}; }
  };

  if (!sesion) return <Ingreso onEntrar={entrar} servidor={servidor} />;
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
        <button type="button" className="enlace" onClick={salir}>Cerrar sesión</button>
      </header>
      {verEmpresa && <Empresa onCerrar={() => setVerEmpresa(false)} onAplicar={setMarca} />}
      <main>
        <h1>{marca.bienvenida}</h1>
        <Franja version={version} />
        {deEjemplo && <p className="suave">Abre con 5 CV ficticios de ejemplo.</p>}
        {servidor && (
          <PanelServidor empresa={sesion.empresa ?? ""} estado={estadoSrv} puedeLink={sesion.rol === "rrhh" || sesion.rol === "full"}
            onActualizar={() => void cargarDelServidor()} onCrearLink={() => (busId ? servidor.crearLink(busId) : Promise.reject(new Error("No hay búsqueda abierta.")))} />
        )}
        {servidor && rol === "lider" && vistaLider && <VistaLider lista={vistaLider} />}
        <BusquedaEditor datos={datos} onCambio={setDatos} editaPesos={puede(rol, "pesosYCriterios")} puedeEditar={puede(rol, "investigarAviso")} />
        {puede(rol, "cargarCv") && (
          <CargaCV max={MAX} actuales={deEjemplo ? 0 : cands.length} onAgregar={(nuevos, ms) => {
            const solo = nuevos.map(({ name, text }) => ({ name, text }));
            setCands((prev) => (deEjemplo ? solo : [...prev, ...solo]));
            void agregarCVs(nuevos);
            if (ms != null) setCargas((c) => [...c, { cvs: nuevos.length, ms }]);
            setDeEjemplo(false);
            setSel(null);
          }} />
        )}
        {!(servidor && rol === "lider") && <Tablero resultados={resultados} rol={rol} ciego={ciego} onVer={setSel} procesos={lista}
          onDescartar={(i, si) => setProcesos((x) => ({ ...x, [cands[i].name]: { ...procDe(i), descartado: si ? { por: sesion.mail, at: Date.now() } : undefined } }))} />}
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
