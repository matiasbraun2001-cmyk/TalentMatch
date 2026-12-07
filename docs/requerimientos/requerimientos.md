# Requerimientos — versión 0.1

Fecha: 2026-12-06 · Responsables: Paula y Gonzalo · Estado: propuesto (falta aprobación de Matias y Paula)

Prioridad: M = imprescindible para la versión 1, D = deseable, F = futuro.

## Funcionales

| ID | Requerimiento | Prioridad | Origen | Prueba | Estado |
| --- | --- | --- | --- | --- | --- |
| RF-01 | Iniciar sesión con usuario y contraseña reales, con bloqueo tras 5 intentos fallidos | M | Diagnóstico | PR-01: login correcto entra; 5 fallidos bloquean 15 min | Pendiente (backend) |
| RF-02 | Gestionar empresas, usuarios y roles (Administrador, Reclutador, Entrevistador, Lector) | M | Prompt maestro | PR-02: un Lector no puede editar ni ver otra empresa | Pendiente |
| RF-03 | Crear una búsqueda: puesto, requisitos obligatorios y deseables, pesos por dimensión | M | Plan TalentMatch | PR-03: pesos que no suman 100 se rechazan | Parcial (el prototipo reparte en proporción) |
| RF-04 | Cargar entre 3 y 5 CV en PDF por comparación (máximo a definir) | M | Objetivo | PR-04: 2 CV piden uno más; PDF dañado da error claro | Pendiente (definir máximo) |
| RF-05 | Extraer aptitudes, habilidades, experiencia y formación universitaria o adicional (sin secundaria) | M | Objetivo | PR-05: los 5 CV de prueba dan los datos esperados por Paula | Parcial |
| RF-06 | Puntuar cada dimensión de 1 a 5 citando la evidencia del CV | M | Criterios RR. HH. | PR-06: cada puntaje muestra una cita; sin evidencia = 1 | Pendiente |
| RF-07 | Comparar candidatos lado a lado con gráfico y ventajas/desventajas | M | Plan TalentMatch | PR-07: el ranking coincide con el cálculo manual de Paula | Orden coincide; puntaje sobrestima (ver auditoría) |
| RF-08 | Exigir revisión humana antes de cerrar el ranking | M | Doc legal | PR-08: no se puede exportar sin marcar "revisado por" | Hecho en prototipo |
| RF-09 | Registrar el consentimiento del candidato y el aviso de uso de IA | M | Doc legal | PR-09: un CV sin consentimiento no entra a la base | Hecho en prototipo |
| RF-10 | Exportar informe individual y comparativo en PDF | M | Prototipo | PR-10: el PDF trae fecha, búsqueda, revisor y pesos | Hecho en prototipo |
| RF-11 | Borrar datos del candidato a pedido y automáticamente al vencer el plazo | M | Doc legal | PR-11: tras el plazo no existen en base ni backup activo | Parcial |
| RF-12 | Tema visual por empresa (logo, colores, tipografía, textos) | D | Prompt maestro | PR-12: cambiar A no altera B; contraste menor a 4,5:1 se rechaza | Hecho en prototipo |
| RF-13 | Modo claro y oscuro con preferencia del dispositivo y guardada | D | Prompt maestro | PR-13: la preferencia persiste al volver a entrar | Hecho en prototipo |
| RF-14 | Evaluar la prueba técnica con IA como recomendación | D | Prototipo | PR-14: la IA no recibe edad, género ni nacionalidad | Hecho en prototipo |
| RF-15 | Agenda, banco de preguntas, CV desde el correo, base de candidatos | F | Prototipo | Se definen al priorizarlas | Prototipo |

## No funcionales

| ID | Requerimiento | Prioridad | Prueba |
| --- | --- | --- | --- |
| RNF-01 | Cifrado en tránsito (HTTPS) y en reposo para CV y evaluaciones | M | PNF-01: escaneo de configuración TLS sin fallas |
| RNF-02 | Aislamiento total de datos entre empresas | M | PNF-02: prueba que intenta leer otra empresa y falla |
| RNF-03 | Ningún dato personal en el almacenamiento del navegador | M | PNF-03: inspección del navegador tras una sesión |
| RNF-04 | Registro de auditoría de accesos y cambios, no borrable | M | PNF-04: cada acción del flujo deja una entrada |
| RNF-05 | Comparar 5 CV en menos de 60 segundos (sin IA) | M | PNF-05: medición con los 5 CV de prueba |
| RNF-06 | Accesibilidad WCAG 2.1 AA en ambos modos | M | PNF-06: revisión automática + prueba con teclado |
| RNF-07 | Backup diario, restauración probada cada mes | M | PNF-07: acta de restauración mensual |
| RNF-08 | Dependencias sin vulnerabilidades altas o críticas conocidas | M | PNF-08: escaneo en cada cambio |
| RNF-09 | Disponibilidad objetivo 99,5 % (a confirmar) | D | PNF-09: monitoreo mensual |
| RNF-10 | Interfaz en español rioplatense, preparada para otros idiomas | D | PNF-10: ningún texto fijo en el código |
