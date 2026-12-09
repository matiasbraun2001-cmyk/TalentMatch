# NUVORA: historia del proyecto

**Desde el inicio (5 de diciembre de 2026) hasta el 9 de diciembre de 2026**

Este documento cuenta qué es NUVORA, por qué existe, cómo se fue construyendo, qué se decidió en cada etapa, qué se cambió y por qué, en qué estado está hoy y qué falta. Está pensado para que cualquier persona, incluso sin conocimientos técnicos, pueda entender el proyecto de punta a punta.

> NUVORA se llamó **TalentMatch** en sus primeros días. Algunas carpetas, archivos y el repositorio de código todavía usan ese nombre, a propósito, para no perder lo que ya estaba armado.

---

## Índice

1. Resumen en un minuto
2. Qué es NUVORA y por qué existe
3. Principios que guían el producto
4. Cómo se usa hoy, paso a paso
5. Roles de usuario
6. Quiénes trabajan en el proyecto
7. Historia, día por día
8. Lo que cambió en el camino (antes y ahora)
9. Cómo se controla la calidad
10. Estado actual
11. Lo que falta
12. Glosario
13. Fuentes de este documento

---

## 1. Resumen en un minuto

- **Qué hace:** NUVORA ayuda a elegir personal. Lee los CV, los compara con el puesto que se busca y arma un ranking con un informe de cada persona.
- **Qué no hace:** no descarta ni contrata a nadie sola. Siempre decide una persona.
- **Qué la hace distinta:** no se queda en títulos y años de experiencia. Mide por separado cinco áreas: habilidades técnicas, habilidades blandas, aptitudes, formación (universitaria, terciaria y cursos; nunca la secundaria) y experiencia.
- **Cómo es justa:** los datos personales (nombre, edad, género, origen, foto, etc.) no influyen en el puntaje. Hay un "modo ciego" que los oculta mientras se evalúa. Una prueba interna con 34 variantes de un mismo CV no mostró ningún cambio de puntaje.
- **Dónde está hoy:** hay un prototipo funcionando, con la marca NUVORA, que se usa para probar y mostrar. En paralelo hay una versión nueva de la app y un servidor en construcción, probados solo con datos ficticios.
- **Próxima meta:** una Versión 1 completa en lo funcional, con fecha objetivo alrededor del 20 de diciembre de 2026.

---

## 2. Qué es NUVORA y por qué existe

### El problema

En muchos procesos de selección se mira casi solamente lo que está a la vista en un CV: el título y los años de experiencia. Eso deja afuera cosas que en el trabajo diario importan tanto o más: la capacidad de aprender, de adaptarse, de trabajar en equipo, de comunicar, y los cursos concretos que una persona hizo para el puesto.

Además, revisar CV a mano lleva tiempo. Según la medición del director del proyecto, hoy se tarda alrededor de **1 minuto y 30 segundos por CV**. La meta de NUVORA es bajarlo a **15 segundos por CV**.

### La idea

NUVORA lee cada CV, lo compara con los requisitos del puesto y le da una nota de 1 a 10 en cada una de estas áreas:

| Área | Qué mide |
| --- | --- |
| Habilidades técnicas | Los conocimientos que pide el puesto, con evidencia en trabajos o proyectos |
| Habilidades blandas | Trabajo en equipo, comunicación, empatía, responsabilidad, sinceridad y saber pedir ayuda, apertura al diálogo |
| Aptitudes (competencias) | Aprendizaje, adaptabilidad, resolución de problemas |
| Formación | Estudios universitarios o terciarios y cursos. La secundaria no cuenta |
| Experiencia | Años y tipo de experiencia |

Con eso arma un ranking y un informe por persona, con ventajas, desventajas y un gráfico que muestra en qué se apoya la nota.

### Las frases de la marca

- «Cada persona tiene un talento, una historia que merece ser escuchada, más allá de un currículum.»
- Eslogan: «Las oportunidades empiezan cuando aprendemos a mirar más allá.»

---

## 3. Principios que guían el producto

Estos principios se fijaron al comienzo y se respetaron en todos los cambios posteriores.

1. **Siempre decide una persona.** La app ordena y sugiere. Nunca borra, descarta ni contrata a nadie por su cuenta. Cuando un CV no encaja, la app lo avisa y una persona elige qué hacer.
2. **Los datos personales no influyen.** Nombre, género, edad, origen, nacionalidad, barrio, foto o religión no suman ni restan. El modo ciego cambia los nombres por "Candidato A, B, C…" y arranca prendido.
3. **El prestigio no suma.** Al principio se había pensado una regla sobre instituciones "prestigiosas". Se quitó porque la prueba de sesgo mostró que era la única fuente de sesgo. Los cursos valen por lo que aportan al puesto, no por dónde se hicieron.
4. **Todo puntaje es explicable.** Cada punto se apoya en algo que dice el CV. El mismo CV da siempre la misma nota.
5. **Las habilidades blandas se demuestran.** Que un CV diga "trabajo en equipo" no alcanza. Sin una prueba en la entrevista, las blandas declaradas valen como máximo un 40 %.
6. **La devolución al candidato la manda una persona.** La app arma un borrador; Recursos Humanos lo revisa y lo envía.
7. **Simple y sin vueltas.** Una sola escala (de 1 a 10) en toda la app, pocos botones y lenguaje claro.

---

## 4. Cómo se usa hoy, paso a paso

El prototipo sigue cinco pasos, que se ven en un menú al costado: **Búsqueda, Cargar CV, Comparar, Entrevistas y Cerrar búsqueda**.

1. **Búsqueda.** Se pega el texto del aviso de empleo. La app detecta sola los requisitos, el rubro y el tipo de puesto, y propone el peso de cada área. Hay plantillas de pesos según el tipo de puesto.
2. **Cargar CV.** Se suben los CV (archivo o texto), hasta 50 por búsqueda. Con el botón "Mi mail" se puede conectar Gmail u Outlook y elegir qué CV recibidos sumar.
3. **Comparar.** Arriba aparece el recuadro **"Los 5 que más encajan"**, que junta los CV de la búsqueda y los guardados en la base de datos. Solo muestra a quienes llegan a **7 o más**, cada uno con una línea que explica por qué. Debajo está la lista completa, una línea por CV. Quienes tienen menos de 7 quedan en un grupo cerrado, "No encajan con esta búsqueda", y una persona decide si se guardan para el futuro o se borran.
4. **Entrevistas.** Se agendan con Google Calendar: el candidato recibe la invitación por mail, con videollamada y recordatorio, y la app muestra si aceptó. La invitación nunca lleva notas internas ni puntajes. El líder técnico adjunta y evalúa la prueba técnica de 1 a 10.
5. **Cerrar búsqueda.** Al cerrar, se elige qué CV se borran y cuáles se guardan en la base de datos para búsquedas futuras.

Cada persona tiene su **informe**, con la nota por área, un gráfico, y los botones "Ver CV" y "Descargar CV" (con el modo ciego prendido, el CV sale sin nombre ni datos de contacto).

**Chispa** es la mascota de la app: acompaña con ayudas, avisos y un tutorial. No toma decisiones.

---

## 5. Roles de usuario

| Rol | Qué ve y qué hace |
| --- | --- |
| Recursos Humanos | Ve el CV completo, agenda entrevistas, gestiona estados, la base de datos y las búsquedas |
| Líder técnico | Ve solo lo técnico de cada candidato. Es el único que adjunta y evalúa la prueba técnica |
| Administrador | Ve todo pero solo mira: no evalúa, no descarga, no agenda, no carga ni borra. Puede ajustar pesos, criterios y la marca de la empresa |
| Acceso completo | Para la dirección del proyecto. Puede hacer todo, menos evaluar la prueba técnica, que queda solo para el líder |

Los estados de cada candidato son: **Nuevo, Entrevista agendada, Entrevista hecha, Sigue y No sigue**.

En el prototipo, los permisos se aplican en la pantalla. La protección real de los datos por rol está en el servidor, que ya está escrito y probado, y se conectará en la versión final.

---

## 6. Quiénes trabajan en el proyecto

### Personas

| Persona | Función |
| --- | --- |
| Matias | Director del proyecto. Define qué se hace, qué se pausa y cuándo. Toma todas las decisiones |
| Mateo | Desarrollo: la app y el servidor, y revisión del código |
| Manuel | Diseño: ideas visuales, colores, tipografía y pantallas |
| Paula | Jefa de Recursos Humanos: define los criterios de evaluación y valida el puntaje. Su validación está pendiente |

### Asistencia de inteligencia artificial

El código, los documentos y las pruebas se produjeron con la asistencia de **Claude**, un asistente de inteligencia artificial, siempre bajo la dirección de Matias y con su aprobación en cada cambio.

Para ordenar el trabajo, Claude también hizo revisiones "en el papel" de distintos especialistas: arquitectura de software, auditoría de código y riesgos, cumplimiento legal y consultoría estratégica. **Esas revisiones son borradores de trabajo y no reemplazan la revisión de profesionales reales.**

---

## 7. Historia, día por día

### 5 de diciembre: la idea y el primer prototipo

Matias pidió un prototipo que evaluara y comparara de 3 a 5 candidatos para un puesto de desarrollo, midiendo el conocimiento técnico y la capacidad de adaptarse a un equipo.

- Se armaron **5 CV ficticios**, a propósito, para no usar datos de personas reales. Se diseñaron con calidades que no dependen de los títulos: hay dos candidatos muy buenos, dos promedio y uno con muchos títulos y años de experiencia pero sin evidencia de lo que dice.
- Se definió una **búsqueda de ejemplo**: Desarrollador/a Full Stack Junior en un equipo ágil.
- Se hizo una **evaluación manual de referencia** de esos 5 CV. Es la "vara" contra la que se calibra la app.
- Primer prototipo web: carga de CV, puntaje por área, informe con gráfico y exportación.
- Nació **Chispa**, una mascota propia, para no usar personajes de terceros.

**Por qué un puntaje por palabras clave y evidencia, y no por IA:** porque es explicable (cada punto tiene un motivo en el CV), da siempre el mismo resultado y no depende de un servicio externo.

### 6 de diciembre: los datos personales, el mail y el diagnóstico

- Se incorporaron los primeros cuidados sobre datos personales: ocultar datos sensibles, revisión humana obligatoria del ranking y borrado de datos con plazos.
- Se agregó la lectura de CV desde **Gmail u Outlook**.
- Se probaron varias **paletas de colores**. Matias pidió colores más suaves y que "no parezca hecho por IA".
- Se hizo un **diagnóstico completo** del proyecto: requerimientos, revisión técnica y una hoja de ruta por etapas. Encontró un problema de seguridad en una librería que lee los PDF, que se corrigió al día siguiente.
- Se hizo una primera **comparación con 12 aplicaciones parecidas**, para ver qué tenían ellas que faltaba en NUVORA.

### 7 de diciembre: orden, seguridad y la entrevista con el director

- Se creó el **repositorio de código** y se ordenó todo el proyecto.
- Se actualizaron las librerías para cerrar el problema de seguridad encontrado.
- Se agregaron el **modo claro y oscuro** y los **temas por empresa** (cada cliente puede usar sus colores y logo, con control de legibilidad).
- Se hizo un **relevamiento** con Matias en bloques de preguntas. Algunas definiciones:

    - Hasta 50 CV por búsqueda.
    - Usuarios: Recursos Humanos, líderes y gerencia.
    - Pesos de cada área según el tipo de puesto.
    - Los cursos suman como diferencial y sirven para desempatar.
    - Las blandas clave son empatía, responsabilidad, sinceridad y pedir ayuda, y apertura al diálogo, y se demuestran en la entrevista.
    - Al cerrar una búsqueda se decide si los CV se borran o se guardan.
- Se conectó **Google Calendar**: invitación real al candidato, videollamada automática, recordatorio y aviso de si aceptó. Para entrevistas presenciales, la dirección es obligatoria y lleva un link al mapa.

### 8 de diciembre: roles, marca NUVORA y servidor

Fue el día de más cambios.

**Producto**

- **Competencias dinámicas:** las habilidades a medir salen del aviso y de su rubro (15 rubros), no de una lista fija.
- **Roles:** Recursos Humanos, líder técnico y administrador. Matias corrigió dos cosas: el administrador solo mira, y la prueba técnica la evalúa solo el líder.
- **Modo ciego** prendido por defecto, también en los PDF y en los mensajes de Chispa.
- **Escala de 1 a 10**, calibrada contra la evaluación manual: el error promedio por área bajó de 2 puntos a 1.
- Regla para los CV que **exageran** ("domino todas las tecnologías") sin mostrarlo.
- Se quitó la regla de **instituciones prestigiosas**.
- **Descarte con confirmación:** la app marca "coincidencia baja", pero una persona confirma.
- **Base de datos de candidatos** en una carpeta de Google Drive, con borrado a los 12 meses.
- Se ocultaron por ahora las funciones con IA, salvo una comparación entre candidatos que verificaba cada cita contra el CV (esa comparación se quitó al día siguiente).

**Marca**

- Matias eligió el nombre **NUVORA** y su identidad: el símbolo "Umbral" (un arco con una franja de luz), una paleta verde y dorada para el modo claro y azul para el oscuro, y tipografías pensadas para leerse bien.
- Se hizo el **logotipo final** y un libro de marca.

**Tecnología**

- Se empezó una **versión nueva de la app**, más ordenada, para poder crecer. Una prueba confirma que da exactamente las mismas notas que el prototipo.
- Se escribió el **servidor** (dónde se guardan los datos con seguridad por empresa y por rol) y se instaló en un **entorno de prueba, solo con datos ficticios**.
- El prototipo se publicó también en la web.

**Pantalla**

- Nueva distribución: los **pasos al costado**, una **Chispa nueva** con la identidad NUVORA (que se puede mover para que no tape nada) y una versión adaptada al **celular**.

**Plan**

- Matias decidió dejar en pausa los temas legales, de negocio y de presupuesto, y concentrarse en la parte visual, el uso y los roles.

### 9 de diciembre: limpieza, foco y documentación

Matias revisó el prototipo pantalla por pantalla y pidió **simplificar**. Aprobó 26 puntos de limpieza y luego varios ajustes más:

- **Una sola escala de 1 a 10** en toda la app (antes había partes con 1 a 100 y con 1 a 5).
- El aviso se carga **solo pegando el texto** (se sacaron las opciones de link y archivo).
- Un solo botón de mail, **"Mi mail"**.
- El historial se **guarda solo**.
- Estados claros: Nuevo, Entrevista agendada, Entrevista hecha, Sigue, No sigue.
- El **menú de pasos** muestra solo los nombres y acompaña al usuario mientras baja por la página.
- Se sacaron elementos que confundían: etiquetas técnicas de estado, el botón para avisar al líder (ahora el líder evalúa directo en la app), la comparación con IA, métricas internas y el botón "Descargar informe".
- **Umbral de encaje en 7 de 10:** solo se destaca y se sugiere a quien llega a 7. Nace el recuadro **"Los 5 que más encajan"**.
- **Lista compacta:** una línea por CV, con los que no encajan agrupados aparte. Matias aprobó primero una maqueta.
- Guardar en la base de datos pasa a ser **un clic**.
- En el informe aparecen **"Ver CV"** y **"Descargar CV"**.

También se preparó la documentación de uso: un **manual paso a paso**, una **guía de prueba de usabilidad** para que una persona externa dé su visto bueno, un documento de referencia, un documento de equipo y roles, y este documento.

Estos cambios están en una versión de vista previa, esperando el visto bueno final de Matias para pasar a la versión principal.

---

## 8. Lo que cambió en el camino (antes y ahora)

| Tema | Antes | Ahora | Por qué |
| --- | --- | --- | --- |
| Nombre | TalentMatch | NUVORA | Identidad propia, sin "Talent" en el nombre |
| Escala | 1 a 100 y 1 a 5 según la pantalla | 1 a 10 en todos lados | Más simple de leer y comparar |
| Prestigio de la institución | Restaba o sumaba | No influye | Era la única fuente de sesgo |
| Modo ciego | Opcional | Prendido por defecto, con botón visible | Evaluar sin prejuicios desde el primer momento |
| Aviso de empleo | Texto, archivo o link | Solo texto pegado | Menos pasos y menos errores |
| Botones de mail | Cuatro | Uno: "Mi mail" | Simplificar |
| Estados del candidato | Varios, con cambios | Nuevo, Entrevista agendada, Entrevista hecha, Sigue, No sigue | Reflejan el proceso real |
| Visto bueno del líder | Se le pedía por mail | El líder evalúa dentro de la app | Menos idas y vueltas |
| Sugerencias | Desde 50 sobre 100 | Solo desde 7 sobre 10 | Mostrar solo a quien realmente encaja |
| Los que no encajan | "Coincidencia baja" y botón Descartar | Grupo aparte; la persona elige guardar o borrar | Nadie queda afuera sin una decisión humana |
| Comparación con IA | Existía, con citas verificadas | Se quitó | Simplificar la V1 |
| Paleta | Varias, hasta "Bosque al alba" | Marca NUVORA (verde y dorado; azul en oscuro) | Identidad definitiva |
| Pantalla | Pasos arriba | Pasos al costado; versión celular | Más fluida |

---

## 9. Cómo se controla la calidad

- **Calibración:** las notas de la app se compararon con una evaluación manual de los 5 CV de prueba. El error promedio por área es de 1 punto sobre 10.
- **Prueba de sesgo:** se cambiaron en los CV el nombre, el género, el origen, la edad, la nacionalidad, el barrio, la institución, la foto y la religión. Fueron 34 variantes y **ningún puntaje cambió**.
- **Pruebas automáticas:** cada cambio importante tiene pruebas que se corren solas, incluida una que verifica que la app nueva da las mismas notas que el prototipo, y pruebas de permisos por rol en el servidor.
- **Datos ficticios:** hasta hoy todas las pruebas se hicieron con CV inventados. No se cargaron datos de personas reales.

Estas pruebas son internas. Todavía falta la validación de los criterios por parte de Recursos Humanos (Paula) y una prueba de usabilidad con una persona externa.

---

## 10. Estado actual (9 de diciembre de 2026)

| Parte | Estado |
| --- | --- |
| Prototipo | Funciona y se usa para probar y mostrar. Tiene la marca NUVORA. Los cambios del 9/12 están en vista previa, esperando el visto bueno para pasar a la versión principal |
| Prototipo en la web | Publicado |
| App nueva | En construcción. Tiene casi todo lo del prototipo y sus pruebas pasan |
| Servidor | Escrito y probado, instalado solo en un entorno de prueba con datos ficticios |
| Marca | Terminada: logo, colores, tipografías y libro de marca |
| Documentación de uso | Manual paso a paso y guía de prueba de usabilidad, hechos el 9/12 |

---

## 11. Lo que falta

**Para la Versión 1 (objetivo: alrededor del 20 de diciembre de 2026)**

- Terminar todo lo funcional.
- Pasar los cambios del 9/12 a la versión principal.
- Validación de los criterios de evaluación y del mínimo de 7 por parte de Recursos Humanos.
- Prueba de usabilidad con una persona externa.
- Definir si la V1 es para demostración y validación (con datos ficticios) o para usar con CV reales.

**Antes de usar NUVORA con CV reales**

- Conectar el servidor definitivo y el ingreso real de usuarios (hoy el prototipo acepta cualquier contraseña, solo para pruebas).
- Cerrar los aspectos legales y de protección de datos. **Están en pausa por decisión del director** y se retomarán más adelante.

**Más adelante**

- Volver a evaluar las funciones con IA, que hoy están ocultas.
- Temas de negocio, presupuesto y registro de marca (en pausa).

---

## 12. Glosario

- **CV:** currículum vitae.
- **Búsqueda:** un puesto que se quiere cubrir, con su aviso y sus requisitos.
- **Encaje:** qué tan bien coincide un CV con una búsqueda. En NUVORA, "encaja" quien llega a 7 de 10.
- **Modo ciego:** forma de ver los CV sin nombre ni datos personales, para evaluar sin prejuicios.
- **Base de datos de candidatos:** CV guardados para búsquedas futuras, con plazo de borrado.
- **Prototipo:** versión de prueba que ya funciona y sirve para mostrar y validar ideas.
- **Servidor (backend):** la parte que guarda los datos de forma segura y controla quién ve qué.
- **Chispa:** la mascota de la app.

---

## 13. Fuentes de este documento

Este documento se armó el 9 de diciembre de 2026 a partir de:

- El historial de cambios del repositorio de código (todas sus ramas y pedidos de cambio).
- Los documentos internos del proyecto: historia técnica, registro de cambios, relevamiento, validaciones y el detalle de los cambios del 9/12.
- El documento de referencia de NUVORA, la lista de documentos y el documento de equipo y roles, todos del 9/12.
- La carpeta del proyecto en Google Drive.

Para el detalle técnico (cómo está hecho el código, dónde está cada cosa) ver [HISTORIA-DEL-PROYECTO.md](https://github.com/matiasbraun2001-cmyk/TalentMatch/blob/main/docs/HISTORIA-DEL-PROYECTO.md), [GUIA-PARA-REVISAR-EL-CODIGO.md](https://github.com/matiasbraun2001-cmyk/TalentMatch/blob/main/docs/GUIA-PARA-REVISAR-EL-CODIGO.md) y el [CHANGELOG](https://github.com/matiasbraun2001-cmyk/TalentMatch/blob/main/CHANGELOG.md).
