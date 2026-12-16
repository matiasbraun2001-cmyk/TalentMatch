# Logo nuevo de NUVORA (9 de diciembre de 2026)

Matias eligió la opción T ("mezcla suave", con el nombre en Sora) y aprobó ponerla en el prototipo. Reemplaza al símbolo Umbral del 8/12.

## Qué es
- **Símbolo:** un arco (la puerta) con una flecha que sube por el medio, la idea de "mirar más allá" y crecer. Las rayitas de los costados son la chispa.
- **Nombre:** NUVORA en Sora SemiBold (600), pasado a trazos para que se vea igual en cualquier computadora.
- **Versión simple:** solo el arco y la flecha, más gruesa, para tamaños chicos (ícono de la app, pestaña del navegador, barra y menú). A menos de unos 40 px las rayitas finas se pierden.

## Colores
| | Fondo | Arco | Flecha y rayitas | Palo de la flecha | Nombre |
|---|---|---|---|---|---|
| Claro | #F4EEE3 | #0F4D47 | #7D5F27 | #D4AF7C | #0F4D47 |
| Oscuro | #0E1226 | #C9AE84 | #7C9CFF | #7C9CFF | #F7F4EE |

En la versión simple, toda la flecha va en un solo color (#7D5F27 en claro y #7C9CFF en oscuro), así se lee bien en tamaños chicos.

## Archivos
- `svg/`: originales en vector (horizontal, símbolo, símbolo simple, ícono de app, favicon adaptativo que cambia solo con el modo del sistema).
- `png/`: exportaciones listas (horizontal 1600, con fondo 1260, símbolo 512, ícono de app 1024/512/192/180, favicon 32/16).
- `generar.py`: arma todos los SVG desde cero. `python3 generar.py <Sora-SemiBold.ttf> svg`. Las medidas salen de la imagen aprobada; comparada con la original, solo cambian los bordes suavizados.

## Dónde se usa en el prototipo
`prototipo/patch-2026-12-09r.py`: símbolo completo en la pantalla de ingreso y en la de carga; símbolo simple en la barra, el menú de pasos y el favicon.
