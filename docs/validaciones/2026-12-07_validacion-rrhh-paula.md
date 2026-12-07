# Validación de RR. HH.: criterios, pesos y matriz de permisos

Fecha: 2026-12-07 · Rol: Paula (RR. HH., equipo de consultoría) · Estado: **Validado con observaciones**. Falta el visto bueno final de Paula antes de usar datos reales.

## 1. Pesos

**Decisión:** se adoptan los pesos de la app, **35 / 25 / 20 / 10 / 10** (técnicos, blandas, competencias y aptitudes, formación, experiencia). Reemplazan a los del borrador anterior (35 / 20 / 15 / 20 / 10).

**Por qué:** en el bloque 1, Matias pidió comparar por competencias, tecnologías y habilidades hard y soft, y no principalmente por educación. Bajar formación de 20 a 10 y subir blandas y aptitudes refleja ese pedido.

- Los pesos son por puesto. Para otro tipo de búsqueda, RR. HH. los puede ajustar, pero siempre tienen que sumar 100.
- Cada cambio de pesos queda registrado con la fecha y quién lo hizo.

## 2. Criterios (criterios.txt)

| Punto | Decisión |
| --- | --- |
| Escala 1 a 5 con evidencia del CV | Se mantiene |
| Blanda solo declarada = máximo 2 y "a verificar en entrevista" | Se mantiene |
| Obligatorio faltante no descarta (puesto junior) | Se mantiene, coherente con "la app recomienda, no descarta" |
| Categorías: Bueno 78 o más · Promedio 55 a 77 · Desastroso menos de 55 | Se mantienen. En la app conviene decir "Bajo encaje" en lugar de "Desastroso". |
| Cursos como diferencial (hasta +5, solo a 10 puntos o menos del mejor) | Aprobado, con un ajuste: que cuenten solo los cursos relacionados con el puesto, porque un curso genérico no debería desempatar |
| Datos que nunca influyen | Se mantienen: edad, foto, género, estado civil, nacionalidad, domicilio, DNI, salud, religión, política y gremio |
| Inglés como filtro aparte | Se mantiene, sin sumar puntos |

## 3. Calibración con los pesos nuevos

Recalculé la evaluación manual de los 5 CV de prueba con 35 / 25 / 20 / 10 / 10 y la comparé con la app:

| Candidato | Manual (pesos nuevos) | App (palabras clave + cursos) | Diferencia |
| --- | --- | --- | --- |
| Martina Ibáñez | 84 | 100 | +16 |
| Tomás Quiroga | 82,5 | 100 | +17,5 |
| Lucía Ferreyra | 68 | 65 | −3 |
| Valentina Sosa | 68 | 68 | 0 |
| Rodrigo Paz | 31,5 | 42 | +10,5 |

Error medio: 9,4 puntos.

**Caso Lucía / Valentina:** con los pesos nuevos, la evaluación manual las da **empatadas en 68**. Que la app ponga a Valentina 3 puntos arriba no es un error: es el efecto buscado de darle más peso a las habilidades blandas. Valentina tiene blandas 5 y Lucía 2,5, mientras que Lucía tiene más formación y experiencia, que ahora pesan menos.

Recomendación: cuando dos candidatos quedan a 5 puntos o menos, la app debería mostrar **"empate técnico"** y decidir en la entrevista, no por el ranking.

**Problemas que siguen:**
- La app satura en 100 a los dos mejores y sobrestima a Rodrigo.
- El puntaje por evidencia citada (RF-06) sigue siendo necesario antes de usar la app con datos reales.
- Hay que repetir esta prueba con 10 CV o más.

## 4. Matriz de permisos

Usuarios: RR. HH. = Reclutador, líder del equipo = Entrevistador, gerencia = Lector, y Administrador.

| Acción | Administrador | Reclutador (RR. HH.) | Entrevistador (líder) | Lector (gerencia) |
| --- | --- | --- | --- | --- |
| Configurar empresa, marca y usuarios | Sí | No | No | No |
| Crear y editar búsquedas y pesos (con registro de cambios) | Sí | Sí | No | No |
| Cargar y borrar CV | Sí | Sí | No | No |
| Ver CV completos | Sí | Sí | Solo sus candidatos | No |
| Ver ranking y comparación | Sí | Sí | Solo sus candidatos | Sí, sin datos personales |
| Cargar prueba técnica y notas | Sí | Sí | Sí, de sus candidatos | No |
| Ejecutar evaluación con IA | Sí | Sí | No | No |
| **Agendar entrevista e invitar por Calendar** (nuevo) | Sí | Sí | Sí, de sus candidatos | No |
| **Decidir quién sigue** (nuevo; Matias: deciden RR. HH. y el líder) | Sí | Sí | Sí, junto con RR. HH. | No |
| **Enviar devolución al candidato** (nuevo) | Sí | Sí | No | No |
| Confirmar revisión humana y exportar | Sí | Sí | Sí, de sus candidatos | No |
| **Cerrar búsqueda: borrar CV o pasarlos a la base** (nuevo) | Sí | Sí | No | No |
| **Guardar CV en la base de candidatos** (nuevo) | Sí | Sí | No | No |
| Ver registro de auditoría | Sí | No | No | No |
| Atender pedidos de acceso o borrado | Sí | Sí | No | No |

**Cambios respecto del borrador:**
- Se agregan 5 acciones nuevas.
- El líder ahora puede confirmar la revisión humana de sus candidatos, porque decide junto con RR. HH.

**Pregunta para Matias:** ¿gerencia tiene que ver nombre y CV de los finalistas una vez cerrada la revisión humana? Hoy ve solo el ranking, sin datos personales.

## 5. Pendientes

- [ ] Actualizar criterios.txt con los pesos nuevos y el ajuste de cursos relacionados.
- [ ] Mostrar "empate técnico" a 5 puntos o menos.
- [ ] Puntaje por evidencia (RF-06) y nueva calibración con 10 CV o más.
- [ ] Visto bueno final de Paula.
