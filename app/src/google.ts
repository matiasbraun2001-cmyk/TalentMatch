/* Conexión con Google Calendar y Google Drive desde la app nueva.
   Usa el inicio de sesión de Google en el navegador (Google Identity Services): no guarda contraseñas ni secretos.
   Necesita un "ID de cliente" de Google Cloud en VITE_GOOGLE_CLIENT_ID (es público, no es una clave secreta).
   Permisos mínimos: calendar.events (crear y leer los eventos que crea) y drive.file (solo los archivos que crea la app). */
import { eventoGoogle, type Entrevista, type Proceso, type Respuesta } from "./proceso";

export const SCOPE_CAL = "https://www.googleapis.com/auth/calendar.events";
export const SCOPE_DRIVE = "https://www.googleapis.com/auth/drive.file";
const CLIENT_ID: string = (import.meta as { env?: Record<string, string> }).env?.VITE_GOOGLE_CLIENT_ID ?? "";

type Pedir = (scopes: string[]) => Promise<string>;
let pedirToken: Pedir | null = null;
/** Para pruebas o para otro proveedor de acceso. */
export function usarAcceso(f: Pedir | null) { pedirToken = f; }
export const googleConfigurado = () => !!pedirToken || !!CLIENT_ID;
export const SIN_GOOGLE = "Para usar Google Calendar y Drive en la app nueva hace falta el ID de cliente de Google (VITE_GOOGLE_CLIENT_ID). Mientras tanto podés bajar la invitación .ics.";

/* ---- Google Identity Services ---- */
interface TokenResp { access_token?: string; expires_in?: number; error?: string }
interface Gis { accounts: { oauth2: { initTokenClient(o: { client_id: string; scope: string; callback: (r: TokenResp) => void; error_callback?: (e: unknown) => void }): { requestAccessToken(o?: { prompt?: string }): void } } } }
let gisCarga: Promise<Gis> | null = null;
function cargarGis(): Promise<Gis> {
  const w = window as unknown as { google?: Gis };
  if (w.google?.accounts?.oauth2) return Promise.resolve(w.google);
  gisCarga ??= new Promise((ok, mal) => {
    const s = document.createElement("script");
    s.src = "https://accounts.google.com/gsi/client"; s.async = true;
    s.onload = () => (w.google ? ok(w.google) : mal(new Error("No cargó el acceso de Google.")));
    s.onerror = () => { gisCarga = null; mal(new Error("No se pudo cargar el acceso de Google. Revisá la conexión.")); };
    document.head.appendChild(s);
  });
  return gisCarga;
}
const cache = new Map<string, { token: string; vence: number }>();
async function token(scopes: string[]): Promise<string> {
  if (pedirToken) return pedirToken(scopes);
  if (!CLIENT_ID) throw new Error(SIN_GOOGLE);
  const k = scopes.slice().sort().join(" ");
  const c = cache.get(k);
  if (c && c.vence > Date.now() + 60000) return c.token;
  const g = await cargarGis();
  const r = await new Promise<TokenResp>((ok, mal) => {
    g.accounts.oauth2.initTokenClient({ client_id: CLIENT_ID, scope: k, callback: ok, error_callback: () => mal(new Error("No diste permiso a Google.")) }).requestAccessToken();
  });
  if (!r.access_token) throw new Error("Google no dio permiso" + (r.error ? ` (${r.error})` : "") + ".");
  cache.set(k, { token: r.access_token, vence: Date.now() + (r.expires_in ?? 3000) * 1000 });
  return r.access_token;
}
async function api<T>(url: string, scopes: string[], init: RequestInit = {}): Promise<T> {
  const t = await token(scopes);
  const res = await fetch(url, { ...init, headers: { Authorization: "Bearer " + t, ...(init.headers || {}) } });
  if (!res.ok) {
    const msg = res.status === 401 || res.status === 403 ? "Google no dio permiso para esto. Volvé a conectar tu cuenta." : res.status === 404 ? "Google no encontró el evento o el archivo." : `Google respondió con un error (${res.status}).`;
    throw new Error(msg);
  }
  return (res.status === 204 ? null : await res.json()) as T;
}

/* ---- Google Calendar ---- */
const CAL = "https://www.googleapis.com/calendar/v3/calendars/primary/events";
interface Evento { id: string; htmlLink?: string; hangoutLink?: string; attendees?: { email?: string; self?: boolean; organizer?: boolean; responseStatus?: Respuesta }[] }

/** Crea el evento e invita al candidato (Google le manda el mail con Sí / No / Quizás). */
export async function crearEntrevista(iv: Entrevista, nombre: string, puesto: string, p?: Proceso) {
  const ev = await api<Evento>(`${CAL}?sendUpdates=all&conferenceDataVersion=1`, [SCOPE_CAL], {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(eventoGoogle(iv, nombre, puesto, p)),
  });
  const m = iv.mail.trim().toLowerCase();
  const invitado = (ev.attendees ?? []).some((a) => String(a.email || "").toLowerCase() === m && !a.self && !a.organizer);
  return { id: ev.id, link: /^https:\/\//.test(ev.htmlLink || "") ? ev.htmlLink! : "", meet: /^https:\/\/meet\.google\.com\//.test(ev.hangoutLink || "") ? ev.hangoutLink! : "", invitado, respuesta: "needsAction" as Respuesta, at: Date.now() };
}
/** Lee si el candidato aceptó, rechazó o todavía no respondió. */
export async function respuestaDe(idEvento: string, mail: string): Promise<Respuesta> {
  const ev = await api<Evento>(`${CAL}/${encodeURIComponent(idEvento)}`, [SCOPE_CAL]);
  const a = (ev.attendees ?? []).find((x) => String(x.email || "").toLowerCase() === mail.trim().toLowerCase());
  return a?.responseStatus ?? "needsAction";
}

/* ---- Google Drive: base de datos de candidatos en una carpeta ---- */
export const CARPETA_BASE = "TalentMatch - Base de datos";
const DRIVE = "https://www.googleapis.com/drive/v3/files";
export interface Ficha { v: 1; nombre: string; cv: string; puesto: string; guardado: string; borrarEl: string; consentimiento: true; por: string }
export interface ArchivoBase { id: string; name: string; createdTime?: string; appProperties?: { borrarEl?: string; nombre?: string } }

export function fichaDe(nombre: string, cv: string, puesto: string, por: string, ahora = new Date()): Ficha {
  const borrar = new Date(ahora); borrar.setMonth(borrar.getMonth() + 12); // conservación de la base: 12 meses
  return { v: 1, nombre, cv, puesto, guardado: ahora.toISOString(), borrarEl: borrar.toISOString(), consentimiento: true, por };
}
let carpetaId = "";
export async function carpetaBase(): Promise<string> {
  if (carpetaId) return carpetaId;
  const q = encodeURIComponent(`name='${CARPETA_BASE}' and mimeType='application/vnd.google-apps.folder' and trashed=false`);
  const r = await api<{ files: { id: string }[] }>(`${DRIVE}?q=${q}&fields=files(id)&spaces=drive`, [SCOPE_DRIVE]);
  if (r.files?.[0]?.id) return (carpetaId = r.files[0].id);
  const c = await api<{ id: string }>(DRIVE, [SCOPE_DRIVE], { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ name: CARPETA_BASE, mimeType: "application/vnd.google-apps.folder" }) });
  return (carpetaId = c.id);
}
export async function guardarEnBase(f: Ficha): Promise<ArchivoBase> {
  const padre = await carpetaBase();
  const meta = { name: `${f.nombre} - ${f.guardado.slice(0, 10)}.json`, parents: [padre], mimeType: "application/json", appProperties: { borrarEl: f.borrarEl.slice(0, 10), nombre: f.nombre.slice(0, 100) } };
  const b = "tm" + Math.random().toString(36).slice(2);
  const body = `--${b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n${JSON.stringify(meta)}\r\n--${b}\r\nContent-Type: application/json\r\n\r\n${JSON.stringify(f)}\r\n--${b}--`;
  return api<ArchivoBase>("https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,name,createdTime,appProperties", [SCOPE_DRIVE], { method: "POST", headers: { "Content-Type": `multipart/related; boundary=${b}` }, body });
}
export async function listarBase(): Promise<ArchivoBase[]> {
  const padre = await carpetaBase();
  const q = encodeURIComponent(`'${padre}' in parents and trashed=false`);
  const r = await api<{ files: ArchivoBase[] }>(`${DRIVE}?q=${q}&fields=files(id,name,createdTime,appProperties)&orderBy=createdTime desc&pageSize=200`, [SCOPE_DRIVE]);
  return r.files ?? [];
}
export const leerFicha = (id: string) => api<Ficha>(`${DRIVE}/${encodeURIComponent(id)}?alt=media`, [SCOPE_DRIVE]);
export const borrarDeBase = (id: string) => api<null>(`${DRIVE}/${encodeURIComponent(id)}`, [SCOPE_DRIVE], { method: "DELETE" });
/** Para las pruebas: olvida la carpeta encontrada. */
export const _reiniciar = () => { carpetaId = ""; cache.clear(); };
