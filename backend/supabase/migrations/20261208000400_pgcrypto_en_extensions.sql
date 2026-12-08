-- En Supabase pgcrypto vive en el esquema "extensions", no en "public".
-- Las funciones que generan o comparan tokens tienen que poder encontrar gen_random_bytes() y digest().
alter function tm_crear_link(uuid, int) set search_path = public, extensions;
alter function tm_alta_por_link(text, text, text, text, text, boolean, text, text) set search_path = public, extensions;
