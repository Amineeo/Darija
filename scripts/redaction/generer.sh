#!/usr/bin/env bash
# Écrit les unités, importe leurs sons, valide le contenu : bash scripts/redaction/generer.sh 37 38
set -euo pipefail
ici="$(cd "$(dirname "$0")" && pwd)"; racine="$(cd "$ici/../.." && pwd)"
python3 "$ici/ecrire.py" "$@"
prefixes=()
for n in "$@"; do prefixes+=("$(basename "$(ls -d "$racine"/content/unites/*-"$n"-*)" | cut -c1-5)"); done
sons="$(mktemp -d)"; trap 'rm -rf "$sons"' EXIT
python3 "$ici/extraire.py" "$sons" "${prefixes[@]}"
for p in "${prefixes[@]}"; do rm -rf "$racine/public/audio/$p"; done
cd "$racine"
npm run -s audio:import -- "$sons" 2>&1 | tail -8
npm run -s content:validate 2>&1 | tail -30 | cut -c1-250
