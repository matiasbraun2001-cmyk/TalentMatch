# Guía para revisar el código de TalentMatch

Para quien revisa el código a pedido de Matias. Primero conviene leer [HISTORIA-DEL-PROYECTO.md](HISTORIA-DEL-PROYECTO.md) (unos 15 minutos), que cuenta qué se pidió y por qué.

Todo el código lo escribió un asistente de IA (Claude), con pruebas automáticas. Una mirada humana con experiencia vale mucho, sobre todo en los puntos de la sección 4.

## 1. Cómo correrlo

**App nueva** (React 19 + TypeScript 5.9 + Vite 8 + Vitest 4):

```
cd app
npm install          # .npmrc ya trae legacy-peer-deps
npm test             # 38 pruebas
npm run typecheck
npm run dev          # http://localhost:5173
```

Para que Calendar y Drive funcionen hace falta `VITE_GOOGLE_CLIENT_ID` en `app/.env.local` (ver `app/README.md`). Sin él, la app funciona igual y lo avisa.

Usuarios de prueba: `rrhh@talentmatch.demo`, `lider@talentmatch.demo` y `admin@talentmatch.demo`, con cualquier contraseña. Cualquier otro mail entra con acceso completo.

**Backend** (Supabase, sin desplegar): `backend/README.md`. Las pruebas de permisos corren con `backend/pruebas/correr.sh` contra un Postgres local.

**Prototipo:** `prototipo/talentmatch.html` se abre en el navegador, pero la IA y los conectores (Gmail, Calendar, Drive) funcionan solo cuando la página está publicada dentro de Claude. Las pruebas `tests/pw*.js` usan Playwright y esperan el HTML en `/tmp/tm/` (hay que ajustar la ruta).

## 2. Por dónde empezar a leer

1. **El motor de puntaje:** `app/src/motor/`. Es el corazón.
   - `datos.ts`: áreas, rubros, términos y pesos.
   - `texto.ts`: normalización y coincidencias.
   - `busqueda.ts`: lectura del aviso.
   - `experiencia.ts`: años y tipo de experiencia.
   - `puntaje.ts`: el análisis.
   - `__tests__/paridad.test.ts`: confirma que da lo mismo que el prototipo.
2. **Roles y permisos:**
   - `app/src/roles.ts`: lo que se muestra en pantalla.
   - `backend/supabase/migrations/20261208000200_permisos.sql`: la seguridad real, con RLS.
3. **Proceso del candidato:**
   - `app/src/proceso.ts`: reglas de agenda, evaluación técnica, visto bueno y devolución. Ahí está `calSafe`, que limpia la invitación.
   - `app/src/componentes/Proceso.tsx`: la pantalla.
4. **Integración con Google:** `app/src/google.ts`. Usa Google Identity Services y la API REST; pide los permisos mínimos `calendar.events` y `drive.file`.
5. **Marco comparativo con IA (prototipo):** `prototipo/patch-2026-12-08z.py`. Son el prompt, `mScrub` (saca los datos personales) y `mCheck` (verifica cada cita contra el CV).

## 3. Decisiones que pueden parecer raras (y por qué están)

- **Prototipo en un solo HTML con parches de Python:** permitía publicarlo como página dentro de Claude y registrar cada cambio. Es deuda conocida: por eso existe `app/`.
- **Puntaje por palabras clave y no por IA:** para que sea explicable y reproducible, y para poder probar que no hay sesgo.
- **Permisos solo de pantalla en el prototipo y en `app/`:** todavía no hay servidor. La seguridad real es la RLS del backend.
- **`@ts-nocheck` en `busqueda.ts` y `puntaje.ts`:** se migraron tal cual para mantener la paridad exacta. Tiparlos es una tarea pendiente.
- **Carpeta de Drive con un id fijo en el prototipo** (`patch-2026-12-08aa.py`): es la carpeta de Matias. No es un secreto, porque sin su sesión de Google no da acceso a nada. Si no existe, la app crea otra.
- **Carpetas `apps/`, `packages/`, `db/`:** quedaron de la estructura inicial y están vacías o reservadas. La app real está en `app/`.

## 4. Dónde más sirve una segunda mirada

1. **Seguridad del backend:** las políticas RLS por rol y empresa, la función de login (bloqueo tras 5 intentos), la subida pública de CV y el borrado automático.
2. **Datos personales hacia la IA:** si `mScrub` deja pasar algo. Mails, teléfonos, links y renglones con edad, DNI, domicilio y similares se reemplazan, pero es una lista de patrones.
3. **El motor:** si las reglas (sinónimos por rubro, tope de blandas, castigo a la sobreafirmación, tipos de experiencia) tienen casos borde que den puntajes injustos.
4. **`google.ts`:** manejo de tokens, errores y la subida multipart a Drive.
5. **Accesibilidad y estructura de los componentes** de `app/`, y qué conviene separar más.
6. **Pruebas:** si cubren lo importante, o si hay pruebas que pasan "por casualidad".

## 5. Lo que no hay que buscar

- **Claves o contraseñas:** no hay. Se revisó antes de subir el código.
- **CV reales:** no hay. Todos los CV son ficticios.
- **Logos de terceros:** no hay. Los temas "Banco azul" y "Banco rojo" son ejemplos genéricos.
