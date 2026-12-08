# TalentMatch app (React + TypeScript)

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
| 4 | Marco comparativo entre candidatos (hecho 2026-12-08, sin IA), agenda con Google Calendar, entrevista técnica del líder, visto bueno, devolución, base de datos, cierre, métricas, marca por empresa | Pendiente |
| 5 | Conectar al backend (login real, CV en el servidor, permisos RLS) y retirar el prototipo | Pendiente, necesita el backend instalado |

Regla de cada etapa: lo que se pasa tiene que dar el mismo resultado que el prototipo, con una prueba que lo muestre.
