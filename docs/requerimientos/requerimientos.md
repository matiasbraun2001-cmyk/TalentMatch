# Requerimientos — versión 0.1

Fecha: 2026-12-06 · Actualizado: 2026-12-07 con las respuestas de Matias al bloque 1 · Responsables: Paula y Gonzalo · Estado: propuesto (falta aprobación de Paula)

Prioridad: M = imprescindible para la versión 1, D = deseable, F = futuro.

## Funcionales

| ID | Requerimiento | Prioridad | Origen | Prueba | Estado |
| --- | --- | --- | --- | --- | --- |
| RF-01 | Iniciar sesión con usuario y contraseña reales, con bloqueo tras 5 intentos fallidos | M | Diagnóstico | PR-01: login correcto entra; 5 fallidos bloquean 15 min | Pendiente (backend) |
| RF-02 | Gestionar empresas, usuarios y roles (Administrador, Reclutador, Entrevistador, Lector) | M | Prompt maestro | PR-02: un Lector no puede editar ni ver otra empresa | Pendiente |
| RF-03 | Crear una búsqueda: puesto, requisitos obligatorios y deseables, pesos por dimensión | M | Plan TalentMatch | PR-03: pesos que no suman 100 se rechazan | Parcial (el prototipo reparte en proporción) |
| RF-04 | Cargar hasta 50 CV (PDF o TXT) por comparación | M | Matias, bloque 1 | PR-04: 50 CV entran; el 51 avisa el límite; PDF dañado da error claro | Hecho en prototipo |
| RF-05 | Extraer aptitudes, habilidades, experiencia y formación universitaria o adicional (sin secundaria) | M | Objetivo | PR-05: los 5 CV de prueba dan los datos esperados por Paula | Parcial |
| RF-06 | Comparar a todos por igual en competencias, tecnologías y habilidades hard y soft; puntuar cada dimensión de 1 a 5 citando la evidencia | M | Criterios RR. HH. + Matias, bloque 1 | PR-06: cada puntaje muestra una cita; sin evidencia = 1 | Parcial (pesos 35/25/20/10/10 en prototipo; falta escala 1 a 5) |
| RF-06b | Cursos y capacitaciones adicionales como diferencial solo para quien se destaca (a 10 puntos o menos del mejor): hasta +5 y desempate | M | Matias, bloque 1 | PR-06b: un candidato fuera del grupo destacado no suma por cursos; dos empatados se ordenan por cursos | Hecho en prototipo |
| RF-07 | Comparar candidatos lado a lado con gráfico y ventajas/desventajas | M | Plan TalentMatch | PR-07: el ranking coincide con el cálculo manual de Paula | Orden coincide; puntaje sobrestima (ver auditoría) |
| RF-08 | Exigir revisión humana antes de cerrar el ranking | M | Doc legal | PR-08: no se puede exportar sin marcar "revisado por" | Hecho en prototipo |
| RF-09 | Registrar el consentimiento del candidato y el aviso de uso de IA | M | Doc legal | PR-09: un CV sin consentimiento no entra a la base | Hecho en prototipo |
| RF-10 | Exportar informe individual y comparativo en PDF | M | Prototipo | PR-10: el PDF trae fecha, búsqueda, revisor y pesos | Hecho en prototipo |
| RF-11 | Borrar datos del candidato a pedido y automáticamente al vencer el plazo | M | Doc legal | PR-11: tras el plazo no existen en base ni backup activo | Parcial |
| RF-12 | Tema visual por empresa (logo, colores, tipografía, textos) | D | Prompt maestro | PR-12: cambiar A no altera B; contraste menor a 4,5:1 se rechaza | Hecho en prototipo |
| RF-13 | Modo claro y oscuro con preferencia del dispositivo y guardada | D | Prompt maestro | PR-13: la preferencia persiste al volver a entrar | Hecho en prototipo |
| RF-14 | Evaluar la prueba técnica con IA como recomendación | D | Prototipo | PR-14: la IA no recibe edad, género ni nacionalidad | Hecho en prototipo |
| RF-15 | Funciones actuales del prototipo en la versión 1: agenda, banco de preguntas, CV desde el correo, base de candidatos, IA con prueba técnica, aviso por link, mascota | M | Matias, bloque 1 | Una prueba por función al pasarlas a la versión 1 | Prototipo |
| RF-16 | Crear el evento de entrevista en Google Calendar e invitar al candidato (aviso de Google por mail) | M | Matias, bloque 1 | PR-16: el evento aparece en el calendario del reclutador con el candidato invitado | Hecho en prototipo (requiere conectar Google Calendar) |
| RF-17 | La app recomienda; nunca descarta candidatos en forma automática | M | Matias, bloque 1 | PR-17: ningún candidato queda fuera del ranking sin acción de una persona | Cumple |

## No funcionales

| ID | Requerimiento | Prioridad | Prueba |
| --- | --- | --- | --- |
| RNF-01 | Cifrado en tránsito (HTTPS) y en reposo para CV y evaluaciones | M | PNF-01: escaneo de configuración TLS sin fallas |
| RNF-02 | Aislamiento total de datos entre empresas | M | PNF-02: prueba que intenta leer otra empresa y falla |
| RNF-03 | Ningún dato personal en el almacenamiento del navegador | M | PNF-03: inspección del navegador tras una sesión |
| RNF-04 | Registro de auditoría de accesos y cambios, no borrable | M | PNF-04: cada acción del flujo deja una entrada |
| RNF-05 | Comparar 50 CV en menos de 60 segundos (sin IA) | M | PNF-05: medición con 50 CV de prueba |
| RNF-06 | Accesibilidad WCAG 2.1 AA en ambos modos | M | PNF-06: revisión automática + prueba con teclado |
| RNF-07 | Backup diario, restauración probada cada mes | M | PNF-07: acta de restauración mensual |
| RNF-08 | Dependencias sin vulnerabilidades altas o críticas conocidas | M | PNF-08: escaneo en cada cambio |
| RNF-09 | Disponibilidad objetivo 99,5 % (a confirmar) | D | PNF-09: monitoreo mensual |
| RNF-10 | Interfaz en español rioplatense, preparada para otros idiomas | D | PNF-10: ningún texto fijo en el código |
