# Bloqueantes legales antes de usar CV reales: qué se puede hacer y qué mejorar

- Fecha: 2026-12-08
- Revisora: Laura (rol simulado de abogada, asistido por IA). No es un dictamen: lo tiene que validar un abogado matriculado.
- Pedido por: Matias ("que revisen los bloqueantes legales antes del CV y que diga qué se puede hacer y mejorar")
- Base: revisión del 07/12 (docs/validaciones/2026-12-07_revision-legal-laura.md), con 9 bloqueantes, y los cambios del 08/12 (roles, modo ciego, métricas, sugeridos de la base y ocultar la IA).

## Resumen

De los 9 bloqueantes:

- **3 avanzan con trabajo nuestro:** seguridad (4), borrado y derechos (7) y textos y registro del consentimiento (5).
- **4 necesitan a personas de afuera:** abogado (1), clientes (2), proveedores (3) y Paula (6).
- **El de Calendar (8) se resuelve con un cambio chico.**
- **La inscripción en la AAIP (9) es un trámite.**

Los cambios del 08/12 mejoran el cumplimiento, salvo la regla de "prestigiosa", que conviene revisar.

## Bloqueante por bloqueante

| # | Bloqueante | Estado al 08/12 | Qué se puede hacer ya | Quién |
| --- | --- | --- | --- | --- |
| 1 | Validación por un abogado matriculado | Pendiente | Mandarle el [informe legal consolidado](https://claude.ai/artifact/MDvtSJhACXqrFT8nZKthmR) y este documento. Tiene 13 preguntas preparadas. | Matias |
| 2 | Contrato de encargado firmado con cada cliente | Borrador de 17 cláusulas | Dejar listo el modelo de contrato con los anexos de datos, seguridad y subencargados, para firmarlo apenas haya un cliente. | Abogado + Matias |
| 3 | Transferencia internacional (Anthropic, Google, alojamiento) | Pendiente | Revisar si los términos comerciales de cada proveedor ya incluyen cláusulas equivalentes a la Res. 188/2026. Si no, firmar el módulo encargado a encargado. Conviene elegir un alojamiento con región en Sudamérica para achicar el problema. | Gonzalo + abogado |
| 4 | Seguridad mínima en producción | En curso | El código del backend que sigue en el plan incluye login real, roles con permisos en la base, cifrado, separación por empresa, registro de auditoría que no se puede borrar y backups. | Mateo / Gonzalo |
| 5 | Textos finales y registro del consentimiento | Parcial: hay casillas y registro en el navegador | Guardar cada consentimiento en el servidor con el texto, la versión, la fecha y quién lo dio. Pedir el de la base de 12 meses aparte, sin casilla premarcada. Sumar el link de subida de CV, donde el propio candidato acepta. | Mateo + abogado |
| 6 | Pesos validados por Paula y prueba de sesgo | Pesos por rubro propuestos, sin firma | Paula firma las plantillas por rubro. Se hace una prueba de sesgo: mismos CV cambiando solo el nombre, el género implícito o la institución, y el puntaje no tiene que moverse. El modo ciego ayuda. | Paula + Gigi |
| 7 | Borrado automático y derechos (acceso, rectificación, supresión, explicación) | Parcial: "Mis datos" y borrado en el navegador | Tarea programada en el servidor que borre a los 6 y 12 meses. Formulario de derechos para el candidato, que llegue a RR. HH. con aviso de plazo (10 días corridos o 5 hábiles). | Mateo |
| 8 | Plantilla de Calendar sin datos internos | Parcial | Revisar que la invitación lleve solo puesto, fecha, modalidad y notas para la persona. Nunca puntaje, estado ni comentarios del líder. Hoy cumple, pero falta un control que lo impida. | Mateo |
| 9 | Inscripción en la AAIP | Pendiente | Inscribir la base de usuarios de TalentMatch en el registro de la AAIP y avisar a cada cliente que inscriba su base de candidatos. | Matias |

## Cambios del 08/12 vistos desde lo legal

| Cambio | Efecto | Qué mejorar |
| --- | --- | --- |
| Roles: el líder ve solo lo técnico | Mejora la minimización de datos (art. 4): el líder no ve contacto ni datos personales | Que en el servidor el líder tampoco *reciba* esos datos, no solo que no los vea |
| Administrador que solo mira | Bien para la segregación de funciones | Registrar en la auditoría cada vez que mira un CV completo |
| Modo ciego | Reduce el sesgo (Ley 23.592, Convenio OIT 111) | Aplicarlo también al PDF y a los avisos de Chispa (G-T08). Considerar que esté prendido por defecto en la primera revisión |
| Sugeridos de la base | Válido si el candidato consintió las búsquedas futuras | Mostrar en el sugerido la fecha de vencimiento del consentimiento. No sugerir CV vencidos |
| IA de evaluación oculta | Baja el riesgo de transferencia y de decisión automatizada mientras no se use | Si vuelve en la v2, mantener la revisión humana obligatoria y el aviso al candidato |
| Regla de "prestigiosa" (−1 punto) | **Riesgo**: penaliza cómo está escrito el CV, no lo que la persona sabe. Puede leerse como trato desigual | Recomendación: en vez de restar, ignorar la palabra (que no sume ni reste) y documentarlo. Decide Matias |

## Qué puede esperar

Sigue igual que el 07/12:

- **BCRA:** cuando haya un banco interesado.
- **Ley 24.240:** si algún día se cobra a consumidores.
- **Seguimiento de los proyectos de ley:** 1751-D-2026 y 3397-D-2026.
