# Revisión del estado actual y lista cerrada de la v1

- Fecha: 2026-12-08
- Pedido por: Matias
- Revisan: Gonzalo (arquitectura) y Gigi (auditoría). Son roles virtuales del equipo de consultoría: es una revisión asistida, no una auditoría externa.
- Base de la revisión: prototipo v1796699273-cdd6, repo commit b015139, 22 parches y 7 pruebas automáticas vigentes.

## Resumen

La app ya cubre el flujo completo de una búsqueda:

1. Aviso.
2. CV.
3. Ranking.
4. Entrevista.
5. Evaluación técnica.
6. Devolución.
7. Cierre.

Todo eso funciona solo dentro del navegador. Las tres brechas de fondo son:

- No hay servidor.
- Los permisos se aplican solo en la pantalla.
- El puntaje no está calibrado.

Desde el 6 de diciembre la v1 creció de 17 a unas 30 funciones. Por eso proponemos congelar la lista (ver al final).

## Gonzalo: arquitectura

| # | Hallazgo | Riesgo | Qué hacer |
| --- | --- | --- | --- |
| A1 | Toda la app es un único HTML de 339 KB, armado aplicando 22 parches en orden sobre una plantilla. | Alto: cada cambio nuevo es más difícil y más frágil. | En la v1 real, separar en componentes (React + TypeScript, como dice el diagnóstico). Los parches quedan como historia del prototipo. |
| A2 | Los roles (RR. HH., líder, administrador, acceso completo) se aplican ocultando botones y bloqueando clics. | Alto: cualquiera con conocimientos técnicos los saltea. | Permisos en la base de datos con RLS (está en el código del backend que sigue). |
| A3 | Los CV viven en la memoria del navegador o en el espacio privado de Claude del usuario. | Alto: no se pueden compartir entre personas reales ni auditar. | Servidor con almacenamiento cifrado y vencimiento automático. |
| A4 | Las tres funciones ocultas (blandas en la entrevista, adaptar con IA, evaluación con IA) siguen en el código, apagadas con banderas. | Bajo. | Mantenerlas apagadas y decidir en la v2 si vuelven. |
| A5 | El puntaje mezcla palabras clave con reglas. Sobreestima hasta 18 puntos a los mejores y satura en 100. | Medio: la terna puede salir bien ordenada pero con números engañosos. | Calibración en escala del 1 al 10 por área (paso 7 del plan). |
| A6 | El mail para leer CV usa permisos restringidos de Google, que piden verificación y evaluación anual. | Medio: demora de semanas para salir a producción. | Pedir la verificación al empezar el backend y, mientras tanto, usar la casilla por búsqueda. |

## Gigi: auditoría

| # | Hallazgo | Severidad | Estado o qué hacer |
| --- | --- | --- | --- |
| G-T01 | Vulnerabilidad de pdf.js | Crítica | Resuelta el 07/12 |
| G-T02 | Login sin contraseña real | Alta | Pendiente: backend, paso 4 del plan |
| G-T03 | Librerías desde CDN | Media | Resuelta el 07/12 |
| G-T04 | CV en el almacenamiento del navegador | Alta | Resuelta en el prototipo (solo en memoria) |
| G-T05 | Repositorio | Media | Resuelta: repo privado con historial completo |
| G-T06 (nuevo) | En el navegador quedan el mail del usuario (`tm-session`), el registro legal (`tm-legal:`) y los mails de los líderes (`tm-lider:`). Son datos personales de empleados, no de candidatos, pero RNF-03 pide no dejar ninguno. | Media | Pasarlos al servidor en la v1. En el prototipo se aceptan. |
| G-T07 (nuevo) | Dos pruebas viejas (pw15 y pw16) fallan a propósito porque cambiaron los estados y se ocultó el panel de blandas. | Baja | Actualizarlas o retirarlas. |
| G-T08 (nuevo) | El modo ciego cambia los nombres en la pantalla, pero el PDF descargado y los mensajes de Chispa siguen mostrando el nombre real. | Media | Aplicar el modo ciego también al PDF y a los avisos. |
| G-F02 | El puntaje sobreestima frente a la evaluación manual | Alta | Pendiente: calibración del 1 al 10 |
| G-F05 | Matriz de permisos | Media | Resuelta: roles v1 (docs/arquitectura/2026-12-08_roles-v1.md) |
| G-F06 | Paleta final | Baja | Resuelta: Bosque al alba |
| G-F07 (nuevo) | La regla de restar un punto si el CV dice "prestigiosa" puede verse como trato desigual según cómo se escribe el CV. | Media | Revisión de Laura (paso 3 del plan) |

## Lista cerrada de funciones de la v1

**Propuesta: congelar.** Lo que no está en esta lista va a la v2. Matias puede cambiarla una sola vez, antes de empezar el backend.

**Entra en la v1 (M):**

1. **Ingreso y permisos**
   - Login real.
   - Roles RR. HH., líder técnico, administrador y acceso completo.
2. **Búsquedas**
   - Aviso por link, texto o PDF.
   - Competencias que cambian según el rubro.
   - Pesos por tipo de puesto.
3. **CV**
   - Carga de hasta 50 CV: archivo, texto pegado, Gmail u Outlook (confirmado por Matias en el bloque 4) o casilla de mail por búsqueda. Para leer Gmail en producción hace falta la verificación de Google: mientras tanto se usa la casilla.
   - Link para que el candidato suba su CV.
4. **Evaluación**
   - Ranking con torta explicada y puntaje por área del 1 al 10.
   - Modo ciego.
   - Revisión humana antes de exportar.
5. **Entrevistas**
   - Agenda con o sin RR. HH., o técnica, con Google Calendar.
   - Prueba técnica adjunta y evaluada solo por el líder.
6. **Seguimiento**
   - Estado: Por realizar / Entrevista hecha.
   - Visto bueno del líder.
   - Devolución redactada por IA y enviada por la persona.
7. **Base de datos y cierre**
   - Base de datos con consentimiento y sugeridos.
   - Cierre de búsqueda: borrar los CV o pasarlos a la base.
8. **Seguimiento del proceso:** métricas de la búsqueda.
9. **Para cada empresa**
   - Marca propia.
   - Modo claro y oscuro.
10. **Exportar:** PDF individual y comparativo.
11. **Cumplimiento legal**
    - Consentimientos.
    - "Mis datos".
    - Borrado a los 6 meses (búsqueda) y a los 12 meses (base).
    - Leyenda de la AAIP.

**Queda para la v2 (F):**

- Evaluación con IA.
- Adaptar el perfil con IA.
- Blandas en la entrevista.
- Preguntas de entrevista.
- Que el candidato elija el horario.
- Asistente por WhatsApp.
- Integración con portales.
- Detección de CV inconsistentes.
- Rol de lector de gerencia.
