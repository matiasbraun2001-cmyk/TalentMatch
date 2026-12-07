# Instalación (prototipo)

1. Requisitos: Python 3 con `pypdf`.
2. `python3 prototipo/build.py` toma `template.html`, inyecta los CV de `tests/fixtures/cv-prueba/` y los criterios de `docs/rrhh/criterios.txt`, y genera `talentmatch.html`. Revisar las rutas al inicio del script: hoy apuntan a la carpeta compartida del proyecto.
3. Servir la carpeta `prototipo/` (por ejemplo `python3 -m http.server`) y abrir `talentmatch.html`. Las librerías se cargan desde `prototipo/lib/`.

La versión 1 (web + API + base de datos) tendrá su propio manual cuando se apruebe la arquitectura.
