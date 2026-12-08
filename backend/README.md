# Backend de TalentMatch / NUVORA (v1)

Código del servidor sobre **Supabase** (opción A del diagnóstico): Postgres con seguridad por filas (RLS), funciones en TypeScript (Deno) y almacenamiento privado para los CV.

> **Estado (2026-12-08):** instalado en el proyecto Supabase `nuvora-piloto` (`ahzgwtdbxdeploumqhez`, plan Free, región us-east-1) **solo con datos ficticios**. Se sube con `.github/workflows/backend.yml`: 40 pruebas locales → migraciones y funciones → prueba de humo → prueba de punta a punta (20 controles, crea y borra sus propios datos).
>
> Antes de cargar CV reales: crear el proyecto en São Paulo (sa-east-1) por la transferencia internacional, cerrar lo legal y programar `purgar` (usa la clave `secret` nueva).

## Qué resuelve

| Pedido | Dónde está |
| --- | --- |
| Login real | `functions/login` (contraseña de Supabase Auth, bloqueo de 15 min tras 5 intentos fallidos, queda en auditoría) e `functions/invitar` (solo "acceso completo" invita usuarios) |
| Permisos por rol | `migrations/..._permisos.sql`: políticas RLS según la matriz de `docs/arquitectura/2026-12-08_roles-v1.md` |
| Servidor donde se guardan los CV | buckets privados `cv` y `pruebas` (`migrations/..._archivos_y_tareas.sql`), carpeta por empresa, máx. 5 MB, PDF o TXT |
| Link para que el candidato suba su CV | `tm_crear_link` (token de un solo uso guardado como hash), `functions/subir-cv` y la página `publico/subir-cv.html` |
| Borrado a los 6 / 12 meses | `tm_purgar()` cada día a las 3:00 (pg_cron) + `functions/purgar` borra los archivos |

## Roles en el servidor

| Acción | RR. HH. | Líder técnico | Administrador | Acceso completo |
| --- | --- | --- | --- | --- |
| Ver CV completo | Sí | No (solo técnicos y competencias) | Sí (solo mirar) | Sí |
| Cargar o borrar CV, agendar, estado | Sí | No | No | Sí |
| Base de datos de candidatos | Sí | No | No | Sí |
| Adjuntar y evaluar la entrevista técnica | No | **Solo el líder** | No | No |
| Pesos, criterios y marca | No | No | Sí | Sí |
| Crear link de subida de CV | Sí | No | No | Sí |

El texto del CV (`cv_texto`) no se lee directo de la tabla: se pide con `tm_ver_cv()`, que controla el rol y deja registro. Toda tabla escribe en `auditoria`, que no se puede modificar ni borrar.

## Estructura

```
backend/
  supabase/migrations/   esquema, permisos, archivos y tareas
  supabase/functions/    login, invitar, subir-cv, purgar (+ _compartido)
  publico/subir-cv.html  página pública para el candidato
  pruebas/               prueba de permisos en Postgres local (40 casos)
```

## Cómo instalarlo

Guía paso a paso (cuenta, claves en GitHub y subida automática): [INSTALAR-SUPABASE.md](INSTALAR-SUPABASE.md). Resumen manual:


1. Crear el proyecto en Supabase (región más cercana) y activar la extensión **pg_cron** en el panel.
2. Instalar la CLI de Supabase y vincular: `supabase link --project-ref <ref>`.
3. Subir las tablas y permisos: `supabase db push`.
4. Configurar el secreto con los dominios permitidos: `supabase secrets set TM_ORIGENES="https://app.dominio.com"`.
5. Subir las funciones: `supabase functions deploy login invitar subir-cv purgar`. La función `subir-cv` y `login` se despliegan con `--no-verify-jwt` porque las usa gente sin sesión.
6. Programar `purgar` una vez por día (Scheduled Functions o un cron externo) con la clave de servicio en el encabezado `Authorization: Bearer`.
7. Publicar `publico/subir-cv.html` en el dominio de la empresa y cambiar la constante `FUNCION` por la URL real de `subir-cv`.
8. Crear el primer usuario con acceso completo desde el panel (Auth → Invite) y cargarlo en `miembros`.
9. Conectar la app: cambiar el login de prueba y el guardado en memoria por llamadas a Supabase (tarea pendiente de Mateo).

Las claves nunca van en el repo ni en documentos compartidos: viven en los secretos de Supabase.

## Cómo correr las pruebas

Necesita PostgreSQL 16 instalado (`initdb`, `pg_ctl`, `psql`).

```
bash backend/pruebas/correr.sh
```

Arranca un Postgres temporal en el puerto 55432, simula lo que Supabase trae (`auth.uid()`, storage, cron), aplica las migraciones y corre 40 pruebas de permisos. Resultado al 2026-12-08: **40 de 40 pasan**. El simulador instala pgcrypto en el esquema `extensions`, igual que Supabase.

## Pendiente antes de producción

- Revisión legal del texto de consentimiento (`functions/subir-cv/consentimiento.ts`, versión `consent-v1-2026-12-08`, borrador).
- Contrato de encargado y cláusulas de transferencia internacional (ver informe legal).
- Verificación de Google para leer Gmail (permisos restringidos).
- Conectar la app al backend y una prueba de punta a punta con datos ficticios.
