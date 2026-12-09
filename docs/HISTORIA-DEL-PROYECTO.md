# TalentMatch: historia completa del proyecto

Del 5 al 8 de diciembre de 2026. Documento para leer antes de revisar el código: qué se pidió, qué se preguntó, qué se decidió, por qué, y dónde está en el repo.

> Hay una versión para leer sin conocimientos técnicos, con la historia hasta el 9/12/2026 y el estado actual: [NUVORA-historia-del-proyecto.md](NUVORA-historia-del-proyecto.md). Ese documento también corrige la tabla de la sección 2: Mateo (desarrollo), Manuel (diseño) y Paula (RR. HH.) son personas reales.

Escrito por Claude (asistente de IA) a pedido de Matias, director del proyecto. Para una guía de por dónde empezar a leer el código, ver [GUIA-PARA-REVISAR-EL-CODIGO.md](GUIA-PARA-REVISAR-EL-CODIGO.md).

---

## 1. Qué es TalentMatch

Una herramienta de apoyo a la selección de personal. Lee CV (PDF o texto), los compara con una búsqueda laboral y propone un ranking que **siempre revisa una persona**.

La idea de Matias: en los trabajos se valoran casi solo los estudios y la experiencia, pero también importan las aptitudes, las habilidades técnicas y blandas, y los cursos específicos. TalentMatch mide las cinco cosas por separado:

| Área | Qué mide |
| --- | --- |
| Técnicos | Conocimientos que pide el puesto, con evidencia en trabajos o proyectos |
| Blandas | Trabajo en equipo, comunicación, empatía, etc. Solo valen del todo si se prueban en entrevista |
| Competencias (aptitudes) | Aprendizaje, adaptabilidad, resolución de problemas |
| Formación | Universitaria o terciaria y cursos (nunca la secundaria) |
| Experiencia | Años y tipo de experiencia (desarrollo, área vecina, freelance, etc.) |

Los cursos suman como diferencial: hasta +5 puntos y sirven para desempatar.

## 2. Quiénes participan

| Rol | Quién | Nota |
| --- | --- | --- |
| Director | Matias | Persona real. Decide todo |
| Arquitecto | Gonzalo | Rol simulado por Claude |
| Auditoría | Gigi | Rol simulado por Claude |
| Desarrollo | Mateo | Rol simulado por Claude |
| Diseño | Manuel | Rol simulado por Claude |
| RR. HH. | Paula | Rol simulado por Claude. La Paula real todavía tiene que validar y firmar sus criterios |
| Abogada | Laura | Rol simulado por Claude. **No reemplaza a un abogado real** |

Todo el código, los documentos y las revisiones los hizo Claude. Las "validaciones" de Paula, Gonzalo, Gigi y Laura son revisiones asistidas: sirven como borrador, pero no reemplazan la mirada de esas personas reales.

## 3. Dos versiones de la app

| Versión | Dónde | Estado |
| --- | --- | --- |
| **Prototipo** | `prototipo/template.html` (un solo HTML grande) | Es la versión de uso. Publicado como página privada dentro de Claude. Usa los conectores de Claude (Gmail, Outlook, Google Calendar, Google Drive, búsqueda web) y la IA de Claude |
| **App nueva** | `app/` (React + TypeScript + Vite) | Hecha por etapas a partir del prototipo, con pruebas automáticas. Ya tiene todo lo del prototipo menos la IA. Corre sola en el navegador. Para Calendar y Drive necesita un ID de cliente de Google |
| **Backend** | `backend/` (Supabase: Postgres + funciones) | Código listo y probado (40 de 40 pruebas de permisos), **sin desplegar**. Falta crear la cuenta |

El prototipo creció con "parches": cada cambio es un script de Python (`prototipo/patch-AAAA-MM-DD*.py`) que reemplaza texto exacto en `template.html`. Así queda registrado qué cambió y por qué, pero el HTML final es difícil de leer. Por eso se hizo la app nueva (tarea T3).

---

## 4. Cronología

### 5 de diciembre: la idea y el primer prototipo

**Pedido de Matias:** un prototipo que evalúe y compare de 3 a 5 candidatos para un puesto de desarrollo, que mida conocimiento técnico y la adaptación a un equipo con distintas formas de trabajar.

**Qué se hizo:**
- **5 CV ficticios** (a propósito, para no usar datos de personas reales), con calidades que no dependen de títulos ni años:
  - Tomás y Martina son buenos.
  - Lucía y Valentina son promedio.
  - Rodrigo es "desastroso": tiene licenciatura, maestría y 12 años de experiencia, pero no muestra evidencia y no encaja. Está en `tests/fixtures/cv-prueba/`.
- **Búsqueda de ejemplo:** Desarrollador/a Full Stack Junior en un equipo Scrum.
- **Criterios de RR. HH.:** escala de 1 a 5 por área. Las blandas que solo están declaradas valen como máximo 2 y se verifican en entrevista. Un requisito obligatorio que falta no descarta, porque el puesto es junior. Están en `docs/rrhh/criterios.txt`.
- **Evaluación manual de referencia:** Tomás 82, Martina 80,5, Lucía 71,5, Valentina 66 y Rodrigo 37,5. Es la "verdad" contra la que se calibra la app.
- **Prototipo web:**
  - Carga de CV con lectura de PDF en el navegador.
  - Puntaje por palabras clave en las 5 áreas.
  - Informe con ventajas, desventajas y un gráfico de torta.
  - Exportar a PDF.
- **Chispa:** una mascota propia, una batería con un rayo. Se eligió en lugar de un personaje conocido para no usar marcas de terceros. Ayuda en los errores y en el tutorial.
- **Una presentación de 11 diapositivas.**

**Por qué palabras clave y no IA para el puntaje:** es explicable (cada punto tiene una evidencia en el CV), es reproducible (da lo mismo cada vez) y no depende de un servicio externo. La IA quedó como complemento opcional.

### 6 de diciembre: lo legal, los mails y el diagnóstico

**Pedido de Matias:** que la app cumpla la ley argentina y que pueda leer CV desde el mail.

**Qué se hizo:**
- **Documento legal** basado en la Ley 25.326 de datos personales. Puntos clave:
  - La empresa que usa la app es la responsable de los datos y TalentMatch es el encargado del tratamiento.
  - Mandar datos a EE. UU. (Claude, Google) requiere cláusulas modelo o consentimiento expreso.
  - La IA solo recomienda: siempre revisa una persona y se avisa al candidato.
  - Conservación: 6 meses desde el cierre de la búsqueda.
- **En la app:**
  - Consentimientos y política de privacidad.
  - Ocultar datos personales (edad, foto, estado civil, nacionalidad, domicilio).
  - Revisión humana obligatoria del ranking antes de exportar.
  - Borrado automático, página "Mis datos" y leyenda de la AAIP.
- **Lectura de CV desde Gmail u Outlook** con los conectores de Claude. Lee solo los adjuntos o los mails con una etiqueta.
- **Prueba técnica:** se puede adjuntar un test escrito (PDF o TXT), un video de la videollamada (la app saca 8 capturas en el navegador, sin audio) o notas del entrevistador. Matias pidió que la evaluación con IA solo se habilite si el candidato tiene la prueba técnica.
- **Lectura del aviso por link:** con el conector de búsqueda web. Matias quiere que alcance con pegar el link.
- **Base de datos de candidatos:**
  - Guarda candidatos para búsquedas futuras, con consentimiento y borrado a 12 meses.
  - Matias decidió que el ícono guarde directo, sin ventana de confirmación, porque el candidato ya dio su consentimiento al postularse. Queda registrado en el log legal.
- **Banco de preguntas de entrevista:** analíticas, con repregunta y "qué escuchar".
- **Paleta:** pasó por varias versiones: índigo y amarillo, verde pino, lavanda y menta, y terracota. Matias pidió colores más suaves y que "no parezca hecho por IA".
- **Diagnóstico de consultoría**, a pedido de Matias con un "prompt maestro" que define el equipo y las reglas: no cambiar nada sin autorización y no guardar secretos. Incluye:
  - Informe ejecutivo, 12 puntos técnicos y arquitectura propuesta (React + TS, Postgres multiempresa con RLS, servicio gestionado tipo Supabase).
  - Requerimientos RF-01 a RF-15 y RNF-01 a RNF-10.
  - Auditoría de Gigi y hoja de ruta en 7 etapas.
  - **Hallazgo crítico:** la versión de pdf.js (3.11.174) era vulnerable a CVE-2024-4367, que permite ejecutar código con un PDF armado.

### 7 de diciembre: repo, seguridad y relevamiento (bloques 1 a 3)

**Matias autorizó "solucionar todo el diagnóstico punto por punto" y crear el repo privado.**

**Seguridad y estructura:**
- pdf.js actualizado a una versión empaquetada en `prototipo/lib/`, sin CDN y con `isEvalSupported: false`. jsPDF también actualizado. Ver ADR-0002.
- El historial fuera de Claude queda solo en memoria.
- Botón "Empresa" con temas por cliente. El contraste AA es obligatorio y el logo pide confirmar que hay autorización del titular. Ver ADR-0003.
- Modo claro, oscuro o automático.
- El repo se creó vacío desde la cuenta de Matias, porque la integración no podía crearlo. Primer commit: `73f96b3`.

**Relevamiento:** la entrevista con Matias en 5 bloques. Las respuestas están en `docs/relevamiento/`.

| Bloque | Qué se preguntó | Qué respondió / se decidió |
| --- | --- | --- |
| 1 | Alcance de la v1, quién la usa, cuántos CV | Funciones actuales + Google Calendar. Usuarios: RR. HH., líderes y gerencia. Hasta 50 CV. Pesos 35/25/20/10/10. Cursos hasta +5 y desempate solo a ≤10 puntos del mejor |
| 2 | De dónde llegan los CV, quién decide, qué pasa al cerrar | CV por mail y portales. Deciden RR. HH. y el líder. Al cerrar: "¿borrar los CV o guardarlos en la base?". Devolución redactada por IA, que revisa y manda RR. HH. Portales sin API pública: casilla de mail por búsqueda (alias con "+"). Visto bueno del líder |
| 3 | Pesos, blandas, cursos | Pesos según el tipo de puesto (9 plantillas). Blandas clave: empatía, responsabilidad, sinceridad y pedir ayuda, apertura al diálogo. Se demuestran en entrevista; sin prueba, tope 40 %. Los cursos valen por lo que aportan, no por la institución. Los datos personales nunca influyen. Regla de "prestigiosa" (−1), que después se sacó |

**Google Calendar** (pedido de Matias):
- Crear el evento e invitar al candidato.
- Google manda el mail con Sí, No o Quizás.
- Meet automático, recordatorio por mail un día antes y aviso 30 minutos antes.
- La app muestra si el candidato aceptó y permite reagendar.
- En las presenciales, dirección obligatoria con link a Google Maps.
- **Problema real que apareció:** "no me llega el mail". Matias probaba con su propio mail y Google no invita al organizador. Se agregó un aviso.

**Otras decisiones del día:**
- Sacar por ahora las preguntas de entrevista. Siguen en el código, ocultas con la bandera `SHOW_Q`.
- No poner "(opcional)" en las etiquetas.
- "Mis publicaciones": los avisos investigados se guardan.
- **Paleta definitiva "Bosque al alba"**, una mezcla de las paletas mitológicas Artemisa, Atenea, Hécate y Eos. El acta está en `docs/validaciones/`.

**Validaciones simuladas** (en `docs/validaciones/`):
- Laura subió la criticidad de los arts. 12 y 25 y marcó 9 bloqueantes.
- Paula fijó los pesos y la matriz de permisos. Lucía y Valentina empatan con 68 en la evaluación manual, y no es un error.
- Gonzalo confirmó que los portales no tienen API pública.

### 8 de diciembre (madrugada): competencias, roles y bloques 4 y 5

**Motor de competencias dinámicas** (prompt de Matias con 3 PDF de referencia, en `docs/referencias/`):
- Las competencias salen del aviso y de su rubro (15 áreas).
- Hay sinónimos solo dentro del rubro.
- Cada competencia tiene un estado frente al CV: acreditada, declarada, parcial, a validar, falta o transferible.
- Ver `docs/funcionalidades/competencias-dinamicas.md`.

**Roles** (pedido de Matias; los diseñaron Paula y Mateo):

| Rol | Puede |
| --- | --- |
| RR. HH. | CV completo, agenda, contacto, estado, base de datos, búsquedas, PDF |
| Líder técnico | Ver solo técnicos y competencias. Adjuntar y evaluar la entrevista técnica (es el **único** que evalúa) |
| Administrador | **Solo mira** (corrección de Matias). Ve todo, pero no evalúa, no descarga, no agenda y no carga ni borra. Sí cambia pesos, criterios y marca |
| Acceso completo | Cualquier mail que no sea de prueba. Lo pidió Matias para entrar "yo solo, sin ser administrador". Todo menos evaluar la técnica |

Los usuarios de prueba son `rrhh@`, `lider@` y `admin@talentmatch.demo`. En el prototipo los permisos son **solo de pantalla**; la seguridad real está en el backend (RLS). Ver `docs/arquitectura/2026-12-08_roles-v1.md`.

**Ocultado por ahora a pedido de Matias**, con el código intacto detrás de banderas:
- "Blandas en la entrevista" (`SHOW_SOFT`).
- "Adaptar el perfil con IA" (`SHOW_PERFAI`).
- La evaluación con IA (`SHOW_AIEVAL`).

El tope del 40 % para las blandas sigue en el cálculo. Los estados del candidato quedaron en dos: "Por realizar" y "Entrevista hecha".

**Bloques 4 y 5:**
- Integraciones v1: Gmail y Outlook para leer CV, Google Calendar y casilla por búsqueda.
- Metas de tiempo: hoy se tarda 1 min 30 s por CV a mano; la meta es 15 s por CV y la terna en 10 s.
- Comparación con 12 apps parecidas. Faltaban: modo ciego, métricas, sugerir candidatos de la base, CV inconsistente, que el candidato elija horario y una página de postulación.
- Se implementaron el modo ciego (los nombres pasan a "Candidato A, B, C…"), las métricas y los sugeridos de la base.

**Plan pedido por Matias, en orden:**
1. Revisión de Gonzalo y Gigi.
2. Bloqueantes legales de Laura.
3. Backend.
4. Calibrar el puntaje a escala de 1 a 10.
5. Carpeta en Drive.
6. Manual.
7. Nuevo diagnóstico.

Todo se hizo:
- **Backend v1** en `backend/`:
  - Migraciones con RLS por rol.
  - Almacenamiento privado por empresa.
  - Funciones de login (bloqueo tras 5 intentos), invitar, subir CV y purgar.
  - Página pública para que el candidato suba su CV.
  - 40 de 40 pruebas de permisos. No está desplegado.
- **Escala de 1 a 10:**
  - Cada área tiene una nota de 1 a 10 (de a 0,5).
  - La experiencia cuenta según su tipo: desarrollo 10, área vecina 6, freelance o voluntariado 5, y rotación alta (3 o más trabajos de menos de 1 año) 4.
  - El error contra la evaluación manual bajó de 2,0 a 1,0 punto por área.
  - Ver `docs/validaciones/2026-12-08_calibracion-escala-1-10.md`.
- **Nuevo diagnóstico:** 24 tareas (T1–T9, P1–P5, L1–L7, N1–N3) y 6 decisiones (D1–D6).

### 8 de diciembre (madrugada, después del nuevo diagnóstico)

**Grupo 1** ("empecemos por lo primero"):
- **T8:** el modo ciego también tapa los nombres en los PDF y en Chispa.
- **L6:** la invitación de Calendar nunca lleva puntaje, ranking, estado ni comentarios internos. La función `calSafe` saca esas líneas y avisa.
- **P3:** si el CV dice dominar "todas las tecnologías" sin mostrarlo, Técnicos vale 60 %. Las tecnologías muy viejas que la búsqueda no pide restan 0,05, solo en Sistemas. Rodrigo pasó de 7/10 a 3,5/10 en Técnicos; la evaluación manual le da 3.
- **T9:** se actualizaron las pruebas viejas.

**Decisiones D4 y D5** (Matias: "sí a todo"):
- **D4:** se sacó la regla de "prestigiosa". La había pedido Matias, pero Laura recomendó quitarla y la prueba de sesgo mostró que era la única fuente de sesgo. Ahora no suma ni resta.
- **D5:** el modo ciego arranca prendido.

**Prueba de sesgo (P2):**
- Se cambiaron nombre, género, origen, edad, nacionalidad, barrio, institución, foto y religión en los CV.
- Fueron 34 variantes y ningún puntaje cambió.
- Ver `docs/validaciones/2026-12-08_prueba-de-sesgo.md` y `tests/pw26-sesgo.js`.

**T3, la app nueva en componentes** (Matias: "sí"):
- **Etapa 1:** el motor de puntaje pasa a 5 módulos TypeScript. Una prueba de paridad confirma que da exactamente los mismos totales que el prototipo: Lucía 61, Tomás 84, Valentina 52, Martina 80, Rodrigo 22.
- **Etapa 2:** ingreso con roles, carga de CV, tablero de 1 a 10 e informe.
- **Etapa 3:**
  - Lectura de PDF con pdfjs-dist 5, empaquetado y sin código eval; controla la firma %PDF- y el máximo de 5 MB.
  - Torta con flechas e informe en PDF.
  - Editor de búsqueda; los pesos solo los cambian el administrador y el acceso completo.

**Criterios de RR. HH.:** Matias pidió que Paula le diera opciones de qué hacer con ellos. Eligió dejarlos para cuando vuelva la IA (la opción 5 de Paula).

**Marco comparativo entre candidatos:**
- Matias renombró así el "PDF comparativo" y quiere que se pueda comparar con IA según los criterios de Paula.
- Primero se hizo sin IA en la app nueva (`app/src/marco.ts`).
- Después Matias eligió "Prender la IA ya para esto", solo para el marco y en el prototipo:
  - Compara de a pares: en qué gana cada uno, en qué es mejor el de abajo y si la diferencia puede invertirse.
  - Por cada candidato: aporte, riesgo, cómo acompañarlo y qué verificar en la entrevista.
  - A la IA le llegan los CV **sin nombres (C1, C2…), sin mails, teléfonos, links ni renglones con datos personales**.
  - Cada afirmación lleva una cita del CV, y **la app verifica cada cita contra el CV**: la que no está se descarta y se avisa. Así la IA no puede inventar.
  - La parte de IA entra al PDF solo después de que una persona la aprueba. Si cambian los CV o los pesos, queda desactualizada.
  - Prueba: `tests/pw27-marco.js`.

**T3 etapa 4** (lo que Matias pidió):
- **Agenda con Google Calendar:** invita al candidato y muestra si aceptó; sin Google, baja un archivo .ics.
- **Entrevista técnica:** el líder adjunta la prueba, puntúa cada requisito de 1 a 5 y elige el resultado. Si aprueba o no aprueba, eso fija el visto bueno; "con dudas" lo deja pendiente.
- **Estado y devolución:** quedó, sigue o no quedó. Se abre lista en Gmail o en el programa de mail, y la manda la persona.
- **Descarte:** la app marca "Coincidencia baja" y **una persona confirma con el botón Descartar**, que se puede deshacer. Matias lo pidió así, por la ley de datos (art. 20: nada de decisiones automáticas).
- **Base de datos en una carpeta de Google Drive** ("por ahora", dijo Matias), con borrado a los 12 meses y cierre de búsqueda.
- **Métricas:** segundos por CV contra la meta de 15. Matias: "como está ahora está bien".
- **Avisos por búsqueda:** Matias eligió una mezcla de **campanita con número** arriba y **franja** abajo del título, con Candidatos, Agendadas y Técnicas hechas.
- **Marca por empresa:** colores con control de contraste y logo solo con autorización.
- 38 de 38 pruebas.
- En el prototipo, cada CV guardado en la base se copia también como .txt a la carpeta de Drive "TalentMatch - Base de datos".

---

## 5. Decisiones vigentes (resumen)

| Tema | Decisión | Por qué |
| --- | --- | --- |
| Puntaje | Palabras clave + evidencia, escala 1–10 | Explicable y reproducible; calibrado contra la evaluación manual |
| IA | Solo en el marco comparativo, con citas verificadas y aprobación humana | La ley pide revisión humana y la IA no debe inventar |
| Datos personales | Nunca influyen; modo ciego prendido por defecto | Ley 23.592 (no discriminación) y 25.326; la prueba de sesgo da 0 cambios |
| Prestigio | No suma ni resta | Era la única fuente de sesgo |
| Blandas | Tope 40 % sin prueba en entrevista | Declararlas no las demuestra |
| Cursos | Hasta +5, valen por aporte, no por institución | Pedido de Matias |
| Descarte | La app sugiere, la persona confirma | Art. 20 Ley 25.326 |
| Administrador | Solo mira | Corrección de Matias |
| Base de datos | Carpeta de Drive por ahora; borrado a 12 meses | Pedido de Matias; servidor más adelante |
| Paleta | "Bosque al alba", Fraunces + Nunito Sans | Elegida por Matias, con acta |

## 6. Lo que está oculto o pendiente a propósito

- **Ocultos con banderas en el prototipo:**
  - Evaluación con IA (`SHOW_AIEVAL`).
  - Adaptar el perfil con IA (`SHOW_PERFAI`).
  - Blandas en la entrevista (`SHOW_SOFT`).
  - Preguntas de entrevista (`SHOW_Q`).
- **Para más adelante, según Matias:**
  - Depósito de búsquedas.
  - Criterios de RR. HH. con IA.
  - Backend desplegado y presupuesto.
  - Rediseño más directo de Manuel.
- **Externo:** abogado real, firma de Paula e inscripción en la AAIP. Hasta cerrarlos, **no usar con CV reales**.

La lista completa con casillas está en el doc "TalentMatch: lo que falta hacer".

## 7. Dónde está cada cosa

| Qué | Dónde |
| --- | --- |
| Historial de cambios por fecha | `CHANGELOG.md` |
| Prototipo y sus parches | `prototipo/` |
| App nueva | `app/` (ver `app/README.md`) |
| Backend | `backend/` (ver `backend/README.md`) |
| Pruebas del prototipo (Playwright) | `tests/pw*.js` |
| Pruebas de la app nueva (Vitest) | `app/src/**/__tests__/` |
| Relevamiento con Matias | `docs/relevamiento/` |
| Validaciones (Paula, Laura, Gonzalo, Manuel) | `docs/validaciones/` |
| Arquitectura y roles | `docs/arquitectura/` |
| Auditoría | `docs/auditoria/` |
| Criterios de RR. HH. | `docs/rrhh/criterios.txt` |
