# TalentMatch

Herramienta de apoyo a la selección de personal: lee CV, los compara con una búsqueda y propone un ranking que siempre revisa una persona. Evalúa aptitudes, habilidades, experiencia y formación universitaria o adicional (no secundaria).

**Para empezar:** [Historia completa del proyecto](docs/HISTORIA-DEL-PROYECTO.md) (qué se pidió, qué se decidió y por qué) y [Guía para revisar el código](docs/GUIA-PARA-REVISAR-EL-CODIGO.md).

**Estado (2026-12-08):** prototipo publicado en uso (`prototipo/`), app nueva en React + TypeScript con todo lo del prototipo menos la IA (`app/`), y backend Supabase listo sin desplegar (`backend/`). No usar con datos de personas reales hasta cerrar la revisión legal (abogado, AAIP) y las observaciones de [la auditoría](docs/auditoria/2026-12-06_auditoria-inicial.md).

## Equipo

| Rol | Persona |
| --- | --- |
| Director del proyecto | Matias |
| Arquitecto de software | Gonzalo |
| Desarrollo | Mateo |
| Especialista funcional / RR. HH. | Paula |
| Diseño | Manuel |
| Auditoría independiente | Gigi |

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `app/` | App nueva (React + TypeScript), ver `app/README.md` |
| `backend/` | Backend Supabase (sin desplegar), ver `backend/README.md` |
| `prototipo/` | Prototipo actual (HTML único + librerías en `lib/`). `build.py` inyecta CV de prueba y criterios en `template.html` |
| `tests/prototipo/` | Pruebas del prototipo (jsdom y Playwright). Rutas a revisar: se escribieron para otro entorno |
| `tests/fixtures/cv-prueba/` | 5 CV y una búsqueda, todos ficticios |
| `docs/requerimientos/` | Requerimientos funcionales y no funcionales con ID y prueba |
| `docs/arquitectura/` | Decisiones de arquitectura (ADR) |
| `docs/auditoria/` | Informes de Gigi y estado de cada observación |
| `docs/rrhh/` | Criterios de evaluación y banco de preguntas (borradores para Paula) |
| `docs/funcionalidades/` | Una ficha por funcionalidad (esquema de 12 puntos) |
| `apps/web`, `apps/api`, `db/`, `packages/temas` | Reservadas para la versión 1 |

Documento completo del diagnóstico: https://claude.ai/artifact/AjdusEoBB5Xs8AwACNgDAR

## Reglas

- Ningún secreto (claves, contraseñas, tokens) en el repositorio ni en Drive.
- Cada requerimiento tiene ID y una prueba asociada; nada se da por terminado sin prueba.
- Las observaciones de auditoría tienen prioridad y responsable.
- Logos y marcas de terceros solo con autorización escrita del titular.
