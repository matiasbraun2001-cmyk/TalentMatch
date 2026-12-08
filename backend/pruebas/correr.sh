#!/bin/bash
# Prueba las migraciones y los permisos en un Postgres 16 local (sin Supabase).
set -e
D=$(mktemp -d); PGB=/usr/lib/postgresql/16/bin
chown postgres "$D"
su postgres -c "$PGB/initdb -D $D/data -A trust -U postgres >/dev/null"
su postgres -c "$PGB/pg_ctl -D $D/data -o '-p 55432 -k $D' -l $D/log start >/dev/null"
trap 'su postgres -c "$PGB/pg_ctl -D $D/data stop -m fast >/dev/null"' EXIT
P="psql -h $D -p 55432 -U postgres -v ON_ERROR_STOP=1 -q"
$P -c "create database tm"
H=$(cd "$(dirname "$0")" && pwd)
$P -d tm -f "$H/stub_supabase.sql"
$P -d tm -f "$H/aplicar_supabase_defaults.sql"
for f in "$H"/../supabase/migrations/*.sql; do $P -d tm -f "$f"; done
$P -d tm -f "$H/permisos.sql"
