// POST /invitar — el usuario con acceso completo invita a alguien a su empresa con un rol.
// Body: { org_id, mail, rol: "rrhh" | "lider" | "admin" | "full", nombre }
// Supabase le manda un mail para que cree su contraseña.
import { comoUsuario, cors, json, mailValido, servicio } from "../_compartido/comun.ts";

const ROLES = ["rrhh", "lider", "admin", "full"];

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return json(req, { error: "Método no permitido" }, 405);
  const { org_id = "", mail = "", rol = "", nombre = "" } = await req.json().catch(() => ({}));
  const m = String(mail).trim().toLowerCase();
  if (!mailValido(m) || !ROLES.includes(rol)) return json(req, { error: "Revisá el mail y el rol." }, 400);

  // Quien invita tiene que tener acceso completo en esa empresa (se pregunta con SU sesión, respetando RLS)
  const yo = comoUsuario(req);
  const { data: miRol } = await yo.rpc("tm_rol_en", { org: org_id });
  if (miRol !== "full") return json(req, { error: "Solo el acceso completo puede invitar usuarios." }, 403);

  const db = servicio();
  const inv = await db.auth.admin.inviteUserByEmail(m, { data: { nombre } });
  if (inv.error || !inv.data.user) return json(req, { error: "No se pudo mandar la invitación." }, 500);
  const { error } = await db.from("miembros").upsert({ org_id, user_id: inv.data.user.id, rol, nombre });
  if (error) return json(req, { error: "No se pudo asignar el rol." }, 500);
  return json(req, { ok: true });
});
