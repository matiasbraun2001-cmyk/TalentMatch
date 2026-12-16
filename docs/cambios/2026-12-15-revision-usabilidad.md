# Revisión de usabilidad de NUVORA (prototipo del 15/12/2026, 23:59)

Hecha por Claude con mirada de testing y QA. Qué se revisó: capturas de las pantallas principales (ingreso, inicio, tablero, informe, armar aviso, historial, celular), las pruebas automáticas del día y el recorrido completo de una búsqueda. Qué NO se revisó: no hubo personas usuarias reales, no se probó con Gmail ni Calendar reales, no se probó con lector de pantalla. Es una opinión experta, no una validación. Para validar, hace falta que Paula y 3 a 5 personas de RR. HH. usen la app con una tarea real.

Capturas en /mnt/project-files/nuvora-docs/qa-15-12/ (01 a 07).

## Nota general: 7 de 10

| Aspecto | Nota | Comentario |
|---|---|---|
| Se entiende para qué sirve | 8 | "¿Quién encaja mejor en tu equipo?" y los 5 CV de ejemplo hacen que se entienda enseguida. |
| Claridad de los textos | 7 | En general simples y en español. Hay palabras que cambian de lugar en lugar. |
| Navegación | 6 | El menú izquierdo no siempre marca dónde estás. |
| Consistencia | 6 | Mismos nombres con efectos distintos (ver abajo). |
| Avisos y errores | 6 | Los bloqueos se explican, pero no siempre dicen qué hacer primero. |
| Resultados fáciles de leer | 8 | Encaje / Encaje parcial / No encaja con colores, chips verdes y motivo en una línea. |
| Funcionamiento en celular | 6 | Entra bien y se lee; el tablero con tantas columnas es incómodo. |
| Confianza y control | 8 | Nunca se guarda ni se borra nada solo; todo pide decisión. |

## Lo que está bien
- Una sola pantalla guía el recorrido: Búsqueda, Cargar CV, Comparar, Entrevistas, Cerrar búsqueda.
- Los resultados no usan puntaje y explican el motivo en palabras ("Le falta: React. Fuerte en técnicos").
- Las acciones destructivas piden confirmar.
- El modo CV anónimo está prendido por defecto y avisa que no es perfecto.
- Estilo coherente: verde, píldoras, letras claras en modo oscuro.

## Problemas encontrados, de más a menos importante

### Alta
1. **Columna "Resultado" cortada en el tablero.** En pantalla de 1280 px la columna con el resultado queda cortada a la derecha y hay que desplazar. Es lo más importante del tablero y no debería esconderse.
2. **Se pierde lo guardado fuera de Claude.** Fuera de Claude, historial, plantillas y base de CV viven solo mientras la página está abierta. El aviso existe pero está en letra chica. Alguien puede perder una búsqueda sin enterarse.
3. **El menú izquierdo marca el paso equivocado.** Estando en el tablero o en un informe aparece resaltado "Entrevistas". Desorienta.
4. **Tres lugares para "guardar" y poca explicación.** Plantillas (criterios), Historial (búsquedas) y Base de datos (CV) son cosas distintas pero se parecen. Falta una frase corta que diga qué guarda cada una, en el mismo lugar donde se usa.

### Media
5. **"Cerrar búsqueda" aparece en tres lugares** (menú, botón del panel, ventana) y la elección CV por CV puede sentirse larga para quien solo quiere terminar.
6. **Palabras que se parecen:** Borrar, Borrar todos, Quitar, Sacar de la búsqueda, Descartar. Conviene dejar solo dos: "Quitar de esta búsqueda" (no borra) y "Borrar" (borra para siempre).
7. **Vocabulario del resultado mezclado:** Encaje, Encaje parcial, No encaja, "a confirmar", "por confirmar". Unificar.
8. **Para cargar CV hay que "Confirmar requisitos" antes.** El bloqueo aparece como aviso y abre un panel; para alguien nuevo no es obvio que ese es el primer paso. Mostrarlo como paso 1 visible.
9. **Numeración "Candidato N".** El número sale del orden de carga, no del ranking, entonces en el tablero el primero puede ser "Candidato 4". Es correcto pero puede confundir; aclarar con una nota breve.
10. **Botón "Armar aviso" con poco peso visual.** Se ve como texto suelto al lado de "Editar búsqueda y criterios".

### Baja
11. "Mostrando 6 de 19 requisitos" no explica cómo ver los demás hasta que se lee la línea completa.
12. Tipografía chica en las aclaraciones (13 px) para lectura con cansancio; usar las preferencias de tamaño ayuda, pero el estándar podría ser 14 px.
13. Falta revisar contraste de algunas letras grises sobre fondo "niebla" con una herramienta de contraste.

## Qué recomiendo hacer primero
1. Que el resultado del tablero entre completo sin desplazar (problema 1).
2. Un banner claro y fijo, fuera de Claude: "Esto no se guarda si cerrás la página" (problema 2).
3. Corregir el resaltado del menú (problema 3).
4. Un cartelito de una línea en cada lugar de guardado (problema 4).
5. Probar con Paula y 3 personas de RR. HH. con una tarea real y cronómetro.

## Cómo probaría yo (plan de pruebas)
- Tarea 1: crear una búsqueda nueva, cargar 3 CV, confirmar requisitos y ver quién encaja. Medir tiempo y dudas.
- Tarea 2: agendar una entrevista y cancelarla.
- Tarea 3: cerrar la búsqueda guardando 1 CV y descartando 2; volver a encontrarlo en la base.
- Tarea 4: buscar en la base con una frase como "inglés avanzado y ventas en retail".
- Tarea 5: subir el mismo CV dos veces y resolver el aviso de duplicado.
- Repetir en celular y en modo oscuro. Anotar cada pausa de más de 5 segundos.

## Estado de los arreglos (actualizado 16/12 01:00)
- Problema 1 (columna Resultado cortada): arreglado.
- Problema 2 (se pierde lo guardado fuera de Claude): aviso fijo agregado.
- Problema 3 (menú marca el paso equivocado): arreglado (16/12 01:20).
- Problema 4 (tres lugares para guardar): la base de datos ahora aclara qué guarda y dónde están las plantillas.
- Problema 10 (botón Armar aviso): el botón se sacó por pedido de Matias.
- Resto: pendientes.
