# TalentMatch: revisión legal asistida (protección de datos y laboral, Argentina)

Fecha: 7 de diciembre de 2026 · Revisora: "Laura" (rol simulado de abogada especialista, asistido por IA) · Versión 0.1 · Estado: Borrador para validar

> **Aviso importante.** Esto es una **revisión asistida, no un dictamen**. La armó un asistente de IA a partir de fuentes públicas. No reemplaza a un abogado matriculado y **hay que validarla con uno antes de usar datos de personas reales**. Las citas de normas se tomaron de las fuentes enlazadas; donde no pude confirmar algo, lo digo.

**Material revisado**

- Doc legal "TalentMatch: cumplimiento legal en Argentina" (rev. 9, 6/12/2026). Leído completo.
- Doc "TalentMatch — Diagnóstico inicial del equipo de consultoría" (rev. 12). Leí las secciones "Registro de riesgos legales y regulatorios (Argentina)" y "Contrato de encargado: cláusulas mínimas" (dentro de "Avance de resolución").
- Funciones nuevas que me pasaron: Google Calendar, devolución por mail, pesos de puntaje y desempate por cursos, hasta 50 CV por comparación y base de candidatos a 12 meses.

**Qué encontré, en corto**

1. El registro está bien armado. Cambio la criticidad de 5 filas y corrijo 3 datos: el mecanismo de transferencia (la Res. 188/2026 trae un módulo de encargado a encargado, que es el caso de Anthropic y Google), el marco BCRA vigente (hoy es la Sección 10 del texto ordenado de riesgos de TI, Com. "A" 8401, no la "A" 7724) y lo que dice el doc legal sobre el proyecto 1751-D-2026, que no pude confirmar.
2. Las funciones nuevas agregan dos proveedores de hecho (Google Calendar y el mail del usuario) y un riesgo nuevo de sesgo indirecto por los pesos y el desempate por cursos.
3. El contrato de encargado tiene buena base, pero le faltan el objeto, las categorías de datos, los plazos, la ubicación, la responsabilidad, la jurisdicción y el anexo de seguridad. Si el cliente es un banco, además hay que sumar las cláusulas de la Sección 10 del BCRA.

---

## 1. Estado de las normas clave al 7/12/2026

| Norma o tema | Estado verificado | Impacto en TalentMatch | Fuente |
| --- | --- | --- | --- |
| **Ley 25.326** y Decreto 1558/2001 | **Vigente.** Ninguna de las reformas en trámite está aprobada. | Es el marco obligatorio hoy. | [LexLatin, 15/10/2026](https://www.lexlatin.com/entrevistas/ley-datos-personales-argentina-nuevo-proyecto-ley-estandar-rgpd) |
| **Proyecto 1751-D-2026** (dip. Martín Yeza) | Ingresó a Diputados el 22/4/2026. Está en estado "en deliberación" y no se registra ningún avance posterior. Tiene 72 artículos, reemplazaría a la Ley 25.326 y suma bases legales alternativas al consentimiento (entre ellas el interés legítimo), además de reglas sobre IA. | **Corrección al doc legal:** el doc dice que el proyecto exige revisión humana obligatoria y multas de hasta el 3% de la facturación. **No pude confirmar esos dos puntos** en las fuentes consultadas. Hay que validarlos con el texto oficial o sacarlos. | [Digital Policy Alert](https://digitalpolicyalert.org/change/19257-data-protection-regulation-in-bill-providing-regulatory-framework-for-protection-of-personal-data-and-privacy-no-1751-d-2026) · [IAPP, 2/6/2026](https://iapp.org/news/a/se-impulsa-un-nuevo-proyecto-de-reforma-del-r-gimen-de-protecci-n-de-datos-en-argentina) |
| **Proyecto 3397-D-2026** (dip. Agustín Rossi) | Reingresó el 16/7/2026 y reproduce el proyecto del Ejecutivo de 2023, que redactó la AAIP. Prevé revisión humana de decisiones automatizadas con efectos adversos o discriminatorios, aviso de incidentes a la autoridad en 72 h, delegado de protección de datos y evaluaciones de impacto para tratamientos de alto riesgo. No está aprobado. | Es el proyecto que mejor encaja con el "estándar" que el doc legal le atribuye al 1751-D. Conviene diseñar pensando en él: revisión humana, aviso de incidentes en 72 h y evaluación de impacto. | [Marval, 27/8/2026](https://www.marval.com/publicacion/nuevo-proyecto-de-ley-de-proteccion-de-datos-17691) · [LexLatin](https://www.lexlatin.com/entrevistas/ley-datos-personales-argentina-nuevo-proyecto-ley-estandar-rgpd) |
| **Res. AAIP 198/2023** (cláusulas modelo de la Red Iberoamericana) | **Vigente.** La Res. 188/2026 no la deroga y dice que las dos son compatibles. | Sigue siendo una vía válida para las transferencias internacionales. | [Boletín Oficial, 18/10/2023](https://www.boletinoficial.gob.ar/detalleAviso/primera/296189/20231018) · [AAIP: transferencias internacionales](https://argentina.gob.ar/aaip/datospersonales/transferencias-internacionales) |
| **Res. AAIP 188/2026** (cláusulas modelo del Convenio 108) | Es del 20/11/2026 y se publicó en el BO el 25/11/2026. Aprueba **tres módulos**: responsable a responsable, **responsable a encargado** y **encargado a encargado**. Si se usan tal cual, no hace falta pedirle aprobación a la AAIP. Si se modifican, hay que pedir aprobación dentro de los 30 días de firmadas (Disp. 60/2016). | **Corrección:** para Anthropic y Google, TalentMatch actúa como encargado que contrata subencargados, así que corresponde el **módulo encargado a encargado**. El doc legal no distingue módulos. | [Boletín Oficial, Res. 188/2026](https://www.boletinoficial.gob.ar/pdf/aviso/primera/350736/20261125) · [Abogados.com.ar](https://abogados.com.ar/aprobacion-de-las-clausulas-contractuales-modelo-del-convenio-108-para-transferencias-internacionales-de-datos-personales/40590) |
| **Ley 27.802** (Modernización Laboral) | Se sancionó el 27/2/2026, se publicó el 6/3/2026 y está vigente desde su publicación, salvo algunas partes que entran en vigor en enero de 2027 y 2028. Modifica la LCT (Ley 20.744). **No pude confirmar si toca los arts. 17, 73 u 81.** Las fuentes consultadas no hablan de la etapa de selección ni de algoritmos. Incorpora la "formación profesional en condiciones igualitarias" como derecho y digitaliza documentos laborales. | Lo dejo como pregunta abierta para un laboralista (ver sección 6). La Ley 23.592 y el Convenio OIT 111 cubren la etapa de selección de todos modos. | [Marval: especial Ley 27.802](https://www.marval.com/Publicacion/especial-ley-de-modernizacion-laboral-ley-27802-17500) · [Normas que modifica](https://www.argentina.gob.ar/normativa/nacional/norma-423680/normas-modificadas) |
| **AAIP e IA** | **No encontré ninguna resolución nueva de la AAIP sobre IA ni sobre selección de personal en 2025 o 2026.** Siguen siendo referencia la Res. 161/2023 (programa de transparencia y datos personales en IA), la [Guía para usar la IA de manera responsable](https://www.argentina.gob.ar/noticias/guia-de-la-aaip-para-usar-la-inteligencia-artificial-de-manera-responsable) (no obligatoria) y la Res. 4/2019 (criterios orientadores sobre decisiones automatizadas). Como antecedente comparado, no vinculante en Argentina: la AEPD española publicó recordatorios sobre el uso de IA para analizar CV. | La guía y la Res. 4/2019 son el criterio con el que la AAIP va a mirar la app. Hay que tratarlas como el estándar práctico. | [Res. 161/2023](https://www.argentina.gob.ar/normativa/nacional/norma-389231/texto) · [Diario Judicial](https://www.diariojudicial.com/news-95865-ia-con-proteccion-de-datos) · [AEPD: IA y CV](https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/agencia-recuerda-garantias-para-utilizar-ia-en-analisis-curriculums) |
| **BCRA: tercerización y riesgo tecnológico** | **Corrección:** la norma vigente es el texto ordenado "Requisitos mínimos para la gestión y control de los riesgos de tecnología y seguridad de la información" (al 13/2/2026). Su **Sección 10, "Gestión de la relación con terceras partes", viene de la Com. "A" 8401** (vigente desde el 6/2/2026). La "A" 7724 (2023) fue una etapa anterior de este mismo marco. | Si el cliente es un banco: aviso previo de 60 días a la SEFYC cuando el servicio es crítico, contenido mínimo del contrato (10.3.1), subcontratación con derechos de auditoría para la entidad y la SEFYC (10.3.2), monitoreo y auditoría. | [BCRA: texto ordenado](https://www.bcra.gob.ar/archivos/Pdfs/Texord/t-rmgcti.pdf) · [InvGate sobre la "A" 7724](https://blog.invgate.com/es/comunicacion-a-7724-bcra) · [BCRA "A" 7783](https://www.bcra.gob.ar/archivos/Pdfs/comytexord/A7783.pdf) |

---

## 2. Revisión del registro de riesgos legales (15 filas)

Uso la misma clasificación del registro: **Confirmada** (sale del texto de la norma), **Interpretación** (depende del caso) y **Buena práctica** (recomendable).

| # | Norma | Clasificación actual → propuesta | Criticidad actual → propuesta | Comentario y corrección |
| --- | --- | --- | --- | --- |
| 1 | Ley 25.326, arts. 5 y 6 | Confirmada → **Confirmada** (deber de informar) **+ Interpretación** (base legal) | Alta → Alta | De acuerdo con el deber de informar (art. 6). Que el consentimiento sea la única base posible es discutible: el art. 5, inc. 2, ap. d, exceptúa los datos necesarios para una relación contractual o precontractual, y un candidato que manda su CV puede encuadrar ahí. Recomiendo **mantener el consentimiento** porque intervienen IA y transferencia internacional, y guardar prueba de quién consintió, cuándo y con qué texto (Res. 4/2019). El aviso tiene que nombrar ahora a Google Calendar y la base a 12 meses. |
| 2 | Ley 25.326, art. 4 | Confirmada → Confirmada | Alta → Alta | De acuerdo. Hay dos novedades. (a) **50 CV por comparación** contradicen el objetivo de 3 a 5 y el RF-04. No es ilegal, pero hay que justificar que el volumen es proporcionado. (b) El doc legal fija **6 meses** para el historial y la función nueva **12 meses** para la base: son dos finalidades distintas y conviene que la política lo diga así. |
| 3 | Ley 25.326, art. 7 | Confirmada → Confirmada | Alta → Alta | De acuerdo. Agrego que las **notas de la invitación de Calendar** y el **texto de la devolución** no pueden tener datos sensibles ni inferencias (salud, embarazo, religión). Recomiendo filtrar los datos sensibles **antes** de mandarlos a la IA, no solo pedirle que los ignore (ya figura como pendiente). |
| 4 | Ley 25.326, art. 9 | Confirmada → Confirmada | Crítica → Crítica | De acuerdo. Sumo el art. 10 (confidencialidad) y el Decreto 1558/2001, art. 25, que exige que el contrato con el encargado detalle los niveles de seguridad. Hoy es **bloqueante** porque no hay backend ni login real. |
| 5 | Ley 25.326, art. 12 | Confirmada → Confirmada | Alta → **Crítica** | Lo subo porque **cada evaluación** ya transfiere datos a EE. UU. (Anthropic) y ahora también lo hace Calendar (Google). Corrección: usar las cláusulas modelo de la **Res. 188/2026, módulo encargado a encargado**, o las de la Res. 198/2023, o verificar que los contratos estándar de Anthropic y Google las incluyan. El consentimiento del candidato sirve como respaldo, pero no conviene que sea la única vía. |
| 6 | Ley 25.326, arts. 14 a 16 | Confirmada → Confirmada | Media → **Alta** | Lo subo porque la función de **devolución "no sigue"** va a generar pedidos de acceso y explicación. Los plazos son cortos (10 días corridos para acceso y 5 hábiles para rectificación o supresión) y los cumple el **responsable**, así que TalentMatch tiene que darle herramientas para exportar y borrar. |
| 7 | Ley 25.326, art. 25 | Confirmada → Confirmada | Alta → **Crítica** | Lo subo porque, sin contrato, TalentMatch no puede demostrar que es encargado y podría ser considerado cesionario o responsable. Dos precisiones: el art. 25.2 permite conservar los datos hasta **2 años** después de terminado el servicio solo con autorización expresa del cliente; y la base de candidatos tiene que ser **de cada empresa**. Si TalentMatch cruzara candidatos entre clientes, pasaría a ser responsable. |
| 8 | Ley 25.326, art. 21 | Interpretación → Interpretación | Media → Media | De acuerdo. Hay que aclarar en el registro que cada empresa inscribe su base de candidatos y que TalentMatch inscribe **su propia base de usuarios** (cuentas, logins). El doc legal dice "inscribir la base de TalentMatch" sin distinguir. |
| 9 | Res. AAIP 47/2018 | Buena práctica → Buena práctica | Media → **Alta** | La clasificación es correcta: son medidas "recomendadas". Pero en la práctica la AAIP y los clientes grandes las usan como vara para evaluar el art. 9. Si el cliente es un banco, le van a pedir algo equivalente o más exigente. |
| 10 | Res. AAIP 4/2019 y Convenio 108+ (Ley 27.699) | Interpretación → Interpretación | Alta → Alta | De acuerdo. Dos notas. (a) La Res. 4/2019 tiene criterios **orientadores**. (b) Hay que confirmar si el Protocolo que crea el Convenio 108+ ya está en vigor a nivel internacional (necesita un número mínimo de ratificaciones). Si no lo está, lo que obliga hoy es la ratificación argentina como compromiso, más que el texto del 108+. Agregar que, **con 50 CV**, la revisión humana tiene que ser real: si el usuario solo aprieta "confirmar", en la práctica la decisión es automatizada. |
| 11 | Ley 23.592 y LCT, arts. 17 y 81 | Confirmada / Interpretación → igual | Alta → Alta | De acuerdo. Agrego el **Convenio OIT 111** (ratificado por Ley 17.677), que cubre expresamente el **acceso al empleo**, o sea, la etapa de selección. Sumo el riesgo de **sesgo indirecto** por los pesos y el desempate por cursos (fila nueva N5). Hay que confirmar con un laboralista la redacción de la LCT después de la Ley 27.802. El INADI se disolvió (Decreto 696/2024), pero la ley se sigue reclamando ante la justicia. |
| 12 | Ley 25.506 | Interpretación → Interpretación | Baja → Baja | De acuerdo. Para dar el consentimiento alcanza con una forma electrónica bien registrada, sin firma digital. Lo importante es el **registro de prueba**: texto, versión, fecha y hora, y el identificador del titular. |
| 13 | Ley 24.240 | Interpretación → Interpretación | Baja → Baja | De acuerdo mientras los clientes sean empresas y el uso sea gratuito. Si se vende a personas o microemprendedores que lo usan para sí, aplican el botón de arrepentimiento y el de baja. |
| 14 | Ley 22.362 (marcas) | Confirmada → Confirmada | Media → Media | De acuerdo. Mantener la regla de usar empresas ficticias en las demos. Ojo con las presentaciones comerciales: usar el logo de BBVA o Santander sin autorización también es riesgoso ahí. |
| 15 | Normas BCRA | Interpretación → **Confirmada para el banco + Interpretación** sobre si TalentMatch es un "servicio crítico" | Media → Media (condicional) | Corrección de la norma: Sección 10 del texto ordenado de riesgos de TI (Com. "A" 8401). Un software de selección de personal probablemente **no** sea un servicio crítico, así que el aviso de 60 días a la SEFYC no aplicaría. Aun así, el banco va a exigir por contrato casi todo lo de 10.3.1 y 10.3.2. Lo confirma el área de riesgo del banco. |

**Faltantes en el registro:** no figura la Res. AAIP 14/2018 (leyenda obligatoria en el pie de la app), que sí está en el doc legal. Sugiero agregarla como Confirmada, criticidad Baja.

---

## 3. Filas nuevas para el registro

| # | Funcionalidad o tema | Norma | Qué pide | Clasificación | Criticidad | Qué tendría que hacer la app |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | **Google Calendar**: crear el evento, invitar al candidato por mail y leer si aceptó | Ley 25.326, arts. 6, 12 y 25; Política de datos de usuario de Google API | Google pasa a ser **subencargado** y recibe el mail, el nombre y la fecha (con transferencia a EE. UU.). Hay que informarlo y tener un mecanismo de transferencia. Leer si el candidato aceptó es tratamiento de datos. | Confirmada (informar y transferir) · Interpretación (si alcanza con el contrato del cliente con Google Workspace) | Alta | Nombrar a Google en la política y en el aviso al candidato. Pedir solo el permiso mínimo de Calendar (eventos creados por la app). Según Google, ese permiso suele ser "sensible", lo que implica verificar la app, pero no la auditoría anual que exige Gmail: **a confirmar** con la documentación vigente de Google. No guardar más que el estado de la respuesta. Si la empresa usa su propio Google Workspace, el evento vive en la cuenta de la empresa (que es responsable) y TalentMatch solo actúa a su pedido: dejarlo así en el contrato. |
| N2 | **Dirección y notas** en la invitación presencial | Ley 25.326, arts. 4, 7 y 10 | La dirección suele ser de la oficina (no es dato del candidato), pero **las notas las ve el candidato y quedan en Google**. | Buena práctica (plantilla) · Confirmada (no incluir datos sensibles ni evaluaciones) | Media | Plantilla de notas con solo datos logísticos (sala, documento que tiene que llevar, contacto). **Prohibir** puntajes, comentarios internos o datos de otros candidatos. Revisar que la lista de invitados no deje a la vista mails de otros candidatos (un evento por candidato). |
| N3 | **Devolución al candidato** ("sigue", "no sigue", "seleccionado") que se abre en Gmail o en el programa de mail del usuario | Ley 25.326, arts. 4, 6 y 15; Res. 4/2019; Ley 23.592 | Lo envía el usuario, no TalentMatch: bien hecho, porque reduce el rol de TalentMatch. El texto no puede revelar el ranking ni datos de otros candidatos, ni dar motivos discriminatorios. | Interpretación (contenido) · Buena práctica (avisar que puede pedir explicación) | Media | Texto neutro en el "no sigue", sin puntajes ni comparaciones. Sumar una línea del tipo "Podés pedir información sobre tus datos y una revisión humana escribiendo a [mail del responsable]". No poner datos del candidato en la URL más allá de lo necesario (quedan en el historial del navegador y en logs). Registrar en la app que se generó la devolución, no su contenido completo. |
| N4 | **Base de candidatos a 12 meses** con consentimiento | Ley 25.326, arts. 4, 5, 6 y 25; Decreto 1558/2001 | Es una finalidad distinta de la búsqueda puntual y necesita consentimiento **separado, opcional y revocable**. El borrado tiene que ser real al vencer el plazo. | Confirmada | Alta | Casilla aparte, sin tildar por defecto (ya está en el doc legal). La base es **de cada empresa**, nunca compartida entre clientes. Borrado automático a los 12 meses que incluya las copias de respaldo dentro de su ciclo. Aviso al candidato antes de vencer, si se quiere renovar. Botón para salir de la base en cualquier momento. Ajustar el doc legal: hoy dice 6 meses para el historial y 12 para la base, y tiene que quedar claro que son dos plazos distintos. |
| N5 | **Pesos de puntaje** (técnicos 35, blandas 25, competencias 20, formación 10, experiencia 10) y **desempate por cursos** (hasta +5, solo entre quienes están a 10 puntos o menos del primero) | Ley 23.592; Convenio OIT 111; LCT, arts. 17 y 81; Res. 4/2019; Guía AAIP de IA | Riesgo de **discriminación indirecta**: un criterio neutro en apariencia que perjudica más a un grupo protegido. Ejemplos: los cursos pagos favorecen a quien tiene mejor posición económica (motivo que menciona la Ley 23.592); las pausas por maternidad o cuidados reducen cursos y experiencia; las habilidades blandas valuadas por IA pueden premiar estilos de redacción asociados al género o al origen. | Interpretación | **Alta** | (1) Que Paula valide y deje escrito por qué cada peso sirve **para ese puesto**, y versionar los pesos (el diagnóstico todavía dice 35/20/15/20/10: hay que unificar). (2) Que el desempate cuente solo cursos **relevantes para el puesto** y valore igual los gratuitos y los pagos. (3) Prueba de sesgo antes de lanzar: CV equivalentes con distinto nombre, género o pausas laborales, comparando resultados. Como referencia práctica, no legal en Argentina, puede servir la "regla de los cuatro quintos". (4) Mostrar en el informe cuánto sumaron los cursos en cada desempate. (5) Que la experiencia mida pertinencia, no años totales, para no castigar por edad. |
| N6 | **Hasta 50 CV por comparación** | Ley 25.326, art. 4; Res. 4/2019; Convenio 108+ | Con volúmenes grandes, la revisión humana tiende a volverse formal ("sesgo de automatización"), y crecen las transferencias y la superficie de riesgo. | Interpretación | Media | Mantener "no descarta a nadie". Exigir que el revisor vea al menos el detalle de los primeros puestos y de cualquier candidato que pida revisión. Registrar quién revisó y cuánto tiempo. Justificar el máximo de 50 frente al objetivo original de 3 a 5. |
| N7 | **Convenio OIT 111** (Ley 17.677) | Discriminación en el empleo y la ocupación, **incluido el acceso** | Cubre explícitamente la etapa de selección, que la LCT no cubre con claridad. | Confirmada | Alta (junto con la fila 11) | Igual que N5. Citarlo en los Términos y en la evaluación de impacto. |

---

## 4. Contrato de encargado: revisión cláusula por cláusula

Partes: **la empresa cliente (responsable)** y **TalentMatch (encargado)**. Las redacciones son propuestas para discutir con el abogado matriculado.

### 4.1 Las 8 cláusulas del borrador

**Cláusula 1. Uso según instrucciones.** Clasificación correcta (Confirmada, art. 25.1).
Falta: (a) que las instrucciones queden **por escrito** (el contrato y la configuración de la app cuentan como instrucción); (b) el deber de avisar si una instrucción parece ilícita, por ejemplo filtrar por edad; (c) la prohibición de usar los datos para **entrenar modelos**.
> *Propuesta:* "El Encargado tratará los Datos Personales únicamente para prestar el Servicio, según las instrucciones documentadas del Responsable, incluidas las que surjan de este contrato y de la configuración del Servicio. No los usará para fines propios, no los cederá y no los usará ni permitirá que se usen para entrenar modelos de inteligencia artificial. Si considera que una instrucción infringe la normativa de protección de datos o antidiscriminación, avisará al Responsable y podrá suspender su ejecución hasta que se aclare."

**Cláusula 2. Destrucción o devolución al terminar.** Correcta (Confirmada, art. 25.2).
Falta: plazo, formato de devolución, alcance a las copias de respaldo, certificado de borrado y la excepción de hasta 2 años del art. 25.2.
> *Propuesta:* "Al terminar el contrato, y a elección del Responsable, el Encargado devolverá los Datos Personales en un formato estructurado y de uso común dentro de los 30 días, y luego los destruirá, incluidas las copias en los proveedores. Los datos que estén en copias de respaldo se borrarán al cumplirse su ciclo de retención, que no superará los [30] días. El Encargado entregará una constancia escrita de la destrucción. Solo podrá conservar los datos, por hasta 2 años y con las medidas de seguridad correspondientes, si el Responsable lo autoriza expresamente por escrito (art. 25.2, Ley 25.326)."

**Cláusula 3. Seguridad y confidencialidad.** Correcta (Confirmada: arts. 9 y 10, y Decreto 1558/2001, art. 25, que exige que el contrato detalle los niveles de seguridad).
Falta: remitir a un **anexo de medidas** y exigir compromisos de confidencialidad firmados por el personal.
> *Propuesta:* "El Encargado aplicará las medidas técnicas y organizativas del Anexo II, que se basan en la Res. AAIP 47/2018 como mínimo. Solo accederá a los datos el personal que lo necesite para prestar el Servicio, con un compromiso de confidencialidad escrito que seguirá vigente después de terminada su relación con el Encargado."

**Cláusula 4. Transferencias internacionales.** Correcta (Confirmada, art. 12).
Falta: nombrar el mecanismo concreto.
> *Propuesta:* "El Responsable autoriza las transferencias a los países indicados en el Anexo III. Para cada transferencia a un país sin nivel adecuado, el Encargado firmará con el destinatario las cláusulas contractuales modelo aprobadas por la Res. AAIP 188/2026 (módulo encargado a encargado) o por la Res. AAIP 198/2023, o se asegurará de que el contrato del proveedor las incluya sin modificaciones. A pedido del Responsable, le entregará copia."

**Cláusula 5. Subencargados con autorización previa.** Clasificación correcta (Interpretación: la ley no regula a los subencargados de forma expresa, pero el art. 25.1 prohíbe ceder datos). Coincido.
Falta: lista inicial, aviso de cambios, derecho a oponerse y responsabilidad del encargado por sus subencargados.
> *Propuesta:* "El Responsable autoriza a los subencargados del Anexo III (alojamiento: [proveedor]; IA: Anthropic; calendario y, si se activa, correo: Google). El Encargado avisará con al menos 30 días cualquier alta o cambio, y el Responsable podrá oponerse por motivos razonables. Si lo hace, podrá terminar el contrato sin penalidad. El Encargado impondrá a cada subencargado obligaciones equivalentes a las de este contrato y responderá ante el Responsable por su incumplimiento."

**Cláusula 6. Aviso de incidentes en 48 h.** Clasificación correcta (Buena práctica: la ley vigente no fija plazo). 48 h es razonable: le deja margen al responsable si se aprueba el proyecto que pide avisar a la autoridad en 72 h. Un banco puede exigir menos tiempo.
Falta: contenido mínimo del aviso y deber de cooperar.
> *Propuesta:* "El Encargado notificará al Responsable cualquier incidente de seguridad que afecte Datos Personales sin demora indebida y, a más tardar, dentro de las 48 horas de detectarlo. Informará lo que se sepa sobre su naturaleza, las categorías y la cantidad aproximada de titulares y registros, las consecuencias probables, las medidas adoptadas y un contacto. Completará la información a medida que la obtenga y colaborará en los avisos que el Responsable decida dar a titulares o autoridades. Llevará un registro de incidentes."

**Cláusula 7. Ayuda con los derechos ARCO.** Clasificación: propongo pasarla de Buena práctica a **Interpretación cercana a obligación**. Sin la ayuda del encargado, el responsable no puede cumplir los plazos de los arts. 14 a 16.
> *Propuesta:* "El Encargado pondrá a disposición del Responsable herramientas para consultar, exportar, rectificar y suprimir los datos de un titular. Si un titular le escribe directamente, le pasará el pedido al Responsable dentro de los 2 días hábiles y no lo contestará por su cuenta, salvo instrucción. También ayudará a dar la explicación de la lógica de la recomendación y a coordinar la revisión humana (Res. AAIP 4/2019)."

**Cláusula 8. Derecho de auditoría.** Buena práctica para un cliente común. **Para un banco es Confirmada**: Sección 10.3.1 del BCRA, con acceso irrestricto para la entidad y la SEFYC.
> *Propuesta:* "El Responsable podrá verificar el cumplimiento de este contrato una vez al año, o después de un incidente, mediante cuestionarios, informes de auditoría independiente vigentes o una auditoría en sitio avisada con 15 días, a cargo del Responsable y sin acceso a datos de otros clientes."

### 4.2 Cláusulas que faltan

| Cláusula | ¿Solo para bancos? | Propuesta resumida |
| --- | --- | --- |
| **Objeto, naturaleza, finalidad y duración** | No | "Objeto: análisis comparativo de postulaciones, generación de recomendaciones con apoyo de IA, agenda de entrevistas y armado de borradores de devolución. Duración: la del contrato de servicio." |
| **Categorías de datos y de titulares** (Anexo I) | No | Titulares: candidatos y usuarios del cliente. Datos: identificación y contacto, contenido del CV, pruebas técnicas, puntajes y notas, estado de la entrevista y de la invitación. Datos **excluidos**: sensibles (art. 7) y DNI, foto, edad, estado civil y nacionalidad para evaluar. |
| **Plazos de conservación** | No | Datos de la búsqueda: [6] meses desde el cierre. Base de candidatos: 12 meses desde el consentimiento, renovable. Capturas de video: se borran al terminar el análisis. Respaldos: [30] días. Registros de auditoría: [x] meses, a definir con el abogado. |
| **Ubicación de los datos** (Anexo III) | No (en bancos es más exigente) | País y región de cada proveedor. Aviso previo de cualquier cambio. Para bancos, un cambio de ubicación cuenta como una nueva tercerización (Sección 10.2). |
| **Decisiones automatizadas y no descarte** | No | "El Servicio emite recomendaciones y no descarta candidatos. La decisión es del Responsable, que se compromete a una revisión humana efectiva." |
| **Asistencia en la evaluación de impacto y en la prueba de sesgo** | No | El encargado entrega documentación del modelo, los pesos y sus versiones, y los resultados de sus pruebas de sesgo. |
| **Responsabilidad e indemnidad** | No | Cada parte responde por sus propios incumplimientos. El encargado responde si trata datos fuera de las instrucciones. El responsable responde por la licitud de lo que carga y de las instrucciones que da (consentimientos, pesos, uso discriminatorio). Topes a discutir, sin topes para el dolo ni para los incumplimientos de protección de datos, según lo que admita el abogado. |
| **Ley aplicable y jurisdicción** | No | Ley argentina. Tribunales a definir (por ejemplo, CABA). Para bancos, ver la cláusula de resolución de disputas de 10.3.1. |
| **Anexo II: medidas de seguridad** | No | Cifrado en tránsito y en reposo, control de acceso por rol (matriz del diagnóstico), segundo factor de autenticación, registro de auditoría inalterable, respaldos y pruebas de restauración, gestión de vulnerabilidades, separación entre empresas, borrado verificable y plan de respuesta a incidentes. Referencia: Res. AAIP 47/2018. |
| **Acceso irrestricto de la entidad y de la SEFYC/BCRA** a información, instalaciones y documentación | **Sí** | Sección 10.3.1 del BCRA. |
| **Niveles de servicio, métricas y continuidad** (plan de continuidad y soluciones alternativas) | **Sí** (recomendable para todos) | Sección 10.3.1 del BCRA. |
| **Plan de salida o finalización**, planeada o forzada, con entrega de datos y documentación | **Sí** | Sección 10.2 del BCRA. |
| **Subcontratistas que asumen el cumplimiento normativo y otorgan auditoría** a la entidad y a la SEFYC | **Sí** | Sección 10.3.2 del BCRA. Ojo: es difícil conseguirlo de Anthropic o Google. Hay que verificarlo antes de ofrecerle el servicio a un banco. |
| **Aviso de cambios societarios o gerenciales** y responsable designado por el proveedor | **Sí** | Sección 10.3.1 del BCRA. |
| **Coordinación ante ciberincidentes** y gestión de reclamos de clientes | **Sí** | Secciones 10.3.1 y 8 del BCRA. |
| **Información para la notificación del banco a la SEFYC** (naturaleza del servicio, ubicaciones, subcontrataciones) | **Sí**, solo si el banco lo considera un servicio crítico | Sección 10.1 del BCRA (60 días de anticipación). |

---

## 5. Bloqueantes y temas que pueden esperar

### Bloqueantes antes de usar datos reales

1. **Validación de esta revisión y de los borradores** (política, Términos, consentimientos y contrato) por un abogado matriculado en datos personales y laboral.
2. **Contrato de encargado firmado** con cada empresa cliente, con sus anexos de datos, seguridad y subencargados (art. 25).
3. **Mecanismo de transferencia internacional** cerrado con Anthropic, Google y el proveedor de alojamiento: cláusulas modelo de la Res. 188/2026 (módulo encargado a encargado) o de la Res. 198/2023, o la verificación de que sus contratos las incluyen (art. 12).
4. **Seguridad mínima en producción:** backend, login real con roles, cifrado, separación entre empresas, registro de auditoría y respaldos (art. 9; puntos G-T02, G-T04 y G-T05 del diagnóstico).
5. **Textos finales de información y consentimiento** que mencionen IA, transferencias, Google Calendar, la devolución y la base a 12 meses como consentimiento aparte, con **registro de prueba** del consentimiento.
6. **Validación de los pesos por Paula, justificada por puesto y versionada, y una prueba de sesgo**, incluido el desempate por cursos, como parte de una evaluación de impacto mínima.
7. **Borrado automático funcionando** (6 meses para las búsquedas y 12 para la base) y **circuito de derechos** (acceso, rectificación, supresión, explicación y revisión humana) probado dentro de los plazos legales.
8. **Plantilla de Calendar sin datos internos**, si Calendar entra en la versión 1.
9. **Inscripción ante la AAIP** de la base de usuarios de TalentMatch, y aviso a los clientes de que inscriban la suya (art. 21).

### Puede esperar

- Cláusulas y controles del BCRA: solo cuando haya un banco interesado, pero **antes** de ofrecerle el servicio.
- Verificación de Google para leer Gmail (si esa función se deja para la versión 2) y la de Calendar antes de abrir el acceso a muchos usuarios.
- Botones de arrepentimiento y de baja (Ley 24.240), si algún día se cobra a consumidores.
- Firma digital (Ley 25.506): no hace falta para los consentimientos.
- Seguimiento de los proyectos 1751-D-2026 y 3397-D-2026 y de la entrada en vigor del Protocolo del Convenio 108+.
- Delegado de protección de datos: solo si se aprueba la reforma o lo pide un cliente.
- La lista completa de la Res. 47/2018 más allá del mínimo del punto 4 de bloqueantes.

---

## 6. Preguntas abiertas para el abogado matriculado

1. **Base legal:** ¿alcanza la excepción precontractual (art. 5, inc. 2, ap. d) para el CV que manda el propio candidato, o conviene exigir siempre consentimiento expreso, dado que hay IA y transferencia a EE. UU.?
2. **Roles:** ¿TalentMatch es solo encargado en todas las funciones? Hay que mirar en particular la base de candidatos, las mejoras del servicio y las métricas agregadas. ¿Qué tendría que evitar para no pasar a ser responsable?
3. **Transferencias:** ¿alcanzan los acuerdos estándar de procesamiento de datos de Anthropic y Google, o hay que firmar el módulo encargado a encargado de la Res. 188/2026 sin cambios? Si se modifica, ¿se aplica el plazo de 30 días de la Disp. 60/2016?
4. **Proyecto 1751-D-2026:** ¿el texto oficial incluye revisión humana obligatoria y multas de hasta el 3% de la facturación, como dice el doc legal? Si no las incluye, ¿lo corregimos y citamos el 3397-D-2026?
5. **Ley 27.802:** ¿modificó los arts. 17, 73, 81 u otros artículos de la LCT que afecten la etapa de selección o los datos del trabajador?
6. **Sesgo indirecto:** ¿qué prueba documental haría falta para defender los pesos y el desempate por cursos ante un reclamo por la Ley 23.592 o el Convenio OIT 111? ¿Se invierte la carga de la prueba, como dice la jurisprudencia en casos de discriminación?
7. **Res. 4/2019 y Convenio 108+:** ¿qué exigencias concretas de explicación y revisión humana aplican hoy a un responsable privado? ¿El Protocolo del 108+ ya está en vigor?
8. **Inscripción (art. 21):** ¿qué bases tiene que inscribir TalentMatch y cuáles cada cliente? ¿Cómo está hoy el trámite en TAD?
9. **Plazos de conservación:** ¿son razonables 6 meses para las búsquedas y 12 para la base? ¿Hay algún plazo de prescripción laboral o por discriminación que justifique guardar más tiempo una constancia mínima (no el CV) de cómo se decidió?
10. **Devolución "no sigue":** ¿conviene dar un motivo general o ninguno? ¿Qué riesgo tiene cada opción frente a un pedido de acceso (art. 15) o a un reclamo por discriminación?
11. **Bancos:** ¿un software de selección de personal puede considerarse servicio crítico según la Sección 10.1 del BCRA? ¿Qué pasa si los subencargados (Anthropic, Google) no aceptan dar derechos de auditoría a la SEFYC?
12. **Responsabilidad:** ¿qué topes e indemnidades son razonables y válidos en un contrato B2B de este tipo?

---

## Fuentes consultadas (7/12/2026)

- [Digital Policy Alert: proyecto 1751-D-2026](https://digitalpolicyalert.org/change/19257-data-protection-regulation-in-bill-providing-regulatory-framework-for-protection-of-personal-data-and-privacy-no-1751-d-2026)
- [IAPP: nuevo proyecto de reforma (1751-D-2026)](https://iapp.org/news/a/se-impulsa-un-nuevo-proyecto-de-reforma-del-r-gimen-de-protecci-n-de-datos-en-argentina)
- [Marval: nuevo proyecto de ley de protección de datos (Rossi)](https://www.marval.com/publicacion/nuevo-proyecto-de-ley-de-proteccion-de-datos-17691)
- [LexLatin: qué propone el nuevo proyecto (3397-D-2026)](https://www.lexlatin.com/entrevistas/ley-datos-personales-argentina-nuevo-proyecto-ley-estandar-rgpd)
- [Boletín Oficial: Res. AAIP 188/2026](https://www.boletinoficial.gob.ar/pdf/aviso/primera/350736/20261125)
- [Abogados.com.ar: aprobación de las cláusulas modelo del Convenio 108](https://abogados.com.ar/aprobacion-de-las-clausulas-contractuales-modelo-del-convenio-108-para-transferencias-internacionales-de-datos-personales/40590)
- [Boletín Oficial: Res. AAIP 198/2023](https://www.boletinoficial.gob.ar/detalleAviso/primera/296189/20231018)
- [AAIP: transferencias internacionales](https://argentina.gob.ar/aaip/datospersonales/transferencias-internacionales)
- [Marval: especial Ley 27.802](https://www.marval.com/Publicacion/especial-ley-de-modernizacion-laboral-ley-27802-17500)
- [Argentina.gob.ar: normas modificadas por la Ley 27.802](https://www.argentina.gob.ar/normativa/nacional/norma-423680/normas-modificadas)
- [Res. AAIP 161/2023 (programa de IA)](https://www.argentina.gob.ar/normativa/nacional/norma-389231/texto)
- [AAIP: Guía para usar la IA de manera responsable](https://www.argentina.gob.ar/noticias/guia-de-la-aaip-para-usar-la-inteligencia-artificial-de-manera-responsable)
- [Diario Judicial: IA con protección de datos](https://www.diariojudicial.com/news-95865-ia-con-proteccion-de-datos)
- [AEPD: garantías para usar IA en el análisis de CV (referencia comparada)](https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/agencia-recuerda-garantias-para-utilizar-ia-en-analisis-curriculums)
- [BCRA: texto ordenado de riesgos de tecnología y seguridad de la información (Sección 10, Com. "A" 8401)](https://www.bcra.gob.ar/archivos/Pdfs/Texord/t-rmgcti.pdf)
- [InvGate: Com. "A" 7724](https://blog.invgate.com/es/comunicacion-a-7724-bcra)
- [BCRA: Com. "A" 7783](https://www.bcra.gob.ar/archivos/Pdfs/comytexord/A7783.pdf)

El texto de las Leyes 25.326, 23.592, 20.744, 17.677 y del Decreto 1558/2001 se cita por su contenido conocido. Antes de usarlo, hay que confirmar la versión vigente en [Infoleg](https://www.infoleg.gob.ar/).
