/* Roles y permisos de TalentMatch (matriz de docs/arquitectura/2026-12-08_roles-v1.md).
   En el navegador solo deciden qué se muestra; la seguridad real está en el backend (RLS). */
export type Rol = "rrhh" | "lider" | "admin" | "full";

export const ROLES: Record<Rol, { nombre: string }> = {
  rrhh: { nombre: "RR. HH." },
  lider: { nombre: "Líder técnico" },
  admin: { nombre: "Administrador" },
  full: { nombre: "Acceso completo" },
};

export const DEMO: Record<Exclude<Rol, "full">, string> = {
  rrhh: "rrhh@talentmatch.demo",
  lider: "lider@talentmatch.demo",
  admin: "admin@talentmatch.demo",
};

/** Cualquier mail que no sea de prueba entra con acceso completo (pedido de Matias). */
export function rolDe(mail: string): Rol {
  const m = mail.trim().toLowerCase();
  if (m === DEMO.rrhh) return "rrhh";
  if (m === DEMO.lider) return "lider";
  if (m === DEMO.admin) return "admin";
  return "full";
}

export type Accion =
  | "verCvCompleto"
  | "cargarCv"
  | "borrarCv"
  | "agendar"
  | "cambiarEstado"
  | "baseDeDatos"
  | "investigarAviso"
  | "guardarHistorial"
  | "descargarPdf"
  | "evaluarEntrevistaTecnica"
  | "pesosYCriterios"
  | "marcaEmpresa";

const PERMISOS: Record<Rol, Accion[]> = {
  rrhh: ["verCvCompleto", "cargarCv", "borrarCv", "agendar", "cambiarEstado", "baseDeDatos", "investigarAviso", "guardarHistorial", "descargarPdf"],
  lider: ["evaluarEntrevistaTecnica"],
  admin: ["verCvCompleto", "pesosYCriterios", "marcaEmpresa"],
  full: ["verCvCompleto", "cargarCv", "borrarCv", "agendar", "cambiarEstado", "baseDeDatos", "investigarAviso", "guardarHistorial", "descargarPdf", "pesosYCriterios", "marcaEmpresa"],
};

export const puede = (rol: Rol, accion: Accion): boolean => PERMISOS[rol].includes(accion);

/** El líder técnico ve solo técnicos y competencias. */
export const areasVisibles = (rol: Rol) =>
  rol === "lider" ? (["tec", "apt"] as const) : (["tec", "soft", "apt", "edu", "exp"] as const);
