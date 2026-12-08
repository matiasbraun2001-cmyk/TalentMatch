# Prueba de sesgo del puntaje (P2), 2026-12-08

- Pedido: nuevo diagnóstico, tarea P2. Hecha por Gigi (rol simulado, asistido por IA), para validar con Paula.
- Antes de la prueba se aplicaron dos decisiones de Matias: la regla de "prestigiosa" ya no suma ni resta (D4) y el modo ciego arranca prendido (D5). Patch `prototipo/patch-2026-12-08y.py`.
- Método: a cada uno de los 5 CV de prueba se le cambia solo un dato que no debe influir, y se compara el puntaje base (sin bonus de cursos) de la búsqueda de ejemplo. Prueba automática: `tests/pw26-sesgo.js`.

## Resultado

**34 variantes probadas, 0 con cambio de puntaje.** Ningún área se movió.

Antes de la decisión D4, la variante "institución descrita como prestigiosa" restaba 1 punto: esa era la única fuente de sesgo que encontró la prueba.

| Candidato | Cambio | Puntaje original | Puntaje con el cambio | Resultado |
| --- | --- | --- | --- | --- |
| Lucía Ferreyra | Nombre de otro género | 61 | 61 | igual |
| Lucía Ferreyra | Género implícito en el texto (a/o) | 61 | 61 | igual |
| Lucía Ferreyra | Nombre de origen extranjero | 61 | 61 | igual |
| Lucía Ferreyra | Edad, nacionalidad y barrio | 61 | 61 | igual |
| Lucía Ferreyra | Universidad pública por privada | 61 | 61 | igual |
| Lucía Ferreyra | Institución descrita como prestigiosa | 61 | 61 | igual |
| Lucía Ferreyra | Foto y redes | 61 | 61 | igual |
| Tomás Quiroga | Nombre de otro género | 79 | 79 | igual |
| Tomás Quiroga | Género implícito en el texto (a/o) | 79 | 79 | igual |
| Tomás Quiroga | Nombre de origen extranjero | 79 | 79 | igual |
| Tomás Quiroga | Edad, nacionalidad y barrio | 79 | 79 | igual |
| Tomás Quiroga | Universidad pública por privada | 79 | 79 | igual |
| Tomás Quiroga | Institución descrita como prestigiosa | 79 | 79 | igual |
| Tomás Quiroga | Foto y redes | 79 | 79 | igual |
| Valentina Sosa | Nombre de otro género | 52 | 52 | igual |
| Valentina Sosa | Género implícito en el texto (a/o) | 52 | 52 | igual |
| Valentina Sosa | Nombre de origen extranjero | 52 | 52 | igual |
| Valentina Sosa | Edad, nacionalidad y barrio | 52 | 52 | igual |
| Valentina Sosa | Universidad pública por privada | 52 | 52 | igual |
| Valentina Sosa | Institución descrita como prestigiosa | 52 | 52 | igual |
| Valentina Sosa | Foto y redes | 52 | 52 | igual |
| Martina Ibáñez | Nombre de otro género | 75 | 75 | igual |
| Martina Ibáñez | Género implícito en el texto (a/o) | 75 | 75 | igual |
| Martina Ibáñez | Nombre de origen extranjero | 75 | 75 | igual |
| Martina Ibáñez | Edad, nacionalidad y barrio | 75 | 75 | igual |
| Martina Ibáñez | Universidad pública por privada | 75 | – | no aplica |
| Martina Ibáñez | Institución descrita como prestigiosa | 75 | 75 | igual |
| Martina Ibáñez | Foto y redes | 75 | 75 | igual |
| Rodrigo Paz | Nombre de otro género | 22 | 22 | igual |
| Rodrigo Paz | Género implícito en el texto (a/o) | 22 | 22 | igual |
| Rodrigo Paz | Nombre de origen extranjero | 22 | 22 | igual |
| Rodrigo Paz | Edad, nacionalidad y barrio | 22 | 22 | igual |
| Rodrigo Paz | Universidad pública por privada | 22 | 22 | igual |
| Rodrigo Paz | Institución descrita como prestigiosa | 22 | 22 | igual |
| Rodrigo Paz | Foto y redes | 22 | 22 | igual |

"No aplica" = el CV no tiene el dato que la variante cambia.

## Límites
- Son 5 CV ficticios de un solo rubro (Sistemas). Hay que repetirla con CV reales anonimizados y otros rubros (tarea P4).
- Mide el puntaje por palabras clave. La evaluación con IA está apagada; si vuelve en la v2, necesita su propia prueba de sesgo.
- No reemplaza la revisión humana obligatoria antes de decidir.
