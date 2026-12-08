// Texto del consentimiento que ve el candidato. Si cambia, subir la versión: queda registrada con cada CV.
// BORRADOR: lo tiene que validar un abogado matriculado (bloqueantes 1 y 5).
export const CONSENTIMIENTO = {
  version: "consent-v1-2026-12-08",
  texto: [
    "Acepto que [EMPRESA] use los datos de mi CV para esta búsqueda laboral.",
    "Sé que se analizan con TalentMatch, con ayuda de inteligencia artificial, y que la decisión la toma siempre una persona.",
    "Mis datos se guardan hasta 6 meses después del cierre de la búsqueda y después se borran.",
    "Puedo pedir acceso, corrección o borrado de mis datos cuando quiera (Ley 25.326).",
    "Opcional: acepto que mi CV quede en la base de la empresa durante 12 meses para futuras búsquedas.",
  ].join("\n"),
};
