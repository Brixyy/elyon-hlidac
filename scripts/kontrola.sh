#!/usr/bin/env bash
# Jedna kontrola serveru (společná pro řetěz hlidani.yml a potvrzeni.yml).
# Vypíše HTTP kód (000 = server neodpověděl) a skončí 0, jen když server odpovídá „připraven“.
#   bash scripts/kontrola.sh <adresa> [diag]
# S „diag“ při neúspěchu vypíše na stderr, jak dopadne zvlášť IPv4 a IPv6 a na jakou adresu (#40).
telo=$(mktemp)
trap 'rm -f "$telo"' EXIT
kod=$(curl -s -m 20 -o "$telo" -w "%{http_code}" "$1") || true
echo "${kod:-000}"
[ "$kod" = "200" ] && grep -q '"status":"ready"' "$telo" && exit 0
if [ "${2:-}" = diag ]; then
  for v in 4 6; do
    echo "Diagnostika IPv$v: $(curl -s -$v -m 8 -o /dev/null -w '%{http_code} %{remote_ip} rc=%{exitcode} %{errormsg}' "$1" || true)" >&2
  done
fi
exit 1
