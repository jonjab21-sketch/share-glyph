#!/usr/bin/env bash
# usage: ship.sh <github-user> <repo>
set -euo pipefail
USER="$1"; REPO="$2"
DIR=/workspace/ghsite
URL="https://${USER}.github.io/${REPO}/"
OG="${URL}card.png"
HANDLE="@${USER}"

cd "$DIR"
cp index.html index.tpl.html
sed -e "s|@@URL@@|${URL}|g" \
    -e "s|@@OGIMAGE@@|${OG}|g" \
    -e "s|@@HANDLE@@|${HANDLE}|g" \
    -e "s|@@BEFORE@@|${BEFORE:-https://pub-a941bfd863a24f91a60e6c4979c18a84.r2.dev/pi-sandbox-uploads/393988727292039168/2026-12-23/before.html}|g" \
    -e "s|@@AFTER@@|${AFTER:-https://pub-a941bfd863a24f91a60e6c4979c18a84.r2.dev/pi-sandbox-uploads/393988727292039168/2026-12-23/after.html}|g" \
    index.tpl.html > index.html
rm index.tpl.html

echo "--- head of index.html ---"
sed -n '1,25p' index.html
