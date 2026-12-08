// POST /login — login real con mail y contraseña. Bloquea 15 minutos tras 5 intentos fallidos (RF-01).
// Devuelve la sesión de Supabase y los roles del usuario en cada empresa.
import { anonimo, cors, json, mailValido, servicio } from "../_compartido/comun.ts";

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return json(req, { error: "Método no permitido" }, 405);
  const { mail = "", password = "" } = await req.json().catch(() => ({}));
  const m = String(mail).trim().toLowerCase();
  if (!mailValido(m) || !password) return json(req, { error: "Revisá el mail y la contraseña." }, 400);

  const db = servicio();
  const { data: bloqueado } = await db.rpc("tm_login_bloqueado", { p_mail: m });
  if (bloqueado) return json(req, { error: "Demasiados intentos. Probá de nuevo en 15 minutos." }, 423);

  const { data, error } = await anonimo().auth.signInWithPassword({ email: m, password: String(password) });
  if (error || !data.session) {
    await db.rpc("tm_login_fallo", { p_mail: m });
    // Mismo mensaje para mail inexistente o contraseña mala: no revela qué cuentas existen
    return json(req, { error: "El mail o la contraseña no coinciden." }, 401);
  }
  await db.rpc("tm_login_ok", { p_mail: m });
  const { data: roles } = await db.from("miembros")
    .select("org_id, rol, organizaciones(nombre)").eq("user_id", data.user.id);
  await db.from("auditoria").insert({ user_id: data.user.id, accion: "login", objeto: "auth" });
  return json(req, { session: data.session, roles: roles ?? [] });
});
