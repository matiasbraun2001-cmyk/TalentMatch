-- TalentMatch · archivos privados y tareas programadas · 2026-12-08
-- Bucket privado "cv": rutas <org_id>/<candidato_id>/<archivo>. Cifrado en reposo lo da el proveedor (AES-256).
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('cv', 'cv', false, 5242880, array['application/pdf','text/plain'])
on conflict (id) do nothing;

-- Leer: RR. HH., admin y acceso completo (el líder no ve el archivo del CV)
create policy cv_leer on storage.objects for select to authenticated
  using (bucket_id = 'cv' and tm_es(((storage.foldername(name))[1])::uuid, array['rrhh','admin','full']::tm_rol[]));
-- Subir y borrar: RR. HH. y acceso completo (el link del candidato sube con la clave de servicio)
create policy cv_subir on storage.objects for insert to authenticated
  with check (bucket_id = 'cv' and tm_es(((storage.foldername(name))[1])::uuid, array['rrhh','full']::tm_rol[]));
create policy cv_borrar on storage.objects for delete to authenticated
  using (bucket_id = 'cv' and tm_es(((storage.foldername(name))[1])::uuid, array['rrhh','full']::tm_rol[]));

-- Pruebas técnicas: bucket privado "pruebas"; las sube el líder o el acceso completo, las ven todos los de la empresa
insert into storage.buckets (id, name, public, file_size_limit)
values ('pruebas', 'pruebas', false, 524288000) on conflict (id) do nothing;
create policy pru_leer on storage.objects for select to authenticated
  using (bucket_id = 'pruebas' and tm_rol_en(((storage.foldername(name))[1])::uuid) is not null);
create policy pru_subir on storage.objects for insert to authenticated
  with check (bucket_id = 'pruebas' and tm_es(((storage.foldername(name))[1])::uuid, array['lider','full']::tm_rol[]));

-- Borrado automático todos los días a las 3:00 (hora del servidor)
-- pg_cron: se activa solo si el servidor lo ofrece (Supabase sí; el Postgres de pruebas usa un simulador)
do $$ begin
  if exists (select 1 from pg_available_extensions where name = 'pg_cron') then
    create extension if not exists pg_cron;
  end if;
end $$;
select cron.schedule('tm-purgar', '0 3 * * *', $$select tm_purgar()$$);
