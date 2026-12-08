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
    armar.ts        arma la búsqueda como el prototipo
    tipos.ts        tipos públicos
    __tests__/      prueba de paridad con el prototipo
  roles.ts        roles y permisos (misma matriz que el backend)
  componentes/    Ingreso, CargaCV, Tablero, Informe
  App.tsx         une todo
```

## Etapas

| Etapa | Qué incluye | Estado |
| --- | --- | --- |
| 1 | Motor de puntaje en módulos, con el mismo resultado que el prototipo (prueba de paridad) | Hecha 2026-12-08 |
| 2 | Pantallas base: ingreso con roles, carga de CV (texto y TXT), tablero 1 a 10 y informe, modo ciego por defecto | Hecha 2026-12-08 |
| 3 | Tipar los módulos del motor (sacar `@ts-nocheck`), PDF con pdf.js, torta con flechas, PDF del informe, pesos y criterios, aviso por link | Pendiente |
| 4 | Agenda con Google Calendar, entrevista técnica del líder, visto bueno, devolución, base de datos, cierre, métricas, marca por empresa | Pendiente |
| 5 | Conectar al backend (login real, CV en el servidor, permisos RLS) y retirar el prototipo | Pendiente, necesita el backend instalado |

Regla de cada etapa: lo que se pasa tiene que dar el mismo resultado que el prototipo, con una prueba que lo muestre.
