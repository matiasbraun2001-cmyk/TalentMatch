import { useState } from "react";
import type { Resultado } from "../motor";
import { leerArchivo } from "../lector";
import { puede, type Rol } from "../roles";
import {
  ESTADOS, RESPUESTAS, RES_TEC, asunto, calSafe, devolucion, gmailUrl, guardarEvalTec, ics, mailtoUrl, mapsUrl, pedirVistoBueno, validarEntrevista,
  type Entrevista, type Estado, type Modalidad, type Proceso as TProceso, type ResTec, type Tono,
} from "../proceso";
import { SIN_GOOGLE, crearEntrevista, fichaDe, googleConfigurado, guardarEnBase, respuestaDe } from "../google";

interface Props {
  r: Resultado; nombre: string; nombreReal: string; cv: string; puesto: string; rol: Rol; usuario: string;
  requisitos: string[]; p: TProceso; onCambio: (p: TProceso) => void; enBase: boolean; onGuardadoBase: () => void;
}
const manana = () => { const d = new Date(); do d.setDate(d.getDate() + 1); while (d.getDay() === 0 || d.getDay() === 6); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
const fecha = (n: number) => new Date(n).toLocaleString("es-AR", { dateStyle: "medium", timeStyle: "short" });
function bajar(nombre: string, texto: string, tipo: string) {
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([texto], { type: tipo })); a.download = nombre; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

/** Proceso de un candidato: estado, agenda con Google Calendar, entrevista técnica del líder, visto bueno, devolución y base de datos en Drive. */
export function Proceso(pr: Props) {
  return (
    <section className="tarjeta" aria-labelledby="proc-t">
      <h2 id="proc-t">Proceso de {pr.nombre}</h2>
      {pr.rol !== "lider" && <EstadoSel {...pr} />}
      {pr.rol !== "lider" && <Agenda {...pr} />}
      <Tecnica {...pr} />
      {puede(pr.rol, "agendar") && <Devolucion {...pr} />}
      {puede(pr.rol, "baseDeDatos") && <Base {...pr} />}
    </section>
  );
}

function EstadoSel({ p, onCambio, rol }: Props) {
  return (
    <div className="fila">
      <label htmlFor="estado">Estado</label>
      <select id="estado" value={p.estado} disabled={!puede(rol, "cambiarEstado")} onChange={(e) => onCambio({ ...p, estado: e.target.value as Estado })}>
        {ESTADOS.map((s) => <option key={s}>{s}</option>)}
      </select>
      {p.vb && <span className="pildora suave">Líder: {p.vb.estado === "pedido" ? "visto bueno pedido" : p.vb.estado === "aprobado" ? "✓ aprobado" : "✕ no aprobado"}</span>}
    </div>
  );
}

function Agenda({ p, onCambio, rol, nombre, nombreReal, puesto }: Props) {
  const iv0: Entrevista = p.entrevista ?? { fecha: manana(), hora: "10:00", dur: 45, mod: "Videollamada", tipo: "rrhh", quien: "", link: "", dir: "", notas: "", mail: "" };
  const [iv, setIv] = useState<Entrevista>(iv0);
  const [abierto, setAbierto] = useState(false);
  const [msg, setMsg] = useState("");
  const [ocupado, setOcupado] = useState(false);
  const set = (k: keyof Entrevista, v: string | number) => setIv({ ...iv, [k]: v });
  const g = p.entrevista?.google;
  const puedeAgendar = puede(rol, "agendar");

  const agendar = async () => {
    const err = validarEntrevista(iv); if (err) return setMsg(err);
    const corte = calSafe(iv.notas, p).cortadas;
    const nuevo: TProceso = { ...p, entrevista: { ...iv } };
    if (!googleConfigurado()) { onCambio(nuevo); setAbierto(false); return setMsg("Entrevista agendada en TalentMatch. " + SIN_GOOGLE); }
    setOcupado(true); setMsg("Creando el evento en Google Calendar…");
    try {
      const google = await crearEntrevista(iv, nombreReal, puesto, p);
      onCambio({ ...nuevo, entrevista: { ...iv, google } }); setAbierto(false);
      setMsg((google.invitado ? `Listo: Google le mandó la invitación a ${iv.mail}. Va a poder responder Sí, No o Quizás.` : `El evento se creó, pero ${iv.mail} no quedó como invitado (si es tu propio mail, Google no se invita a sí mismo). Probá con el mail del candidato.`)
        + (corte ? ` Saqué ${corte === 1 ? "una línea" : corte + " líneas"} de las notas porque tenían puntaje, estado o comentarios internos.` : ""));
    } catch (e) { onCambio(nuevo); setMsg("Quedó agendada en TalentMatch, pero Google Calendar no respondió: " + (e as Error).message); }
    finally { setOcupado(false); }
  };
  const verRespuesta = async () => {
    if (!g || !p.entrevista) return;
    setOcupado(true);
    try { const respuesta = await respuestaDe(g.id, p.entrevista.mail); onCambio({ ...p, entrevista: { ...p.entrevista, google: { ...g, respuesta } } }); setMsg(RESPUESTAS[respuesta]); }
    catch (e) { setMsg((e as Error).message); } finally { setOcupado(false); }
  };

  return (
    <div className="bloque">
      <h3>Entrevista</h3>
      {p.entrevista ? (
        <p>
          {p.entrevista.tipo === "tec" ? "Técnica" : "RR. HH."} · {p.entrevista.fecha} {p.entrevista.hora} · {p.entrevista.dur} min · {p.entrevista.mod}
          {p.entrevista.mod === "Presencial" && p.entrevista.dir && <> · <a href={mapsUrl(p.entrevista.dir)} target="_blank" rel="noopener">Cómo llegar</a></>}
          {g && <><br /><span className="pildora suave" role="status">{RESPUESTAS[g.respuesta ?? "needsAction"]}</span>{g.link && <> <a href={g.link} target="_blank" rel="noopener">Ver en Google Calendar</a></>}{g.meet && <> · <a href={g.meet} target="_blank" rel="noopener">Meet</a></>}</>}
        </p>
      ) : <p className="suave">Sin entrevista agendada.</p>}
      {puedeAgendar && (
        <div className="fila">
          <button type="button" className="pildora" onClick={() => { setIv(iv0); setAbierto(!abierto); }}>{p.entrevista ? (g?.respuesta === "declined" ? "Reagendar" : "Cambiar") : "Agendar entrevista"}</button>
          {g && <button type="button" className="pildora" disabled={ocupado} onClick={verRespuesta}>¿Respondió?</button>}
          {p.entrevista && <button type="button" className="enlace" onClick={() => bajar(`Entrevista - ${nombre}.ics`, ics(p.entrevista!, nombreReal, puesto, p), "text/calendar")}>Bajar invitación .ics</button>}
        </div>
      )}
      {abierto && puedeAgendar && (
        <div className="formulario">
          <div className="grilla">
            <label>Fecha<input type="date" value={iv.fecha} onChange={(e) => set("fecha", e.target.value)} /></label>
            <label>Hora<input type="time" value={iv.hora} onChange={(e) => set("hora", e.target.value)} /></label>
            <label>Duración<select value={iv.dur} onChange={(e) => set("dur", +e.target.value)}>{[30, 45, 60, 90].map((n) => <option key={n} value={n}>{n} min</option>)}</select></label>
            <label>Tipo<select value={iv.tipo} onChange={(e) => set("tipo", e.target.value)}><option value="rrhh">RR. HH.</option><option value="tec">Técnica</option></select></label>
            <label>Modalidad<select value={iv.mod} onChange={(e) => set("mod", e.target.value as Modalidad)}><option>Videollamada</option><option>Presencial</option><option>Teléfono</option></select></label>
            <label>Mail del candidato<input type="email" value={iv.mail} onChange={(e) => set("mail", e.target.value)} /></label>
          </div>
          {iv.mod === "Videollamada" && <label>Link de la videollamada<input value={iv.link} placeholder="Si lo dejás vacío, Google crea un Meet" onChange={(e) => set("link", e.target.value)} /></label>}
          {iv.mod === "Presencial" && <label>Dirección<input value={iv.dir} onChange={(e) => set("dir", e.target.value)} /></label>}
          <label>Quiénes entrevistan<input value={iv.quien} onChange={(e) => set("quien", e.target.value)} /></label>
          <label>Notas para el candidato<textarea rows={3} value={iv.notas} placeholder="Ej.: traé tu notebook" onChange={(e) => set("notas", e.target.value)} /></label>
          <p className="suave">La invitación solo lleva puesto, fecha, modalidad y estas notas. Nunca puntaje, estado ni comentarios internos.</p>
          <button type="button" className="cta" disabled={ocupado} onClick={agendar}>{googleConfigurado() ? "Agendar e invitar por Google Calendar" : "Agendar"}</button>
        </div>
      )}
      {msg && <p role="status" className="aviso">{msg}</p>}
    </div>
  );
}

function Tecnica({ p, onCambio, rol, usuario, requisitos }: Props) {
  const e = p.evalTec;
  const [items, setItems] = useState<Record<string, number>>(e?.items ?? {});
  const [nivel, setNivel] = useState(e?.nivel ?? 0);
  const [res, setRes] = useState<ResTec | "">(e?.res ?? "");
  const [com, setCom] = useState(e?.com ?? "");
  const [msg, setMsg] = useState("");
  const esLider = puede(rol, "evaluarEntrevistaTecnica");
  const opciones = <><option value={0}>No se vio</option>{[1, 2, 3, 4, 5].map((n) => <option key={n} value={n}>{n} de 5</option>)}</>;
  const adjuntar = async (f: File | undefined) => {
    if (!f) return;
    try { const texto = await leerArchivo(f); onCambio({ ...p, prueba: { nombre: f.name, tipo: /\.pdf$/i.test(f.name) ? "pdf" : "txt", texto } }); setMsg(`Adjunté la prueba técnica: ${f.name}.`); }
    catch (er) { setMsg((er as Error).message); }
  };
  const guardar = () => {
    if (!res) return setMsg("Elegí el resultado: Aprueba, Con dudas o No aprueba.");
    onCambio(guardarEvalTec(p, { por: usuario, items, nivel, res, com }));
    setMsg("Guardé la evaluación técnica. RR. HH. ya la ve.");
  };
  return (
    <div className="bloque">
      <h3>Entrevista técnica</h3>
      {p.prueba ? <p>Prueba adjunta: <b>{p.prueba.nombre}</b></p> : <p className="suave">Todavía no hay prueba técnica adjunta.</p>}
      {esLider && (
        <label>Adjuntar la prueba (PDF o TXT)<input type="file" accept=".pdf,.txt,application/pdf,text/plain" onChange={(ev) => adjuntar(ev.target.files?.[0])} /></label>
      )}
      {esLider ? (
        <div className="formulario">
          <p className="suave">Puntuá lo que viste, de 1 (no lo sabe) a 5 (lo domina). Lo que no se vio queda sin puntaje.</p>
          <div className="grilla">
            {requisitos.map((q) => <label key={q}>{q}<select value={items[q] ?? 0} onChange={(ev) => setItems({ ...items, [q]: +ev.target.value })}>{opciones}</select></label>)}
            <label><b>Nivel técnico general</b><select value={nivel} onChange={(ev) => setNivel(+ev.target.value)}>{opciones}</select></label>
            <label><b>Resultado</b><select value={res} onChange={(ev) => setRes(ev.target.value as ResTec)}><option value="">Elegí</option>{(Object.keys(RES_TEC) as ResTec[]).map((k) => <option key={k} value={k}>{RES_TEC[k]}</option>)}</select></label>
          </div>
          <label>Comentarios para RR. HH.<textarea rows={3} value={com} onChange={(ev) => setCom(ev.target.value)} /></label>
          <button type="button" className="cta" onClick={guardar}>Guardar evaluación y visto bueno</button>
        </div>
      ) : e ? (
        <div>
          <p><b>{RES_TEC[e.res]}</b>{e.nivel ? ` · ${e.nivel}/5` : ""} · por {e.por} el {fecha(e.at)}</p>
          <div className="chips">{Object.entries(e.items).filter(([, v]) => v).map(([k, v]) => <span key={k} className="chip">{k} · {v}/5</span>)}</div>
          {e.com && <p style={{ whiteSpace: "pre-wrap" }}>{e.com}</p>}
        </div>
      ) : <p className="suave">El líder técnico todavía no cargó su evaluación.</p>}
      {puede(rol, "agendar") && !e && (!p.vb || p.vb.estado !== "pedido") && (
        <button type="button" className="pildora" onClick={() => { onCambio(pedirVistoBueno(p, "lider")); setMsg("Le pedí el visto bueno al líder técnico."); }}>Pedir visto bueno al líder</button>
      )}
      {msg && <p role="status" className="aviso">{msg}</p>}
    </div>
  );
}

function Devolucion({ p, onCambio, r, nombreReal, puesto, usuario }: Props) {
  const [abierto, setAbierto] = useState(false);
  const [tono, setTono] = useState<Tono>(p.devolucion?.tono ?? "sigue");
  const [texto, setTexto] = useState("");
  const [mail, setMail] = useState(p.devolucion?.mail ?? p.entrevista?.mail ?? "");
  const [su, setSu] = useState("");
  const [err, setErr] = useState("");
  const abrir = (t: Tono) => { setTono(t); setTexto(devolucion(r, nombreReal, puesto, t, usuario.split("@")[0])); setSu(asunto(t, puesto)); setAbierto(true); };
  const listo = () => {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.trim())) { setErr("Poné un mail válido de la persona."); return false; }
    setErr(""); onCambio({ ...p, devolucion: { tono, mail: mail.trim(), at: Date.now() } }); return true;
  };
  return (
    <div className="bloque">
      <h3>Devolución</h3>
      {p.devolucion && <p className="suave">Preparada ({p.devolucion.tono === "si" ? "quedó" : p.devolucion.tono === "no" ? "no quedó" : "sigue en el proceso"}) el {fecha(p.devolucion.at)} para {p.devolucion.mail}.</p>}
      <div className="fila">
        <button type="button" className="pildora" onClick={() => abrir("si")}>Quedó</button>
        <button type="button" className="pildora" onClick={() => abrir("sigue")}>Sigue en el proceso</button>
        <button type="button" className="pildora" onClick={() => abrir("no")}>No quedó</button>
      </div>
      {abierto && (
        <div className="formulario">
          <label>Mail del candidato<input type="email" value={mail} onChange={(e) => setMail(e.target.value)} /></label>
          <label>Asunto<input value={su} onChange={(e) => setSu(e.target.value)} /></label>
          <label>Texto (revisalo antes de mandarlo)<textarea rows={12} value={texto} onChange={(e) => setTexto(e.target.value)} /></label>
          {err && <p role="alert" className="error">{err}</p>}
          <div className="fila">
            <button type="button" className="cta" onClick={() => listo() && window.open(gmailUrl(mail.trim(), su, texto), "_blank", "noopener")}>Enviar por Gmail</button>
            <button type="button" className="pildora" onClick={() => listo() && window.open(mailtoUrl(mail.trim(), su, texto), "_blank", "noopener")}>Abrir en mi programa de mail</button>
          </div>
          <p className="suave">TalentMatch no manda el mail solo: lo abrís listo, lo revisás y lo mandás vos.</p>
        </div>
      )}
    </div>
  );
}

function Base({ nombreReal, cv, puesto, usuario, enBase, onGuardadoBase }: Props) {
  const [msg, setMsg] = useState("");
  const [ocupado, setOcupado] = useState(false);
  const guardar = async () => {
    if (!googleConfigurado()) return setMsg(SIN_GOOGLE.replace("Mientras tanto podés bajar la invitación .ics.", ""));
    setOcupado(true); setMsg("Guardando en tu Drive…");
    try { await guardarEnBase(fichaDe(nombreReal, cv, puesto, usuario)); onGuardadoBase(); setMsg("Guardado en la carpeta “TalentMatch - Base de datos” de tu Drive. Se borra a los 12 meses."); }
    catch (e) { setMsg((e as Error).message); } finally { setOcupado(false); }
  };
  return (
    <div className="bloque">
      <h3>Base de datos</h3>
      <div className="fila">
        <button type="button" className="pildora" disabled={ocupado || enBase} onClick={guardar}>{enBase ? "✓ Guardado en Drive" : "Guardar CV en la base (Drive)"}</button>
      </div>
      {msg && <p role="status" className="aviso">{msg}</p>}
    </div>
  );
}
