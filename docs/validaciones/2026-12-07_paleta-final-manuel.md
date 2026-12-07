# Paleta definitiva de TalentMatch

Fecha: 2026-12-07 · Rol: Manuel (diseño, equipo de consultoría) · Estado: **Reemplazada** el mismo día por `2026-12-07_paleta-bosque-al-alba.md` (elección de Matias). Antes: Cerrada. Cierra la observación G-F06 de la auditoría.

## Decisión

La paleta final es la gama que eligió Matias el 6/12: terracota, menta, azul marino, mostaza, naranja y tierra. Reemplaza a todas las anteriores:
- índigo y amarillo;
- verde pino y beige;
- lavanda y menta;
- ciruela y salvia (propuesta, no elegida).

Ya está aplicada en la app. Con este documento se cierra: no se cambia sin una nueva acta.

Por qué funciona contra la competencia:
- LinkedIn, Indeed, Computrabajo y Workday usan azules saturados.
- Mercado Libre y Amazon usan amarillo, y Bumeran usa rosa.
- La terracota como color de acción y la tierra como fondo no las usa ningún competidor relevado.

## Tokens (modo claro / oscuro)

| Uso | Token | Claro | Oscuro |
| --- | --- | --- | --- |
| Acción (botones principales) | --cta | #B5573A terracota | #B5573A |
| Acción, hover | --ctah | #9A4730 | #9A4730 |
| Tinta, títulos y marca | --ink / --pri | #1F2A44 azul marino | #ECE6DC / #C9D2E6 |
| Texto secundario | --mute | #6B5E50 | #B3A796 |
| Fondo | --bg | #F7F2EA tierra | #16191F |
| Tarjeta | --card | #FFFFFF | #1F232B |
| Superficie suave | --soft | #F1E8DC | #272C35 |
| Bordes | --line | #E7DCCD | #363C47 |
| Estado: fortaleza | --ok | #2F7D63 | #86D0B5 |
| Estado: a mejorar | --warn | #9A6A12 | #E6C06A |
| Estado: brecha | --bad | #A3402F | #EC9A87 |

**Gráfico (6 áreas):**

| Área | Color |
| --- | --- |
| Técnicos | terracota #B5573A |
| Blandas | menta #6CC1A2 |
| Competencias | azul marino #2B3A5E |
| Formación | mostaza #E2B23A |
| Experiencia | naranja #E0873A |
| Cursos | **#8A6A4F tierra oscura** (reemplaza al violeta #8E6BBF, que quedó fuera de la gama) |

**Tipografía:**
- Títulos: Fraunces.
- Texto: Nunito Sans.

## Contraste (WCAG AA, texto ≥ 4,5:1)

| Combinación | Contraste | Resultado |
| --- | --- | --- |
| Blanco sobre terracota (botón) | 4,78 | Cumple |
| Tinta sobre tierra | 12,79 | Cumple |
| Secundario sobre fondo | 5,64 | Cumple |
| Fortaleza, a mejorar y brecha sobre tarjeta | 4,96 / 4,73 / 6,30 | Cumplen |
| Oscuro: texto, estados y secundario | 6,66 a 14,18 | Cumplen |
| Tinta sobre menta / mostaza | 6,64 / 7,24 | Cumplen |
| **Blanco sobre menta / mostaza** | 2,15 / 1,97 | **No cumple: prohibido** |
| **Terracota como texto sobre tierra** | 4,29 | **No cumple: usar #9A4730** |

## Reglas

1. La terracota es solo para la acción principal. Hay un botón terracota por pantalla.
2. Sobre menta, mostaza o naranja el texto va en azul marino, nunca en blanco.
3. Los links sobre fondo tierra van en #9A4730.
4. Sin degradados y con bordes finos. Las esquinas son redondeadas y los botones, píldora.
5. Los temas de cada empresa cliente reemplazan estos tokens solo dentro de su cuenta. La marca TalentMatch no cambia.

## Pendiente en la app

- [ ] Cambiar el color de "Cursos" a #8A6A4F.
- [ ] Revisar que los links sobre fondo tierra usen #9A4730.
