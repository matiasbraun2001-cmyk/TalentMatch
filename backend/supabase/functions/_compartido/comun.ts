// Utilidades compartidas por las funciones de TalentMatch (Supabase Edge Functions, Deno)
import { createClient, type SupabaseClient } from "npm:@supabase/supabase-js@2";

export const URL_SUPABASE = Deno.env.get("SUPABASE_URL")!;
const CLAVE_ANON = Deno.env.get("SUPABASE_ANON_KEY")!;
const CLAVE_SERVICIO = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
// Orígenes que pueden llamar (la app y la página de subida). Se configura por variable de entorno.
const ORIGENES = (Deno.env.get("TM_ORIGENES") ?? "").split(",").map((s) => s.trim()).filter(Boolean);

export function cors(req: Request): HeadersInit {
  const o = req.headers.get("origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ORIGENES.includes(o) ? o : ORIGENES[0] ?? "",
    "Access-Control-Allow-Headers": "authorization, content-type",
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
