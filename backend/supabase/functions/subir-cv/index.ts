// POST /subir-cv — el candidato sube su CV con el link que le pasó RR. HH.
// No pide cuenta. Valida el token, guarda el archivo en el bucket privado "cv" y registra el consentimiento.
import { cors, json, mailValido, servicio, sha256 } from "../_compartido/comun.ts";
import { CONSENTIMIENTO } from "./consentimiento.ts";

const MAX_BYTES = 5 * 1024 * 1024;
const TIPOS = ["application/pdf", "text/plain"];

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return json(req, { error: "Método no permitido" }, 405);

  let f: FormData;
  try { f = await req.formData(); } catch { return json(req, { error: "Formulario inválido" }, 400); }
  const token = String(f.get("token") ?? "");
  const nombre = String(f.get("nombre") ?? "").trim();
  const mail = String(f.get("mail") ?? "").trim().toLowerCase();
  const archivo = f.get("archivo");
  const aceptaBusqueda = f.get("acepta_busqueda") === "si";
  const aceptaBase = f.get("acepta_base") === "si";

  if (!/^[0-9a-f]{48}$/.test(token)) return json(req, { error: "El link no es válido." }, 400);
  if (nombre.length < 2 || nombre.length > 120) return json(req, { error: "Escribí tu nombre." }, 400);
  if (!mailValido(mail)) return json(req, { error: "Revisá tu mail." }, 400);
  if (!aceptaBusqueda) return json(req, { error: "Para postularte tenés que aceptar el uso de tus datos para esta búsqueda." }, 400);
  if (!(archivo instanceof File)) return json(req, { error: "Adjuntá tu CV." }, 400);
  if (archivo.size > MAX_BYTES) return json(req, { error: "El archivo pesa más de 5 MB." }, 413);
  if (!TIPOS.includes(archivo.type)) return json(req, { error: "Solo PDF o TXT." }, 415);

  const db = servicio();
  const hash = await sha256(token);
  const { data: link } = await db.from("links_subida")
    .select("org_id, busqueda_id, activo, vence").eq("token_hash", hash).maybeSingle();
  if (!link || !link.activo || new Date(link.vence) < new Date()) {
    return json(req, { error: "El link venció o ya no está activo. Pedile uno nuevo a la empresa." }, 410);
  }

  // Revisa la firma del PDF para no aceptar otro tipo de archivo renombrado
  const bytes = new Uint8Array(await archivo.arrayBuffer());
  if (archivo.type === "application/pdf" && new TextDecoder().decode(bytes.slice(0, 5)) !== "%PDF-") {
    return json(req, { error: "El archivo no es un PDF válido." }, 415);
  }
  const ext = archivo.type === "application/pdf" ? "pdf" : "txt";
  const ruta = `${link.org_id}/${crypto.randomUUID()}.${ext}`;
  const sub = await db.storage.from("cv").upload(ruta, bytes, { contentType: archivo.type, upsert: false });
  if (sub.error) return json(req, { error: "No se pudo guardar el archivo. Probá de nuevo." }, 500);

  const texto = ext === "txt" ? new TextDecoder().decode(bytes).slice(0, 60000) : null; // el PDF se lee en la app
  const { data: id, error } = await db.rpc("tm_alta_por_link", {
    tok: token, p_nombre: nombre, p_mail: mail, p_archivo: ruta, p_texto: texto,
    acepta_base: aceptaBase, version: CONSENTIMIENTO.version, hash: await sha256(CONSENTIMIENTO.texto),
  });
  if (error) {
    await db.storage.from("cv").remove([ruta]);
    return json(req, { error: "El link venció o la búsqueda ya cerró." }, 410);
  }
  return json(req, { ok: true, id, mensaje: "¡Listo! Recibimos tu CV. La empresa te va a contactar por mail." });
});
