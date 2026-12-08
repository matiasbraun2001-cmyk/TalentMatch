// POST /purgar — tarea diaria: borra los candidatos vencidos y sus archivos del almacenamiento.
// Se programa desde Supabase (Integrations > Cron) con la clave de servicio en el encabezado Authorization.
import { CLAVES_PURGA, json, servicio } from "../_compartido/comun.ts";

Deno.serve(async (req) => {
  const auth = req.headers.get("Authorization") ?? "";
  if (!CLAVES_PURGA.some((k) => auth === `Bearer ${k}`)) return json(req, { error: "No autorizado" }, 401);
  const db = servicio();
  const { data: borrados, error } = await db.rpc("tm_purgar");
  if (error) return json(req, { error: error.message }, 500);

  const { data: pend } = await db.from("archivos_a_borrar").select("ruta, bucket").limit(1000);
  let archivos = 0;
  for (const b of ["cv", "pruebas"]) {
    const rutas = (pend ?? []).filter((x) => x.bucket === b).map((x) => x.ruta);
    if (!rutas.length) continue;
    const r = await db.storage.from(b).remove(rutas);
    if (!r.error) {
      await db.from("archivos_a_borrar").delete().in("ruta", rutas);
      archivos += rutas.length;
    }
  }
  return json(req, { candidatos_borrados: borrados, archivos_borrados: archivos });
});
