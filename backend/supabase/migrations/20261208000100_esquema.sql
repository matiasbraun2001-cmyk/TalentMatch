-- TalentMatch · backend v1 (opción A: Supabase) · 2026-12-08
-- Esquema multiempresa con roles, CV en servidor, consentimientos, auditoría y link de subida.
-- Roles (docs/arquitectura/2026-12-08_roles-v1.md):
--   rrhh  = RR. HH.: todo lo del candidato, menos evaluar la entrevista técnica
--   lider = Líder técnico: solo técnicos y competencias; adjunta y evalúa la entrevista técnica
--   admin = Administrador: ve todo, no modifica candidatos; cambia pesos, criterios y marca
--   full  = Acceso completo (dueño): todo, menos evaluar la entrevista técnica

create extension if not exists pgcrypto;

create type tm_rol as enum ('rrhh','lider','admin','full');

-- ---------- Empresas y miembros ----------
create table organizaciones (
  id uuid primary key default gen_random_uuid(),
  nombre text not null check (length(nombre) between 1 and 80),
  marca jsonb not null default '{}'::jsonb,          -- colores, tipografía, textos, logo (ruta en storage)
  criterios text,                                    -- criterios de RR. HH.
  creada timestamptz not null default now()
);

create table miembros (
  org_id uuid not null references organizaciones on delete cascade,
  user_id uuid not null,                             -- auth.users.id
  rol tm_rol not null,
  nombre text,
  creado timestamptz not null default now(),
  primary key (org_id, user_id)
);
create index on miembros (user_id);

-- Rol del usuario actual en una empresa (null si no es miembro)
create function tm_rol_en(org uuid) returns tm_rol
language sql stable security definer set search_path = public as $$
  select rol from miembros where org_id = org and user_id = auth.uid()
$$;

create function tm_es(org uuid, roles tm_rol[]) returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce(tm_rol_en(org) = any(roles), false)
$$;

-- ---------- Búsquedas ----------
create table busquedas (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  puesto text not null check (length(puesto) between 1 and 160),
  requisitos text,
  area text not null default 'gen',
  pesos jsonb not null default '{"tec":25,"soft":31,"apt":23,"edu":8,"exp":13}'::jsonb,
  estado text not null default 'abierta' check (estado in ('abierta','cerrada')),
  cierre date,
  creada_por uuid default auth.uid(),
  creada timestamptz not null default now()
);
create index on busquedas (org_id);

-- ---------- Candidatos (CV en servidor) ----------
create table candidatos (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  busqueda_id uuid references busquedas on delete set null,
  nombre text not null,
  mail text,
  telefono text,
  cv_texto text,                                     -- solo se lee con tm_ver_cv() (queda auditado)
  cv_archivo text,                                   -- ruta en el bucket privado "cv": <org_id>/<candidato_id>.pdf
  fuente text not null default 'archivo' check (fuente in ('archivo','mail','pegado','link','base')),
  estado text not null default 'Por realizar' check (estado in ('Por realizar','Entrevista hecha')),
  en_base boolean not null default false,
  vence timestamptz not null default now() + interval '6 months',
  cargado_por uuid default auth.uid(),
  creado timestamptz not null default now()
);
create index on candidatos (org_id, busqueda_id);
create index on candidatos (vence);

-- Competencias detectadas por la app, con puntaje 1–10 y la evidencia citada
create table competencias (
  id bigserial primary key,
  org_id uuid not null references organizaciones on delete cascade,
  candidato_id uuid not null references candidatos on delete cascade,
  area text not null check (area in ('tec','soft','apt','edu','exp')),
  nombre text not null,
  estado text not null check (estado in ('acreditada','declarada','parcial','a validar','falta','transferible')),
  puntaje smallint check (puntaje between 1 and 10),
  evidencia text
);
create index on competencias (candidato_id);

create table entrevistas (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  candidato_id uuid not null references candidatos on delete cascade,
  tipo text not null check (tipo in ('rrhh','tec')),
  fecha timestamptz not null,
  duracion_min smallint not null default 45,
  modalidad text not null check (modalidad in ('Videollamada','Presencial','Telefónica')),
  link text, direccion text, notas text, quien text,
  evento_google text,
  creada_por uuid default auth.uid(),
  creada timestamptz not null default now()
);

create table pruebas_tecnicas (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  candidato_id uuid not null references candidatos on delete cascade,
  tipo text not null check (tipo in ('escrita','video','notas')),
  archivo text, notas text,
  subida_por uuid default auth.uid(),
  creada timestamptz not null default now()
);

create table evaluaciones_tecnicas (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  candidato_id uuid not null unique references candidatos on delete cascade,
  items jsonb not null default '{}'::jsonb,          -- {"React":4,"SQL":3}
  nivel smallint check (nivel between 1 and 5),
  resultado text not null check (resultado in ('aprueba','dudas','no')),
  comentario text,
  por uuid not null default auth.uid(),
  creada timestamptz not null default now()
);

-- ---------- Consentimientos (prueba legal; no se borran con el candidato) ----------
create table consentimientos (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  candidato_id uuid references candidatos on delete set null,
  titular_mail text,
  alcance text not null check (alcance in ('busqueda','base')),
  texto_version text not null,
  texto_hash text not null,
  via text not null check (via in ('link','rrhh')),
  otorgado timestamptz not null default now(),
  registrado_por uuid default auth.uid()
);

-- ---------- Link para que el candidato suba su CV ----------
create table links_subida (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizaciones on delete cascade,
  busqueda_id uuid not null references busquedas on delete cascade,
  token_hash text not null unique,                   -- se guarda solo el hash del token
  vence timestamptz not null default now() + interval '30 days',
  usos_max int not null default 200,
  usos int not null default 0,
  activo boolean not null default true,
  creado_por uuid default auth.uid(),
  creado timestamptz not null default now()
);

-- ---------- Auditoría (no se puede modificar ni borrar) ----------
create table auditoria (
  id bigserial primary key,
  org_id uuid,
  user_id uuid default auth.uid(),
  accion text not null,
  objeto text not null,
  objeto_id uuid,
  detalle jsonb,
  en timestamptz not null default now()
);

create function tm_auditoria_inmutable() returns trigger language plpgsql as $$
begin raise exception 'La auditoría no se puede modificar ni borrar'; end $$;
create trigger auditoria_inmutable before update or delete on auditoria
  for each row execute function tm_auditoria_inmutable();

create function tm_auditar() returns trigger
language plpgsql security definer set search_path = public as $$
declare j jsonb;
begin
  j := to_jsonb(coalesce(new, old));
  insert into auditoria (org_id, accion, objeto, objeto_id, detalle)
  values (coalesce(j->>'org_id', j->>'id')::uuid, lower(tg_op), tg_table_name,
          case when tg_table_name = 'miembros' then (j->>'user_id')::uuid else (j->>'id')::uuid end,
          case when tg_op = 'UPDATE' then jsonb_build_object('cambios',
            (select jsonb_object_agg(k, to_jsonb(new)->k) from jsonb_object_keys(to_jsonb(new)) k
              where to_jsonb(new)->k is distinct from to_jsonb(old)->k and k <> 'cv_texto')) else null end);
  return coalesce(new, old);
end $$;

create trigger aud_busquedas after insert or update or delete on busquedas for each row execute function tm_auditar();
create trigger aud_candidatos after insert or update or delete on candidatos for each row execute function tm_auditar();
create trigger aud_entrevistas after insert or update or delete on entrevistas for each row execute function tm_auditar();
create trigger aud_pruebas after insert or update or delete on pruebas_tecnicas for each row execute function tm_auditar();
create trigger aud_evaluaciones after insert or update or delete on evaluaciones_tecnicas for each row execute function tm_auditar();
create trigger aud_consent after insert on consentimientos for each row execute function tm_auditar();
create trigger aud_miembros after insert or update or delete on miembros for each row execute function tm_auditar();
create trigger aud_links after insert or update on links_subida for each row execute function tm_auditar();
create trigger aud_org after update on organizaciones for each row execute function tm_auditar();

-- ---------- Reglas que RLS no cubre por columna ----------
-- Pesos y requisitos de cálculo: solo admin o acceso completo. RR. HH. crea la búsqueda con los pesos del rubro.
create function tm_regla_busquedas() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if tg_op = 'UPDATE' and new.pesos is distinct from old.pesos
     and not tm_es(new.org_id, array['admin','full']::tm_rol[]) then
    raise exception 'Solo el administrador o el acceso completo cambian los pesos';
  end if;
  if tg_op = 'UPDATE' and new.estado = 'cerrada' and old.estado = 'abierta' then
    new.cierre := coalesce(new.cierre, current_date);
  end if;
  return new;
end $$;
create trigger regla_busquedas before update on busquedas for each row execute function tm_regla_busquedas();

-- Vencimiento: 6 meses desde el cierre de la búsqueda; 12 meses si pasa a la base.
create function tm_regla_vence() returns trigger language plpgsql as $$
begin
  if new.en_base and (tg_op = 'INSERT' or not old.en_base) then
    new.vence := now() + interval '12 months';
  end if;
  return new;
end $$;
create trigger regla_vence before insert or update on candidatos for each row execute function tm_regla_vence();

create function tm_cierre_vence() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.estado = 'cerrada' and old.estado = 'abierta' then
    update candidatos set vence = (new.cierre + interval '6 months')
      where busqueda_id = new.id and not en_base;
  end if;
  return new;
end $$;
create trigger cierre_vence after update on busquedas for each row execute function tm_cierre_vence();

-- El líder solo evalúa; nadie más puede cargar la evaluación técnica (pedido de Matias, 2026-12-08)
-- (lo controla RLS; este trigger fija el autor)
create function tm_regla_eval() returns trigger language plpgsql as $$
begin new.por := auth.uid(); return new; end $$;
create trigger regla_eval before insert or update on evaluaciones_tecnicas for each row execute function tm_regla_eval();
