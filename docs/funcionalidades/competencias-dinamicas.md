# Motor de competencias dinámicas

Pedido de Matias, 2026-12-08. Las competencias no salen de una lista fija: salen del aviso de cada búsqueda y de su rubro, y se cruzan con lo que de verdad dice el CV.

## Qué había antes

- Un léxico fijo pensado para sistemas (JavaScript, React, Git, etc.) se aplicaba a todas las búsquedas.
- Si el CV mencionaba una tecnología que la búsqueda no pedía, sumaba igual como "extra". Por ejemplo, a un médico le podía sumar "Python".
- Un aviso en PDF solo se pegaba como texto: no se analizaba.

## Qué hace ahora

1. **Aviso en PDF, texto o link.**
   - Con Claude, extrae puesto, rubro, especialidad, nivel, responsabilidades, requisitos excluyentes y deseables, competencias técnicas, conocimientos, herramientas, blandas, aptitudes, formación y experiencia. Tiene una regla explícita: nada de competencias genéricas ni de otros rubros.
   - Sin Claude, la app lee el aviso por secciones ("Requisitos", "Excluyentes", "Deseables", "Conocimientos", "Responsabilidades"). Saltea "Ofrecemos", "Beneficios" y "Sobre nosotros". Cada ítem que no está en el léxico se convierte en una competencia propia con sus palabras clave.
2. **Rubro.**
   - La app detecta el rubro (15 plantillas) por el puesto, la especialidad o el texto del aviso.
   - Las herramientas y conocimientos de cada rubro salen de los documentos de Matias: el *Compendio de herramientas por área* y la *Radiografía del mercado laboral 2021-2027*. Cubren salud, administración, RR. HH., atención al cliente, ventas, marketing, logística, gastronomía, limpieza, docencia, química, estética, gerencia y sistemas.
   - Los sinónimos amplios (con comodín) solo valen dentro del rubro de la búsqueda.
3. **Sin arrastre.**
   - Solo cuenta lo que pide la búsqueda.
   - Como "extra" solo suman las herramientas del mismo rubro.
   - Las blandas y aptitudes extra solo cuentan si el aviso no pide ninguna.
4. **Estado de cada competencia frente al CV:**

   | Estado | Cuándo | Valor |
   | --- | --- | --- |
   | Acreditada | Aparece en experiencia, proyectos o logros | 100 % |
   | Declarada | Solo está mencionada | 85 % |
   | Parcial | Coincide en parte | 50 % |
   | A validar | Blandas: se confirman en la entrevista | — |
   | Falta | No aparece en el CV | 0 % |
   | Transferible | Lo marca la IA, siempre con una cita del CV | — |

   Lo excluyente pesa el doble que lo deseable.
5. **Perfil para esta búsqueda.** Es un panel nuevo en el informe y no modifica el CV original. Tiene estas secciones:
   - competencias técnicas y conocimientos;
   - herramientas y sistemas;
   - blandas;
   - aptitudes;
   - formación;
   - experiencia relevante, con líneas del CV ordenadas por relación con el aviso;
   - transferibles;
   - a validar;
   - lo que falta, con lo excluyente primero.

   Con "Adaptar el perfil con IA", Claude escribe un resumen y marca las transferibles. Cada dato tiene que traer una cita del CV, y la app descarta lo que no encuentra en el texto real. El resultado se guarda por búsqueda (`perfiles[clave]`), separado de las demás.

## Prueba de aceptación

Usé el mismo CV (una administrativa con algo de programación) frente a tres avisos: tests/avisos/medico.txt, fullstack.txt y admin.txt.

| Aviso | Rubro | Competencias que muestra | Puntaje |
| --- | --- | --- | --- |
| Médico/a clínico/a | Salud | Historia clínica, diagnóstico diferencial, triage, protocolos, título y matrícula. Ninguna de sistemas ni de administración | 34 |
| Full stack | Sistemas | JavaScript, TypeScript, React, Node.js, SQL, Git, APIs, Docker, etc. | 45 |
| Administrativo/a | Administración | Excel, facturación, conciliaciones, cuentas corrientes, Tango/SAP, gestión documental | 83 |

En la prueba con la IA simulada (tests/pw18.js), un conocimiento inventado ("Kubernetes") se descartó por no tener respaldo en el CV.
