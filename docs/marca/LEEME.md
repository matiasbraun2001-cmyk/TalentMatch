# NUVORA, marca oficial (8 de diciembre de 2026)

Decidido por Matias: nombre NUVORA; modo claro con la paleta "Verde y energía dorada"; modo oscuro con "Hora azul"; símbolo Umbral, que cambia de color según el modo; Confluencia es la versión monocromática.

- svg/: archivos maestros. Los "-adaptativo" cambian solos entre claro y oscuro según el sistema. favicon.svg también.
- png/: exportaciones listas (símbolo 512, horizontal 1600, vertical 800, ícono de app 1024/512/192/180, favicon 32/16, monocromo).
- colores-nuvora.css y colores-nuvora.json: colores con su uso. Los CMYK son aproximados: pedir prueba de color a la imprenta.
- Logotipo: letras dibujadas a medida (trazo único geométrico), no dependen de ninguna fuente instalada.
- Tipografías: Sora (títulos), Atkinson Hyperlegible (texto), Instrument Serif itálica (solo frases institucionales).

## Páginas
- Marca oficial (kit): https://claude.ai/artifact/SsD8ZdMBtUMU7WhFmwV7AA (copia: kit-marca-oficial.html)
- Libro de marca (exploración, viabilidad del nombre): https://claude.ai/artifact/XuGZQ6ioa4hut3xoCCEaWF (copia: libro-de-marca.html)

## Aplicación al prototipo
prototipo/patch-2026-12-08ab.py pasa el prototipo a NUVORA (publicado en la versión 1796745292-2f61). Pendiente: buscar NUVORA en INPI (clases 42 y 35) y pasar la marca a la app nueva (app/).

## Logotipo final (8 de diciembre de 2026)
Lámina con todas las versiones, reglas y usos incorrectos: https://claude.ai/artifact/5VZjJJCF4puPLrfKasbJtC
- Versiones: horizontal (principal), vertical, símbolo Umbral, ícono de app, favicon y monocromo Confluencia, en claro y oscuro. Firma con el eslogan en Instrument Serif itálica.
- Área de respeto: X = el doble del ancho de la franja de luz, alrededor de todo el logo. Entre símbolo y nombre, media altura del símbolo.
- Mínimos: horizontal 96 px o 25 mm; símbolo 24 px o 6 mm (por debajo de 32 px en claro, mejor el ícono); ícono y favicon 16 px.
- El nombre NUVORA es dibujado: nunca se escribe con Sora ni con otra fuente. En claro va en verde profundo #0F4D47; en oscuro, marfil #F7F4EE.
- El favicon tiene el trazo apenas más grueso a propósito, para leerse a 16 px.
- La app y el prototipo usan el logotipo dibujado (prototipo/patch-2026-12-08ac.py y app/src/componentes/Logo.tsx).
