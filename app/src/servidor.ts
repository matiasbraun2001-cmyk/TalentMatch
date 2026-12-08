/* Conexión con el backend de NUVORA en Supabase (etapa 5).
   Si no hay clave pública configurada, la app sigue en modo prototipo (todo en el navegador).
   La seguridad real la ponen las políticas RLS del servidor: acá solo se piden datos. */
import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import type { Rol } from "./roles";

export interface ConfigServidor { url: string; clave: string; paginaSubida?: string }
export interface SesionServidor { mail: string; rol: Rol; orgId: string; empresa: string; userId: string }
export interface BusquedaServidor { id: string; puesto: string; requisitos: string; area: string; pesos: Record<string, number> | null }
export interface CandidatoServidor { id: string; nombre: string; texto: string; archivo: string | null; fuente: string }
export interface VistaTecnica { id: string; nombre: string; tecnicas: { nombre: string; estado: string; puntaje: number | null }[]; competencias: { nombre: string; estado: string; puntaje: number | null }[] }
export interface Competencia { area: "tec" | "soft" | "apt" | "edu" | "exp"; nombre: string; estado: "acreditada" | "declarada" | "parcial" | "a validar" | "falta" | "transferible"; puntaje?: number }

const env = (import.meta as unknown as { env?: Record<string, string | boolean | undefined> }).env ?? {};
const str = (k: string) => (typeof env[k] === "string" ? (env[k] as string) : "");
// Proyecto nuvora-piloto. La clave "publishable" es pública por diseño (la seguridad está en RLS), por eso puede ir en el código.
const CLAVE_PILOTO = "sb_publishable_EzttHMttwH4mc-35cuGB5w_vcLVyF1s";
const clave = str("VITE_SUPABASE_PUBLISHABLE_KEY") || (env.PROD === true && str("VITE_MODO") !== "prototipo" ? CLAVE_PILOTO : "");
/** Con servidor: en la versión publicada siempre; en desarrollo solo si se configura la clave. */
export const CONFIG: ConfigServidor | null = clave
  ? {
      url: str("VITE_SUPABASE_URL") || "https://ahzgwtdbxdeploumqhez.supabase.co",
      clave,
      paginaSubida: str("VITE_PAGINA_SUBIDA") || (typeof location !== "undefined" ? `${location.origin}/subir-cv.html` : undefined),
    }
  : null;

export class ErrorServidor extends Error {}

/** Lector de PDF/TXT que se usa para los CV que llegan por el link (el servidor guarda el archivo, no el texto). */
type Lector = (f: File) => Promise<string>;

export function crearServidor(cfg: ConfigServidor, leer?: Lector) {
  const db: SupabaseClient = createClient(cfg.url, cfg.clave, { auth: { persistSession: false, autoRefreshToken: true } });
  let sesion: SesionServidor | null = null;

  const necesito = () => { if (!sesion) throw new ErrorServidor("Tenés que iniciar sesión."); return sesion; };
  const falla = (e: { message?: string } | null, texto: string) => { if (e) throw new ErrorServidor(`${texto}${e.message ? ` (${e.message})` : ""}`); };

  return {
    db,
    get sesion() { return sesion; },

    /** Login real: función `login` (bloquea tras 5 intentos) y después la sesión queda en el cliente. */
    async entrar(mail: string, password: string): Promise<SesionServidor> {
      const r = await fetch(`${cfg.url}/functions/v1/login`, {
        method: "POST", headers: { "Content-Type": "application/json", apikey: cfg.clave },
        body: JSON.stringify({ mail, password }),
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new ErrorServidor(j.error ?? "No se pudo iniciar sesión.");
      await db.auth.setSession({ access_token: j.session.access_token, refresh_token: j.session.refresh_token });
      const rol = j.roles?.[0];
      if (!rol) throw new ErrorServidor("Tu usuario todavía no está asignado a ninguna empresa. Pedile acceso a quien administra NUVORA.");
      sesion = { mail: j.session.user.email, userId: j.session.user.id, rol: rol.rol, orgId: rol.org_id, empresa: rol.organizaciones?.nombre ?? "" };
      return sesion;
    },

    async salir() { sesion = null; await db.auth.signOut({ scope: "local" }).catch(() => undefined); },

    /** La búsqueda abierta más reciente de la empresa; si no hay y el rol puede, la crea. */
    async busquedaActual(porDefecto: { puesto: string; requisitos: string; area: string }): Promise<BusquedaServidor | null> {
      const s = necesito();
      const { data, error } = await db.from("busquedas").select("id, puesto, requisitos, area, pesos")
        .eq("org_id", s.orgId).eq("estado", "abierta").order("creada", { ascending: false }).limit(1);
      falla(error, "No se pudo leer la búsqueda.");
      if (data?.length) return data[0] as BusquedaServidor;
      if (s.rol !== "rrhh" && s.rol !== "full") return null;
      const ins = await db.from("busquedas").insert({ org_id: s.orgId, ...porDefecto }).select("id, puesto, requisitos, area, pesos").single();
      falla(ins.error, "No se pudo crear la búsqueda.");
      return ins.data as BusquedaServidor;
    },

    async guardarBusqueda(id: string, d: { puesto: string; requisitos: string; area: string; pesos?: Record<string, number> }) {
      const { error } = await db.from("busquedas").update(d).eq("id", id);
      falla(error, "No se pudo guardar la búsqueda.");
    },

    /** Candidatos de la búsqueda con el texto del CV (queda registrado quién lo miró). Solo RR. HH., admin y acceso completo. */
    async candidatos(busquedaId: string): Promise<CandidatoServidor[]> {
      necesito();
      const { data, error } = await db.from("candidatos").select("id, nombre, cv_archivo, fuente").eq("busqueda_id", busquedaId).order("creado");
      falla(error, "No se pudieron leer los candidatos.");
      const out: CandidatoServidor[] = [];
      for (const c of data ?? []) {
        const t = await db.rpc("tm_ver_cv", { cand: c.id });
        falla(t.error, "No se pudo abrir el CV.");
        let texto = (t.data as string | null) ?? "";
        if (!texto && c.cv_archivo && leer) {
          // CV subido por el link: el servidor guarda el PDF; se lee acá y se guarda el texto para la próxima
          const f = await db.storage.from("cv").download(c.cv_archivo);
          if (!f.error && f.data) {
            texto = await leer(new File([f.data], c.cv_archivo.split("/").pop() ?? "cv.pdf", { type: f.data.type || "application/pdf" })).catch(() => "");
            if (texto) await db.from("candidatos").update({ cv_texto: texto }).eq("id", c.id);
          }
        }
        out.push({ id: c.id, nombre: c.nombre, texto, archivo: c.cv_archivo, fuente: c.fuente });
      }
      return out;
    },

    /** RR. HH. o acceso completo cargan un CV: el archivo va al depósito privado y el texto a la tabla. */
    async subirCV(busquedaId: string, nombre: string, texto: string, archivo?: File): Promise<string> {
      const s = necesito();
      let ruta: string | null = null;
      if (archivo) {
        const ext = archivo.type === "application/pdf" ? "pdf" : "txt";
        ruta = `${s.orgId}/${crypto.randomUUID()}.${ext}`;
        const up = await db.storage.from("cv").upload(ruta, archivo, { contentType: ext === "pdf" ? "application/pdf" : "text/plain", upsert: false });
        falla(up.error, "No se pudo guardar el archivo del CV.");
      }
      const ins = await db.from("candidatos")
        .insert({ org_id: s.orgId, busqueda_id: busquedaId, nombre: nombre.slice(0, 120), cv_texto: texto, cv_archivo: ruta, fuente: archivo ? "archivo" : "pegado" })
        .select("id").single();
      if (ins.error) { if (ruta) await db.storage.from("cv").remove([ruta]); falla(ins.error, "No se pudo guardar el candidato."); }
      const id = (ins.data as { id: string }).id;
      // Quien carga declara tener el consentimiento del candidato (casilla obligatoria en la pantalla)
      const con = await db.from("consentimientos").insert({ org_id: s.orgId, candidato_id: id, alcance: "busqueda", texto_version: "carga-rrhh-v1", texto_hash: "declarado-por-rrhh", via: "rrhh" });
      falla(con.error, "No se pudo registrar el consentimiento.");
      return id;
    },

    async borrarCandidato(id: string) {
      const { error } = await db.from("candidatos").delete().eq("id", id);
      falla(error, "No se pudo borrar el candidato.");
    },

    /** Guarda lo que detectó el motor, para que el líder técnico vea técnicos y competencias sin ver el CV. */
    async guardarCompetencias(candidatoId: string, lista: Competencia[]) {
      const s = necesito();
      const del = await db.from("competencias").delete().eq("candidato_id", candidatoId);
      falla(del.error, "No se pudieron actualizar las competencias.");
      if (!lista.length) return;
      const { error } = await db.from("competencias").insert(lista.map((c) => ({ org_id: s.orgId, candidato_id: candidatoId, ...c, puntaje: c.puntaje ?? null })));
      falla(error, "No se pudieron guardar las competencias.");
    },

    /** Vista del líder técnico: sin contacto ni CV. */
    async vistaTecnica(busquedaId: string): Promise<VistaTecnica[]> {
      const { data, error } = await db.rpc("tm_candidatos_tecnicos", { bus: busquedaId });
      falla(error, "No se pudo leer la vista técnica.");
      return ((data ?? []) as { candidato_id: string; nombre: string; tecnicas: VistaTecnica["tecnicas"]; competencias: VistaTecnica["competencias"] }[])
        .map((x) => ({ id: x.candidato_id, nombre: x.nombre, tecnicas: x.tecnicas ?? [], competencias: x.competencias ?? [] }));
    },

    /** Link para que el candidato suba su CV. El token viaja en el # (no queda en registros) y se muestra una sola vez. */
    async crearLink(busquedaId: string, dias = 30): Promise<string> {
      const s = necesito();
      const { data, error } = await db.rpc("tm_crear_link", { bus: busquedaId, dias });
      falla(error, "No se pudo crear el link.");
      const base = cfg.paginaSubida || "subir-cv.html";
      return `${base}#t=${data as string}&e=${encodeURIComponent(s.empresa)}`;
    },
  };
}
export type Servidor = ReturnType<typeof crearServidor>;
