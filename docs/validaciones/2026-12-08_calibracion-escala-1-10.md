# Calibración del puntaje: escala 1 a 10 (2026-12-08)

Pedido de Matias: "calibrar el puntaje del 1 al 10, qué tan bueno es".

## Qué cambió en la app
- Cada área se muestra como **nota de 1 a 10** (10 × proporción del área, mínimo 1, de a medio punto). El total sigue de 0 a 100 y además se muestra como nota (84 → 8,4/10).
- **Experiencia por tipo** (criterios de RR. HH.): desarrollo formal hasta 10; área vecina (soporte, mesa de ayuda, QA) hasta 6; freelance, voluntariado, código abierto, mentoría o práctica hasta 5; tres o más trabajos de menos de un año ("alta rotación") hasta 4. La regla de área vecina solo aplica a búsquedas de Sistemas.
- Leyenda en el informe "Por área" y en el PDF.
- Patch: `prototipo/patch-2026-12-08w.py`. Prueba: `tests/pw24-escala10.js`.

## Contra la evaluación manual (5 CV de prueba)

| Candidato | App (antes) | App (ahora) | Manual |
| --- | --- | --- | --- |
| Tomás | 88 | 84 | 82 |
| Martina | 85 | 80 | 80,5 |
| Lucía | 61 | 61 | 71,5 |
| Valentina | 56 | 52 | 66 |
| Rodrigo | 40 | 34 | 37,5 |

- Error medio por área (sin blandas): **de 2,0 a 1,0 punto sobre 10**.
- Error medio del total: de 6,7 a 6,1. El orden es el mismo que el manual.
- La diferencia que queda en Lucía y Valentina es **a propósito**: las blandas del CV valen hasta 4/10 hasta que se prueben en la entrevista (decisión del bloque 3). El evaluador manual las puntuó desde el CV.

## Probado y descartado
- Bajar "solo declarado" de 0,85 a 0,7: no mejora el error por área y empeora el total (8,9). Se dejó en 0,85.

## Pendiente
- Rodrigo en Técnicos: la app da 7/10 y el manual 3/10. El CV dice "experto en todas las tecnologías" sin respaldo y usa tecnologías viejas (PHP 5, FTP). Falta una regla de "declaración exagerada" y de vigencia de la tecnología (para revisar con Paula).
- Validar las topes de experiencia con Paula.

## Actualización: regla P3 (CV que exagera)
- Si el CV dice dominar "todas las tecnologías" sin mostrarlo, Técnicos vale 60 %. Tecnologías muy viejas que la búsqueda no pide (PHP 5, jQuery, FTP, VB6, Flash): −0,5 en Técnicos. Solo para búsquedas de Sistemas.
- Rodrigo: Técnicos 7 → 3,5 (manual 3). Error medio por área sin blandas: 1,0 → 0,82.
- El total de Rodrigo baja a 22 (manual 37,5): la diferencia que queda está en Formación (5 contra 8) y en blandas. Para revisar con Paula.
