# Cambios del prototipo del 15/12/2026 (día completo)

Versión de trabajo: https://claude.ai/artifact/XZbAPJDuKQQw8MK4otPmFK (rama `claude/project-thread-gxccxr`, PR 12). El prototipo principal (nuvora-rust-omega.vercel.app) NO se tocó: se actualiza solo cuando Matias diga "pasalo al principal".

## 1. Resumen en una frase
Se renombró la mascota (Nuvi), se rediseñaron estados, agenda y comparación, se eligió la paleta "Niebla azulada", se sumaron recordatorios, plantillas y el sonido de aviso, se armó el selector de varias búsquedas, y se construyeron las 5 funciones nuevas. El flujo "Pasar al líder" se construyó y se apagó "por ahora".

## 2. Nuvi (antes Chispa)
- Cambia por hora (hora de la PC): 7:00 a 11:59 taza de café, 12:00 a 19:59 anteojos, 20:00 a 6:59 gorrito.
- Modo silencio en Configuración. No sugiere el próximo paso (Matias no lo quiso).
- Nuvi no avisa nada al abrir, cambiar, crear, cerrar o borrar una búsqueda.
- Pendiente: tono (Cercano/Formal) y nombre definitivo.

## 3. Estados, agenda y comparación
- Estado: Agendar entrevista, Avanza, No avanza (sin "Entrevista hecha").
- Agendar entrevista: sin campo Tipo, solo Videollamada o Presencial; diseño con iniciales del candidato (por ejemplo "TB"); la etiqueta dice "Con RR. HH.".
- Resultados por requisitos, sin puntaje: ★ Mejor encaje, Encaje, Encaje parcial, No encaja.
- Comparar abre solo al tocar el botón, lado a lado con Alto/Medio/Bajo.
- "Los 2 que más encajan" con los que no encajan debajo.

## 4. Diseño
- Paleta elegida: gama C "Niebla azulada" en modo claro, oscuro y descanso (sin beige). CTA verde, nunca azul.
- Modo oscuro: letras grises, verde oscuro y negras pasan a blanco suave; brillo suavizado; sin parpadeo de letras.
- Sonido de notificación: opción 5 (marimba) con volumen ajustable (`tm-vol`).

## 5. Recordatorios de entrevista y calendario
- Menú izquierdo, debajo de "Ver análisis de informe": semana, cuándo te aviso (15 min, 1 h, 1 día), próximas, "Cancelar entrevista".
- Revisa Google Calendar al abrir (solo funciona dentro de Claude). Si el candidato rechaza o se borra el evento, la entrevista se marca rechazada o cancelada.
- El artifact ahora declara conectores: Gmail (search_threads, get_thread), Google Calendar (create_event, get_event), Google Drive (create_file) y descargas.

## 6. Plantillas de búsqueda
- No hay botón "Guardar como plantilla".
- Al cerrar una búsqueda aparece "¿Guardar los criterios para futuras búsquedas?" (Aceptar / Cancelar). Se guardan criterios, etiquetas y filtros, sin ningún CV ni nombre. Se ven en Historial > Plantillas (Usar / Borrar).
- Se guardan en el navegador (clave `tm-plantillas:<email>`).

## 7. Varias búsquedas sin pisarse
- Selector: tocar el nombre de la búsqueda, arriba a la izquierda debajo del logo. Lista las búsquedas guardadas y "+ Nueva búsqueda".
- Cada búsqueda tiene su propio id (`b-auto-<id>`). Antes se guardaba por nombre del puesto y dos búsquedas con el mismo nombre se pisaban.
- Una búsqueda con nombre o requisitos pero sin CV también se guarda.
- Cerrar búsqueda: se borra su guardado automático y queda una búsqueda vacía. Funciona también sin CV propios. Con CV propios sigue pidiendo Guardar o Descartar uno por uno (nunca se guarda nada solo).
- Los campos de texto ya no muestran sugerencias del navegador.
- Limitación: fuera de Claude el guardado dura mientras la página esté abierta; con backend (V2) quedaría permanente.

## 8. Flujo del líder (apagado por ahora)
- Construido: Estado > "Pasar al líder", resumen con CV adjunto, envío por Gmail, respuesta anotada a mano ("Líder: sí avanza / no avanza"), detección de respuesta por Gmail, "Agendar entrevista técnica".
- Hoy está apagado con un interruptor (`LIDER_FLOW=false` en `prototipo/talentmatch.html`). Se reactiva poniéndolo en `true`.
- Pregunta abierta: si el líder opina SIEMPRE antes de la técnica. V2 (backend): el líder responde dentro de NUVORA y se ve Enviado, Visto, Respondió.
- Los correos de Vercel "talent-match-app" fallando no vienen del código; pedirle a Mateo que apague ese proyecto.

## 9. Las 5 funciones nuevas (prompt "5 funciones nuevas")
1. **CV anónimo por búsqueda.** Botón "CV anónimo: activado", se guarda con cada búsqueda. Aparece "Candidato 1, 2…". "Mostrar identidad" pide confirmar; el nombre se revela solo al agendar entrevista. Aclara que no es perfecto (universidad y trabajos anteriores pueden dar pistas).
2. **Reactivar candidatos de búsquedas anteriores.** Aviso "Tenés N personas de búsquedas anteriores que podrían encajar", con "Ver motivo" y "Sumar a esta búsqueda". Nunca se suma solo.
3. **Detector de duplicados.** Detecta mismo correo, mismo teléfono, nombre parecido o contenido casi igual. Opciones: Unir fichas (conserva historial, notas y estados de la ficha anterior), Son personas distintas, Cancelar la subida.
4. **Buscar en la base con palabras comunes.** La frase ("inglés avanzado y haya vendido en retail, más de 5 años, Córdoba") se convierte en filtros visibles que se pueden quitar. Entiende sinónimos y errores de tipeo y muestra el motivo de cada coincidencia.
5. **Aviso del puesto.** Se construyó un borrador de aviso con título, descripción, requisitos (excluyentes y que suman) y qué se ofrece (tono neutro, editable y copiable, sin publicar en portales). Después Matias pidió sacarlo: el botón ("Armar aviso", luego "Aviso de empleo") quedó oculto, no borrado del código (`#avbtn`), y también se ocultó el cuadro viejo de pegar el link del aviso (`#jobbtn`). El cuadro "Texto del aviso" dentro de "Editar búsqueda y criterios" ahora se llama **"Armar búsqueda"**: ahí se pega el aviso y se arman los requisitos.

Se construyeron en la misma rama de trabajo (no en cinco PR separados) para verlas juntas. Pruebas automáticas: pool de ejemplo con 3 perfiles, frase en palabras comunes, aviso, duplicado por correo (Unir), "Mostrar identidad".

## 9 bis. Arreglos de la revisión de calidad
- Tablero: Resultado y Estado quedan siempre a la vista (fijos a la derecha); los requisitos se desplazan.
- Fuera de Claude aparece un aviso fijo: lo que se carga se pierde si se cierra o recarga la página (botón "Entendido").
- La base de datos aclara que guarda solo los CV que la persona elige y dónde están las plantillas.
- El Historial ya no muestra "mejor: Candidato X (8,3/10)": era un resto del puntaje.
- Menú izquierdo: ya no marca "Entrevistas" al llegar al final del tablero (se arregló el cálculo del paso activo).
- Requisitos mínimos para aceptar una búsqueda: nombre del puesto, al menos un requisito y al menos un requisito excluyente. Si falta algo, NUVORA no deja cargar CV, dice qué falta y abre "Búsqueda y criterios". "+ Nueva búsqueda" abre ese panel directamente.

## 10. Decisiones y reglas vigentes
- Sin puntaje; requisitos Excluyente / No excluyente; nada de "imprescindible".
- Matias no es técnico: explicar en español rioplatense simple.
- Legal, backend y negocio en pausa; foco en frontend, visuales y roles.
- Mostrar una imagen antes de cambiar cuando lo pide.
- No tocar el prototipo principal sin "pasalo al principal".

## 11. Pendientes
- Tono y nombre de Nuvi; revisión en celular.
- Si el líder siempre opina antes de la técnica.
- Notificaciones y recordatorios que digan de qué búsqueda son.
- Guardar plantillas también en la cuenta de Claude (hoy en el navegador).
- Suavizar el degradé del menú en oscuro.

## 12. Revisión de usabilidad (QA)
Ver el anexo `2026-12-15-revision-usabilidad.md`.
