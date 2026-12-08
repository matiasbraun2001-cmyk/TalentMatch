-- TalentMatch · permisos por rol con RLS · 2026-12-08
-- Regla general: nadie ve datos de otra empresa. Dentro de la empresa, cada rol según la matriz v1.

alter table organizaciones        enable row level security;
alter table miembros              enable row level security;
alter table busquedas             enable row level security;
alter table candidatos            enable row level security;
alter table competencias          enable row level security;
alter table entrevistas           enable row level security;
alter table pruebas_tecnicas      enable row level security;
alter table evaluaciones_tecnicas enable row level security;
alter table consentimientos       enable row level security;
alter table links_subida          enable row level security;
alter table auditoria             enable row level security;

-- Atajos
-- T = todos los roles, V = ven el CV completo, E = editan candidatos
-- (se escriben literal en cada política para que se lean solas)

-- organizaciones: la ven sus miembros; marca y criterios los cambian admin y acceso completo
create policy org_ver on organizaciones for select using (tm_rol_en(id) is not null);
create policy org_editar on organizaciones for update using (tm_es(id, array['admin','full']::tm_rol[]));

-- miembros: cada uno ve a los de su empresa; usuarios y roles los gestiona el acceso completo
create policy mie_ver on miembros for select using (tm_rol_en(org_id) is not null);
create policy mie_alta on miembros for insert with check (tm_es(org_id, array['full']::tm_rol[]));
create policy mie_cambio on miembros for update using (tm_es(org_id, array['full']::tm_rol[]));
create policy mie_baja on miembros for delete using (tm_es(org_id, array['full']::tm_rol[]));

-- búsquedas: todos las ven (el líder necesita saber el puesto); crean y editan RR. HH. y acceso completo;
-- admin solo cambia pesos (lo controla el trigger tm_regla_busquedas)
create policy bus_ver on busquedas for select using (tm_rol_en(org_id) is not null);
create policy bus_alta on busquedas for insert with check (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy bus_editar on busquedas for update using (tm_es(org_id, array['rrhh','admin','full']::tm_rol[]));
create policy bus_borrar on busquedas for delete using (tm_es(org_id, array['full']::tm_rol[]));

-- candidatos: el líder NO lee la tabla (ni contacto ni CV); usa tm_candidatos_tecnicos()
create policy can_ver on candidatos for select using (tm_es(org_id, array['rrhh','admin','full']::tm_rol[]));
create policy can_alta on candidatos for insert with check (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy can_editar on candidatos for update using (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy can_borrar on candidatos for delete using (tm_es(org_id, array['rrhh','full']::tm_rol[]));
-- el texto del CV no se lee directo: solo con tm_ver_cv(), que deja registro
revoke select on candidatos from authenticated, anon;
grant select (id, org_id, busqueda_id, nombre, mail, telefono, cv_archivo, fuente, estado, en_base, vence, cargado_por, creado)
  on candidatos to authenticated;

-- competencias: el líder ve solo técnicos y competencias
create policy com_ver on competencias for select using (
  tm_es(org_id, array['rrhh','admin','full']::tm_rol[])
  or (tm_es(org_id, array['lider']::tm_rol[]) and area in ('tec','apt')));
create policy com_alta on competencias for insert with check (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy com_borrar on competencias for delete using (tm_es(org_id, array['rrhh','full']::tm_rol[]));

-- entrevistas: agendan RR. HH. y acceso completo; el líder ve solo las técnicas
create policy ent_ver on entrevistas for select using (
  tm_es(org_id, array['rrhh','admin','full']::tm_rol[])
  or (tm_es(org_id, array['lider']::tm_rol[]) and tipo = 'tec'));
create policy ent_alta on entrevistas for insert with check (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy ent_editar on entrevistas for update using (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy ent_borrar on entrevistas for delete using (tm_es(org_id, array['rrhh','full']::tm_rol[]));

-- pruebas técnicas: las adjuntan el líder y el acceso completo; las ven todos
create policy pru_ver on pruebas_tecnicas for select using (tm_rol_en(org_id) is not null);
create policy pru_alta on pruebas_tecnicas for insert with check (tm_es(org_id, array['lider','full']::tm_rol[]));
create policy pru_borrar on pruebas_tecnicas for delete using (tm_es(org_id, array['lider','full']::tm_rol[]));

-- evaluación técnica: SOLO el líder la carga o la cambia; los demás la ven
create policy eva_ver on evaluaciones_tecnicas for select using (tm_rol_en(org_id) is not null);
create policy eva_alta on evaluaciones_tecnicas for insert with check (tm_es(org_id, array['lider']::tm_rol[]));
create policy eva_editar on evaluaciones_tecnicas for update using (tm_es(org_id, array['lider']::tm_rol[]));

-- consentimientos: los ven RR. HH., admin y acceso completo; nunca se editan ni se borran
create policy con_ver on consentimientos for select using (tm_es(org_id, array['rrhh','admin','full']::tm_rol[]));
create policy con_alta on consentimientos for insert with check (tm_es(org_id, array['rrhh','full']::tm_rol[]));

-- links de subida: los gestionan RR. HH. y acceso completo
create policy lin_ver on links_subida for select using (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy lin_alta on links_subida for insert with check (tm_es(org_id, array['rrhh','full']::tm_rol[]));
create policy lin_editar on links_subida for update using (tm_es(org_id, array['rrhh','full']::tm_rol[]));

-- auditoría: la leen admin y acceso completo; nadie escribe directo (solo los triggers)
create policy aud_ver on auditoria for select using (tm_es(org_id, array['admin','full']::tm_rol[]));
revoke insert, update, delete on auditoria from authenticated, anon;

-- ---------- Funciones ----------

-- Leer el CV completo: deja registro de quién lo miró
create function tm_ver_cv(cand uuid) returns text
language plpgsql security definer set search_path = public as $$
declare o uuid; t text;
begin
  select org_id, cv_texto into o, t from candidatos where id = cand;
  if o is null or not tm_es(o, array['rrhh','admin','full']::tm_rol[]) then
    raise exception 'Sin permiso para ver este CV';
  end if;
  insert into auditoria (org_id, accion, objeto, objeto_id) values (o, 'ver_cv', 'candidatos', cand);
  return t;
end $$;

-- Vista del líder técnico: sin contacto, sin CV, solo técnicos y competencias
create function tm_candidatos_tecnicos(bus uuid)
returns table (candidato_id uuid, nombre text, tecnicas jsonb, competencias jsonb, entrevista_tecnica timestamptz, tiene_prueba boolean)
language plpgsql stable security definer set search_path = public as $$
declare o uuid;
begin
  select org_id into o from busquedas where id = bus;
  if o is null or tm_rol_en(o) is null then raise exception 'Sin permiso'; end if;
  return query
    select c.id, c.nombre,
      coalesce((select jsonb_agg(jsonb_build_object('nombre',k.nombre,'estado',k.estado,'puntaje',k.puntaje)) from competencias k where k.candidato_id=c.id and k.area='tec'),'[]'),
      coalesce((select jsonb_agg(jsonb_build_object('nombre',k.nombre,'estado',k.estado,'puntaje',k.puntaje)) from competencias k where k.candidato_id=c.id and k.area='apt'),'[]'),
      (select min(e.fecha) from entrevistas e where e.candidato_id=c.id and e.tipo='tec'),
      exists(select 1 from pruebas_tecnicas p where p.candidato_id=c.id)
    from candidatos c where c.busqueda_id = bus;
end $$;

-- Crear un link de subida: devuelve el token una sola vez; se guarda solo su hash
create function tm_crear_link(bus uuid, dias int default 30) returns text
language plpgsql security definer set search_path = public as $$
declare o uuid; tok text;
begin
  select org_id into o from busquedas where id = bus and estado = 'abierta';
  if o is null or not tm_es(o, array['rrhh','full']::tm_rol[]) then raise exception 'Sin permiso o búsqueda cerrada'; end if;
  tok := encode(gen_random_bytes(24), 'hex');
  insert into links_subida (org_id, busqueda_id, token_hash, vence)
    values (o, bus, encode(digest(tok, 'sha256'), 'hex'), now() + make_interval(days => least(greatest(dias,1),90)));
  return tok;
end $$;

-- Alta de un CV por el link (la llama solo la función subir-cv con la clave de servicio)
create function tm_alta_por_link(tok text, p_nombre text, p_mail text, p_archivo text, p_texto text,
                                 acepta_base boolean, version text, hash text) returns uuid
language plpgsql security definer set search_path = public as $$
declare l links_subida; c uuid;
begin
  select * into l from links_subida where token_hash = encode(digest(tok,'sha256'),'hex') for update;
  if l.id is null or not l.activo or l.vence < now() or l.usos >= l.usos_max then
    raise exception 'El link no es válido o venció';
  end if;
  if exists (select 1 from busquedas where id = l.busqueda_id and estado = 'cerrada') then
    raise exception 'La búsqueda ya cerró';
  end if;
  update links_subida set usos = usos + 1 where id = l.id;
  insert into candidatos (org_id, busqueda_id, nombre, mail, cv_archivo, cv_texto, fuente, en_base, cargado_por)
    values (l.org_id, l.busqueda_id, left(p_nombre,120), left(p_mail,160), p_archivo, p_texto, 'link', coalesce(acepta_base,false), null)
    returning id into c;
  insert into consentimientos (org_id, candidato_id, titular_mail, alcance, texto_version, texto_hash, via, registrado_por)
    values (l.org_id, c, p_mail, 'busqueda', version, hash, 'link', null);
  if acepta_base then
    insert into consentimientos (org_id, candidato_id, titular_mail, alcance, texto_version, texto_hash, via, registrado_por)
      values (l.org_id, c, p_mail, 'base', version, hash, 'link', null);
  end if;
  return c;
end $$;
revoke execute on function tm_alta_por_link(text,text,text,text,text,boolean,text,text) from public, authenticated, anon;

-- Borrado automático (se programa con pg_cron todos los días a las 3:00)
create function tm_purgar() returns int
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  insert into auditoria (org_id, user_id, accion, objeto, objeto_id, detalle)
    select org_id, null, 'purga', 'candidatos', id, jsonb_build_object('vence', vence) from candidatos where vence < now();
  delete from candidatos where vence < now();
  get diagnostics n = row_count;
  update links_subida set activo = false where activo and vence < now();
  return n;
end $$;
revoke execute on function tm_purgar() from public, authenticated, anon;

-- ---------- Bloqueo de login: 5 intentos fallidos = 15 minutos (RF-01) ----------
create table intentos_login (mail text not null, en timestamptz not null default now());
create index on intentos_login (mail, en);
alter table intentos_login enable row level security;   -- sin políticas: solo la clave de servicio

create function tm_login_bloqueado(p_mail text) returns boolean
language sql stable security definer set search_path = public as $$
  select count(*) >= 5 from intentos_login where mail = lower(p_mail) and en > now() - interval '15 minutes'
$$;
create function tm_login_fallo(p_mail text) returns void
language sql security definer set search_path = public as $$
  insert into intentos_login (mail) values (lower(p_mail));
$$;
create function tm_login_ok(p_mail text) returns void
language sql security definer set search_path = public as $$
  delete from intentos_login where mail = lower(p_mail);
$$;
revoke execute on function tm_login_bloqueado(text), tm_login_fallo(text), tm_login_ok(text) from public, authenticated, anon;

-- ---------- Archivos a borrar del almacenamiento ----------
-- Cuando se borra un candidato (a mano o por vencimiento) su archivo queda anotado acá;
-- la función "purgar" lo borra del bucket. Sin políticas: solo la clave de servicio.
create table archivos_a_borrar (ruta text primary key, bucket text not null default 'cv', en timestamptz not null default now());
alter table archivos_a_borrar enable row level security;
create function tm_anotar_archivo() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if old.cv_archivo is not null then insert into archivos_a_borrar (ruta) values (old.cv_archivo) on conflict do nothing; end if;
  return old;
end $$;
create trigger anotar_archivo after delete on candidatos for each row execute function tm_anotar_archivo();
