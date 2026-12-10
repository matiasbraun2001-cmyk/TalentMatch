# NUVORA: documentación completa al 9-12-2026

**Todo lo hecho, corregido y decidido desde el inicio (5 de diciembre de 2026) hasta el 9 de diciembre de 2026 a la noche**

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
12. Todo lo del 9/12: para qué sirve y cómo funciona
13. Registro de decisiones y correcciones
14. Ideas elegidas para Configuración
15. Dónde está cada cosa
16. Glosario
17. Fuentes de este documento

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
5. **Cerrar búsqueda.** Al cerrar, aparece cada CV **sin nada marcado**, con dos opciones: "Guardar" (va a la base de datos para futuras búsquedas) o "Descartar". No se puede cerrar hasta decidir todos, y nada se guarda solo ni de a muchos.

La **base de datos para futuras búsquedas** arranca vacía. Un CV entra ahí solo cuando una persona lo decide: con "Guardar para futuras búsquedas" en un CV que no encaja, o al cerrar la búsqueda. Cada CV guardado se borra solo a los 12 meses.

Cada persona tiene su **informe**, con la nota por área, un gráfico, los botones "Ver CV" y "Descargar CV" (con el modo ciego prendido, el CV sale sin nombre ni datos de contacto), y los botones "Agendar entrevista" y "Escribir devolución". Los CV que no encajan también tienen "Ver CV", para mirarlos antes de decidir si se guardan o se borran.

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

- Matias eligió el nombre **NUVORA** y su identidad: el símbolo "Umbral" (un arco con una franja de luz; el 9/12 se reemplazó por el logo de la opción T), una paleta verde y dorada para el modo claro y azul para el oscuro, y tipografías pensadas para leerse bien.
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
- En el informe aparecen **"Ver CV"** y **"Descargar CV"**. Los botones no dicen "PDF", a pedido de Matias, aunque el CV se abre en PDF.

**A la tarde y a la noche**

- **Logo nuevo (opción T):** Matias eligió un arco con una flecha que sube y el nombre escrito en la tipografía Sora. Reemplaza al símbolo "Umbral". Hay versión clara (verde y dorado) y oscura (dorado y celeste), y una versión simple (solo arco y flecha) para tamaños chicos: la barra, el menú y la pestaña del navegador.
- **Base de datos vacía:** los 5 CV de prueba que estaban guardados se borraron. La base arranca sin nada hasta que una persona decida guardar.
- **Sin "Guardar en la base de datos" en el informe:** se sacó ese botón. "Agendar entrevista" y "Escribir devolución" quedaron (Matias corrigió el pedido para que solo se sacara ese botón).
- **Nada se guarda solo:** se sacó el botón "Guardar los N CV de esta búsqueda" y el guardado automático. Al cerrar la búsqueda se decide CV por CV. Lo aprobó Matias en una tarjeta de decisión.
- **"Ver CV" en los que no encajan:** para poder mirar el CV antes de guardarlo o borrarlo.
- **Ideas de otras apps:** se compararon 8 aplicaciones parecidas y salieron 25 ideas para una futura pantalla de Configuración. Matias eligió 7 (ver sección 14), dejó 4 para más adelante y descartó el resto.
- **Etiquetas:** Matias eligió 6 grupos de etiquetas para candidatos y búsquedas (ver sección 14).
- **Historia del proyecto:** se escribió la historia completa para leer sin conocimientos técnicos, y se subió a Drive y a GitHub.

También se preparó la documentación de uso: un **manual paso a paso**, una **guía de prueba de usabilidad** para que una persona externa dé su visto bueno, un documento de referencia, un documento de equipo y roles, y este documento.

Todos estos cambios están en una versión de vista previa, esperando el visto bueno final de Matias para pasar a la versión principal.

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
| Menú de pasos | Con números (1, 2, 3…) y tildes | Solo los nombres; el color sigue al paso que tocás | Pedido de Matias |
| Logo | Símbolo "Umbral" (arco con franja de luz) | Arco con flecha que sube (opción T) | Elección de Matias |
| Base de datos de candidatos | Traía 5 CV de prueba; se podía guardar todo junto | Arranca vacía; se guarda solo a mano, CV por CV | Que decida siempre una persona |
| Guardar en la base desde el informe | Había que volver a subir el PDF, después un clic | Se sacó el botón del informe | Se guarda en los que no encajan o al cerrar la búsqueda |
| Informe de cada candidato | "Descargar informe" | "Ver CV" y "Descargar CV" | Lo útil es pasar el CV a un compañero |
| Lista de CV | Tarjetas grandes | Una línea por CV; los que no encajan en un grupo cerrado | Que 20 o 50 CV no llenen la pantalla |
| Ícono de base de datos ("pilita azul") | En cada tarjeta | Se sacó | Confundía |
| Etiquetas de estado | "A validar", "Deseable", "Declarada", "Acreditada" | Se sacaron | Simplificar |
| Marco comparativo | Existía | Se sacó | Simplificar |

---

## 9. Cómo se controla la calidad

- **Calibración:** las notas de la app se compararon con una evaluación manual de los 5 CV de prueba. El error promedio por área es de 1 punto sobre 10.
- **Prueba de sesgo:** se cambiaron en los CV el nombre, el género, el origen, la edad, la nacionalidad, el barrio, la institución, la foto y la religión. Fueron 34 variantes y **ningún puntaje cambió**.
- **Pruebas automáticas:** cada cambio importante tiene pruebas que se corren solas, incluida una que verifica que la app nueva da las mismas notas que el prototipo, y pruebas de permisos por rol en el servidor.
- **Datos ficticios:** hasta hoy todas las pruebas se hicieron con CV inventados. No se cargaron datos de personas reales.

Estas pruebas son internas. Todavía falta la validación de los criterios por parte de Recursos Humanos (Paula) y una prueba de usabilidad con una persona externa.

---

## 10. Estado actual (9 de diciembre de 2026, a la noche)

| Parte | Estado |
| --- | --- |
| Prototipo | Funciona y se usa para probar y mostrar. Tiene la marca NUVORA. Los cambios del 9/12 están en vista previa, esperando el visto bueno para pasar a la versión principal |
| Prototipo en la web | Publicado |
| App nueva | En construcción. Tiene casi todo lo del prototipo y sus pruebas pasan |
| Servidor | Escrito y probado, instalado solo en un entorno de prueba con datos ficticios |
| Marca | Logo nuevo (opción T) elegido el 9/12, ya en la vista previa del prototipo. La app nueva todavía tiene el logo anterior |
| Documentación de uso | Manual paso a paso y guía de prueba de usabilidad, hechos y actualizados el 9/12 |
| Configuración | 7 ideas elegidas, todavía no hechas. Falta definir juntos qué va adentro del engranaje |

---

## 11. Lo que falta

**Para la Versión 1 (objetivo: alrededor del 20 de diciembre de 2026)**

- Terminar todo lo funcional.
- Pasar los cambios del 9/12 a la versión principal.
- Hacer la pantalla de Configuración (un solo engranaje) con las 7 ideas elegidas.
- Revisar las propuestas de mejora del 9-12-2026 (PDF aparte).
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

## 12. Todo lo del 9/12: para qué sirve y cómo funciona

Cada cosa que se hizo o se cambió el 9 de diciembre, explicada en tres partes: **qué es**, **para qué sirve** y **cómo se usa**. Todo esto está en la vista previa del prototipo (https://claude.ai/artifact/88HmGVDwbBJYU1geNjXPxn). Para entrar, elegí un usuario de prueba (RR. HH., líder técnico o administrador), poné cualquier contraseña y aceptá los términos.

### En el prototipo

**Menú de pasos (al costado)**
- *Qué es:* la lista Búsqueda, Cargar CV, Comparar, Entrevistas y Cerrar búsqueda, sin números.
- *Para qué sirve:* para saber en qué parte del proceso estás y saltar a cualquier paso.
- *Cómo se usa:* tocás un paso y la página baja hasta esa parte. El paso donde estás queda pintado, y el color acompaña también si bajás con el mouse o el dedo.

**Búsqueda (pegar el aviso)**
- *Qué es:* la ventana "Editar búsqueda y criterios", con el puesto, la fecha de cierre, el texto del aviso y el peso de cada área.
- *Para qué sirve:* para que NUVORA sepa qué se busca. Con el texto del aviso saca sola los requisitos (técnicos, blandas, competencias, formación).
- *Cómo se usa:* pegás el texto completo del aviso y tocás "Listo". Arriba aparece "Buscando [puesto] · N requisitos detectados".

**Cargar CV**
- *Qué es:* la zona "Soltá los CV acá" y el botón "Elegir archivos". También se puede pegar el texto de un CV.
- *Para qué sirve:* para sumar a la búsqueda los CV que querés evaluar, hasta 50.
- *Cómo se usa:* arrastrás los archivos o tocás "Elegir archivos". Cada CV pasa por carga y evaluación, y en unos segundos aparece con su nota de 1 a 10.

**Mi mail**
- *Qué es:* un botón en el menú para conectar Gmail u Outlook.
- *Para qué sirve:* para traer CV que te llegaron por mail sin descargarlos uno por uno.
- *Cómo se usa:* tocás "Mi mail", elegís Gmail u Outlook y después marcás qué CV sumar a la búsqueda. NUVORA no lee otros correos. (Hoy funciona solo dentro de Claude; en la web va a andar cuando se conecte el servidor.)

**Modo ciego**
- *Qué es:* el botón "Modo ciego: activado".
- *Para qué sirve:* para evaluar sin prejuicios: cambia los nombres por "Candidato A, B, C…" y oculta los datos personales.
- *Cómo se usa:* viene prendido. Lo tocás para apagarlo o prenderlo. Si descargás un CV con el modo ciego prendido, sale sin nombre ni datos de contacto.

**Lista compacta de CV**
- *Qué es:* una línea por CV, con su lugar, su nota, el porqué y los botones.
- *Para qué sirve:* para que 20 o 50 CV no llenen la pantalla y veas primero a los que sirven.
- *Cómo se usa:* arriba están los que **encajan** (7 o más), ordenados de mayor a menor. "Ver análisis" abre su informe.

**Grupo "No encajan con esta búsqueda"**
- *Qué es:* un grupo cerrado, abajo de la lista, con los CV que tienen menos de 7.
- *Para qué sirve:* para que no molesten, pero sin que la app los descarte sola: decidís vos.
- *Cómo se usa:* tocás "Ver" para abrirlo. En cada CV tenés tres botones: **"Ver CV"** (lo mirás antes de decidir), **"Guardar para futuras búsquedas"** (pasa a la base de datos y sale de esta búsqueda) o **"Borrar"** (hay que tocarlo dos veces, para no borrar sin querer).

**Recuadro "Los 5 que más encajan"**
- *Qué es:* un resumen arriba de Comparar.
- *Para qué sirve:* para ver de un vistazo los mejores, sin leer uno por uno. Junta los CV de esta búsqueda y los de la base de datos.
- *Cómo se usa:* muestra hasta 5, solo con 7 o más, cada uno con una línea que explica por qué. "Ver informe" abre el informe. Si un CV viene de la base, tiene "Sumar a esta búsqueda". Si nadie llega a 7, te lo avisa. Es una sugerencia: no descarta a nadie.

**Tablero para decidir**
- *Qué es:* una tabla con la nota de cada área, la nota total, la prueba técnica, el estado y la entrevista de cada candidato.
- *Para qué sirve:* para comparar a todos en una sola pantalla y llevar el estado de cada uno.
- *Cómo se usa:* cambiás el estado en la lista (Nuevo, Entrevista agendada, Entrevista hecha, Sigue, No sigue) y tocás "Agendar" para la entrevista. Tocando el nombre abrís su informe.

**Informe de cada candidato**
- *Qué es:* la ficha de cada persona, con su nota, un gráfico, lo mejor, lo que hay que mirar, el perfil para la búsqueda, lo que le falta y una recomendación.
- *Para qué sirve:* para entender por qué tiene esa nota y preparar la entrevista.
- *Cómo se usa:* elegís el candidato en las pestañas de arriba. Abajo están la prueba técnica y la evaluación del líder.

**"Ver CV" y "Descargar CV"**
- *Qué es:* dos botones arriba del informe.
- *Para qué sirve:* para mirar el CV o pasárselo a un compañero.
- *Cómo se usa:* "Ver CV" lo abre en la pantalla y "Descargar CV" lo baja como archivo (PDF). Si lo subiste como archivo, es el original. Si vino de los ejemplos o de texto pegado, se arma con el texto que leyó NUVORA. El líder técnico no ve estos botones.

**"Agendar entrevista" y "Escribir devolución"**
- *Para qué sirven:* el primero manda la invitación con Google Calendar (videollamada o presencial con dirección); el segundo arma un borrador de respuesta al candidato.
- *Cómo se usan:* desde el informe o el tablero. La devolución tiene dos botones, "Copiar" y "Enviar"; nunca sale sola, la manda una persona.

**Base de datos para futuras búsquedas**
- *Qué es:* el lugar donde quedan guardados CV para usarlos en otras búsquedas. Está abajo de todo en la página.
- *Para qué sirve:* para no perder buenos candidatos que no eran para esta búsqueda.
- *Cómo se usa:* arranca **vacía**. Un CV entra solo si lo guardás vos: con "Guardar para futuras búsquedas" o al cerrar la búsqueda. Muestra la nota de 1 a 10 con la búsqueda actual. Cada CV se borra solo a los 12 meses.

**Cerrar búsqueda**
- *Qué es:* el último paso.
- *Para qué sirve:* para terminar una búsqueda y decidir qué pasa con cada CV.
- *Cómo se usa:* aparece cada CV sin nada marcado, con "Guardar" o "Descartar". Elegís uno por uno y no se puede cerrar hasta decidir todos. Nada se guarda solo ni de a muchos.

**Historial**
- *Qué es:* la lista de búsquedas anteriores.
- *Para qué sirve:* para volver a abrir una búsqueda vieja.
- *Cómo se usa:* se guarda solo mientras trabajás. Tocás "Historial" en el menú y después "Abrir" o "Borrar".

**Logo nuevo**
- *Qué es:* el arco con la flecha que sube (opción T).
- *Dónde se ve:* completo en la pantalla de ingreso; simple (solo arco y flecha) en la barra, el menú y la pestaña del navegador. Cambia solo según el modo claro u oscuro.

**Lo que ve cada rol**
- *RR. HH.:* todo lo anterior.
- *Líder técnico:* solo técnicos y competencias, con su "nota técnica". Es el único que adjunta y evalúa la prueba técnica (de 1 a 10).
- *Administrador:* mira todo pero no carga, no agenda, no evalúa ni borra. Tiene la pantalla "Empresa".

### Documentos del día

| Documento | Para qué sirve | Cómo se usa |
| --- | --- | --- |
| Manual de uso | Explica la app paso a paso | Leerlo con la vista previa abierta al lado |
| Guía de prueba de usabilidad | Para que una persona externa pruebe la app y dé su visto bueno | Se le pasa a esa persona junto con el link de la vista previa, y la sigue paso a paso |
| Cambios del prototipo del 9 de diciembre | Detalle de cada cambio del día | Para Mateo, cuando revisa el paquete de cambios (PR 8) |
| Historia del proyecto | Cuenta el proyecto desde el 5/12 para alguien que no lo conoce | Para presentar NUVORA a un cliente o a alguien nuevo |
| Esta documentación | Todo junto: historia, decisiones, cómo funciona cada cosa y dónde está | Es el documento principal para consultar |
| Propuestas de mejora | 23 ideas para unificar y mejorar, con el engranaje y los filtros | Marcar Sí, No o Charlar en la tabla del final |
| Las 7 ideas elegidas y etiquetas | Lo que elegiste para la futura pantalla de Configuración | Base para definir juntos qué va en el engranaje |
| Logo nuevo (archivos) | Logo en claro, oscuro, ícono de app y un zip con todo | Para usar en presentaciones, redes o la app |
| Maquetas | Imágenes de cómo quedaría algo antes de hacerlo | Para aprobar o corregir antes del cambio |

### Qué hay en la carpeta de Drive "NUVORA - Documentación 9-12-2026"

- **NUVORA - Documentación 9-12-2026** (este documento, en Google Doc y en PDF).
- **NUVORA - Propuestas de mejora 9-12-2026** (PDF) y la carpeta **Propuestas de mejora - imágenes** con las maquetas del engranaje y de los filtros.
- **NUVORA - Historia del proyecto (hasta 9-12-2026)**.
- La carpeta **NUVORA - Cambios del prototipo 9-12-2026**, con el documento de cambios, el manual de uso, la guía de usabilidad, las maquetas de la lista y de cerrar búsqueda, y adentro la carpeta **Logo nuevo (9-12-2026)**.
- La carpeta **Ideas, Configuración y etiquetas (9-12-2026)**, con la imagen de las 7 ideas elegidas, las etiquetas, las imágenes del umbral ajustable (idea descartada) y una copia de "Ideas para Nuvora".

---

## 13. Registro de decisiones y correcciones

Lo que decidió Matias, en orden. Cuando un pedido se corrigió, queda anotado cómo quedó al final.

| Fecha | Decisión | Cómo quedó |
| --- | --- | --- |
| 8/12 | El administrador solo mira | No evalúa, no descarga, no agenda, no carga ni borra |
| 8/12 | La prueba técnica la evalúa solo el líder | Igual |
| 8/12 | Lo legal, el negocio y el presupuesto, en pausa | Foco en lo visual, el uso y los roles |
| 9/12 | Aprobó los 26 puntos de limpieza | Hechos en la vista previa |
| 9/12 | Pasos sin números | Al principio se pidió sacar los números; se aclaró que también sin tildes. Quedaron solo los nombres |
| 9/12 | Sacar etiquetas "A validar", "Deseable" | Hecho. No afectaban el puntaje |
| 9/12 | Sacar "Visto bueno del líder" y el marco comparativo | Hecho |
| 9/12 | Los 5 mejores, automático | Recuadro "Los 5 que más encajan", solo con 7 o más |
| 9/12 | Corte de encaje | Se pidió "más de 70" (escala vieja); quedó **7 de 10**, fijo |
| 9/12 | Los que no encajan | Aviso en el CV (no en Chispa) con "Guardar para futuras búsquedas" o "Borrar" |
| 9/12 | "Pilita azul" | Primero se pidió que preguntara Guardar o Descartar; después Matias pidió sacarla. Se sacó |
| 9/12 | Lista con muchos CV | Opciones 1 y 3: una línea por CV y grupo cerrado para los que no encajan. Se aprobó una maqueta antes |
| 9/12 | Ver el CV en PDF | Botones "Ver CV" y "Descargar CV", sin la palabra "PDF" |
| 9/12 | "Descargar informe" | Se sacó |
| 9/12 | Logo | Opción T |
| 9/12 | Base de datos | Primero se pidió sacar del informe "Agendar", "Escribir devolución" y "Guardar en la base"; Matias corrigió: **solo** "Guardar en la base". La base arranca vacía |
| 9/12 | Guardado | Nada se guarda solo ni de a muchos; al cerrar, CV por CV |
| 9/12 | Umbral de encaje ajustable | Descartado: el corte queda fijo en 7 |
| 9/12 | Configuración | Un solo engranaje. Preferencias: modo claro u oscuro (sin "automático") y tamaño de letra. Lo que va adentro se define juntos |
| 9/12 | Pesos por búsqueda | Los pone libremente quien arma la búsqueda, sin límites del administrador |
| 9/12 | Quién cambia la configuración | Acceso completo. El administrador solo mira |

## 14. Ideas elegidas para Configuración

De las 25 ideas sacadas de apps parecidas, Matias eligió:

| Sí | Más adelante |
| --- | --- |
| Una pantalla de Configuración por secciones (un solo engranaje) | Áreas y sedes |
| Pesos por búsqueda | Motivos de "No sigue" |
| Plantillas de búsqueda | Plazo de borrado |
| No ver la nota de otro antes de cargar la propia | Registro de actividad |
| Plantillas de mensajes | |
| Preferencias personales (claro u oscuro y tamaño de letra) | |
| Etiquetas y filtros guardados | |

Las que dijo que **no** (no se vuelven a proponer): marca por empresa en Configuración, campos propios, requisitos imprescindibles, guía de entrevista, estados editables, avisos a elección, menciones, tareas, pantalla de usuarios, tabla de permisos, equipo por búsqueda, rol "quien pide", rol consultora y umbral de encaje ajustable.

**Etiquetas elegidas (6 grupos):** modalidad (remoto, híbrido, presencial…), ubicación (zona, cercanía, viajar, mudarse), jornada y tipo de contrato, disponibilidad, idiomas con nivel (A1 a C2) y nivel de experiencia (sin experiencia a director). Quedan dos puntos para revisar juntos: algunas etiquetas describen al candidato y otras a la búsqueda, y "cercanía" necesita el domicilio, que el modo ciego oculta.

## 15. Dónde está cada cosa

| Qué | Dónde |
| --- | --- |
| Prototipo (versión principal) | https://claude.ai/artifact/X1B21d2i7CK9ShjWKLopg8 y https://nuvora-rust-omega.vercel.app |
| Prototipo con los cambios del 9/12 (vista previa) | https://claude.ai/artifact/88HmGVDwbBJYU1geNjXPxn |
| Paquete de cambios del prototipo | [PR 8](https://github.com/matiasbraun2001-cmyk/TalentMatch/pull/8) en GitHub |
| Detalle técnico de los cambios del 9/12 | docs/cambios/2026-12-09-prototipo-limpieza-y-encaje.md (en el PR 8) |
| Historia del proyecto | [PR 9](https://github.com/matiasbraun2001-cmyk/TalentMatch/pull/9) y Google Doc "NUVORA - Historia del proyecto" |
| Logo nuevo | docs/marca/logo-2026-12-09/ (PR 8) y carpeta de Drive "Logo nuevo (9-12-2026)" |
| Manual de uso | https://claude.ai/artifact/46HCQAtDAcdEDroBpJf9PW |
| Guía de prueba de usabilidad | https://claude.ai/artifact/6rpXPC6Wjnk1va92rBqsVo |
| Ideas de Configuración elegidas | https://claude.ai/artifact/JoJRJ5BGCZYVYCU2zQsjz7 |
| Ideas descartadas y para más adelante | https://claude.ai/artifact/9Wzrsa4EkJZzC9CwCZKHvH |
| Todo lo del 9/12 en Drive | Carpeta "NUVORA - Documentación 9-12-2026" (ver sección 12) |
| Propuestas de mejora | PDF "NUVORA - Propuestas de mejora 9-12-2026" |

---

## 16. Glosario

- **CV:** currículum vitae.
- **Búsqueda:** un puesto que se quiere cubrir, con su aviso y sus requisitos.
- **Encaje:** qué tan bien coincide un CV con una búsqueda. En NUVORA, "encaja" quien llega a 7 de 10.
- **Modo ciego:** forma de ver los CV sin nombre ni datos personales, para evaluar sin prejuicios.
- **Base de datos de candidatos:** CV guardados para búsquedas futuras, con plazo de borrado.
- **Prototipo:** versión de prueba que ya funciona y sirve para mostrar y validar ideas.
- **Servidor (backend):** la parte que guarda los datos de forma segura y controla quién ve qué.
- **Chispa:** la mascota de la app.

---

## 17. Fuentes de este documento

Este documento se armó el 9 de diciembre de 2026 a la noche, a partir de la historia del proyecto escrita ese mismo día y de:

- El historial de cambios del repositorio de código (todas sus ramas y pedidos de cambio).
- Los documentos internos del proyecto: historia técnica, registro de cambios, relevamiento, validaciones y el detalle de los cambios del 9/12.
- El documento de referencia de NUVORA, la lista de documentos y el documento de equipo y roles, todos del 9/12.
- La carpeta del proyecto en Google Drive.
- Las conversaciones del proyecto del 9/12, donde Matias pidió, corrigió y aprobó cada cambio.

Para el detalle técnico (cómo está hecho el código, dónde está cada cosa) ver [HISTORIA-DEL-PROYECTO.md](https://github.com/matiasbraun2001-cmyk/TalentMatch/blob/main/docs/HISTORIA-DEL-PROYECTO.md), [GUIA-PARA-REVISAR-EL-CODIGO.md](https://github.com/matiasbraun2001-cmyk/TalentMatch/blob/main/docs/GUIA-PARA-REVISAR-EL-CODIGO.md) y el [CHANGELOG](https://github.com/matiasbraun2001-cmyk/TalentMatch/blob/main/CHANGELOG.md).
