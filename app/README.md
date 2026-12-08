# NUVORA app (React + TypeScript)

Versión ordenada en componentes de la app (tarea T3 del nuevo diagnóstico). El prototipo publicado (`prototipo/template.html`) sigue siendo la versión de uso hasta terminar la etapa 4.

## Cómo correrla

```
cd app
npm install        # .npmrc ya trae legacy-peer-deps
npm run dev        # http://localhost:5173
npm test           # pruebas (motor, roles y pantallas)
npm run typecheck
npm run build
```

## Estructura

```
src/
  motor/          motor de puntaje, separado del prototipo
    datos.ts        áreas, rubros, términos y pesos
    texto.ts        normalización y coincidencias
    busqueda.ts     lectura del aviso y requisitos
    experiencia.ts  años y tipo de experiencia
    puntaje.ts      análisis, nota de 1 a 10, cursos
  lector.ts       lee CV en PDF o TXT (máx. 5 MB, verifica la firma %PDF-)
  pdf.ts          informe individual y marco comparativo en PDF
  marco.ts        marco comparativo entre candidatos (estructura de los criterios de Paula)
    armar.ts        arma la búsqueda como el prototipo
    tipos.ts        tipos públicos
    __tests__/      prueba de paridad con el prototipo
  roles.ts        roles y permisos (misma matriz que el backend)
  componentes/    Ingreso, CargaCV, BusquedaEditor, Tablero, Informe, Torta
  App.tsx         une todo
```

## Etapas

| Etapa | Qué incluye | Estado |
| --- | --- | --- |
| 1 | Motor de puntaje en módulos, con el mismo resultado que el prototipo (prueba de paridad) | Hecha 2026-12-08 |
| 2 | Pantallas base: ingreso con roles, carga de CV (texto y TXT), tablero 1 a 10 y informe, modo ciego por defecto | Hecha 2026-12-08 |
| 3 | CV en PDF (pdf.js 5 empaquetado), torta con flechas, PDF del informe, búsqueda editable (puesto, aviso pegado, tipo de puesto), pesos solo para administrador y acceso completo, tipos en texto, datos y experiencia | Hecha 2026-12-08. Quedan para la etapa 4: tipos en busqueda.ts y puntaje.ts, aviso por link (necesita el backend o un conector), PDF comparativo y criterios de RR. HH. (van con la IA en la v2) |
| 4 | Marco comparativo (sin IA), agenda con Google Calendar (invita y muestra si aceptó, .ics si no hay Google), entrevista técnica (el líder adjunta, evalúa y da el visto bueno), estado y devolución (quedó / sigue / no quedó, por Gmail o mail), descarte sugerido y confirmado por una persona, base de datos en una carpeta de Drive y cierre de búsqueda, métricas (meta 15 s por CV), avisos por búsqueda (campanita + franja) y marca por empresa | Hecha 2026-12-08. Para Calendar y Drive falta el ID de cliente de Google (ver abajo). Tipos de busqueda.ts y puntaje.ts hechos el 2026-12-08 (sin @ts-nocheck, paridad OK) y marca NUVORA aplicada |
| 5 | Conectar al backend (login real, CV en el servidor, permisos RLS) y retirar el prototipo | Primera parte hecha 2026-12-08: `src/servidor.ts` (login real, búsqueda, CV al depósito privado con consentimiento, competencias para el líder, link de subida, CV del link leídos en el navegador). Pruebas: `servidor.test.tsx` (servidor simulado) y `servidor.integracion.test.ts` (Supabase real, corre dentro de la prueba de punta a punta). Falta: procesos/entrevistas/evaluación técnica en el servidor, publicar la app y retirar el prototipo |

Regla de cada etapa: lo que se pasa tiene que dar el mismo resultado que el prototipo, con una prueba que lo muestre.

## Conectar con el servidor (Supabase)

En `.env.local` (o en las variables del hosting):

```
VITE_SUPABASE_URL=https://ahzgwtdbxdeploumqhez.supabase.co
VITE_SUPABASE_PUBLISHABLE_KEY=sb_publishable_...   # clave pública, no es secreta
VITE_PAGINA_SUBIDA=https://<dominio>/subir-cv.html
```

Sin `VITE_SUPABASE_PUBLISHABLE_KEY` la app funciona como el prototipo (todo en el navegador, usuarios de prueba).

## Google Calendar y Drive

La app usa el inicio de sesión de Google en el navegador. Hace falta un **ID de cliente OAuth** (es público, no es una clave secreta):

1. En Google Cloud, crear un proyecto y habilitar Google Calendar API y Google Drive API.
2. Crear un ID de cliente OAuth de tipo "Aplicación web", con el origen donde corre la app (por ejemplo http://localhost:5173).
3. Copiar `.env.example` a `.env.local` y poner `VITE_GOOGLE_CLIENT_ID`.

Permisos que pide: `calendar.events` (crear y leer los eventos que crea) y `drive.file` (solo los archivos que crea la app, en la carpeta "TalentMatch - Base de datos"). Sin el ID, la app agenda igual y ofrece bajar la invitación .ics.
