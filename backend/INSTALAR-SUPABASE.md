# Instalar el backend de NUVORA en Supabase (paso a paso)

Plan gratuito, región São Paulo, **solo datos ficticios** hasta cerrar lo legal.

Quién hace cada paso: 👤 = Matias (cuenta y claves), 🤖 = Claude (código y subida automática).

**Regla de oro:** las claves secretas (contraseña de la base, token de acceso, `service_role` / `secret`) **nunca** se pegan en el chat, en mails ni en documentos. Solo se cargan en GitHub como *secretos*. El "Reference ID" del proyecto no es secreto.

---

## 1. 👤 Crear la cuenta y el proyecto (10 min)

1. Entrar a <https://supabase.com/dashboard> → **Sign up** (lo más simple: "Continue with GitHub").
2. Crear la organización: nombre `NUVORA`, plan **Free**.
3. **New project**:
   - Name: `nuvora-piloto`
   - Database password: tocar **Generate a password** y guardarla en un gestor de contraseñas (o un lugar seguro). La vas a necesitar en el paso 3.
   - Region: **South America (São Paulo)**.
   - Si aparecen opciones de seguridad ("Enable Data API", "automatic RLS"), dejarlas como vienen.
4. Esperar 1–2 minutos a que el proyecto quede verde.
5. Ir a **Project Settings → General** y copiar el **Project ID / Reference ID** (unas 20 letras). Ese sí se puede pasar por el chat.

## 2. 👤 Crear el token de acceso (2 min)

1. Arriba a la derecha, tu avatar → **Account preferences → Access Tokens** (o <https://supabase.com/dashboard/account/tokens>).
2. **Generate new token** (es el *Personal access token*), nombre `github-nuvora`, vencimiento 30 o 90 días.
3. Copiarlo (se muestra una sola vez). **No lo pegues en el chat.**

## 3. 👤 Cargar las claves en GitHub (5 min)

En **GitHub** (no en Supabase): <https://github.com/matiasbraun2001-cmyk/TalentMatch/settings/secrets/actions> para los secretos y <https://github.com/matiasbraun2001-cmyk/TalentMatch/settings/variables/actions> para la variable. Tienen que ser *repository* secrets de **Actions** (no de Codespaces, Dependabot ni de un Environment).

Pestaña **Secrets** → *New repository secret* (dos veces):

| Nombre | Valor |
| --- | --- |
| `SUPABASE_ACCESS_TOKEN` | el token del paso 2 |
| `SUPABASE_DB_PASSWORD` | la contraseña de la base del paso 1 |

Pestaña **Variables** → *New repository variable*:

| Nombre | Valor |
| --- | --- |
| `SUPABASE_PROJECT_ID` | el Reference ID del paso 1 |

Avisarle a Claude: "listo".

## 4. 🤖 Subida automática

El flujo `.github/workflows/backend.yml` hace solo:

1. corre las 40 pruebas de permisos en un Postgres local;
2. vincula el proyecto y sube tablas, permisos, buckets `cv`/`pruebas` y la tarea diaria de borrado (`supabase db push`);
3. sube las funciones `login`, `invitar`, `subir-cv` y `purgar`;
4. hace una prueba de humo: cada función responde y rechaza lo inválido.

Se dispara con cada cambio en `backend/` y también a mano desde **Actions → Backend Supabase → Run workflow** (cuando esté en `main`). Si faltan claves, no sube nada y avisa cuáles faltan.

## 5. 👤 Crear tu usuario (3 min)

1. Supabase → **Authentication → Users → Add user → Create new user**: tu mail, una contraseña tuya, tildar **Auto Confirm User**.
2. Volver a correr el instalador (o avisarle a Claude): si todavía no hay miembros, crea "Empresa Demo (ficticia)" y le da acceso completo al primer usuario. Alternativa manual: `backend/supabase/primer-usuario.sql` en el SQL Editor (con el traductor de Chrome apagado, porque rompe el panel).

## 6. 🤖 + 👤 Prueba de punta a punta con datos ficticios

- Claude prueba el login con tu usuario (vos escribís la contraseña, no la pasás) y un link de subida con los CV ficticios de `cv-prueba/`.
- Pendiente para después: publicar `publico/subir-cv.html` en un dominio (y cargar ese dominio en la variable `TM_ORIGENES`) y conectar la app.

## Cosas a saber del plan gratuito

- Gratis: 500 MB de base, 1 GB de archivos, 500.000 llamadas a funciones por mes. Alcanza de sobra para el piloto.
- **Si el proyecto pasa 7 días sin uso, Supabase lo pausa.** Se reactiva con un botón en el panel; los datos no se pierden.
- Sin copias de seguridad descargables en Free: por eso solo datos ficticios.
