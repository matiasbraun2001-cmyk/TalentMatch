#!/bin/bash
# Prueba de punta a punta contra el proyecto real de Supabase, SOLO con datos ficticios.
# Crea una empresa y usuarios de prueba, recorre el circuito y al final borra todo lo que creó.
# Necesita: SUPABASE_ACCESS_TOKEN y SUPABASE_PROJECT_ID (no imprime ninguna clave).
set -uo pipefail
REF="$SUPABASE_PROJECT_ID"; API="https://api.supabase.com/v1/projects/$REF"; URL="https://$REF.supabase.co"
H="$(cd "$(dirname "$0")" && pwd)"; CV="$H/../../tests/fixtures/cv-prueba/CV_A_Lucia_Ferreyra.pdf"
ok=0; mal=0
chequear() { if [ "$2" = "$3" ]; then echo "✔ $1"; ok=$((ok+1)); else echo "✘ $1 (esperado: $3, obtenido: $2)"; mal=$((mal+1)); fi; }
sql() { curl -sS -X POST "$API/database/query" -H "Authorization: Bearer $SUPABASE_ACCESS_TOKEN" -H "Content-Type: application/json" -d "$(jq -n --arg q "$1" '{query:$q}')"; }

# Claves del proyecto (se ocultan en el registro)
KEYS=$(curl -sS "$API/api-keys?reveal=true" -H "Authorization: Bearer $SUPABASE_ACCESS_TOKEN")
ANON=$(jq -r '([.[]|select(.name=="anon")][0].api_key) // ([.[]|select(.type=="publishable")][0].api_key) // empty' <<<"$KEYS")
SERV=$(jq -r '([.[]|select(.name=="service_role")][0].api_key) // ([.[]|select(.type=="secret")][0].api_key) // empty' <<<"$KEYS")
[ -n "${GITHUB_ACTIONS:-}" ] && { echo "::add-mask::$ANON"; echo "::add-mask::$SERV"; }
PUBL=$(jq -r '([.[]|select(.type=="publishable")][0].api_key) // empty' <<<"$KEYS")
echo "Clave pública (publishable, va en la app; no es secreta): $PUBL"
SECR=$(jq -r '([.[]|select(.type=="secret")][0].api_key) // empty' <<<"$KEYS")
[ -n "${GITHUB_ACTIONS:-}" ] && [ -n "$SECR" ] && echo "::add-mask::$SECR"
echo "Claves del proyecto: $(jq -c '[.[] | {name, type, largo: (.api_key|length)}]' <<<"$KEYS")"
[ -n "$ANON" ] && [ -n "$SERV" ] || { echo "No se pudieron leer las claves del proyecto"; exit 1; }
echo "Región del proyecto: $(curl -sS "$API" -H "Authorization: Bearer $SUPABASE_ACCESS_TOKEN" | jq -r .region)"

PASS="E2e-$(openssl rand -hex 12)"; SUF=$(openssl rand -hex 3)
M_RRHH="e2e-rrhh-$SUF@nuvora.test"; M_LIDER="e2e-lider-$SUF@nuvora.test"
alta() { curl -sS -X POST "$URL/auth/v1/admin/users" -H "apikey: $SERV" -H "Authorization: Bearer $SERV" -H "Content-Type: application/json" \
  -d "$(jq -n --arg e "$1" --arg p "$PASS" '{email:$e,password:$p,email_confirm:true}')" | jq -r .id; }
U_RRHH=$(alta "$M_RRHH"); U_LIDER=$(alta "$M_LIDER")
ORG=$(sql "insert into organizaciones (nombre) values ('E2E prueba automática $SUF') returning id" | jq -r '.[0].id')
sql "insert into miembros (org_id,user_id,rol,nombre) values ('$ORG','$U_RRHH','rrhh','E2E RRHH'),('$ORG','$U_LIDER','lider','E2E Líder')" >/dev/null

limpiar() {
  echo "--- Limpieza"
  sql "delete from organizaciones where id = '$ORG'" >/dev/null
  r=$(curl -sS -X POST "$URL/functions/v1/purgar" -H "Authorization: Bearer $SERV")
  if [ -n "$SECR" ] && ! jq -e '.candidatos_borrados' <<<"$r" >/dev/null 2>&1; then
    echo "purgar con clave service_role: $r; pruebo con la clave secret"
    r=$(curl -sS -X POST "$URL/functions/v1/purgar" -H "Authorization: Bearer $SECR")
  fi
  echo "purgar: $r"
  jq -e '.candidatos_borrados' <<<"$r" >/dev/null 2>&1; chequear "La tarea de borrado (purgar) funciona" "$?" "0"
  for u in "$U_RRHH" "$U_LIDER"; do curl -sS -o /dev/null -X DELETE "$URL/auth/v1/admin/users/$u" -H "apikey: $SERV" -H "Authorization: Bearer $SERV"; done
  quedan=$(sql "select (select count(*) from organizaciones where id='$ORG') + (select count(*) from auth.users where email like 'e2e-%@nuvora.test') + (select count(*) from storage.objects where bucket_id='cv' and name like '$ORG/%') as n" | jq -r '.[0].n')
  chequear "No queda nada de la prueba (empresa, usuarios, archivos)" "$quedan" "0"
}
trap limpiar EXIT

echo "--- Login"
c=$(curl -sS -o /tmp/l.json -w '%{http_code}' -X POST "$URL/functions/v1/login" -H "Content-Type: application/json" -d "$(jq -n --arg m "$M_RRHH" '{mail:$m,password:"mala"}')")
chequear "Contraseña mala se rechaza" "$c" "401"
c=$(curl -sS -o /tmp/l.json -w '%{http_code}' -X POST "$URL/functions/v1/login" -H "Content-Type: application/json" -d "$(jq -n --arg m "$M_RRHH" --arg p "$PASS" '{mail:$m,password:$p}')")
chequear "RR. HH. entra con su contraseña" "$c" "200"
T_RRHH=$(jq -r .session.access_token /tmp/l.json); echo "::add-mask::$T_RRHH"
chequear "El login devuelve el rol rrhh" "$(jq -r '.roles[0].rol' /tmp/l.json)" "rrhh"
curl -sS -o /tmp/l2.json -X POST "$URL/functions/v1/login" -H "Content-Type: application/json" -d "$(jq -n --arg m "$M_LIDER" --arg p "$PASS" '{mail:$m,password:$p}')"
T_LIDER=$(jq -r .session.access_token /tmp/l2.json); echo "::add-mask::$T_LIDER"

rest() { curl -sS -X "$1" "$URL/rest/v1/$2" -H "apikey: $ANON" -H "Authorization: Bearer $3" -H "Content-Type: application/json" -H "Prefer: return=representation" ${4:+-d "$4"}; }

echo "--- Búsqueda y link de subida"
BUS=$(rest POST busquedas "$T_RRHH" "$(jq -n --arg o "$ORG" '{org_id:$o,puesto:"Desarrollador/a Junior (ficticio)"}')" | jq -r '.[0].id')
[ "$BUS" != "null" ] && [ -n "$BUS" ]; chequear "RR. HH. crea una búsqueda" "$?" "0"
r=$(rest POST busquedas "$T_LIDER" "$(jq -n --arg o "$ORG" '{org_id:$o,puesto:"No debería"}')")
chequear "El líder NO puede crear búsquedas" "$(jq -r 'if type=="array" then "creó" else "rechazado" end' <<<"$r")" "rechazado"
TOK=$(rest POST rpc/tm_crear_link "$T_RRHH" "$(jq -n --arg b "$BUS" '{bus:$b}')" | jq -r .)
chequear "RR. HH. genera un link de subida" "${#TOK}" "48"; [ "${#TOK}" = 48 ] || echo "  respuesta: $TOK"
r=$(rest POST rpc/tm_crear_link "$T_LIDER" "$(jq -n --arg b "$BUS" '{bus:$b}')")
chequear "El líder NO puede generar links" "$(jq -r 'if type=="string" then "generó" else "rechazado" end' <<<"$r")" "rechazado"

echo "--- El candidato sube su CV (ficticio)"
c=$(curl -sS -o /tmp/s.json -w '%{http_code}' -X POST "$URL/functions/v1/subir-cv" -F "token=$TOK" -F "nombre=Lucía Ferreyra (ficticia)" -F "mail=lucia.ficticia@nuvora.test" -F "acepta_busqueda=si" -F "archivo=@$CV;type=application/pdf")
chequear "Subida con el link" "$c" "200"; [ "$c" = 200 ] || echo "  respuesta: $(cat /tmp/s.json)"; CAND=$(jq -r .id /tmp/s.json)
c=$(curl -sS -o /dev/null -w '%{http_code}' -X POST "$URL/functions/v1/subir-cv" -F "token=$TOK" -F "nombre=Sin consentimiento" -F "mail=x@nuvora.test" -F "archivo=@$CV;type=application/pdf")
chequear "Sin aceptar el uso de datos se rechaza" "$c" "400"
printf 'no es un pdf' > /tmp/falso.pdf
c=$(curl -sS -o /dev/null -w '%{http_code}' -X POST "$URL/functions/v1/subir-cv" -F "token=$TOK" -F "nombre=Archivo falso" -F "mail=x@nuvora.test" -F "acepta_busqueda=si" -F "archivo=@/tmp/falso.pdf;type=application/pdf")
chequear "Un archivo que no es PDF se rechaza" "$c" "415"

echo "--- Permisos sobre el candidato"
chequear "RR. HH. ve al candidato" "$(rest GET "candidatos?id=eq.$CAND&select=nombre" "$T_RRHH" | jq -r '.[0].nombre')" "Lucía Ferreyra (ficticia)"
chequear "El líder NO ve la tabla de candidatos (contacto)" "$(rest GET "candidatos?id=eq.$CAND&select=mail" "$T_LIDER" | jq -r 'length')" "0"
r=$(rest POST rpc/tm_ver_cv "$T_LIDER" "$(jq -n --arg c "$CAND" '{cand:$c}')")
chequear "El líder NO puede abrir el CV completo" "$(jq -r 'if type=="object" and has("message") then "rechazado" else "abrió" end' <<<"$r")" "rechazado"
chequear "El líder ve la vista técnica" "$(rest POST rpc/tm_candidatos_tecnicos "$T_LIDER" "$(jq -n --arg b "$BUS" '{bus:$b}')" | jq -r '.[0].nombre')" "Lucía Ferreyra (ficticia)"
RUTA=$(rest GET "candidatos?id=eq.$CAND&select=cv_archivo" "$T_RRHH" | jq -r '.[0].cv_archivo')
c=$(curl -sS -o /dev/null -w '%{http_code}' "$URL/storage/v1/object/cv/$RUTA" -H "apikey: $ANON" -H "Authorization: Bearer $T_RRHH")
chequear "RR. HH. descarga el PDF del servidor" "$c" "200"
c=$(curl -sS -o /dev/null -w '%{http_code}' "$URL/storage/v1/object/cv/$RUTA" -H "apikey: $ANON" -H "Authorization: Bearer $T_LIDER")
[ "$c" != "200" ]; chequear "El líder NO descarga el PDF" "$?" "0"
c=$(curl -sS -o /dev/null -w '%{http_code}' "$URL/storage/v1/object/cv/$RUTA" -H "apikey: $ANON")
[ "$c" != "200" ]; chequear "Sin sesión nadie descarga el PDF" "$?" "0"
chequear "Quedó registrado el consentimiento" "$(sql "select count(*) as n from consentimientos where candidato_id='$CAND'" | jq -r '.[0].n')" "1"

if [ -d "$H/../../app/node_modules" ]; then
  echo "--- La app (app/src/servidor.ts) contra el servidor real"
  (cd "$H/../../app" && NUVORA_URL="$URL" NUVORA_CLAVE="${PUBL:-$ANON}" NUVORA_MAIL_RRHH="$M_RRHH" NUVORA_MAIL_LIDER="$M_LIDER" NUVORA_PASS="$PASS" \
    npx vitest run src/__tests__/servidor.integracion.test.ts --reporter verbose > /tmp/integracion.log 2>&1)
  c=$?
  grep -E "✓|×|✗|FAIL|Error|expected|Tests " /tmp/integracion.log
  chequear "La app funciona contra el servidor real (prueba de integración)" "$c" "0"
  if [ -d "$H/../../app/dist-prototipo" ]; then
    echo "--- El prototipo publicado, en un navegador, contra el servidor real"
    (cd "$H/../../app" && NV_DIST="$PWD/dist-prototipo" NV_MAIL_RRHH="$M_RRHH" NV_MAIL_LIDER="$M_LIDER" NV_PASS="$PASS" node scripts/prueba-prototipo-web.mjs)
    chequear "El prototipo publicado funciona contra el servidor (navegador)" "$?" "0"
  fi
fi

echo "--- Resultado: $ok bien, $mal mal"
trap - EXIT; limpiar
echo "=== TOTAL: $ok bien, $mal mal"
[ "$mal" = 0 ]
