# Paleta "Bosque al alba"

Fecha: 2026-12-07 · Rol: Manuel (diseño, equipo de consultoría) · Estado: **Vigente**. Reemplaza el acta `2026-12-07_paleta-final-manuel.md` (terracota y azul marino).

## Decisión

Matias pidió explorar colores de la mitología griega. Se armaron 11 paletas: Nereidas, Atenea, Artemisa, Hera, Afrodita, Selene, Hécate, Perséfone, Deméter, Iris y Eos. Eligió como mejores Artemisa, Atenea y Hécate y pidió mezclarlas con Eos. Esa mezcla es la paleta nueva, aprobada por Matias el 7/12 ("me encanta, quiero eso").

Exploración visual: https://claude.ai/artifact/WhwF6ESggqusHadT7cxRRa

## De dónde sale cada color

- **Artemisa** (caza, puntería): verde bosque para la acción. Es "encontrar al indicado".
- **Atenea** (sabiduría, criterio): fondo pergamino, bronce y olivo.
- **Hécate** (la encrucijada, elegir un camino): tinta casi negra con un toque púrpura y púrpura de acento.
- **Eos** (el amanecer): coral y azafrán, que le dan calidez.

## Colores

| Uso | Claro | Oscuro |
| --- | --- | --- |
| Acción (botón principal) | #2F5D46 (hover #244A37), texto blanco 7,57:1 | igual |
| Tinta | #241F2E (14,2:1 sobre fondo) | #ECE8F0 |
| Texto secundario | #5E574F (6,3:1) | #B3ADB8 |
| Fondo | #F6F1E7 | #14141A |
| Tarjeta | #FFFFFF | #1E1E26 |
| Superficie suave | #EEE7D9 | #26262F |
| Líneas | #E3DBCB | #34343F |

Estados: aprobado #3C7A4E (oscuro #8FCB9E), a revisar #9A6A12, no avanza #A3402F.

Gráfico:
- técnicos: bosque #2F5D46;
- blandas: coral #E0877E;
- competencias: púrpura #5B3A75;
- formación: bronce #B07D3B;
- experiencia: azafrán #E39B36;
- cursos: olivo #7F8F4E.

Plata lunar #C9CED6 queda de reserva para detalles.

Chispa (la mascota) cambia de color: cuerpo bosque, panel coral, tapa azafrán y rayo amarillo.

## Reglas

- Nunca texto blanco sobre coral, azafrán, olivo ni plata.
- Un solo botón verde por pantalla.
- Sin degradados.
- Tipografía igual: Fraunces para títulos y Nunito Sans para texto.
- Todo el texto cumple contraste AA (mínimo 4,5:1).

## Aplicación

Cambio en la app con `prototipo/patch-2026-12-07l.py`. Están actualizados las variables de color en claro y oscuro, el gráfico, el PDF, el tema base "TalentMatch" del botón Empresa y la mascota. Los temas de ejemplo por empresa (banco azul y rojo) no cambian.
