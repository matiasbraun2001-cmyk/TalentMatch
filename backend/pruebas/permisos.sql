-- Pruebas de permisos por rol (PR-01, PR-02, PNF-02, PNF-04 y reglas de Matias del 2026-12-08)
\set org  '''11111111-1111-1111-1111-111111111111'''
\set org2 '''22222222-2222-2222-2222-222222222222'''
\set rrhh '''aaaaaaaa-0000-0000-0000-000000000001'''
\set lider '''aaaaaaaa-0000-0000-0000-000000000002'''
\set admin '''aaaaaaaa-0000-0000-0000-000000000003'''
\set full '''aaaaaaaa-0000-0000-0000-000000000004'''
\set otro '''aaaaaaaa-0000-0000-0000-000000000005'''

create table pruebas_resultado (n serial, prueba text, ok boolean);
grant all on pruebas_resultado to authenticated, service_role; grant usage on sequence pruebas_resultado_n_seq to authenticated, service_role;
create function ok(p text, cond boolean) returns void language sql as $$ insert into pruebas_resultado (prueba, ok) values (p, coalesce(cond,false)) $$;
grant execute on function ok(text, boolean) to authenticated, service_role;
create function falla(p text, sql text) returns void language plpgsql as $$
begin execute sql; perform ok(p, false); exception when others then perform ok(p, true); end $$;
grant execute on function falla(text, text) to authenticated, service_role;

-- Datos de ejemplo (como dueño de la base, sin RLS)
insert into organizaciones (id, nombre) values (:org, 'Empresa ejemplo'), (:org2, 'Otra empresa');
insert into miembros values (:org, :rrhh, 'rrhh', 'Paula'), (:org, :lider, 'lider', 'Mateo'), (:org, :admin, 'admin', 'Admin'), (:org, :full, 'full', 'Matias'), (:org2, :otro, 'full', 'Otro');
insert into busquedas (id, org_id, puesto) values ('b0000000-0000-0000-0000-000000000001', :org, 'Desarrollador/a Full Stack');
insert into candidatos (id, org_id, busqueda_id, nombre, mail, cv_texto) values
 ('c0000000-0000-0000-0000-000000000001', :org, 'b0000000-0000-0000-0000-000000000001', 'Tomás Quiroga', 'tomas@ejemplo.com', 'CV completo de Tomás'),
 ('c0000000-0000-0000-0000-000000000002', :org, 'b0000000-0000-0000-0000-000000000001', 'Martina Ibáñez', 'martina@ejemplo.com', 'CV completo de Martina');
insert into competencias (org_id, candidato_id, area, nombre, estado, puntaje) values
 (:org, 'c0000000-0000-0000-0000-000000000001', 'tec', 'React', 'acreditada', 9),
 (:org, 'c0000000-0000-0000-0000-000000000001', 'apt', 'Resolución de problemas', 'acreditada', 8),
 (:org, 'c0000000-0000-0000-0000-000000000001', 'soft', 'Empatía', 'a validar', 4);
insert into entrevistas (org_id, candidato_id, tipo, fecha, modalidad) values
 (:org, 'c0000000-0000-0000-0000-000000000001', 'tec', now() + interval '1 day', 'Videollamada'),
 (:org, 'c0000000-0000-0000-0000-000000000001', 'rrhh', now() + interval '2 day', 'Presencial');

-- ===== RR. HH. =====
select set_config('tm.uid', :rrhh, false); set role authenticated;
select ok('rrhh ve los 2 candidatos', (select count(*) from candidatos) = 2);
select falla('rrhh no lee cv_texto directo', 'select cv_texto from candidatos');
select ok('rrhh lee el CV con tm_ver_cv', tm_ver_cv('c0000000-0000-0000-0000-000000000001') = 'CV completo de Tomás');
select ok('rrhh ve las 2 entrevistas', (select count(*) from entrevistas) = 2);
select falla('rrhh no puede evaluar la entrevista técnica', $$insert into evaluaciones_tecnicas (org_id, candidato_id, resultado) values ('11111111-1111-1111-1111-111111111111','c0000000-0000-0000-0000-000000000001','aprueba')$$);
select falla('rrhh no cambia pesos', $$update busquedas set pesos = '{"tec":50}' where id = 'b0000000-0000-0000-0000-000000000001'$$);
update candidatos set estado = 'Entrevista hecha' where id = 'c0000000-0000-0000-0000-000000000002';
select ok('rrhh cambia el estado', (select estado from candidatos where id = 'c0000000-0000-0000-0000-000000000002') = 'Entrevista hecha');
select ok('rrhh no ve la auditoría', (select count(*) from auditoria) = 0);
select falla('rrhh no adjunta la prueba técnica', $$insert into pruebas_tecnicas (org_id, candidato_id, tipo) values ('11111111-1111-1111-1111-111111111111','c0000000-0000-0000-0000-000000000001','escrita')$$);
reset role;

-- ===== Líder técnico =====
select set_config('tm.uid', :lider, false); set role authenticated;
select ok('líder no ve la tabla de candidatos', (select count(*) from candidatos) = 0);
select ok('líder ve solo técnicos y competencias', (select count(*) from competencias) = 2 and not exists (select 1 from competencias where area = 'soft'));
select ok('líder ve solo la entrevista técnica', (select count(*) from entrevistas) = 1 and (select tipo from entrevistas limit 1) = 'tec');
select ok('vista técnica del líder sin contacto', (select count(*) from tm_candidatos_tecnicos('b0000000-0000-0000-0000-000000000001')) = 2);
select falla('líder no lee el CV', $$select tm_ver_cv('c0000000-0000-0000-0000-000000000001')$$);
insert into pruebas_tecnicas (org_id, candidato_id, tipo, notas) values (:org, 'c0000000-0000-0000-0000-000000000001', 'notas', 'Resolvió el ejercicio');
insert into evaluaciones_tecnicas (org_id, candidato_id, items, nivel, resultado) values (:org, 'c0000000-0000-0000-0000-000000000001', '{"React":4}', 4, 'aprueba');
select ok('líder evalúa la entrevista técnica', (select resultado from evaluaciones_tecnicas) = 'aprueba');
select falla('líder no agenda entrevistas', $$insert into entrevistas (org_id, candidato_id, tipo, fecha, modalidad) values ('11111111-1111-1111-1111-111111111111','c0000000-0000-0000-0000-000000000001','rrhh',now(),'Videollamada')$$);
reset role;

-- ===== Administrador (solo mira) =====
select set_config('tm.uid', :admin, false); set role authenticated;
select ok('admin ve los candidatos', (select count(*) from candidatos) = 2);
update candidatos set estado = 'Por realizar' where id = 'c0000000-0000-0000-0000-000000000002';
select ok('admin no cambia el estado', (select estado from candidatos where id = 'c0000000-0000-0000-0000-000000000002') = 'Entrevista hecha');
select falla('admin no carga CV', $$insert into candidatos (org_id, nombre) values ('11111111-1111-1111-1111-111111111111','X')$$);
update evaluaciones_tecnicas set resultado = 'no';
select ok('admin no evalúa la entrevista técnica', (select resultado from evaluaciones_tecnicas) = 'aprueba');
update busquedas set pesos = '{"tec":40,"soft":20,"apt":20,"edu":10,"exp":10}' where id = 'b0000000-0000-0000-0000-000000000001';
select ok('admin cambia pesos', (select pesos->>'tec' from busquedas) = '40');
select ok('admin ve la auditoría', (select count(*) from auditoria) > 0);
select ok('quedó registrado que RR. HH. miró un CV', exists (select 1 from auditoria where accion = 'ver_cv'));
select falla('nadie borra la auditoría', 'delete from auditoria');
reset role;

-- ===== Acceso completo =====
select set_config('tm.uid', :full, false); set role authenticated;
select falla('acceso completo no evalúa la entrevista técnica', $$insert into evaluaciones_tecnicas (org_id, candidato_id, resultado) values ('11111111-1111-1111-1111-111111111111','c0000000-0000-0000-0000-000000000002','aprueba')$$);
insert into miembros values (:org, 'aaaaaaaa-0000-0000-0000-000000000009', 'rrhh', 'Nueva persona');
select ok('acceso completo da de alta usuarios', (select count(*) from miembros where org_id = '11111111-1111-1111-1111-111111111111') = 5);
select set_config('tm.token', tm_crear_link('b0000000-0000-0000-0000-000000000001', 30), false);
select ok('se crea el link de subida', length(current_setting('tm.token')) = 48);
select falla('un usuario no llama al alta por link', $$select tm_alta_por_link('x','a','b','c','d',false,'v1','h')$$);
reset role;

-- ===== Otra empresa =====
select set_config('tm.uid', :otro, false); set role authenticated;
select ok('otra empresa no ve nada', (select count(*) from candidatos) = 0 and (select count(*) from busquedas) = 0 and (select count(*) from competencias) = 0);
reset role;

-- ===== Link del candidato (como la función subir-cv, con clave de servicio) =====
set role service_role;
select ok('el candidato sube su CV por el link', tm_alta_por_link(current_setting('tm.token'), 'Lucía Ferreyra', 'lucia@ejemplo.com', 'org/cand/cv.pdf', 'CV de Lucía', true, 'consent-v1', 'abc') is not null);
select falla('un token inventado no sirve', $$select tm_alta_por_link('token-falso','A','a@a.com','p','t',false,'v1','h')$$);
reset role;
select ok('el alta por link registró 2 consentimientos', (select count(*) from consentimientos where via = 'link') = 2);
select ok('con base aceptada vence a 12 meses', (select vence > now() + interval '11 months' from candidatos where fuente = 'link'));

-- ===== Historial del prototipo (documento de la búsqueda) =====
select set_config('tm.uid', :rrhh, false); set role authenticated;
select tm_historial_guardar(:org, 'actual', '{"puesto":"Dev","n":1,"top":"Tomás (80)","cands":[{"name":"Tomás","text":"CV secreto de Tomás","evalTec":null}]}'::jsonb);
select tm_historial_guardar(:org, 'pool', '{"items":[{"name":"Tomás","text":"CV secreto"}]}'::jsonb, 'pool');
select ok('rrhh guarda y lee el historial con el CV', tm_historial_leer(:org, 'actual')->'cands'->0->>'text' = 'CV secreto de Tomás');
select falla('nadie lee la tabla historial directo', 'select * from historial');
reset role;
select set_config('tm.uid', :lider, false); set role authenticated;
select ok('el líder lee la búsqueda SIN el texto del CV', tm_historial_leer(:org, 'actual')->'cands'->0->>'text' = '' and tm_historial_leer(:org, 'actual')->>'top' is null);
select falla('el líder no lee la base de datos', $$select tm_historial_leer('11111111-1111-1111-1111-111111111111', 'pool')$$);
select ok('el líder no ve la base en la lista', (select count(*) from tm_historial_lista(:org) where tipo = 'pool') = 0);
select tm_historial_guardar(:org, 'actual', '{"puesto":"HACKEADO","cands":[{"name":"Tomás","text":"","evalTec":{"res":"aprueba"}}]}'::jsonb);
reset role;
select ok('el líder solo guarda la entrevista técnica: el CV y el puesto no cambian',
  (select datos->'cands'->0->>'text' = 'CV secreto de Tomás' and datos->>'puesto' = 'Dev' and datos->'cands'->0->'evalTec'->>'res' = 'aprueba' from historial where clave = 'actual'));
select set_config('tm.uid', :lider, false); set role authenticated;
select falla('el líder no crea búsquedas nuevas', $$select tm_historial_guardar('11111111-1111-1111-1111-111111111111', 'otra', '{}'::jsonb)$$);
select falla('el líder no borra', $$select tm_historial_borrar('11111111-1111-1111-1111-111111111111', 'actual')$$);
reset role;
select set_config('tm.uid', :admin, false); set role authenticated;
select ok('el admin lee (solo mira)', tm_historial_leer(:org, 'actual') is not null);
select falla('el admin no guarda', $$select tm_historial_guardar('11111111-1111-1111-1111-111111111111', 'actual', '{}'::jsonb)$$);
reset role;
select set_config('tm.uid', :otro, false); set role authenticated;
select falla('otra empresa no lee el historial', $$select tm_historial_leer('11111111-1111-1111-1111-111111111111', 'actual')$$);
reset role;
select ok('el historial no copia el contenido a la auditoría', not exists (select 1 from auditoria where objeto = 'historial' and detalle::text like '%secreto%'));

-- ===== Cierre y borrado automático =====
update busquedas set estado = 'cerrada', cierre = current_date - 200 where id = 'b0000000-0000-0000-0000-000000000001';
select ok('al cerrar, los CV vencen 6 meses después del cierre', (select vence < now() from candidatos where id = 'c0000000-0000-0000-0000-000000000001'));
select ok('el borrado automático quita los vencidos', tm_purgar() = 2);
select ok('el CV de la base sigue', (select count(*) from candidatos) = 1);
select ok('los consentimientos quedan como prueba', (select count(*) from consentimientos) = 2);
select ok('los archivos borrados quedan anotados para sacarlos del bucket', (select count(*) from archivos_a_borrar) = 0);

-- ===== Bloqueo de login =====
select tm_login_fallo('x@ejemplo.com') from generate_series(1,5);
select ok('5 intentos fallidos bloquean el login', tm_login_bloqueado('x@ejemplo.com'));
select tm_login_ok('x@ejemplo.com');
select ok('un login correcto desbloquea', not tm_login_bloqueado('x@ejemplo.com'));

\echo
select n, case when ok then 'OK   ' else 'FALLA' end as resultado, prueba from pruebas_resultado order by n;
select count(*) filter (where ok) as pasaron, count(*) filter (where not ok) as fallaron from pruebas_resultado;
do $$ begin if exists (select 1 from pruebas_resultado where not ok) then raise exception 'Hay pruebas que fallaron'; end if; end $$;
