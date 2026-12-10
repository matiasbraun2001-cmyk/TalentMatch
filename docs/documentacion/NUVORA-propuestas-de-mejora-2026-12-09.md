# NUVORA: propuestas de mejora del prototipo

**9-12-2026 · Análisis completo del prototipo (vista previa con todos los cambios del 9/12)**

## Cómo se hizo este análisis

Entré al prototipo con los tres usuarios de prueba (Recursos Humanos, líder técnico y administrador), en computadora y en celular, y recorrí cada paso: Búsqueda, Cargar CV, Comparar, Entrevistas, Cerrar búsqueda, el informe de cada candidato, el Historial, Mi mail, la base de datos y la pantalla Empresa. Anoté todo lo que se repite, lo que confunde y lo que falta.

Todo lo que propongo es **frontend**: lo que se ve y se usa en pantalla. Nada necesita el servidor, ni tocar lo legal o el negocio, que siguen en pausa. Tampoco vuelvo a proponer las ideas que ya dijiste que no.

Las propuestas están en cuatro grupos:

1. **Botón de Configuración** (el engranaje), con el tamaño de letra.
2. **Filtros** en las búsquedas.
3. **Cosas para unificar** (lo mismo aparece dos o tres veces, o con nombres distintos).
4. **Cosas para mejorar.**

Al final hay una tabla para que marques **Sí**, **No** o **Charlar** en cada una. No cambio nada hasta que me digas.

---

## 1. Botón de Configuración (engranaje)

### Qué pasa hoy
- No hay un lugar de Configuración. El modo claro u oscuro es un botón suelto (sol y luna) abajo del menú.
- No se puede cambiar el tamaño de la letra. Para alguien que lee mucho rato o que ve poco, la letra puede quedar chica, sobre todo en el celular.

### Propuesta
Un solo botón **"⚙ Configuración"** abajo del menú de la izquierda, junto a Historial y Mi mail. En el celular va dentro de "Menú". Al tocarlo se abre una ventana con secciones. La primera es **Preferencias**:

- **Modo:** Claro u Oscuro (sin "automático", como decidiste). Reemplaza al botón del sol y la luna.
- **Tamaño de letra:** cuatro opciones, como pediste: **Pequeña, Normal, Mediana y Grande**.
    - Pequeña: un 10 % más chica que hoy.
    - Normal: como está hoy. Es la que viene elegida.
    - Mediana: un 12 % más grande.
    - Grande: un 25 % más grande.
- Un renglón de muestra que cambia al instante, para ver cómo queda antes de cerrar.
- El cambio se aplica a toda la app (menú, listas, tablero, informe, ventanas y Chispa) y queda guardado para la próxima vez que entres.

<div class="fig"><img src="propuestas-img/mock-config.png" style="width:100%"><br>Maqueta: así se vería el engranaje y la sección Preferencias.</div>

Las otras secciones son las ideas que ya elegiste con "Sí": **Plantillas de búsqueda**, **Plantillas de mensajes** y **Etiquetas y filtros guardados**. Lo que va adentro de cada una lo definimos juntos, como quedamos.

### Para confirmar
- El 9/12 habías elegido **tres** tamaños (normal, mediana y grande). Ahora pediste **cuatro**, sumando pequeña. Propongo las cuatro, en este orden: Pequeña, Normal, Mediana, Grande. ¿Está bien ese orden, o "Mediana" tendría que ir entre Pequeña y Normal?
- Quedamos en que los cambios de Configuración los hace solo el **acceso completo** y que el administrador solo mira. Propongo una excepción: **Preferencias** (modo y letra) es personal, así que cada persona, con cualquier rol, cambia la suya. Las demás secciones siguen siendo solo para el acceso completo.

---

## 2. Filtros en las búsquedas

### Qué pasa hoy
- Dentro de una búsqueda no hay cómo filtrar ni buscar. Con 5 CV no molesta, pero con 30 o 50 hay que bajar y mirar uno por uno.
- La base de datos para futuras búsquedas y el Historial tampoco tienen filtros.

### Propuesta 2A. Filtros en la lista de candidatos de una búsqueda
Una barra arriba de la lista con:

- **Buscador:** por nombre (si el modo ciego está apagado) o por habilidad (por ejemplo "React" o "inglés").
- **Estado:** Nuevo, Entrevista agendada, Entrevista hecha, Sigue, No sigue.
- **Entrevista:** con entrevista agendada, sin entrevista, con prueba técnica.
- **Etiquetas:** los 6 grupos que elegiste (modalidad, ubicación, jornada y contrato, disponibilidad, idiomas con nivel, nivel de experiencia).
- **De dónde viene:** cargado a mano, de Mi mail o de la base de datos.
- **Ordenar por:** nota total, o por un área (técnicos, blandas, competencias, formación, experiencia).

Los filtros activos se ven como "pastillas" que se sacan con una cruz, con un "Limpiar filtros" y la cuenta "Mostrando 2 de 5 CV". Con **"Guardar este filtro"** queda guardado para usarlo otra vez (es la idea 25 que elegiste). Los filtros **solo esconden**: no borran ni descartan a nadie, y el corte de 7 sigue igual.

<div class="fig"><img src="propuestas-img/mock-filtros.png" style="width:100%"><br>Maqueta: barra de filtros con dos filtros activos.</div>

### Propuesta 2B. Filtros en la base de datos para futuras búsquedas
Buscador, etiquetas, "encaja con la búsqueda actual (7 o más)" y "vence pronto" (los que se borran en menos de 30 días).

### Propuesta 2C. Buscador en el Historial
Buscar por nombre del puesto y por fecha, para encontrar una búsqueda vieja sin bajar toda la lista.

### Un tema para charlar
Las etiquetas todavía no se cargan en ningún lado. Para filtrar por etiquetas, primero hay que decidir quién las pone. Propongo que NUVORA las sugiera leyendo el CV (por ejemplo "Inglés B2" o "Híbrido") y que la persona las confirme o corrija. "Cercanía" necesita el domicilio, que el modo ciego oculta: propongo dejarla para más adelante.

---

## 3. Cosas para unificar

### 3.1 La misma lista de candidatos aparece en cuatro lugares
Hoy los mismos CV se ven en: la lista de Cargar CV, el recuadro "Los 5 que más encajan", el Tablero para decidir y las pestañas del informe. Son cuatro listas con el mismo contenido y botones distintos.

<div class="fig"><img src="propuestas-img/hoy-lista.png" style="width:49%"> <img src="propuestas-img/hoy-tablero.png" style="width:49%"><br>Hoy: la lista de Cargar CV (izquierda) y el Tablero (derecha) muestran los mismos candidatos.</div>

**Propuesta:** dejar **una sola lista**, la del Tablero, con los filtros de la sección 2, una línea por CV y el grupo cerrado "No encajan con esta búsqueda" abajo, como aprobaste. En Cargar CV queda solo la zona para subir CV y una línea que dice "5 CV cargados · ver la lista". El recuadro "Los 5 que más encajan" se queda como está, porque es el resumen rápido.

### 3.2 Tres nombres para el mismo botón
"Ver análisis" (lista), "Ver informe" (recuadro de los 5) y tocar el nombre (tablero) abren lo mismo. **Propuesta:** que diga siempre **"Ver informe"**.

### 3.3 Cinco palabras para sacar un CV, y no todas piden confirmación
Hoy existen "Quitar", "Quitar todos", "Borrar", "Descartar" y "Sacar de la búsqueda". "Borrar" pide tocar dos veces, pero **"Quitar" y "Quitar todos" borran al instante, sin preguntar**. "Quitar todos" saca todos los CV de la búsqueda de un toque.

**Propuesta:** usar solo dos palabras: **"Borrar"** (el CV desaparece) y **"Guardar para futuras búsquedas"**. Las dos con confirmación. "Quitar todos" pasa a pedir confirmación ("¿Borrar los 5 CV de esta búsqueda?") o se saca, en línea con tu regla de decidir CV por CV.

### 3.4 Cuatro formas de decir "encaja"
Hoy aparecen "Mejor encaje", "Alta coincidencia", "Encajan con esta búsqueda" y "cumple los requisitos técnicos". **Propuesta:** usar solo **"Encaja"** (7 o más) y **"No encaja"** (menos de 7), y "Mejor encaje" solo para el primero.

### 3.5 Dos caminos a la Búsqueda
El paso "Búsqueda" del menú y el botón "Editar búsqueda y criterios" llevan a lo mismo. **Propuesta:** dejar solo el paso del menú y, arriba, una línea con el puesto y un botón chico "Editar".

### 3.6 "Cerrar búsqueda" dos veces
Está en el menú de pasos y también como botón abajo de la lista. **Propuesta:** dejarlo solo en el menú, que es el último paso.

### 3.7 Dos avisos a la vez al entrar
Al entrar aparecen juntos la ventana "¿Conectamos tu mail?" y el globo de Chispa "¡Carga lista!".

<div class="fig"><img src="propuestas-img/hoy-entrada.png" style="width:80%"><br>Hoy: al entrar se superponen la ventana del mail y el aviso de Chispa.</div>

**Propuesta:** que la ventana del mail aparezca **solo la primera vez**. Las siguientes, lo recuerda Chispa con un mensaje corto, y el botón "Mi mail" sigue en el menú.

### 3.8 La pantalla "Empresa" del administrador
Hoy "Empresa y marca" es un botón aparte, solo para el administrador. **Pregunta:** ¿la dejamos como está o la movemos adentro del engranaje, como una sección más? No propongo cambiar lo que hace, solo dónde está.

---

## 4. Cosas para mejorar

### 4.1 Textos que todavía hablan de "porcentaje"
Mientras carga un CV dice "Sacando porcentaje", pero ahora todo es de 1 a 10. **Propuesta:** "Calculando la nota".

### 4.2 "Puesto 1 de 5" en el informe
En el informe dice "Puesto 1 de 5" para la posición en el ranking. Confunde, porque "puesto" también es el trabajo que se busca. **Propuesta:** "1.º de 5" o "Lugar 1 de 5".

### 4.3 El gráfico de torta muestra otros números
El texto dice "Técnicos 10/10", pero la torta dice "Técnicos 3,5" (lo que ese área suma a la nota final), y aparece "Sin sumar 1,7". Son dos números distintos para la misma área.

<div class="fig"><img src="propuestas-img/hoy-informe.png" style="width:80%"><br>Hoy: el informe muestra "Técnicos 10/10" y la torta "Técnicos 3,5".</div>

**Propuesta:** cambiar la torta por **barras de 1 a 10 por área**, con los mismos números que el texto. O, si preferís la torta, ponerle el título "Cuánto suma cada área a la nota 8,3".

### 4.4 El Tablero tiene muchos colores
Cada columna tiene un color distinto (verde, celeste, violeta, dorado, beige) con intensidades que cambian. Se ve cargado y cuesta leer rápido. **Propuesta:** un solo color, más fuerte cuanto más alta la nota, y sacar el "/10" de cada celda poniendo "de 1 a 10" una sola vez en el título.

### 4.5 El paso "Entrevistas" no muestra las entrevistas
Al tocar "Entrevistas" se llega al Tablero, que es lo mismo que Comparar. **Propuesta:** una lista simple de **próximas entrevistas**: día, hora, candidato, presencial o videollamada, y si aceptó la invitación. Usa lo que ya está conectado con Google Calendar.

### 4.6 La base de datos está escondida al final de la página
Para verla hay que bajar hasta abajo de todo. **Propuesta:** sumar **"Base de datos"** al menú, junto a Historial y Mi mail.

### 4.7 El informe es muy largo
El "Perfil para esta búsqueda" (todas las habilidades, la formación y la experiencia) aparece abierto y ocupa mucho. **Propuesta:** que arranque cerrado, con un "Ver perfil completo", igual que "Ver ventajas, desventajas y detalle por área".

### 4.8 En el celular, los pasos se cortan
Arriba, los pasos no entran y el último queda cortado ("Cerrar búsque…"). Además, el globo de Chispa tapa parte de la lista.

<div class="fig"><img src="propuestas-img/hoy-movil.png" style="width:34%"><br>Hoy en el celular: los pasos se cortan y Chispa tapa contenido.</div>

**Propuesta:** en el celular, mostrar solo el paso actual con flechas para ir al anterior y al siguiente, y que el globo de Chispa se cierre solo a los pocos segundos.

### 4.9 Lo que ve el líder técnico
El líder ve el grupo "No encajan con esta búsqueda (3)" pero no puede hacer nada ahí. Además ve una "Nota técnica" (por ejemplo 9,9) distinta de la nota total (8,3) que ve RR. HH. **Propuesta:** esconderle ese grupo, y que la nota diga siempre **"Nota técnica"** con una ayuda corta: "Solo técnicos y competencias".

### 4.10 Botones de ejemplo mezclados con los reales
"Volver a los 5 de ejemplo" está al lado de "Quitar todos" y "Cerrar búsqueda". **Propuesta:** dejar "Volver a los 5 de ejemplo" solo mientras la búsqueda es la de ejemplo, en un lugar aparte.

---

## Orden sugerido

Si decís que sí a todo, lo haría en este orden, para llegar a la Versión 1 del 20 de diciembre:

1. **Rápidas (un rato cada una):** 3.2, 3.4, 4.1, 4.2, 3.6, 3.3, 3.7, 4.10.
2. **Engranaje con Preferencias** (modo y tamaño de letra): sección 1.
3. **Filtros en la lista** (2A) y **una sola lista** (3.1), que van juntos.
4. **Resto:** 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 2B, 2C, 3.5.

Las plantillas y las etiquetas dentro del engranaje las definimos juntos después.

## Para marcar

| N.º | Propuesta | Sí / No / Charlar |
| --- | --- | --- |
| 1 | Engranaje de Configuración con modo y 4 tamaños de letra | |
| 1b | Preferencias las cambia cada persona, con cualquier rol | |
| 2A | Filtros en la lista de candidatos | |
| 2B | Filtros en la base de datos | |
| 2C | Buscador en el Historial | |
| 3.1 | Una sola lista de candidatos (Tablero con filtros) | |
| 3.2 | Siempre "Ver informe" | |
| 3.3 | Solo "Borrar" y "Guardar", siempre con confirmación | |
| 3.4 | Solo "Encaja" y "No encaja" | |
| 3.5 | Un solo camino para editar la búsqueda | |
| 3.6 | "Cerrar búsqueda" solo en el menú | |
| 3.7 | Ventana del mail solo la primera vez | |
| 3.8 | Mover "Empresa" adentro del engranaje | |
| 4.1 | "Calculando la nota" en vez de "Sacando porcentaje" | |
| 4.2 | "1.º de 5" en vez de "Puesto 1 de 5" | |
| 4.3 | Barras de 1 a 10 en vez de la torta | |
| 4.4 | Tablero con un solo color | |
| 4.5 | Lista de próximas entrevistas | |
| 4.6 | "Base de datos" en el menú | |
| 4.7 | Perfil del informe cerrado al empezar | |
| 4.8 | Pasos en el celular con flechas | |
| 4.9 | Líder: sin grupo "No encajan" y "Nota técnica" explicada | |
| 4.10 | "Volver a los 5 de ejemplo" aparte | |
