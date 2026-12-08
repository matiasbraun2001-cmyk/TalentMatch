// Utilidades compartidas por las funciones de TalentMatch (Supabase Edge Functions, Deno)
import { createClient, type SupabaseClient } from "npm:@supabase/supabase-js@2";

export const URL_SUPABASE = Deno.env.get("SUPABASE_URL")!;
// Supabase da las claves nuevas (SUPABASE_PUBLISHABLE_KEYS / SUPABASE_SECRET_KEYS, en JSON) y las viejas
// (SUPABASE_ANON_KEY / SUPABASE_SERVICE_ROLE_KEY). Se usa la nueva si existe y si no la vieja.
function clave(nueva: string, vieja: string): string {
  try {
    const j = JSON.parse(Deno.env.get(nueva) ?? "");
    if (j && typeof j.default === "string" && j.default) return j.default;
  } catch { /* no está o no es JSON */ }
  return Deno.env.get(vieja) ?? "";
}
const CLAVE_ANON = clave("SUPABASE_PUBLISHABLE_KEYS", "SUPABASE_ANON_KEY");
const CLAVE_SERVICIO = clave("SUPABASE_SECRET_KEYS", "SUPABASE_SERVICE_ROLE_KEY");
/** Claves que puede usar la tarea diaria de borrado: clave secreta (nueva o vieja) o TM_CLAVE_PURGA. */
export const CLAVES_PURGA = [CLAVE_SERVICIO, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "", Deno.env.get("TM_CLAVE_PURGA") ?? ""]
  .filter((k) => k.length >= 20);
// Orígenes que pueden llamar (la app y la página de subida). Se configura por variable de entorno.
const ORIGENES = (Deno.env.get("TM_ORIGENES") ?? "").split(",").map((s) => s.trim()).filter(Boolean);

export function cors(req: Request): HeadersInit {
  const o = req.headers.get("origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ORIGENES.includes(o) ? o : ORIGENES[0] ?? "",
    "Access-Control-Allow-Headers": "authorization, content-type, apikey, x-client-info",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Vary": "Origin",
  };
}

export function json(req: Request, cuerpo: unknown, estado = 200): Response {
  return new Response(JSON.stringify(cuerpo), {
    status: estado,
    headers: { ...cors(req), "Content-Type": "application/json; charset=utf-8" },
  });
}

/** Cliente con la clave de servicio: saltea RLS. Usar solo para lo que no puede hacer el usuario. */
export const servicio = (): SupabaseClient =>
  createClient(URL_SUPABASE, CLAVE_SERVICIO, { auth: { persistSession: false } });

/** Cliente con la sesión del usuario que llama: respeta RLS. */
export const comoUsuario = (req: Request): SupabaseClient =>
  createClient(URL_SUPABASE, CLAVE_ANON, {
    auth: { persistSession: false },
    global: { headers: { Authorization: req.headers.get("Authorization") ?? "" } },
  });

export const anonimo = (): SupabaseClient =>
  createClient(URL_SUPABASE, CLAVE_ANON, { auth: { persistSession: false } });

export async function sha256(texto: string): Promise<string> {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(texto));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}

export const mailValido = (m: string) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m);
