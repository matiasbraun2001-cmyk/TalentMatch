# Historial de cambios

## 2026-12-15 — Engranaje de Configuración, "Mi correo" y campanita
- Un solo botón "Configuración" (engranaje) en el menú, que reemplaza al sol y la luna. Tiene tres secciones: Preferencias (modo Claro, Oscuro o Descanso; colores para daltonismo; tamaño de letra Pequeña, Normal, Mediana o Grande, con renglón de muestra), Notificaciones (sonido activado o desactivado, con botón para probarlo) y Etiquetas (los 6 grupos elegidos, solo para ver por ahora).
- Las preferencias son personales: las cambia cada persona con cualquier rol y quedan guardadas.
- "Mi mail" pasa a decir "Mi correo" (y los demás textos que se ven).
- Parche prototipo/patch-2026-12-15a.py.
- Campanita de notificaciones (arriba a la derecha): contador de sin leer, panel con las avisos más nuevos primero, marcar una o todas como leídas y "Ver detalle" que lleva a la persona. Colores por tipo, siempre con ícono y texto: verde aceptada, rojo rechazada, amarillo pendiente, azul entrevista programada, violeta recordatorio, naranja reprogramación.
- Estados de la invitación (pendiente, aceptada, rechazada, cancelada, reprogramación solicitada, sin respuesta), separados del estado del proceso, con su etiqueta en la agenda. Sin avisos repetidos. Al agendar una entrevista técnica el aviso le llega a RR. HH. y al líder técnico. Plazo para "sin respuesta" y frecuencia de revisión configurables en Configuración. Cada rol ve solo sus avisos.
- En el prototipo las respuestas del candidato se simulan desde el panel ("Probar respuestas del candidato"); lo real necesita el servidor. Parche prototipo/patch-2026-12-15b.py.
- Se saca la tarjeta "Agenda de entrevistas" (pedido de Matias): el estado de la invitación se ve en la columna Entrevista del tablero y las entrevistas se agendan o editan desde ahí. Parche prototipo/patch-2026-12-15c.py.
- Modo daltónico más notorio (paleta azul, naranja y rosa en áreas, puntajes, notificaciones y estados) y colores claro/oscuro fijados de forma explícita. Parche prototipo/patch-2026-12-15d.py.
- Íconos en los modos de color: sol (Día), luna (Oscuro) y cama (Descanso). Parche prototipo/patch-2026-12-15e.py.
- Etiquetas editables (Configuración > Etiquetas): quien maneja el sistema (Administrador o acceso completo) puede agregar, cambiar y sacar etiquetas y grupos, y volver a las originales; los demás roles solo las ven. Se guardan solas. Parche prototipo/patch-2026-12-15f.py.
- Recordatorio de invitaciones pendientes con frecuencia a elección en Configuración > Notificaciones: cada 15 minutos, media hora, 4 horas u 8 horas. Se repite mientras no haya respuesta y se corta si la persona responde o se cancela. Parche prototipo/patch-2026-12-15g.py.
- 15/12 (t): Ordenar con sentido (mayor/menor) y años de experiencia; paso "Informe" en el menú lateral; filtros Entrevista, Prueba técnica, Experiencia y Etiquetas (sin Estado); etiquetas de inglés, certificación, jornada y contrato; competencias en las notas de análisis.
- 15/12 (u): se saca todo lo de prueba técnica, evaluación/entrevista técnica del líder e IA; el filtro "Prueba técnica" pasa a "Nota".
- 15/12 (v): notas de análisis abiertas por defecto; Chispa fija (no se arrastra); al entrar dice "¡Hola!".
- 15/12 (w): al entrar, Chispa dice solo "¡Hola!" (sin otros avisos) hasta que la persona toca algo.
- 15/12 (x): menú lateral con "Ver análisis de informe" siempre visible, lleva al informe del candidato.
- 15/12 (y): aviso bajo la fila cuando el estado es Avanza (Agendar entrevista, Dar devolución, Ver análisis de informe) o No avanza (Borrar, Dar devolución, Ver análisis); mensajes de devolución sugeridos.
- 15/12 (z): "Guardar para futuras búsquedas" también en el aviso No avanza (sigue en el informe); los CV que no encajan tienen "Ver informe".
- 15/12 (za): sello de versión en el menú lateral.
- 15/12 (zb): se sacan Agendar y Ver informe de la fila (queda solo el aviso); CV que no encajan: Ver informe, Ver CV y Borrar; sello de versión 01:40.
- 15/12 (zd): al agendar una entrevista Chispa dice "¡Listo, entrevista agendada! ¿Querés ver las entrevistas agendadas?" con botón que abre la campanita; sello 01:55.
- 15/12 (ze): Chispa pasa abajo a la derecha (ya no tapa el menú lateral ni el sello de versión); sello 02:05.
- 15/12 (zf): con el informe abierto, los pasos del menú (Búsqueda, Cargar CV, Comparar, Entrevistas, Cerrar búsqueda) salen del informe y llevan a su lugar; sello 02:15.
- 15/12 (zg): tablero por requisitos sin puntaje: Excluyente / No excluyente por requisito (con la frase del aviso, Revisar, Confirmar requisitos antes de cargar CV y aviso del efecto al cambiar), resultados Encaja / Encaja a confirmar / No encaja, orden y desempate, Comparar 2 o 3, grupo No encajan con Le falta 1 y Darlo por cumplido / Deshacer ajuste; se ocultan los pesos por área; sello 02:40.
- 15/12 (zh): interruptor de requisito con tilde verde (Excluyente) y solo una X (No excluyente); Chispa quieta al cambiar requisitos (sin mensajes); "Borrar" en vez de ✕; sello 02:55.
- Prototipo 15/12 (zi, zj): tablero "Candidatos de esta búsqueda" con columnas de requisitos (✓ / ✗ / a confirmar), evidencia bajo el nombre y botones Ver informe / Ver CV / Borrar en cada fila; Comparar con palabras Cumple / Falta / A confirmar.
- Prototipo 15/12 (zk): el aviso "avanza en el proceso" también tiene botón Cancelar (vuelve el estado a Nuevo).
- Prototipo 15/12 (zl): casilleros de elegir candidatos en verde, redondeados y más finos (antes azules del navegador).
- Prototipo 15/12 (zm): el interruptor de cada requisito dice "Excluyente" (verde) o "No excluyente" (gris azulado, sin X ni rojo).
- Prototipo 15/12 (zn-zp): Chispa ofrece comparar cuando hay candidatos parecidos (Sí, comparar / Ayudame / Ahora no); sin "Evidencia": fila con etiquetas y línea "Tiene…"; filtros activos en verde (fila, chip y etiqueta); más etiquetas visibles por candidato; zona de subida de CV con la Propuesta A.
- Prototipo 15/12 (zq): desempate con tres opciones: Más experiencia / Menos no excluyentes que faltan / Menos excluyentes a confirmar (se saca Orden de llegada).
- Prototipo 15/12 (zr): "Ver notas de análisis" del informe ya no se abre solo; la persona lo abre con un clic.
- Prototipo 15/12 (zs, zt): más etiquetas (Formación, Habilidades técnicas, Otros datos, Disponibilidad detectable) en filtros y fila; Chispa avisa siempre que haya 2 o más candidatos que encajan y ofrece comparar.
- Prototipo 15/12 (zu): botones flotantes para subir y bajar la pantalla, a la izquierda de Chispa.
- Prototipo 15/12 (zv): "Ayudame" de Chispa tilda a los dos candidatos, marca el botón Comparar y ofrece abrir la comparación.
- Prototipo 15/12 (zw): la primera vez que se compara, Chispa pregunta "¿Lo hago yo o te muestro cómo se hace?" (Hacelo vos / Mostrame cómo / Ahora no).
- 15/12 (zzzc): se saca el recuadro negro de foco alrededor de "Pegar el texto de un CV" y otros desplegables tipo details.
- 15/12 (zzzd): informe sin puntaje (nivel por área Alto/Medio/Bajo y recuadro "En resumen"), vista del líder con "Nivel técnico", textos grises más oscuros y cuadros beige más claros.
- 15/12 (zzz, zzzb): tildes y casillas en verde, botón Ver CV verde, sin puntito en el paso activo del menú y botones de abajo del menú ordenados en dos columnas.
- 15/12 (zzx, zzy): etiquetas viejas guardadas en el navegador se descartan una vez (versión 3) y el menú de Etiquetas ya no se sale por el borde derecho.
- 15/12 (zzv, zzw): desplegables propios (píldoras beige al pasar el mouse y verde suave en la elegida, letras oscuras); campanita con sacudida, onda y rayitos dorados al llegar una notificación.
- 15/12 (zzu): Base de datos sin puntito y con borde punteado como la zona de subir CV; barra de búsqueda sin "Buscando" y con más margen a la izquierda.
- 15/12 (zzs, zzt): campanita dorada y botón "Borrar notificaciones" (con confirmación).
- 15/12 (zzr): menú lateral refinado: paso activo verde con barrita y puntito, hover suave, botón de Chispa verde, botones de abajo redondeados.
- 15/12 (zzp, zzq): estilo verde animado en barra "Buscando", Modo ciego, panel Búsqueda y criterios (campos, requisitos, botones), Base de datos y todos los desplegables (Si hay empate, Ordenar).
- 15/12 (zzo): zona de subir CV sin globitos PDF/TXT/50; solo el texto "Subí solo los CV de las personas seleccionadas".
- 15/12 (zzn): zona "Subí los CV" con ondas en el icono, globitos PDF/TXT/hasta 50, borde verde, botón con sombra y estado "Soltá acá los archivos" al arrastrar.
- 15/12 (zzm): "Los N que más encajan" arranca cerrado y se abre al tocar; en "No encajan" cada CV tiene Guardar (verde) y Borrar (rojo).
- 15/12 (zzk, zzl): "ver la lista" abre y cierra la lista de CV; Chispa ya no habla al cambiar de modo ni al activar modo ciego (solo "¡Hola!" y cuando se toca el asistente).
- 15/12 zzh-zzj: sin Freelance; etiquetas viejas guardadas en el navegador se limpian solas (sin repetidos); zona "Subí los CV" más suave y animada.
- 15/12 zzg: etiquetas aún más cortas (sin horario fijo/flexible, fines de semana, grupo Disponibilidad, supervisor/jefe/director/team leader).
- 15/12 zzf: botón "Chispa · Asistente" en el menú lateral (debajo de Cerrar búsqueda); Chispa solo aparece al tocarlo, con avisos o con el "¡Hola!" al entrar.
- 15/12 zze: Chispa asistente como pestaña en el borde derecho (a la altura de Cerrar búsqueda); al tocarla sale Chispa entera con su cartel.
- 15/12 zzd: Chispa en el rincón (Chispa · Asistente); etiquetas limpias (inglés A1–C2, formación En curso/Completo); flechas ▲▼ solo en Etiquetas, a la izquierda; botones de filtros más finos.
- 15/12 zzc: Chispa ofrece "Hacelo vos" / "Mostrame un tutorial".
- 15/12 zzb: cada candidato muestra una línea y "Ver más" despliega etiquetas y "Tiene…"; flechas subir/bajar en los menús de filtros.
- 15/12 zza: se saca el botón "Mejor primero / Peor primero" de la barra de filtros.
- 15/12 zy: Chispa "Ayudame" dice "Con mucho gusto" y ofrece Hacelo vos / Mostrame cómo; se sacan los botones subir/bajar.
- Prototipo 15/12 (zx): "Ayudame" de Chispa pregunta "¿Lo hago yo o te muestro cómo se hace?"; "Hacelo vos" responde "Dale, lo hago yo" y abre la comparación.
- 15/12 (zc): Chispa no dice "Carga lista" con los CV de ejemplo; "Cancelar" en el aviso No avanza deja a la persona como nueva; sello 01:45.
- Una sola lista de candidatos (propuestas 3.1 y 2A): el Tablero lleva una barra de filtros (buscar, estado, entrevista, etiquetas, de dónde viene, ordenar), pastillas con ✕, "Limpiar filtros", "Mostrando N de M CV" y "Guardar este filtro". Los que no llegan a 7 quedan en el grupo cerrado "No encajan con esta búsqueda" debajo. Cargar CV queda solo con la zona de subida y "N CV cargados · ver la lista". Parche prototipo/patch-2026-12-15h.py.
- Etiqueta de encaje junto a cada candidato según la nota: 7 o más "Mejor encaje", de 5 a menos de 7 "Encaje parcial", menos de 5 "No encaja". Parche prototipo/patch-2026-12-15i.py.
- Propuesta 3.3: "Borrar", "Guardar para futuras búsquedas" y "Borrar todos" siempre con ventana de confirmación (también en el informe). Tablero sin colores en las notas, con etiquetas bajo el nombre y "Cumple" en técnicos (patch 15j). Se saca el filtro "De dónde viene" (15k). Sin "torta": el informe tiene un resumen por área en su lugar; el orden de la lista funciona también con nombres ocultos; RR. HH. puede editar etiquetas y el filtro las muestra todas (15l).
- El informe muestra solo a la persona elegida: se saca la fila con todos los candidatos (patch 15m).
- Al enfocar un candidato: "Perfil para esta búsqueda" siempre abierto; el cuadro de arriba muestra "Ventajas" y "Desventajas" resumidas y el detalle largo queda en "Ver detalle por área, cursos y más" (patch 15n y 15o).
- Informe como la imagen de Matias (volver / guardar / borrar arriba, tarjeta con nombre y nota, CV a la izquierda, análisis por criterio a la derecha). Estados: Entrevista agendada, Entrevista hecha, Avanza, No avanza (sin "Nuevo"). Etiquetas sin Ubicación, con Modalidad, Experiencia e Idiomas primero y scroll (patch 15p).
- El CV del informe también se ve en modo ciego, sin nombre, correo ni teléfono (patch 15q).
- Informe igual a la imagen de Matias: sin texto completo del CV (resumen con Experiencia, Formación y Habilidades, más Ver CV y Descargar), análisis por criterio y notas. Se sacaron del informe el estado, agendar, devolución, perfil, prueba técnica y reporte de IA (siguen en el tablero lo de estado y agendar) (patch 15r).
- Informe: "Ver notas de análisis" desplegable con las 5 ventajas más importantes para el puesto (patch 15s).

## 2026-12-09 — Limpieza del prototipo y "Los que más encajan"
- 26 puntos de limpieza aprobados por Matias: escala única de 1 a 10, aviso = solo pegar el texto, un solo botón "Mi mail", historial que se guarda solo, estados Nuevo / Entrevista agendada / Entrevista hecha / Sigue / No sigue.
- Fuera: columna Líder del tablero, criterios de RR. HH. en el panel, etiquetas de estado, "Avisarle al líder", marco comparativo, números y tildes del menú, pilita de base de datos.
- Nuevo: guardar en la base con un clic, recuadro "Los 5 que más encajan" (solo 7 o más), "No encaja con esta búsqueda" con Guardar o Borrar (decide una persona), lista compacta con el grupo "No encajan" cerrado, menú de pasos que acompaña al tocar y al bajar, y Ver CV / Descargar CV en el informe (se sacó "Descargar informe"). Logo nuevo (opción T) en claro y oscuro, con versión simple para tamaños chicos. La base de datos arranca vacía y el informe ya no tiene "Guardar en la base de datos". Al cerrar la búsqueda se elige CV por CV: Guardar o Descartar, sin nada marcado. Los que no encajan tienen "Ver CV".
- Detalle completo: docs/cambios/2026-12-09-prototipo-limpieza-y-encaje.md. Parches prototipo/patch-2026-12-09a.py a p.

## 2026-12-08 — Marca NUVORA (prototipo)
- Matias eligió el nombre NUVORA y la marca oficial: modo claro con la paleta "Verde y energía dorada" y modo oscuro con "Hora azul". El símbolo Umbral (arco con franja de luz) cambia de color según el modo; Confluencia es la versión monocromática.
- Prototipo pasado a NUVORA: nombre, logo, colores en claro y oscuro (botón azul con texto oscuro en modo oscuro), tipografías Sora y Atkinson Hyperlegible. Los temas de otras empresas siguen funcionando igual.
- Archivos de marca en docs/marca/ (SVG, PNG, colores en CSS y JSON, kit y libro de marca).
- Pruebas pw19, pw22, pw24, pw26, pw27 y pw28 sin errores. Pendiente: búsqueda en INPI.

## 2026-12-08 — T3: tipos completos y marca NUVORA en la app nueva
- busqueda.ts y puntaje.ts tipados: ya no queda ningún módulo con @ts-nocheck. La prueba de paridad con el prototipo sigue dando los mismos totales.
- App nueva con la marca NUVORA: logo Umbral que cambia con el modo, colores claro y oscuro, Sora + Atkinson Hyperlegible, favicon, torta y PDF con los colores nuevos.
- La carpeta de Drive sigue llamándose "TalentMatch - Base de datos" para no perder la que ya existe.
- 38 de 38 pruebas, typecheck y build sin errores.

## 2026-12-08 — T3 etapa 4 y base de datos en Drive
- App nueva: agenda con Google Calendar (invita al candidato, recordatorio y Meet, muestra si aceptó y permite reagendar; sin Google baja un .ics). La invitación nunca lleva puntaje ni comentarios internos.
- Entrevista técnica: el líder adjunta la prueba, puntúa cada requisito de 1 a 5 y da el visto bueno. RR. HH. lo ve y puede pedir el visto bueno. El administrador solo mira.
- Estado y devolución como en el prototipo (quedó / sigue / no quedó), lista para Gmail o el programa de mail.
- Descarte: la app marca "Coincidencia baja" y una persona confirma con el botón Descartar (se puede deshacer). Ninguna decisión es automática.
- Base de datos en la carpeta "TalentMatch - Base de datos" de Google Drive, con borrado a los 12 meses, y cierre de búsqueda (guardar o borrar los CV).
- Métricas (segundos por CV contra la meta de 15 s), avisos por búsqueda con campanita y franja (candidatos, agendadas, técnicas hechas) y marca por empresa con control de contraste y logo autorizado.
- Prototipo: cada CV que se guarda en la base también se copia como .txt a esa carpeta de Drive (conector Google Drive).
- 38 de 38 pruebas en app/; prueba nueva tests/pw28-drive.js.

## 2026-12-08 — Marco comparativo con IA (prototipo)
- Matias eligió prender la IA solo para esto. El "PDF comparativo" ahora se llama "Marco comparativo entre candidatos".
- Nueva tarjeta "Comparar con IA" con los criterios de Paula: de a pares (en qué gana cada uno y si puede invertirse), y por candidato aporte, riesgo, cómo acompañarlo y qué verificar en entrevista.
- A la IA le llegan los CV sin nombres (C1, C2…), sin mails, teléfonos, links ni renglones con datos personales. Cada cita se verifica contra el CV y la que no está se descarta.
- La parte de IA entra al PDF solo después de que una persona la aprueba. Si cambian los CV, la búsqueda o los pesos, queda desactualizada. El líder no la ve y el administrador solo la mira.
- La evaluación con IA, adaptar el perfil y las blandas siguen ocultas. Prueba nueva tests/pw27-marco.js; las otras 10 siguen pasando.

## 2026-12-08 — Marco comparativo entre candidatos (app nueva)
- Reemplaza al "PDF comparativo" con el nombre que pidió Matias. Ranking con categoría, comparación de a pares (en qué gana cada uno y si podría invertirse) y, por candidato, aporte, riesgo y cómo acompañarlo, siguiendo los criterios de Paula.
- Sin IA por ahora. Antes de descargar el PDF, una persona confirma que revisó el ranking. Respeta el modo ciego. El líder no lo ve y el administrador no lo descarga. 25 de 25 pruebas.

## 2026-12-08 — T3 etapa 3
- La app nueva lee CV en PDF (pdf.js 5 empaquetado, sin CDN; verifica que el archivo sea PDF y que pese hasta 5 MB). Con los PDF de prueba da los mismos totales que el prototipo.
- Torta con flechas, descarga del informe en PDF (con modo ciego) y búsqueda editable: puesto, aviso pegado y tipo de puesto. Los pesos solo los cambian el administrador y el acceso completo.
- Tipos en los módulos texto, datos y experiencia. 18 de 18 pruebas pasan.

## 2026-12-08 — T3: app en componentes (etapas 1 y 2)
- Nueva carpeta app/ con React + TypeScript (Vite) y pruebas (Vitest).
- Etapa 1: el motor de puntaje sale del prototipo a 5 módulos. La prueba de paridad da los mismos totales y notas que el prototipo publicado.
- Etapa 2: ingreso con roles, carga de CV (texto y TXT), tablero en escala 1 a 10, informe por área y modo ciego por defecto. 12 de 12 pruebas pasan.
- El prototipo sigue siendo la versión de uso. Plan de las etapas 3 a 5 en app/README.md.

## 2026-12-08 — Decisiones D4 y D5 y prueba de sesgo
- La regla de "prestigiosa" ya no suma ni resta (decisión de Matias, recomendación de Laura). El informe solo avisa que el CV lo menciona.
- El modo ciego arranca prendido. Se puede apagar y la app recuerda la elección.
- Prueba de sesgo (P2): 34 variantes (nombre, género, origen, edad, nacionalidad, barrio, institución, foto y religión), 0 cambios de puntaje. Ver docs/validaciones/2026-12-08_prueba-de-sesgo.md.

## 2026-12-08 — Grupo 1 del nuevo diagnóstico
- T8: con modo ciego, los PDF (texto y nombre del archivo) y los mensajes de Chispa también muestran "Candidato A, B, C".
- L6: la invitación de Calendar nunca lleva puntaje, ranking, estado ni comentarios del líder. Si las notas los tienen, se sacan esas líneas y se avisa.
- P3: si el CV dice dominar "todas las tecnologías" sin mostrarlo, Técnicos vale 60 %. Las tecnologías muy viejas que la búsqueda no pide restan medio punto. Rodrigo pasa de 7/10 a 3,5/10 en Técnicos (manual 3).
- T9: pw15 y pw16 actualizadas a los estados nuevos y al panel de blandas oculto. Prueba nueva pw25-grupo1.js.

## 2026-12-08 — Puntaje en escala 1 a 10 calibrada
- Cada área se ve como nota de 1 a 10 y el total también (ej. 84 = 8,4/10).
- Experiencia según el tipo: desarrollo, área vecina, freelance o voluntariado, y alta rotación.
- Contra la evaluación manual, el error por área bajó de 2,0 a 1,0 punto. Ver docs/validaciones/2026-12-08_calibracion-escala-1-10.md.

## 2026-12-08 — Backend v1 (código, sin desplegar)
- Login real con bloqueo tras 5 intentos, invitación de usuarios y auditoría.
- Permisos por rol en la base (RLS) según la matriz de roles. Solo el líder evalúa la entrevista técnica.
- CV guardados en un almacenamiento privado por empresa (máx. 5 MB, PDF o TXT).
- Link para que el candidato suba su CV, con consentimiento, y página pública.
- Borrado automático a los 6 meses del cierre (12 en la base). 40 de 40 pruebas de permisos pasan. Ver backend/README.md.

## 2026-12-08 — Bloque 5: modo ciego, métricas y sugeridos
- Modo ciego: los nombres pasan a Candidato A, B, C… y se ocultan el texto del CV y el nombre del archivo.
- Métricas de la búsqueda: tiempo por CV (meta 15 s), tiempo de la terna (meta 10 s), CV por fuente y embudo.
- Sugeridos de la base: al abrir un puesto se muestran hasta 3 CV guardados que encajan 50 o más.

## 2026-12-08 — Roles v1 y ajustes pedidos por Matias
- Hay 3 roles con 3 usuarios de prueba: RR. HH. (rrhh@talentmatch.demo), líder técnico (lider@talentmatch.demo) y administrador (admin@talentmatch.demo). La matriz está en docs/arquitectura/2026-12-08_roles-v1.md.
- El líder técnico ve solo técnicos y competencias. Adjunta la entrevista técnica y la evalúa de 1 a 5, con un resultado. RR. HH. ve esa evaluación.
- La entrevista ahora tiene tipo: con RR. HH. o técnica.
- Se ocultaron por ahora "Blandas en la entrevista", "Adaptar el perfil con IA" y la evaluación con IA.
- El estado del candidato tiene solo dos opciones: Por realizar y Entrevista hecha.
- La torta del informe tiene flechas con el nombre y el valor de cada área (patch-2026-12-08s.py).

## 2026-12-08 — Competencias dinámicas por búsqueda
- Las competencias salen del aviso (PDF, texto o link) y de su rubro, no de una lista fija de sistemas. Hay 15 rubros, con herramientas tomadas de los documentos de Matias.
- Cada competencia tiene un estado frente al CV: acreditada, declarada, parcial, a validar, falta o transferible. Lo excluyente se separa de lo deseable.
- Panel "Perfil para esta búsqueda": se adapta a cada puesto sin tocar el CV. Con IA suma un resumen y las transferibles, y descarta lo que no tiene una cita del CV.
- El aviso en PDF se analiza solo. Ver docs/funcionalidades/competencias-dinamicas.md.

## 2026-12-07 (noche) — Bloque 3: criterios
- Pesos por tipo de puesto: 9 plantillas más "General" (el promedio), detectadas por el nombre del puesto o el aviso. Se pueden cambiar a mano. Las barras van de a 1.
- Blandas nuevas: responsabilidad, sinceridad y pedir ayuda, y apertura al diálogo. Sin prueba en la entrevista, las blandas del CV valen hasta 40 %. Hay un panel para puntuarlas de 1 a 5 y un kit de pruebas.
- Cursos: valen por lo que aportan a la búsqueda (1 si se relacionan, 0,25 si no), no por la institución. Se sacaron los nombres de plataformas del detector.
- Menos 1 punto en Formación si el CV destaca el "prestigio" de la escuela o universidad.
- La IA recibe las mismas reglas.

## 2026-12-07 (noche) — Cierre del bloque 2
- Casilla de mail por búsqueda (decisión de Matias sobre los portales): dirección con "+" propia de cada búsqueda, botón Copiar y opción de leer solo lo que llega ahí.
- Visto bueno del líder: pedido por Gmail o programa de mail con un resumen sin datos personales, respuesta registrada (aprobó / no aprobó / sin respuesta) con comentario, columna "Líder" en el tablero y aviso si se marca "Seleccionado" sin aprobación. Se guarda con la búsqueda y en el log legal.
- Devolución: confirmado que la redacta la IA y la envía RR. HH. después de revisarla.

## 2026-12-07 (noche) — Paleta "Bosque al alba"
- Nueva paleta elegida por Matias: mezcla de Artemisa, Atenea, Hécate y Eos. Verde bosque #2F5D46 para la acción, tinta #241F2E, fondo pergamino #F6F1E7 y acentos coral, púrpura, bronce, azafrán y olivo. Acta: docs/validaciones/2026-12-07_paleta-bosque-al-alba.md (reemplaza la de terracota).
- Aplicada en modo claro y oscuro, gráfico, PDF, tema base del botón Empresa y Chispa. Contraste AA verificado.

## 2026-12-07 (noche) — Validaciones y bloque 2
- Validaciones del equipo en docs/validaciones:
  - revisión legal asistida (Laura);
  - criterios, pesos y matriz (Paula);
  - paleta definitiva (Manuel), que cierra G-F06;
  - portales de empleo (Gonzalo).
- Criterios actualizados a los pesos 35/25/20/10/10 y matriz de permisos validada, con 5 acciones nuevas.
- App: fecha de cierre de la búsqueda y botón "Cerrar búsqueda". Al llegar la fecha aparece el aviso para borrar los CV o guardarlos en la base de datos, con la opción "recordármelo en 7 días". Queda en el log legal.
- App: la devolución la redacta Claude (con el texto base como respaldo) a partir de la evaluación, sin puntajes ni datos personales. Se manda por Gmail o por el programa de mail después de revisarla.
- App: "Mis publicaciones". Cada aviso investigado queda guardado y se vuelve a usar con un clic, sin investigarlo de nuevo. Tiene un link opcional a la página de postulantes de la cuenta del portal.
- Paleta: el color de "Cursos" pasa a #8A6A4F (tierra oscura), dentro de la gama elegida.

## 2026-12-07 (noche) — Pedidos de Matias
- Preguntas de entrevista ocultas por ahora (bandera `SHOW_Q=false`; el banco queda en el código para más adelante).
- Devolución por mail: mail de la persona (se completa con el de la entrevista o el del CV), asunto según el tono, y botones "Enviar por Gmail" (abre Gmail con todo listo) y "Abrir en mi programa de mail". Se envía solo cuando la persona usuaria toca Enviar; queda registrado en el log legal.
- Entrevista presencial: campo de dirección (obligatorio) con link a Google Maps y notas para la persona; ambos van en la invitación por mail, en la agenda, en el .ics y en los enlaces de Google Calendar / Outlook. La dirección va como ubicación del evento.
- Se quitó la palabra "opcional" de todas las etiquetas de la app (queda solo en la política de privacidad, donde es un aviso legal).

## 2026-12-07 (noche) — Invitación por mail
- Google Calendar: el evento se crea con el candidato como invitado y aviso a todos, así Google le manda la invitación por mail.
- Videollamada sin link: se agrega un link de Google Meet automático y se guarda en la entrevista.
- Aviso si Google no sumó al candidato como invitado (pasa con el propio mail del organizador, al que Google no le manda invitación).
- Respuesta del candidato: la invitación de Google trae Sí / No / Quizás; la agenda muestra si aceptó, no puede o no respondió (botón "¿Respondió?" y chequeo al abrir). Usa get_event del conector.
- Recordatorio por mail el día antes y aviso 30 minutos antes para quien agenda.

## 2026-12-07 (tarde) — Respuestas del bloque 1
- Capacidad hasta 50 CV por comparación (RF-04).
- Comparación por competencias, tecnologías y habilidades hard/soft; pesos por defecto 35/25/20/10/10 (técnicos, blandas, competencias, formación, experiencia), pendientes de Paula.
- Cursos y capacitaciones adicionales: hasta +5 y desempate, solo para quienes están a 10 puntos o menos del mejor (RF-06b).
- Agenda: crea el evento en Google Calendar e invita al candidato por mail (RF-16). Requiere el conector de Google Calendar.

## 2026-12-07 — Prototipo
- Seguridad: pdf.js 3.11.174 (vulnerable a CVE-2024-4367) reemplazado por 6.5.438 con `isEvalSupported: false`; jsPDF 2.5.1 → 4.2.1. Ambas librerías empaquetadas en `prototipo/lib/` (sin CDN). Cierra G-T01 y G-T03.
- Fuera de Claude, el historial con CV queda solo en memoria y se borran restos en localStorage. Cierra G-T04 en el prototipo.
- Botón "Empresa": nombre, logo, colores, tipografía y texto por empresa, con contraste AA obligatorio y casilla de autorización del logo (RF-12). Ejemplos genéricos "Banco azul" y "Banco rojo".
- Modo Auto / Claro / Oscuro con preferencia guardada (RF-13).
- Revisión humana obligatoria antes de exportar la comparación; el PDF muestra revisor, fecha, pesos y empresa (RF-08, RF-10).

## 2026-12-06 — Diagnóstico inicial
- Diagnóstico técnico, requerimientos v0.1, entrevista funcional, primera auditoría y hoja de ruta.
- 15/12 (zzze): modo silencio de Chispa (Configuración > Preferencias): no aparece nunca ni saluda; solo se muestra al tocar "Chispa · Asistente" y se esconde al cerrar su mensaje.
- 15/12 (zzzf): el grupo "No encajan" va justo debajo de "Los N que más encajan", uno abajo del otro.
- 15/12 (zzzg): Estado = Agendar entrevista / Avanza / No avanza (se saca "Entrevista hecha"); elegir "Agendar entrevista" abre la agenda y al guardar el estado queda en Entrevista agendada.
- 15/12 (zzzh): ventana de agendar sin campo "Tipo" (siempre con RR. HH.) y modalidad solo Videollamada o Presencial.
- 15/12 (zzzi): resultados por requisitos: Mejor encaje (el primero que cumple todo lo excluyente), Encaje, Encaje parcial (antes "Encaja a confirmar") y No encaja.
- 15/12 (zzzj): ventana de agendar por pasos (Cuándo, Dónde, Avisar) con franja verde, iniciales de la persona, barra de progreso, modalidad en dos botones, "Copiar link" y resumen; (zzzk): "★ Mejor encaje" en verde lleno.
- 15/12 (zzzl): ventana de agendar sin números ni tildes de pasos y sin barra de progreso; la ventana se desplaza con una barra verde visible (para subir y bajar).
- 15/12 (zzzm): se sacan los botones flotantes ▲▼ del desplegable de Etiquetas; las barras de desplazamiento de los desplegables son verdes y sin flechas grises.
- 15/12 (zzzn): se saca el selector "Tono" de la ventana Devolución; el tono sale solo del estado (Avanza / No avanza).
- 15/12 (zzzo): Chispa pasa a llamarse Nuvi, con dibujo más cercano (mejillas) y accesorios según la hora de la computadora: mañana 7:00-11:59 taza de café (agarrada de la izquierda), tarde 12:00-19:59 lentes de sol y solcito, noche 20:00-6:59 gorrito de dormir con zzz.
- 15/12 (zzzp): Comparar solo cuando la persona toca el botón (se saca el aviso automático de Nuvi).
- 15/12 (zzzq): Comparar lado a lado con tarjetas (iniciales, nivel Alto/Medio/Bajo por área, "Falta confirmar" y "En resumen"), con el detalle por requisito plegado; (zzzr): sonido de notificación nuevo de Nuvi (tres notas tipo marimba).
- 15/12 zzzs: volumen del sonido de Nuvi (barra 0-100 % en Configuración > Notificaciones).
- 15/12 zzzt: "Resumen para el líder" en el informe (copiar / mandar por mail, respeta modo ciego).
- 15/12 zzzu: plantillas de búsqueda (elegir arriba del panel, "Guardar como plantilla" junto a Confirmar requisitos).
- 15/12 zzzv: "Recordatorios de entrevista" en el menú (semana, cuándo te aviso, próximas entrevistas, aviso en la campanita).
- 15/12 zzzw: resumen para el líder más detallado (experiencia, formación, técnicas, idiomas, competencias, a confirmar).
- 15/12 zzzx: se saca 'Plantillas de búsqueda' (a Matias no le gustó).
- 15/12 zzzy: gama C (Niebla azulada) en claro/oscuro/descanso; botón 'Cancelar entrevista' en Recordatorios.
- 15/12 zzzz: Recordatorios revisa Google Calendar solo (rechazó/borró el evento → se saca y avisa).
- 15/12 zzzz2: al cerrar búsqueda pregunta '¿Guardar los criterios?' (Aceptar/Cancelar) y las guarda en Historial > Plantillas; brillo suave en modo oscuro.
- 15/12 zzzz3: modo oscuro: letras grises, verde oscuro y negras pasan a blanco suave sobre fondo oscuro; botón Comparar/CTA verde en oscuro (no azul).
- 15/12 zzzz4: corrige parpadeo de letras en modo oscuro.
- 15/12 zzzz5: se saca el resumen 📌 de fecha en la ventana Agendar.
- 15/12 zzzz6: Resumen para el líder v2 (mensaje directo), 'Mandar por email' con ventana en la app, seguimiento Enviado/Visto/Respondió, aviso en campanita del líder y respuesta del líder (Avanza/No avanza/Charlar).
- 15/12 zzzz7: en Estado aparece 'Pasar al líder · entrevista técnica' (solo con Entrevista agendada o Avanza) y abre la ventana de correo al líder.
- 15/12 zzzz8: 'Pasar al líder' solo aparece cuando el candidato está en Avanza.
- 15/12 zzzz9: botón 'Pasar al líder · entrevista técnica' visible en la barra que aparece al marcar Avanza.
- 15/12 zzzz10: se saca el botón 'Resumen para el líder' del informe; el resumen solo se manda desde 'Pasar al líder'.
- 16/12 zzzz11: el mensaje al líder ya no incluye el email del candidato; adjunta el CV (ver/descargar en PDF desde la ventana).
- 16/12 zzzz12: se saca 'Descargar CV' de la ventana al líder (solo adjunta).
- 16/12 zzzz13: Pasar al líder (sin 'entrevista técnica'); el líder responde por correo y RR. HH. anota en Estado 'Líder: sí avanza / no avanza'; si sí aparece 'Agendar entrevista técnica' (ventana de agendar con 'Con el líder técnico').
- 16/12 zzzz14: NUVORA revisa Gmail (conexión de Claude) si el líder respondió y avisa en la campanita con el texto; botón 'Revisar si respondió'.
- 16/12 zzzz15: solo Gmail (se saca Outlook); al enviar al líder se abre Gmail.
- 16/12 zzzz16: el seguimiento del líder (c.rl) ahora se guarda con la búsqueda (antes se perdía al recargar); revisa Gmail con in:anywhere (incluye spam) cada 2 min y al volver a la pestaña; Estado permite anotar 'Líder: sí/no' aunque no se haya enviado desde la app.
- zzzz17 (15/12): flujo del líder apagado por ahora (LIDER_FLOW=false): sin "Pasar al líder", sin respuesta del líder, sin entrevista técnica por Estado ni avisos de Gmail. Se reactiva poniendo true.
- zzzz18 (15/12): varias búsquedas sin pisarse: selector arriba (#sbtn), cada búsqueda se guarda con su propio id (b-auto-<sid>), "+ Nueva búsqueda". Antes el guardado era por nombre del puesto (dos búsquedas con el mismo nombre se pisaban).
- zzzz19 (15/12): al cerrar una búsqueda Nuvi ya no avisa (sin 'Listo, cerré…' ni 'no tiene CV propios').
- zzzz20 (15/12): al cerrar una búsqueda se borra su guardado automático (no queda en Historial ni se retoma). Las plantillas y los CV que elegiste guardar no se tocan.
- zzzz21 (15/12): una búsqueda con nombre o requisitos pero sin CV también se guarda (aparece en el selector); al cerrar se vuelve a una búsqueda vacía.
- zzzz22 (15/12): sin mensajes de Nuvi al abrir, cambiar o crear una búsqueda.
- zzzz23 (15/12): 'Cerrar búsqueda' sin CV propios también cierra (antes no hacía nada): pregunta por los criterios y deja una búsqueda vacía.
- zzzz24 (15/12): sin sugerencias del navegador (autocompletar) en los campos de texto, por ejemplo en Puesto.
- zzzz25 (15/12): 5 funciones nuevas. 1) CV anónimo por búsqueda (se guarda con cada búsqueda, "Candidato 1, 2…", botón "Mostrar identidad" con confirmación y se revela solo al agendar entrevista, aclaración de que no es perfecto). 2) Aviso "Tenés N personas de búsquedas anteriores que podrían encajar" con "Ver motivo" y "Sumar" (nunca se suma solo). 3) Detector de duplicados (mismo correo, teléfono, nombre parecido o contenido casi igual): Unir fichas / Son personas distintas / Cancelar la subida. 4) Buscar en la base con palabras comunes: la frase se convierte en filtros que se pueden quitar, con sinónimos y tolerancia a errores de tipeo, y muestra el motivo de cada coincidencia. 5) "Armar aviso": borrador con título, descripción, requisitos y qué se ofrece, en tono neutro, editable y copiable.
- zzzz26 (15/12): el Historial ya no muestra nota X/10 del mejor candidato (era un resto del puntaje).
- zzzz27 (15/12): en el tablero, Resultado y Estado quedan siempre a la vista (fijos a la derecha); los requisitos se desplazan.
- zzzz28 (15/12): botón 'Aviso de empleo' (antes 'Armar aviso') y se saca el cuadro viejo de pegar el link del aviso (oculto, no borrado del código). El texto del aviso se sigue pudiendo pegar dentro de 'Editar búsqueda y criterios'.
- zzzz29 (15/12): en 'Búsqueda y criterios' el cuadro 'Texto del aviso' pasa a llamarse 'Armar búsqueda'; se saca el botón 'Aviso de empleo / Armar aviso' (oculto, no borrado del código).
- zzzz30 (15/12): fuera de Claude aparece un aviso fijo 'lo que cargás se pierde si cerrás la página' (con Entendido); la base de datos aclara qué guarda y dónde están las plantillas.
- zzzz31 (15/12): una búsqueda solo deja cargar CV si tiene nombre del puesto y al menos un requisito excluyente (si no, avisa qué falta y abre 'Búsqueda y criterios'); '+ Nueva búsqueda' abre ese panel. El menú izquierdo ya no marca 'Entrevistas' al llegar al final del tablero.
- zzzz32 (15/12): 'Nuvi · Ayuda': al tocar 'Nuvi · Asistente' se abre una guía con 17 temas (qué es cada función y cómo se usa), buscador de preguntas, recorrido completo por la app (20 pasos), recorrido por tema ('Mostrámelo en pantalla') y lugar reservado para el video tutorial (se arma en otro hilo).
