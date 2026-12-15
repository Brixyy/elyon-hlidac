#!/usr/bin/env bash
# Jedna kontrola serveru (společná pro řetěz hlidani.yml a potvrzeni.yml).
# Vypíše HTTP kód (000 = server neodpověděl) a skončí 0, jen když server odpovídá „připraven“.
#   bash scripts/kontrola.sh <adresa>
telo=$(mktemp)
trap 'rm -f "$telo"' EXIT
kod=$(curl -s -m 20 -o "$telo" -w "%{http_code}" "$1") || true
echo "${kod:-000}"
[ "$kod" = "200" ] && grep -q '"status":"ready"' "$telo"
