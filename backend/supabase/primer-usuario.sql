-- NUVORA · crear la empresa de prueba y darle "acceso completo" al primer usuario.
-- Se pega UNA vez en Supabase > SQL Editor, después de crear el usuario en Authentication > Users.
-- Cambiá solo el mail de la línea marcada. Datos ficticios: no cargar CV reales todavía.
with u as (
  select id from auth.users where email = lower('TU-MAIL@ejemplo.com')   -- <== tu mail
), org as (
  insert into organizaciones (nombre) values ('Empresa Demo (ficticia)') returning id
)
insert into miembros (org_id, user_id, rol, nombre)
select org.id, u.id, 'full', 'Matias' from org, u
returning org_id, user_id, rol;
-- Si no devuelve ninguna fila, el mail no coincide con el del usuario creado.
