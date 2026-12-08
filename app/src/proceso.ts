/* Proceso de cada candidato (etapa 4): entrevista, prueba y evaluación técnica, visto bueno del líder, estado y devolución.
   Mismas reglas que el prototipo publicado. */
import { CATS, type AreaId, type Resultado } from "./motor";

export const ESTADOS = ["Por realizar", "Entrevista hecha"] as const;
export type Estado = (typeof ESTADOS)[number];
export type Modalidad = "Videollamada" | "Presencial" | "Teléfono";

export interface Entrevista {
  fecha: string; hora: string; dur: number; mod: Modalidad; tipo: "rrhh" | "tec";
  quien: string; link: string; dir: string; notas: string; mail: string;
  google?: { id: string; link: string; meet: string; invitado: boolean; respuesta?: Respuesta; at: number };
}
export type Respuesta = "accepted" | "declined" | "tentative" | "needsAction";
export const RESPUESTAS: Record<Respuesta, string> = {
  accepted: "✓ Aceptó la entrevista", declined: "✕ No puede asistir", tentative: "? Quizás asista", needsAction: "⏳ Esperando respuesta",
};
export interface Prueba { nombre: string; tipo: "pdf" | "txt" | "notas"; texto: string }
export type ResTec = "aprueba" | "dudas" | "no";
export const RES_TEC: Record<ResTec, string> = { aprueba: "Aprueba", dudas: "Con dudas", no: "No aprueba" };
export interface EvalTec { por: string; at: number; items: Record<string, number>; nivel: number; res: ResTec; com: string }
export interface VistoBueno { lider: string; estado: "pedido" | "aprobado" | "rechazado"; com: string; at: number }
export type Tono = "si" | "sigue" | "no";
export interface Proceso {
  estado: Estado; entrevista?: Entrevista; prueba?: Prueba; evalTec?: EvalTec; vb?: VistoBueno;
  devolucion?: { tono: Tono; mail: string; at: number };
  /** Descarte confirmado por una persona (la app solo sugiere: coincidencia baja). */
  descartado?: { por: string; at: number };
}
export const procesoVacio = (): Proceso => ({ estado: "Por realizar" });

/** El líder guarda su evaluación. Aprueba o No aprueba también fija el visto bueno; Con dudas lo deja como estaba. */
export function guardarEvalTec(p: Proceso, ev: Omit<EvalTec, "at">, ahora = Date.now()): Proceso {
  const evalTec = { ...ev, com: ev.com.trim().slice(0, 3000), at: ahora };
  if (ev.res === "dudas") return { ...p, evalTec };
  return { ...p, evalTec, vb: { lider: p.vb?.lider || ev.por, estado: ev.res === "aprueba" ? "aprobado" : "rechazado", com: evalTec.com, at: ahora } };
}
export const pedirVistoBueno = (p: Proceso, lider: string, ahora = Date.now()): Proceso => ({ ...p, vb: { lider, estado: "pedido", com: "", at: ahora } });

/* L6: lo que va en la invitación es solo para la persona: nunca puntaje, ranking, estado ni comentarios internos. */
const CAL_BAD = /\b(puntaje|puntos?|ranking|nota|score|\d{1,3}(,\d)? ?\/ ?(10|100)|\d{1,3} ?%|aprobad[oa]|rechazad[oa]|descartad[oa]|seleccionad[oa]|finalista|no sigue|visto bueno|evaluaci[oó]n t[eé]cnica|coincidencia (alta|media|baja)|modo ciego)\b/i;
export function calSafe(texto: string, p?: Proceso): { texto: string; cortadas: number } {
  const propios = [p?.vb?.com, p?.evalTec?.com].filter((x): x is string => !!x && x.trim().length > 3).map((x) => x.trim().toLowerCase());
  let cortadas = 0;
  const out = String(texto || "").split(/\n/).filter((l) => { const mal = CAL_BAD.test(l) || propios.some((o) => l.toLowerCase().includes(o)); if (mal) cortadas++; return !mal; }).join("\n").trim();
  return { texto: out, cortadas };
}
export const mapsUrl = (a: string) => "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(a);
const p2 = (n: number) => String(n).padStart(2, "0");
export function horario(iv: Entrevista): [Date, Date] {
  const a = new Date(`${iv.fecha}T${iv.hora}:00`);
  return [a, new Date(a.getTime() + (iv.dur || 45) * 60000)];
}
const local = (d: Date) => `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}T${p2(d.getHours())}:${p2(d.getMinutes())}:00`;

/** Valida el formulario de la agenda. Devuelve el error para mostrar, o "" si está bien. */
export function validarEntrevista(iv: Entrevista): string {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(iv.fecha) || !/^\d{2}:\d{2}$/.test(iv.hora)) return "Elegí la fecha y la hora.";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(iv.mail.trim())) return "Poné el mail del candidato para mandarle la invitación.";
  if (iv.mod === "Presencial" && iv.dir.trim().length < 5) return "Para una entrevista presencial, escribí la dirección.";
  if (iv.link && !/^https:\/\//.test(iv.link.trim())) return "El link de la videollamada tiene que empezar con https://";
  return "";
}

/** Cuerpo del evento para la API de Google Calendar: invita al candidato, recordatorio por mail un día antes y Meet si hace falta. */
export function eventoGoogle(iv: Entrevista, nombre: string, puesto: string, p?: Proceso, zona = Intl.DateTimeFormat().resolvedOptions().timeZone || "America/Argentina/Buenos_Aires") {
  const [a, b] = horario(iv);
  const notas = iv.notas ? calSafe(iv.notas, p).texto : "";
  const description = [iv.mod, iv.link && "Link: " + iv.link, iv.quien && "Entrevistan: " + iv.quien,
    iv.dir && `Dirección: ${iv.dir}\nCómo llegar (Google Maps): ${mapsUrl(iv.dir)}`, notas && "\nNotas: " + notas, "\nInvitación enviada con TalentMatch."].filter(Boolean).join("\n");
  const meet = iv.mod === "Videollamada" && !iv.link;
  return {
    summary: `Entrevista${iv.tipo === "tec" ? " técnica" : ""}: ${nombre} (${puesto || "búsqueda"})`,
    description,
    ...(iv.mod === "Presencial" ? { location: iv.dir } : iv.link ? { location: iv.link } : {}),
    start: { dateTime: local(a), timeZone: zona },
    end: { dateTime: local(b), timeZone: zona },
    attendees: [{ email: iv.mail.trim(), displayName: nombre }],
    reminders: { useDefault: false, overrides: [{ method: "email", minutes: 1440 }, { method: "popup", minutes: 30 }] },
    ...(meet ? { conferenceData: { createRequest: { requestId: "tm-" + a.getTime() + "-" + Math.random().toString(36).slice(2, 8), conferenceSolutionKey: { type: "hangoutsMeet" } } } } : {}),
  };
}

/** Archivo .ics para cuando no hay Google conectado (sirve para Outlook y cualquier calendario). */
export function ics(iv: Entrevista, nombre: string, puesto: string, p?: Proceso): string {
  const ev = eventoGoogle(iv, nombre, puesto, p, "UTC");
  const [a, b] = horario(iv);
  const z = (d: Date) => d.toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, "");
  const e = (s: string) => s.replace(/\\/g, "\\\\").replace(/;/g, "\;").replace(/,/g, "\\,").replace(/\n/g, "\\n");
  return ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TalentMatch//ES", "METHOD:REQUEST", "BEGIN:VEVENT",
    `UID:tm-${a.getTime()}@talentmatch`, `DTSTAMP:${z(new Date())}`, `DTSTART:${z(a)}`, `DTEND:${z(b)}`,
    `SUMMARY:${e(ev.summary)}`, `DESCRIPTION:${e(ev.description)}`, ...("location" in ev && ev.location ? [`LOCATION:${e(ev.location)}`] : []),
    `ATTENDEE;RSVP=TRUE:mailto:${iv.mail.trim()}`, "BEGIN:VALARM", "TRIGGER:-PT30M", "ACTION:DISPLAY", "DESCRIPTION:Entrevista", "END:VALARM", "END:VEVENT", "END:VCALENDAR"].join("\r\n");
}

/* Devolución al candidato (quedó / sigue / no quedó): la redacta TalentMatch, la revisa y la manda una persona. */
export const asunto = (t: Tono, puesto: string, empresa = "") =>
  (t === "si" ? "¡Buenas noticias! " : t === "no" ? "Gracias por participar: " : "Seguís en el proceso: ") + (puesto || "la búsqueda") + (empresa ? " · " + empresa : "");
export function devolucion(r: Resultado, nombre: string, puesto: string, t: Tono, firma: string): string {
  const pu = puesto || "la búsqueda";
  const cats = CATS as { id: AreaId; name: string }[];
  const bien: string[] = [], crecer: string[] = [];
  for (const k of cats) { const a = r.areas[k.id]; if (k.id !== "exp" && a.score >= 0.6 && a.matched.length) bien.push(`${k.name.toLowerCase()}: ${a.matched.slice(0, 4).join(", ")}`); }
  const TIP: Partial<Record<AreaId, (x: string) => string>> = {
    tec: (x) => `Sumar práctica con ${x}: un proyecto chico en GitHub o un curso con ejercicios sirve mucho para mostrarlo.`,
    soft: (x) => `Mostrar ${x.toLowerCase()} con un ejemplo concreto en el CV o en la entrevista (qué pasó, qué hiciste, cómo terminó).`,
    apt: (x) => `Contar alguna situación de ${x.toLowerCase()}: los ejemplos reales pesan más que la palabra en el CV.`,
    edu: (x) => `Considerar ${x.toLowerCase()} para complementar la formación.`,
  };
  for (const k of cats) { const f = TIP[k.id]; if (f) r.areas[k.id].missing.slice(0, k.id === "tec" ? 3 : 2).forEach((m) => crecer.push(f(m))); }
  const abre = t === "si" ? `¡Felicitaciones! Queremos que seas parte del equipo para ${pu}.`
    : t === "no" ? `Gracias por tu tiempo y por las ganas que pusiste en el proceso para ${pu}. Esta vez decidimos avanzar con otro perfil, y queremos contarte por qué y en qué te puede ir mejor la próxima.`
    : `Gracias por postularte para ${pu}. Queremos contarte cómo vemos tu perfil hasta ahora.`;
  const cierra = t === "si" ? "En los próximos días te escribimos con los pasos que siguen."
    : t === "no" ? "Nos gustaría tenerte en cuenta para próximas búsquedas. Si tenés dudas sobre esta devolución o querés que una persona revise tu evaluación, respondé este mail."
    : "Te vamos a avisar los próximos pasos. Si tenés dudas, respondé este mail.";
  const lista = (a: string[]) => a.slice(0, 4).map((x) => "• " + x.charAt(0).toUpperCase() + x.slice(1)).join("\n");
  return `Hola, ${nombre.split(/\s+/)[0]}:\n\n${abre}\n\nLo que más valoramos:\n${lista(bien.length ? bien : ["tu interés y el tiempo que le dedicaste a postularte"])}\n\n${t === "si" ? "Para seguir creciendo" : "En qué podrías crecer"}:\n${lista(crecer.length ? crecer : ["Seguir mostrando proyectos y ejemplos concretos de tu trabajo."])}\n\n${cierra}\n\nUn saludo,\n${firma}\n\n—\nEsta devolución se preparó con ayuda de TalentMatch y la revisó una persona del equipo.`;
}
export const gmailUrl = (to: string, su: string, body: string) =>
  "https://mail.google.com/mail/?view=cm&fs=1&to=" + encodeURIComponent(to) + "&su=" + encodeURIComponent(su) + "&body=" + encodeURIComponent(body);
export const mailtoUrl = (to: string, su: string, body: string) => "mailto:" + encodeURIComponent(to) + "?subject=" + encodeURIComponent(su) + "&body=" + encodeURIComponent(body);
