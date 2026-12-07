# Auditoría inicial (Gigi)

Fecha: 2026-12-06 · Actualizada: 2026-12-07 · Estado: abierta

No es un dictamen jurídico: los puntos legales de impacto alto deben validarse con un abogado matriculado.

| ID | Hallazgo | Criticidad | Responsable | Estado |
| --- | --- | --- | --- | --- |
| G-T01 | pdf.js 3.11.174 vulnerable a CVE-2024-4367 | Crítica | Mateo | Cerrada 2026-12-07 (pdf.js 6.5.438 + isEvalSupported:false) |
| G-T02 | Login acepta cualquier contraseña | Crítica (producción) | Gonzalo + Mateo | Abierta (requiere backend) |
| G-T03 | Librerías desde CDN sin verificación de integridad | Alta | Mateo | Cerrada 2026-12-07 (empaquetadas en prototipo/lib) |
| G-T04 | CV en localStorage o almacenamiento del artifact | Alta | Gonzalo | Cerrada en prototipo; en producción solo servidor |
| G-T05 | Sin repositorio, CI ni backups | Alta | Gonzalo | En curso (repositorio creado 2026-12-07) |
| G-F01 | Pesos y criterios sin validar por RR. HH. | Alta | Paula | Abierta |
| G-F02 | Puntaje por palabras clave premia cantidad de palabras | Alta | Gonzalo + Paula | Medida: mismo orden que la evaluación manual, sobrestima hasta 18 puntos (error medio 9,5) |
| G-F03 | Funciones sin requerimiento aprobado | Alta | Matias | Abierta |
| G-F04 | 3 a 5 candidatos vs máximo 10 | Media | Matias | Abierta |
| G-F05 | Sin matriz de permisos | Media | Paula + Gonzalo | Borrador en docs/requerimientos/matriz-permisos.md |
| G-F06 | Paleta sin acta de decisión | Baja | Manuel | Abierta |

## Calibración del puntaje (G-F02)

| Candidato | Manual | Prototipo | Diferencia |
| --- | --- | --- | --- |
| Tomás Quiroga | 82 | 100 | +18 |
| Martina Ibáñez | 80,5 | 95 | +14,5 |
| Lucía Ferreyra | 71,5 | 70 | −1,5 |
| Valentina Sosa | 66 | 69 | +3 |
| Rodrigo Paz | 37,5 | 48 | +10,5 |

## Registro legal (resumen)

Confirmadas (Ley 25.326): base legal e información al titular (arts. 5 y 6), calidad y destrucción (art. 4), datos sensibles (art. 7), seguridad (art. 9), transferencias internacionales (art. 12), derechos ARCO (arts. 14 a 16), contrato de encargado (art. 25). Ley 22.362: marcas de terceros solo con autorización.

Interpretaciones a validar: inscripción ante la AAIP (art. 21), decisiones automatizadas (Res. AAIP 4/2019, Convenio 108+), alcance de la Ley 23.592 y LCT a la selección por algoritmo, Ley 25.506, Ley 24.240, normas BCRA si el cliente es un banco.

Buenas prácticas: Res. AAIP 47/2018 como checklist de seguridad.
