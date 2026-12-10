# NUVORA: cambios del prototipo del 9 de diciembre de 2026

Este documento explica en palabras simples todo lo que se cambió en el prototipo el 9/12, por qué se cambió y dónde está cada cosa en el repo. Todo lo decidió Matias. Claude (asistente de IA) hizo los cambios y las pruebas.

- Rama: `claude/project-thread-1i4s1d` (PR 8 hacia `main`).
- Archivo principal: `prototipo/talentmatch.html`. `prototipo/template.html` es el mismo archivo, pero sin los datos de ejemplo.
- Cada cambio quedó en un parche que se puede volver a aplicar: `prototipo/patch-2026-12-09a.py` hasta `patch-2026-12-09p.py`.
- Vista previa para probar: https://claude.ai/artifact/88HmGVDwbBJYU1geNjXPxn. Usuarios de prueba: RR. HH., líder técnico y administrador; entra cualquier contraseña.

## Reglas que no cambiaron

- Siempre decide una persona. La app ordena y sugiere, pero nunca borra ni descarta a nadie por su cuenta.
- La devolución al candidato la arma la app como borrador. RR. HH. la revisa y la manda; nunca sale sola.
- Solo el líder técnico evalúa la prueba técnica.
- Los botones de IA siguen pendientes de la decisión D12. Lo legal, el backend y el negocio están en pausa por decisión de Matias.

## 1. Limpieza general: 26 puntos aprobados (parche a)

Matias pidió revisar qué sobraba, qué se podía unificar y qué se podía mejorar. Aprobó los 26 puntos. Los más importantes:

- **Una sola escala, de 1 a 10, en todos lados**: nota total, tabla, informe, evaluación del líder y kit de habilidades blandas. Antes había partes con 1 a 100 y partes con 1 a 5.
- **Aviso de empleo**: en "Búsqueda" solo se pega el texto del aviso y el sistema saca los requisitos solo. Se sacaron las opciones de link y de PDF.
- **Mail**: queda un solo botón, "Mi mail", en el menú de la izquierda. Antes había cuatro botones de mail (enviar, redactar, revisar, etc.).
- **Historial**: se guarda solo mientras trabajás. Se sacó el botón "Guardar".
- **Estados de cada candidato**: Nuevo, Entrevista agendada, Entrevista hecha, Sigue y No sigue.
- **Devolución**: dos botones, Copiar y Enviar. Enviar abre el mail de la persona.
- Se sacaron las métricas internas y el gráfico de barras de Comparar. También se ordenaron las pestañas del informe según el ranking.
- "Metodologías ágiles" y "Proyectos propios" pasaron de Formación a Competencias. Algunas notas cambian unas décimas; Paula tiene que saberlo.
- Correcciones de textos, títulos, mails de ejemplo y nombres de las áreas.

## 2. Pedidos posteriores de Matias (parches b a h)

- **Tablero para decidir**: se sacó la columna "Líder" (Pedir/Avisar). Quedan solo Estado y Entrevista. (b)
- **Panel de búsqueda**: se sacaron los "Criterios de RR. HH.". Quedan el texto del aviso y el peso de cada área. (b)
- **Mi mail**: conectás Gmail u Outlook y elegís qué CV de tu mail sumar a la búsqueda. No hay etiquetas ni casillas por búsqueda. (c)
- **Modo ciego**: tiene un botón visible para prenderlo y apagarlo. Cuando está prendido, cambia los nombres por "Candidato A", "Candidato B", etc. (c)
- **Menú de pasos**: muestra solo los nombres (Búsqueda, Cargar CV, Comparar, Entrevistas, Cerrar búsqueda), sin números ni tildes. (d, e)
- **Etiquetas de estado**: se sacaron "a validar", "deseable", "declarada" y "acreditada". (f)
- **Visto bueno del líder**: se sacó el botón "Avisarle al líder". El líder evalúa directamente dentro de la app. (g)
- **Marco comparativo**: se sacó entero. (h)

## 3. Base de datos y "Los que más encajan" (parches i a o)

### Base de datos con un clic (i)
Antes había que volver a subir el PDF para guardar a alguien en la base de datos. Ahora se guarda con un clic el CV que ya está cargado, desde el informe ("Guardar en la base de datos") o todos juntos al cerrar la búsqueda. Se sacó la zona para soltar PDF en la base.

### Recuadro "Los 5 que más encajan" (i, k)
Está arriba de todo en Comparar. Junta los CV de la búsqueda y los de la base de datos, y muestra hasta 5. Solo entran los que tienen **7 o más**. Cada uno tiene su nota y una línea con el porqué, por ejemplo: "Tiene JavaScript, TypeScript, React · cumple los requisitos técnicos". Los que vienen de la base tienen el botón "Sumar a esta búsqueda". Si el mismo CV está en la búsqueda y en la base, aparece una sola vez. Lo ve solo RR. HH.

Prueba hecha: un CV de recepcionista sacó 1,7 y uno de químico sacó 2,6 para Desarrollador/a Full Stack Junior. Ninguno de los dos aparece en el recuadro.

### Los que no encajan: decide una persona (l, o)
Si un CV tiene menos de 7, no se sugiere. Aparece con el aviso "No encaja con esta búsqueda" y dos botones:
- **Guardar para futuras búsquedas**: el CV pasa a la base de datos y sale de esta búsqueda.
- **Borrar**: pide tocar de nuevo para confirmar y después se descarta.

Este aviso aparece en la pantalla, no en Chispa. La app no borra nada sola.

### Lista compacta (o)
Para que 20 o 50 CV no llenen la pantalla, cada CV ocupa ahora una línea con su posición, nota, nombre, el porqué y los botones. Arriba está "Encajan con esta búsqueda", con los que tienen 7 o más. Abajo está el grupo **"No encajan con esta búsqueda (N)"**, que arranca cerrado y se abre con "Ver". El modo ciego también funciona en ese grupo. Matias aprobó primero una maqueta.

### Otros ajustes
- **Menú de pasos** (j): al tocar un paso, la página baja a esa parte y el color pasa a ese paso. Si bajás con la rueda del mouse, el color va acompañando. Matias lo había reportado con un video.
- **Pilita azul** (m, n): se sacó el ícono de base de datos que tenía cada tarjeta.
- **"Mejor encaje"** (n): esa etiqueta y el título de Comparar aparecen solo si alguien llega a 7. Si nadie llega, dice "Todavía nadie llega a 7 con esta búsqueda".
- **Ver CV y Descargar CV** (p): en el informe de cada candidato hay dos botones nuevos. "Ver CV" abre el CV en la pantalla y "Descargar CV" lo baja como archivo, para pasárselo a un compañero. Si el CV se cargó como archivo, es el original. Si vino de los ejemplos o del texto pegado, se arma con el texto que leyó NUVORA. Con el modo ciego prendido, sale sin el nombre ni los datos de contacto (mail, teléfono, links). El líder técnico no ve estos botones. Los botones no dicen "PDF", a pedido de Matias.
- **Sin "Descargar informe"** (q): se sacó el botón "Descargar informe" del informe de cada candidato, a pedido de Matias. Quedan solo "Ver CV" y "Descargar CV".
- **Logo nuevo** (r): Matias eligió el logo de la opción T, con un arco y una flecha que sube, y el nombre en Sora. Va en claro (verde y dorado) y en oscuro (dorado y celeste), según el modo. En la pantalla de ingreso se usa el símbolo completo. En la barra, el menú y la pestaña del navegador va una versión simple, solo el arco y la flecha, porque las rayitas finas se pierden en tamaño chico. Archivos y colores: docs/marca/logo-2026-12-09/.
- **Base de datos vacía y sin "Guardar en la base de datos" en el informe** (s): la base para futuras búsquedas arranca vacía. Los 5 CV que habían quedado guardados de las pruebas se borran solos una única vez. Del informe del candidato se sacó el botón "Guardar en la base de datos"; "Agendar entrevista" y "Escribir devolución" quedan. Ahora un CV entra a la base solo si la persona lo decide, con "Guardar para futuras búsquedas" en los que no encajan o al cerrar la búsqueda.
- **Guardar en la base, siempre a mano y de a uno** (t, Matias lo aprobó en la tarjeta): se sacó el botón "Guardar los N CV de esta búsqueda". Al cerrar la búsqueda, cada CV aparece sin marcar, con "Guardar" o "Descartar", y no se puede cerrar hasta decidir todos. Los que se marcan "Descartar" se descartan. Ya no queda ningún camino que guarde CV solo o de a muchos. La base muestra la nota de 1 a 10, como el resto de la app.
- **Ver CV en los que no encajan** (10/12, parche a): cada CV del grupo "No encajan con esta búsqueda" tiene un botón "Ver CV" al lado de "Guardar para futuras búsquedas" y "Borrar", para mirarlo en PDF antes de decidir.
- Sumar un CV desde la base ya no borra los CV de ejemplo.

## 4. Documentos para usar y probar

- Manual de uso paso a paso: https://claude.ai/artifact/46HCQAtDAcdEDroBpJf9PW
- Guía de prueba de usabilidad, para la persona externa que da el visto bueno: https://claude.ai/artifact/6rpXPC6Wjnk1va92rBqsVo
- Los dos están también en PDF, en la carpeta de Drive del proyecto.

## 5. Qué falta

- Pasar estos cambios al prototipo principal (artifact X1B21d2i7CK9ShjWKLopg8) cuando Matias dé el OK.
- Que Paula valide los criterios de evaluación y el mínimo de 7.
- El despliegue "talent-match-app" en Vercel falla también en `main`, así que no lo causan estos cambios. El despliegue "nuvora" funciona.
- Mi mail y algunas funciones con IA solo andan dentro de Claude. En la versión web van a andar cuando se conecte el backend.
