-- NUVORA · historial de búsquedas del prototipo en el servidor · 2026-12-08
-- El prototipo guarda "la búsqueda actual", las búsquedas guardadas y la base de datos como un documento (JSON).
-- Fuera de Claude ese documento vive acá, compartido por la empresa, y solo se toca con estas funciones:
--   * RR. HH. y acceso completo leen y guardan todo.
--   * El líder técnico lee SIN el texto de los CV y solo puede guardar la entrevista técnica (evalTec, test, vb).
--   * El administrador solo mira (lee sin poder guardar).
--   * La base de datos ("pool") la ven solo RR. HH. y acceso completo.
create table historial (
  org_id uuid not null references organizaciones on delete cascade,
  clave text not null check (length(clave) between 1 and 80),
  tipo text not null default 'busqueda' check (tipo in ('busqueda','pool')),
  datos jsonb not null,
  por uuid default auth.uid(),
  actualizado timestamptz not null default now(),
  vence timestamptz not null default now() + interval '6 months',
  primary key (org_id, clave)
);
create index on historial (vence);
alter table historial enable row level security;   -- sin políticas: nadie entra directo, solo por las funciones
revoke all on historial from anon, authenticated;

-- (La auditoría se escribe dentro de cada función, sin copiar el contenido, que puede tener texto de CV.)

-- Lista: lo mínimo para mostrar el historial (sin CV)
create function tm_historial_lista(org uuid)
returns table (clave text, tipo text, puesto text, n int, top text, guardado bigint, con_ia boolean)
language plpgsql stable security definer set search_path = public as $$
declare r tm_rol := tm_rol_en(org);
begin
  if r is null then raise exception 'Sin permiso'; end if;
  return query
    select h.clave, h.tipo, h.datos->>'puesto', coalesce((h.datos->>'n')::int, jsonb_array_length(coalesce(h.datos->'cands','[]'))),
           case when r = 'lider' then null else h.datos->>'top' end,
           coalesce((h.datos->>'savedAt')::bigint, (extract(epoch from h.actualizado) * 1000)::bigint),
           (h.datos->'ai') is not null and h.datos->'ai' <> 'null'::jsonb
    from historial h
    where h.org_id = org and h.vence > now() and (h.tipo = 'busqueda' or r in ('rrhh','full'));
end $$;

-- Leer un documento. El líder lo recibe sin el texto de los CV.
create function tm_historial_leer(org uuid, k text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare r tm_rol := tm_rol_en(org); h historial;
begin
  if r is null then raise exception 'Sin permiso'; end if;
  select * into h from historial where org_id = org and clave = k and vence > now();
  if h.clave is null then return null; end if;
  if h.tipo = 'pool' and r not in ('rrhh','full') then raise exception 'Sin permiso para la base de datos'; end if;
  insert into auditoria (org_id, accion, objeto, detalle) values (org, 'leer', 'historial', jsonb_build_object('clave', k));
  if r = 'lider' then
    return jsonb_set(h.datos - 'top', '{cands}', coalesce((
      select jsonb_agg((c - 'text') || jsonb_build_object('text', '')) from jsonb_array_elements(coalesce(h.datos->'cands','[]')) c), '[]'));
  end if;
  return h.datos;
end $$;

-- Guardar. RR. HH. y acceso completo: todo. Líder: solo la entrevista técnica de cada candidato. Admin: nada.
create function tm_historial_guardar(org uuid, k text, d jsonb, p_tipo text default 'busqueda') returns void
language plpgsql security definer set search_path = public as $$
declare r tm_rol := tm_rol_en(org); viejo jsonb;
begin
  if r is null or r = 'admin' then raise exception 'Sin permiso para guardar'; end if;
  if r = 'lider' then
    if p_tipo <> 'busqueda' then raise exception 'Sin permiso'; end if;
    select datos into viejo from historial where org_id = org and clave = k for update;
    if viejo is null then raise exception 'El líder no crea búsquedas'; end if;
    update historial set actualizado = now(), por = auth.uid(), datos = jsonb_set(viejo, '{cands}', coalesce((
      select jsonb_agg(oc || jsonb_build_object(
               'evalTec', coalesce(nc->'evalTec', oc->'evalTec'),
               'test', coalesce(nc->'test', oc->'test'),
               'vb', coalesce(nc->'vb', oc->'vb')) order by o)
      from jsonb_array_elements(coalesce(viejo->'cands','[]')) with ordinality as x(oc, o)
      left join lateral (select y from jsonb_array_elements(coalesce(d->'cands','[]')) y where y->>'name' = oc->>'name' limit 1) as z(nc) on true), '[]'))
    where org_id = org and clave = k;
  else
    insert into historial (org_id, clave, tipo, datos, vence)
      values (org, k, p_tipo, d, now() + case when p_tipo = 'pool' then interval '12 months' else interval '6 months' end)
    on conflict (org_id, clave) do update set datos = excluded.datos, tipo = excluded.tipo, por = auth.uid(),
      actualizado = now(), vence = excluded.vence;
  end if;
  insert into auditoria (org_id, accion, objeto, detalle) values (org, 'guardar', 'historial', jsonb_build_object('clave', k, 'tipo', p_tipo));
end $$;

create function tm_historial_borrar(org uuid, k text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not tm_es(org, array['rrhh','full']::tm_rol[]) then raise exception 'Sin permiso para borrar'; end if;
  delete from historial where org_id = org and clave = k;
  insert into auditoria (org_id, accion, objeto, detalle) values (org, 'borrar', 'historial', jsonb_build_object('clave', k));
end $$;

grant execute on function tm_historial_lista(uuid), tm_historial_leer(uuid, text), tm_historial_guardar(uuid, text, jsonb, text), tm_historial_borrar(uuid, text) to authenticated;
revoke execute on function tm_historial_lista(uuid), tm_historial_leer(uuid, text), tm_historial_guardar(uuid, text, jsonb, text), tm_historial_borrar(uuid, text) from anon;

-- El borrado automático también vence el historial (6 meses; la base de datos, 12)
create or replace function tm_purgar() returns int
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  insert into auditoria (org_id, user_id, accion, objeto, objeto_id, detalle)
    select org_id, null, 'purga', 'candidatos', id, jsonb_build_object('vence', vence) from candidatos where vence < now();
  delete from candidatos where vence < now();
  get diagnostics n = row_count;
  update links_subida set activo = false where activo and vence < now();
  delete from historial where vence < now();
  return n;
end $$;
revoke execute on function tm_purgar() from public, authenticated, anon;
